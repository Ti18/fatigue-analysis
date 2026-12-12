"""Real Chromium integration checks for the browser-local IndexedDB component.

The test uses the same component JavaScript/CSS/HTML as Streamlit Components v2,
with a small adapter to mount it in a regular document. No user data or network
service is involved; the HTTP server is bound to loopback only.
"""

from __future__ import annotations

import importlib
import json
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
        # Streamlit is not needed to assemble the static component harness.
        sys.modules["streamlit"] = types.ModuleType("streamlit")
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    module = importlib.import_module("ui.browser_history")
    return module


@pytest.fixture
def loopback_page(browser_component):
    from playwright.sync_api import sync_playwright

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"<!doctype html><html><head></head><body></body></html>")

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
        "id": "playwright-checkin-001",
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


def test_indexeddb_opt_in_idempotency_timezone_delete_and_atomic_clear(loopback_page):
    page, context, component = loopback_page
    cdp = context.new_cdp_session(page)
    cdp.send("Emulation.setTimezoneOverride", {"timezoneId": "Europe/Berlin"})
    assert page.evaluate("() => Intl.DateTimeFormat().resolvedOptions().timeZone") == "Europe/Berlin"
    record = _record()
    labels = component.build_browser_labels("ru")
    data = {"mode": "overview", "labels": labels, "locale": "ru-RU", "record": record, "theme": "light"}
    _mount(page, component, data)
    page.wait_for_selector(".fa-empty-title")
    assert _read_db(page)["entries"] == []  # No consent: no saved record.

    page.locator("button[data-action='enable-saving']").click()
    page.wait_for_function("window.__faTriggers.some(([key]) => key === 'saved')")
    saved = _read_db(page)
    assert len(saved["entries"]) == 1
    assert saved["entries"][0]["summary_date"] == "2026-12-10"
    assert saved["summaries"][0]["entry_count"] == 1
    assert any(item.get("key") == "historyConsent" and item.get("value") is True for item in saved["meta"])

    # Updating a confirmed next step must update the existing row, not duplicate it.
    page.evaluate("window.__faDispose && window.__faDispose()")
    updated = {**record, "next_step_id": "rec_general_change"}
    data["record"] = updated
    _mount(page, component, data)
    page.wait_for_function(
        "window.__faTriggers.some(([key]) => key === 'saved') && document.querySelector('.fa-browser-shell').innerText.includes('rec_general_change') === false"
    )
    updated_db = _read_db(page)
    assert len(updated_db["entries"]) == 1
    assert updated_db["entries"][0]["next_step_id"] == "rec_general_change"
    assert updated_db["summaries"][0]["entry_count"] == 1

    # Change timezone on the same origin; the row must still decrement its original summary day.
    cdp.send("Emulation.setTimezoneOverride", {"timezoneId": "America/Los_Angeles"})
    assert page.evaluate("() => Intl.DateTimeFormat().resolvedOptions().timeZone") == "America/Los_Angeles"
    page.evaluate("window.__faDispose && window.__faDispose()")
    history_data = {"mode": "history", "labels": labels, "locale": "ru-RU", "theme": "light"}
    _mount(page, component, history_data)
    page.locator(".fa-record summary").first.click()
    page.wait_for_selector("button[data-action='delete']")
    page.evaluate("window.confirm = () => true")
    page.locator("button[data-action='delete']").click()
    page.wait_for_function("document.querySelector('.fa-record') === null")
    after_delete = _read_db(page)
    assert after_delete["entries"] == []
    assert after_delete["summaries"] == []

    # Recreate an entry and force the clear transaction to abort. None of the stores
    # should be partially cleared and consent must remain set.
    page.evaluate("window.__faDispose && window.__faDispose()")
    cdp.send("Emulation.setTimezoneOverride", {"timezoneId": "Europe/Berlin"})
    assert page.evaluate("() => Intl.DateTimeFormat().resolvedOptions().timeZone") == "Europe/Berlin"
    data["record"] = record
    _mount(page, component, data)
    page.wait_for_selector("button[data-action='disable-saving']")
    pre_clear = _read_db(page)
    assert len(pre_clear["entries"]) == 1
    page.evaluate(
        """() => {
          const originalClear = IDBObjectStore.prototype.clear;
          IDBObjectStore.prototype.clear = function(...args) {
            const request = originalClear.apply(this, args);
            if (this.name === 'entries') {
              const tx = this.transaction;
              request.addEventListener('success', () => tx.abort());
            }
            return request;
          };
          window.confirm = () => true;
        }"""
    )
    page.evaluate("window.__faDispose && window.__faDispose()")
    _mount(page, component, history_data)
    page.wait_for_selector("button[data-action='clear']")
    page.locator("button[data-action='clear']").click()
    page.wait_for_selector(".fa-error")
    after_abort = _read_db(page)
    assert len(after_abort["entries"]) == 1
    assert len(after_abort["summaries"]) == 1
    assert any(item.get("key") == "historyConsent" and item.get("value") is True for item in after_abort["meta"])
