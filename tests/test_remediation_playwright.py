"""Real Chromium checks for v0.4.0 remediation behaviour that needs a DOM.

The component in these tests is mounted with the same Components v2 JavaScript
and CSS used by Streamlit. IndexedDB is a real browser database on loopback.
"""

from __future__ import annotations

import importlib
import shutil
import sys
import threading
import types
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def browser_component():
    pytest.importorskip("playwright.sync_api")
    if "streamlit" not in sys.modules:
        sys.modules["streamlit"] = types.ModuleType("streamlit")
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    return importlib.import_module("ui.browser_history")


@pytest.fixture
def loopback_page(browser_component):
    from playwright.sync_api import sync_playwright

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"<!doctype html><html lang=\"en\"><head></head><body></body></html>")

        def log_message(self, *_args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    component_js = browser_component.COMPONENT_JS.replace(
        "export default function(component) {", "function init(component) {", 1
    )
    chromium_path = shutil.which("chromium") or shutil.which("chromium-browser")

    with sync_playwright() as playwright:
        launch_args = {"headless": True, "args": ["--no-sandbox"]}
        if chromium_path:
            launch_args["executable_path"] = chromium_path
        try:
            browser = playwright.chromium.launch(**launch_args)
        except Exception as error:
            server.shutdown()
            pytest.skip(f"Chromium cannot launch in this environment: {error}")
        context = browser.new_context()
        page = context.new_page()
        try:
            try:
                page.goto(f"http://127.0.0.1:{server.server_port}/", timeout=5000)
            except Exception as error:
                if "ERR_BLOCKED_BY_ADMINISTRATOR" in str(error):
                    pytest.skip("Browser navigation to loopback is blocked by this sandbox policy.")
                raise
            page.set_content(browser_component.COMPONENT_HTML)
            page.add_style_tag(content=browser_component.COMPONENT_CSS)
            page.add_script_tag(content=component_js)
            yield page, context, browser_component
        finally:
            context.close()
            browser.close()
            server.shutdown()


def _record():
    return {
        "id": "remediation-checkin-001",
        "created_at": "2026-12-10T01:00:00.000Z",
        "responses": {
            "sleep_band": "7_to_under_8",
            "workload_level": 4,
            "screen_band": "2_to_4",
            "break_frequency": 4,
            "fatigue_frequency": 3,
        },
        "analysis": {
            "fatigue_score": 2,
            "fatigue_level": "moderate",
            "factor_scores": {"sleep": 1, "workload": 2, "screen_time": 1, "breaks": 2},
            "possible_factors": [{"key": "workload", "score": 2}],
            "recommendations": [{"id": "rec_workload"}, {"id": "rec_breaks"}, {"id": "rec_general_week"}],
        },
    }


def _mount(page, component, data):
    page.evaluate(
        """(data) => {
          window.__faTriggers = [];
          window.__faDispose = init({
            parentElement: document,
            data,
            setTriggerValue: (key, value) => window.__faTriggers.push([key, value])
          });
        }""",
        data,
    )


def _read_db(page):
    return page.evaluate(
        """async () => {
          const request = indexedDB.open('fatigue-analysis-browser-history', 1);
          const db = await new Promise((resolve, reject) => {
            request.onsuccess = () => resolve(request.result);
            request.onerror = () => reject(request.error);
          });
          const tx = db.transaction(['entries', 'summaries', 'meta'], 'readonly');
          const read = (name) => new Promise((resolve, reject) => {
            const req = tx.objectStore(name).getAll();
            req.onsuccess = () => resolve(req.result);
            req.onerror = () => reject(req.error);
          });
          const [entries, summaries, meta] = await Promise.all(['entries','summaries','meta'].map(read));
          db.close();
          return {entries, summaries, meta};
        }"""
    )


def test_f10_enabling_from_history_saves_once_and_stays_idempotent(loopback_page):
    page, _context, component = loopback_page
    record = _record()
    labels = component.build_browser_labels("ru")
    data = {"mode": "history", "lang": "ru", "labels": labels, "locale": "ru-RU", "record": record, "theme": "light"}
    _mount(page, component, data)
    page.wait_for_selector("button[data-action='enable-saving']")
    assert _read_db(page)["entries"] == []

    page.locator("button[data-action='enable-saving']").click()
    page.wait_for_function("window.__faTriggers.some(([key]) => key === 'saved')")
    saved = _read_db(page)
    assert len(saved["entries"]) == 1
    assert saved["summaries"][0]["entry_count"] == 1
    assert saved["entries"][0]["summary_date"] == "2026-12-10"

    # Component rerun in History mode, then the Overview component on the same
    # page: the stable record id must keep both entries and summaries at one.
    page.evaluate("window.__faDispose && window.__faDispose()")
    _mount(page, component, {**data, "mode": "overview"})
    page.wait_for_timeout(1200)
    assert _read_db(page)["summaries"][0]["entry_count"] == 1

    page.evaluate("window.__faDispose && window.__faDispose()")
    _mount(page, component, data)
    page.wait_for_timeout(1200)
    final = _read_db(page)
    assert len(final["entries"]) == 1
    assert final["summaries"][0]["entry_count"] == 1


def test_f02_root_language_uses_the_validated_allowlist(loopback_page):
    page, _context, component = loopback_page
    labels = component.build_browser_labels("en")
    _mount(page, component, {"mode": "history", "lang": "ru", "labels": labels, "locale": "ru-RU", "record": None, "theme": "light"})
    page.wait_for_timeout(300)
    assert page.evaluate("() => document.documentElement.lang") == "ru"

    page.evaluate("window.__faDispose && window.__faDispose()")
    _mount(page, component, {"mode": "history", "lang": "en", "labels": labels, "locale": "en-US", "record": None, "theme": "light"})
    page.wait_for_timeout(300)
    assert page.evaluate("() => document.documentElement.lang") == "en"


def test_f03_collapsed_sidebar_content_does_not_keep_inert_when_opened(loopback_page):
    page, _context, component = loopback_page
    page.evaluate(
        """() => {
          const sidebar = document.createElement('section');
          sidebar.setAttribute('data-testid', 'stSidebar');
          sidebar.setAttribute('data-collapsed', 'true');
          const content = document.createElement('div');
          content.setAttribute('data-testid', 'stSidebarContent');
          content.innerHTML = '<button id="hidden-button">Hidden</button>';
          sidebar.appendChild(content);
          document.body.appendChild(sidebar);
        }"""
    )
    labels = component.build_browser_labels("en")
    _mount(page, component, {"mode": "history", "lang": "en", "labels": labels, "locale": "en-US", "record": None, "theme": "light"})
    page.wait_for_function("() => {const c=document.querySelector('[data-testid=\"stSidebarContent\"]'); return c && c.hasAttribute('inert');}")

    page.evaluate(
        """() => document.querySelector('[data-testid="stSidebar"]').setAttribute('data-collapsed', 'false')"""
    )
    page.wait_for_function("() => !document.querySelector('[data-testid=\"stSidebarContent\"]').hasAttribute('inert')")
