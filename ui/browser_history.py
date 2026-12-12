"""Client-side history for Fatigue Analysis using IndexedDB.

Questionnaire data is persisted in the visitor's browser profile. The history
screens are rendered in JavaScript so individual records are not sent back to
Python merely to display the history page.
"""

from __future__ import annotations

from typing import Any

import streamlit as st

from ui.dashboard import DASHBOARD_TEXT
from ui.translations import TEXT


COMPONENT_HTML = """
<div class="fa-browser-shell" aria-live="polite">
  <div class="fa-browser-status" data-role="status"></div>
  <div class="fa-browser-content" data-role="content">
    <div class="fa-loading">Loading your browser history…</div>
  </div>
</div>
"""

COMPONENT_CSS = r"""
:host { display:block; width:100%; color:var(--st-text-color,#263b37); font-family:var(--st-font,Inter,Arial,sans-serif); }
.fa-browser-shell { width:100%; }
.fa-loading,.fa-error,.fa-empty { padding:24px; border:1px solid #dce9e3; border-radius:18px; background:#fff; color:#52645d; }
.fa-error { border-color:#e8c5bd; background:#fff8f6; color:#8b3e31; line-height:1.5; }
.fa-hero { display:grid; grid-template-columns:1.2fr .8fr; gap:20px; align-items:center; background:#f1f7f3; border:1px solid #dfebe4; border-radius:22px; padding:24px; margin:4px 0 22px; }
.fa-eyebrow { color:var(--fa-accent,#167c80); text-transform:uppercase; letter-spacing:.12em; font-size:11px; font-weight:750; margin-bottom:8px; }
.fa-title { color:#203b34; font-size:clamp(23px,3vw,34px); font-weight:750; letter-spacing:-.03em; margin:0 0 8px; line-height:1.12; }
.fa-copy { color:#5f7069; font-size:14px; line-height:1.6; margin:0; max-width:650px; }
.fa-visit { margin-top:15px; font-size:12px; color:#536b62; display:flex; gap:8px; align-items:center; }
.fa-visit-dot { width:8px;height:8px;border-radius:50%;background:#3a9183;display:inline-block; }
.fa-hero-art { min-height:156px; height:100%; max-height:220px; border-radius:16px; background:linear-gradient(135deg,#dceee5,#edf5ed); overflow:hidden; }
.fa-hero-art img { display:block; width:100%; height:100%; min-height:156px; object-fit:cover; }
.fa-status-pill { display:inline-flex; align-items:center; gap:6px; border-radius:999px; padding:7px 11px; margin-top:13px; font-size:12px; font-weight:650; background:#e2f1e9; color:#286b56; }
.fa-section-title { color:#243b34; font-size:18px; font-weight:730; margin:22px 0 12px; }
.fa-metrics { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:12px; margin:10px 0 20px; }
.fa-card { background:#fff; border:1px solid #e1eae5; border-radius:17px; padding:15px 16px; min-width:0; box-shadow:0 3px 14px rgba(34,77,59,.035); }
.fa-metric-label { font-size:11px; letter-spacing:.02em; color:#6b7b74; font-weight:650; }
.fa-metric-value { font-size:clamp(20px,2.2vw,27px); color:#244e40; font-weight:760; margin:8px 0 3px; overflow-wrap:anywhere; }
.fa-metric-note { font-size:11px; color:var(--fa-muted,#52685f); line-height:1.45; }
.fa-factor-grid { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:12px; }
.fa-factor { display:flex; flex-direction:column; gap:7px; }
.fa-factor-image { width:48px; height:48px; border-radius:13px; overflow:hidden; background:#edf5f0; display:grid; place-items:center; }
.fa-factor-image img { width:100%; height:100%; object-fit:contain; }
.fa-factor-name { font-size:12px; color:#576b62; font-weight:650; }
.fa-factor-score { font-size:23px; color:#244e40; font-weight:760; }
.fa-factor-answer { font-size:11px; color:#84918b; line-height:1.4; }
.fa-chart-grid { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:14px; margin:14px 0; }
.fa-chart-card { background:#fff; border:1px solid #e1eae5; border-radius:17px; padding:16px; min-width:0; }
.fa-chart-title { font-size:13px; font-weight:720; color:#39584c; margin:0 0 12px; }
.fa-donut-wrap { display:flex; align-items:center; gap:18px; min-height:132px; }
.fa-donut { width:116px; height:116px; flex:none; border-radius:50%; display:grid; place-items:center; position:relative; }
.fa-donut:after { content:""; position:absolute; width:69px; height:69px; border-radius:50%; background:#fff; }
.fa-donut-center { z-index:1; position:relative; font-size:17px; font-weight:750; color:#244e40; text-align:center; }
.fa-legend { display:flex; flex-direction:column; gap:8px; min-width:0; }
.fa-legend-row { display:flex; align-items:center; gap:7px; font-size:11px; color:#687970; }
.fa-legend-row strong { margin-left:auto; color:#3e554a; }
.fa-dot { width:8px; height:8px; flex:none; border-radius:50%; }
.fa-chart-svg { width:100%; height:auto; min-height:135px; overflow:visible; }
.fa-chart-empty { min-height:115px; display:grid; place-items:center; color:var(--fa-muted,#52685f); font-size:12px; text-align:center; padding:12px; line-height:1.5; }
.fa-recent-list { display:flex; flex-direction:column; gap:8px; }
.fa-recent-row { display:grid; grid-template-columns:1fr auto auto; gap:12px; align-items:center; padding:11px 12px; background:#f8faf8; border-radius:12px; color:#52645b; font-size:12px; }
.fa-badge { border-radius:999px; padding:5px 9px; font-size:10px; font-weight:700; background:#e4f0e9; color:#306c55; white-space:nowrap; }
.fa-toolbar { display:flex; gap:10px; align-items:center; flex-wrap:wrap; margin:14px 0; }
.fa-select,.fa-button { border:1px solid #dce8e1; border-radius:11px; background:#fff; color:#345448; padding:9px 12px; font:inherit; font-size:12px; }
.fa-button { cursor:pointer; font-weight:650; }
.fa-button:hover { border-color:#79aea0; background:#f2f8f4; }
.fa-button-danger { color:#954b3e; border-color:#ead3cc; }
.fa-records { display:flex; flex-direction:column; gap:9px; }
.fa-record { border:1px solid #e2ebe5; border-radius:14px; padding:12px 14px; background:#fff; }
.fa-record summary { cursor:pointer; display:flex; align-items:center; flex-wrap:wrap; gap:10px; color:#39564a; font-size:12px; font-weight:700; }
.fa-record-detail { padding-top:13px; display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:9px; }
.fa-answer { background:#f7faf8; border-radius:10px; padding:10px; }
.fa-answer-label { font-size:10px; color:#7a8a82; margin-bottom:4px; }
.fa-answer-value { font-size:12px; color:#354f43; font-weight:620; overflow-wrap:anywhere; }
.fa-record-actions { display:flex; justify-content:flex-end; margin-top:10px; }
.fa-note { font-size:11px; line-height:1.55; color:#78877f; margin-top:12px; }
.fa-warning { background:#fff9ed; border:1px solid #efe1c3; color:#79633d; border-radius:12px; padding:11px 13px; font-size:11px; line-height:1.5; margin:12px 0; }
.fa-empty { text-align:center; padding:30px 18px; }
.fa-empty-icon { font-size:35px; margin-bottom:6px; }
.fa-empty-title { font-size:16px; font-weight:720; color:#345548; margin-bottom:6px; }
.fa-empty-copy { font-size:12px; line-height:1.5; color:var(--fa-muted,#52685f); }
@media (max-width:760px) {
 .fa-hero { grid-template-columns:1fr; padding:18px; }
 .fa-hero-art { min-height:116px; max-height:150px; }
 .fa-hero-art img { min-height:116px; }
 .fa-metrics { grid-template-columns:repeat(2,minmax(0,1fr)); }
 .fa-factor-grid { grid-template-columns:repeat(2,minmax(0,1fr)); }
 .fa-chart-grid { grid-template-columns:1fr; }
 .fa-record-detail { grid-template-columns:1fr; }
 .fa-recent-row { grid-template-columns:1fr auto; }
 .fa-recent-row .fa-recent-date { grid-column:1/-1; }
}
.fa-browser-shell {
 --fa-bg:#F4F7F2; --fa-card:#FFFFFF; --fa-ink:#20352F; --fa-muted:#52685F;
 --fa-border:#D7E3DB; --fa-soft:#DDEEE8; --fa-accent:#167C80; --fa-accent-soft:#DDEEE8;
 --fa-chart-1:#167C80; --fa-chart-2:#4C8F86; --fa-chart-3:#A57C34; --fa-chart-4:#5C7A4F;
 --fa-danger-ink:#8A3F33; --fa-warning-bg:#F7EEDB; --fa-warning-ink:#72551F;
 --fa-control-border:#6B7F75;
 color:var(--fa-ink);
}
.fa-browser-shell[data-theme="dark"] {
 --fa-bg:#14221F; --fa-card:#1D302B; --fa-ink:#EDF5F0; --fa-muted:#C0D0C8;
 --fa-border:#39564D; --fa-soft:#29483F; --fa-accent:#70C5B7; --fa-accent-soft:#29483F;
 --fa-chart-1:#70C5B7; --fa-chart-2:#9ED4C9; --fa-chart-3:#E2C58A; --fa-chart-4:#A9C39A;
 --fa-danger-ink:#F2B3A7; --fa-warning-bg:#423A28; --fa-warning-ink:#F0D9A8;
 --fa-control-border:#66857A;
}
.fa-browser-shell .fa-loading,.fa-browser-shell .fa-error,.fa-browser-shell .fa-empty,
.fa-browser-shell .fa-card,.fa-browser-shell .fa-chart-card,.fa-browser-shell .fa-record,
.fa-browser-shell .fa-answer { background:var(--fa-card); border-color:var(--fa-border); color:var(--fa-muted); }
.fa-browser-shell .fa-hero { background:var(--fa-bg); border-color:var(--fa-border); }
.fa-browser-shell .fa-title,.fa-browser-shell .fa-section-title,.fa-browser-shell .fa-chart-title,
.fa-browser-shell .fa-empty-title,.fa-browser-shell .fa-record summary { color:var(--fa-ink); }
.fa-browser-shell .fa-copy,.fa-browser-shell .fa-visit,.fa-browser-shell .fa-note,
.fa-browser-shell .fa-metric-label,.fa-browser-shell .fa-metric-note,
.fa-browser-shell .fa-factor-name,.fa-browser-shell .fa-factor-answer,
.fa-browser-shell .fa-legend-row,.fa-browser-shell .fa-answer-label { color:var(--fa-muted); }
.fa-browser-shell .fa-metric-value,.fa-browser-shell .fa-factor-score,
.fa-browser-shell .fa-donut-center,.fa-browser-shell .fa-answer-value { color:var(--fa-ink); }
.fa-browser-shell .fa-recent-row,.fa-browser-shell .fa-answer { background:var(--fa-soft); color:var(--fa-ink); }
.fa-browser-shell .fa-donut:after { background:var(--fa-card); }
.fa-browser-shell .fa-status-pill { background:var(--fa-accent-soft); color:var(--fa-ink); }
.fa-browser-shell .fa-toolbar .fa-select,.fa-browser-shell .fa-toolbar .fa-button { background:var(--fa-card); color:var(--fa-ink); border-color:var(--fa-control-border); }
.fa-browser-shell .fa-record,.fa-browser-shell .fa-chart-card,.fa-browser-shell .fa-card,
.fa-browser-shell .fa-next-step-card,.fa-browser-shell .fa-library { box-shadow:0 3px 14px rgba(34,77,59,.035); }
.fa-browser-shell .fa-chart-card,.fa-browser-shell .fa-card,.fa-browser-shell .fa-next-step-card,
.fa-browser-shell .fa-library { animation:faFadeUp .32s ease both; }
.fa-browser-shell .fa-card,.fa-browser-shell .fa-chart-card,.fa-browser-shell .fa-record,
.fa-browser-shell .fa-next-step-card { transition:transform .18s ease, box-shadow .18s ease, border-color .18s ease; }
.fa-browser-shell .fa-card:hover,.fa-browser-shell .fa-chart-card:hover { transform:translateY(-1px); box-shadow:0 7px 22px rgba(34,77,59,.075); }
.fa-browser-shell .fa-button { transition:background .16s ease, transform .16s ease, border-color .16s ease; }
.fa-browser-shell .fa-button:hover { transform:translateY(-1px); }
.fa-next-step-card { background:var(--fa-bg); border:1px solid var(--fa-border); border-left:4px solid var(--fa-accent); border-radius:17px; padding:16px 18px; margin:14px 0; }
.fa-next-step-card h4 { color:var(--fa-ink); font-size:15px; margin:5px 0 6px; }
.fa-next-step-card p { color:var(--fa-muted); font-size:12px; line-height:1.55; margin:0; }
.fa-mini-kicker { color:var(--fa-accent); font-size:10px; font-weight:800; letter-spacing:.12em; text-transform:uppercase; }
.fa-library { background:var(--fa-card); border:1px solid var(--fa-border); border-radius:17px; padding:14px 16px; margin:16px 0; }
.fa-library > summary { cursor:pointer; color:var(--fa-ink); font-weight:720; font-size:13px; }
.fa-library-grid { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:8px; padding-top:12px; }
.fa-library-item { border:1px solid var(--fa-border); border-radius:11px; padding:9px 11px; background:var(--fa-soft); }
.fa-library-item summary { cursor:pointer; color:var(--fa-ink); font-size:11px; font-weight:680; }
.fa-library-item p { color:var(--fa-muted); font-size:11px; line-height:1.5; margin:7px 0 0; }
.fa-chart-legend { display:flex; flex-wrap:wrap; gap:9px 14px; padding-top:8px; }
.fa-chart-legend-item { display:inline-flex; align-items:center; gap:6px; color:var(--fa-muted); font-size:10px; }
.fa-chart-legend-dot { width:8px; height:8px; border-radius:50%; display:inline-block; }
.fa-bar-chart { width:100%; height:auto; display:block; }
.fa-bar-figure { margin:0; }
.fa-bar-list { list-style:none; margin:0; padding:0; display:flex; flex-direction:column; gap:10px; }
.fa-bar-row { display:grid; grid-template-columns:minmax(0,1.2fr) minmax(56px,1fr) 3.2rem; gap:.55rem; align-items:center; min-width:0; }
.fa-bar-label { font-size:12px; line-height:1.4; color:var(--fa-ink); overflow-wrap:anywhere; min-width:0; }
.fa-bar-track { display:block; height:10px; min-width:40px; background:var(--fa-soft); border-radius:999px; overflow:hidden; }
.fa-bar-fill { display:block; height:100%; border-radius:999px; }
.fa-bar-value { font-size:12px; font-weight:700; color:var(--fa-ink); text-align:right; white-space:nowrap; font-variant-numeric:tabular-nums; }
@media (max-width:520px) {
 .fa-bar-row { grid-template-columns:minmax(0,1fr) 3.2rem; row-gap:5px; }
 .fa-bar-label { grid-column:1; grid-row:1; }
 .fa-bar-value { grid-column:2; grid-row:1; }
 .fa-bar-track { grid-column:1/-1; grid-row:2; }
}
.fa-warning { background:#fff9ed; border-color:#efe1c3; }
.fa-browser-shell[data-theme="dark"] .fa-warning { background:#423a28; border-color:#6b5b39; color:#f0d9a8; }
.fa-browser-shell[data-theme="dark"] .fa-error { background:#482d2b; border-color:#8b5148; color:#ffd7cf; }
.fa-browser-shell .fa-button:focus-visible,.fa-browser-shell .fa-select:focus-visible,.fa-browser-shell .fa-record summary:focus-visible { outline:3px solid var(--fa-accent); outline-offset:3px; }
.fa-browser-shell .fa-library-step { color:var(--fa-ink); background:var(--fa-soft); border-radius:10px; padding:9px 11px; line-height:1.5; }
.fa-browser-shell .fa-library-item p { color:var(--fa-muted); line-height:1.55; }
.fa-browser-shell[data-theme="dark"] .fa-badge { background:#29483f; color:#c8eee0; }
.fa-browser-shell[data-theme="dark"] .fa-chart-svg text { fill:#c1d0c8 !important; }
.fa-browser-shell .fa-warning { background:var(--fa-warning-bg); border-color:var(--fa-border); color:var(--fa-warning-ink); }
.fa-browser-shell .fa-badge { background:var(--fa-accent-soft); color:var(--fa-ink); }
.fa-browser-shell .fa-status-pill { border:1px solid var(--fa-border); }
.fa-browser-shell .fa-button { background:var(--fa-card); border-color:var(--fa-control-border); color:var(--fa-ink); }
.fa-browser-shell .fa-button-danger { color:var(--fa-danger-ink); border-color:var(--fa-danger-ink); }
.fa-browser-shell .fa-button-danger:hover { background:var(--fa-warning-bg); border-color:var(--fa-danger-ink); color:var(--fa-danger-ink); }
.fa-browser-shell .fa-error { background:var(--fa-card); border-color:#B86A5B; color:var(--fa-danger-ink); }
.fa-browser-shell[data-theme="dark"] .fa-error { background:#482D2B; border-color:#8B5148; }
.fa-browser-shell .fa-button:focus-visible,.fa-browser-shell .fa-select:focus-visible,
.fa-browser-shell .fa-record summary:focus-visible { outline:3px solid var(--fa-accent); outline-offset:3px; }
@keyframes faFadeUp { from { opacity:0; transform:translateY(6px); } to { opacity:1; transform:translateY(0); } }
@media (min-width:1500px) { .fa-hero { padding:30px; gap:26px; } .fa-hero-art { max-height:260px; } .fa-card,.fa-chart-card { padding:18px 20px; } }
@media (max-width:980px) { .fa-metrics { grid-template-columns:repeat(2,minmax(0,1fr)); } .fa-factor-grid { grid-template-columns:repeat(2,minmax(0,1fr)); } }
@media (max-width:520px) {
 .fa-hero { padding:15px; gap:13px; }
 .fa-title { font-size:24px; }
 .fa-metrics,.fa-factor-grid,.fa-library-grid { grid-template-columns:1fr; }
 .fa-toolbar { align-items:stretch; }
 .fa-toolbar > * { flex:1 1 100%; }
 .fa-record summary { gap:7px; }
 .fa-next-step-card { padding:13px; }
}
@media (prefers-reduced-motion:reduce) {
 .fa-browser-shell *, .fa-browser-shell *::before, .fa-browser-shell *::after { animation-duration:.01ms !important; animation-iteration-count:1 !important; transition-duration:.01ms !important; scroll-behavior:auto !important; }
}
"""

COMPONENT_JS = r"""
export default function(component) {
  const { parentElement, data, setTriggerValue } = component;
  const root = parentElement.querySelector('.fa-browser-shell');
  root.dataset.theme = data.theme || 'light';
  const statusEl = root.querySelector('[data-role="status"]');
  const contentEl = root.querySelector('[data-role="content"]');
  let db = null;
  let disposed = false;
  let refreshTimer = null;

  // F-02: Python supplies only the validated interface language. Keep the root
  // language attribute correct on first load, reruns and language changes.
  const pageLanguage = data.lang === 'ru' ? 'ru' : 'en';
  if (document.documentElement.lang !== pageLanguage) document.documentElement.lang = pageLanguage;

  // F-03: Streamlit keeps the collapsed sidebar in the DOM (translated off
  // screen). Mark its genuinely hidden content inert so sequential keyboard
  // focus cannot enter invisible controls. Restore it as soon as the sidebar
  // opens. The guard is installed once per page and observes Streamlit's state.
  function installSidebarInertGuard() {
    if (window.__faSidebarInertGuard) { window.__faSidebarInertGuard.sync(); return; }
    const sync = () => {
      const sidebar = document.querySelector('section[data-testid="stSidebar"]');
      if (!sidebar) return;
      const content = sidebar.querySelector('[data-testid="stSidebarContent"]') || sidebar;
      const collapsed = sidebar.getAttribute('data-collapsed') === 'true';
      if (collapsed) {
        if (!content.hasAttribute('inert')) content.setAttribute('inert', '');
      } else if (content.hasAttribute('inert')) {
        content.removeAttribute('inert');
      }
    };
    let scheduled = false;
    const schedule = () => {
      if (scheduled) return;
      scheduled = true;
      requestAnimationFrame(() => { scheduled = false; sync(); });
    };
    const start = () => {
      sync();
      const observer = new MutationObserver(schedule);
      observer.observe(document.body, {subtree:true, childList:true, attributes:true, attributeFilter:['data-collapsed']});
      window.addEventListener('resize', schedule);
      window.__faSidebarInertGuard = {sync, observer};
    };
    if (document.body) start();
    else document.addEventListener('DOMContentLoaded', start, {once:true});
  }
  installSidebarInertGuard();

  const esc = (value) => String(value ?? '').replace(/[&<>"']/g, ch => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
  const n = (value, fallback=0) => Number.isFinite(Number(value)) ? Number(value) : fallback;
  const fmtDate = (iso) => {
    if (!iso) return '—';
    const d = new Date(iso);
    if (Number.isNaN(d.getTime())) return '—';
    return new Intl.DateTimeFormat(data.locale || 'ru-RU', {day:'2-digit',month:'short',year:'numeric',hour:'2-digit',minute:'2-digit'}).format(d);
  };
  const localDate = (date = new Date()) => `${date.getFullYear()}-${String(date.getMonth()+1).padStart(2,'0')}-${String(date.getDate()).padStart(2,'0')}`;
  const request = (req) => new Promise((resolve,reject) => { req.onsuccess=()=>resolve(req.result); req.onerror=()=>reject(req.error || new Error('IndexedDB request failed')); });
  const transactionDone = (tx) => new Promise((resolve,reject) => { tx.oncomplete=resolve; tx.onerror=()=>reject(tx.error || new Error('IndexedDB transaction failed')); tx.onabort=()=>reject(tx.error || new Error('IndexedDB transaction aborted')); });

  function openDatabase() {
    return new Promise((resolve,reject) => {
      if (!('indexedDB' in window)) { reject(new Error(data.labels.storageUnsupported)); return; }
      const req = indexedDB.open('fatigue-analysis-browser-history', 1);
      req.onupgradeneeded = () => {
        const database = req.result;
        if (!database.objectStoreNames.contains('entries')) database.createObjectStore('entries', {keyPath:'id'});
        if (!database.objectStoreNames.contains('summaries')) database.createObjectStore('summaries', {keyPath:'date'});
        if (!database.objectStoreNames.contains('meta')) database.createObjectStore('meta', {keyPath:'key'});
      };
      req.onsuccess = () => resolve(req.result);
      req.onerror = () => reject(req.error || new Error('Could not open browser history'));
      req.onblocked = () => reject(new Error(data.labels.storageBlocked));
    });
  }
  async function getAll(storeName) {
    const tx = db.transaction(storeName, 'readonly');
    return await request(tx.objectStore(storeName).getAll());
  }
  async function getOne(storeName, key) {
    const tx = db.transaction(storeName, 'readonly');
    return await request(tx.objectStore(storeName).get(key));
  }
  async function getConsent() {
    const item = await getOne('meta', 'historyConsent');
    return item?.value === true;
  }
  async function setConsent(enabled) {
    await putOne('meta', {key:'historyConsent', value:!!enabled});
  }
  async function putOne(storeName, value) {
    const tx = db.transaction(storeName, 'readwrite');
    tx.objectStore(storeName).put(value);
    await transactionDone(tx);
  }
  async function deleteOne(storeName, key) {
    const tx = db.transaction(storeName, 'readwrite');
    tx.objectStore(storeName).delete(key);
    await transactionDone(tx);
  }
  async function pruneExpired() {
    const now = Date.now();
    const entries = await getAll('entries');
    const summaries = await getAll('summaries');
    const entryTx = db.transaction('entries', 'readwrite');
    for (const item of entries) {
      const created = new Date(item.created_at).getTime();
      if (!Number.isFinite(created) || now - created > 7*24*60*60*1000) entryTx.objectStore('entries').delete(item.id);
    }
    await transactionDone(entryTx);
    const cutoff = new Date(); cutoff.setHours(0,0,0,0); cutoff.setDate(cutoff.getDate()-29);
    const summaryTx = db.transaction('summaries', 'readwrite');
    for (const item of summaries) {
      const date = new Date(`${item.date}T12:00:00`);
      if (!Number.isFinite(date.getTime()) || date < cutoff) summaryTx.objectStore('summaries').delete(item.date);
    }
    await transactionDone(summaryTx);
  }
  function summaryWithDelta(current, record, delta) {
    current = current || {
      date: record.summary_date || localDate(new Date(record.created_at)), entry_count:0, fatigue_score_sum:0,
      factor_score_sums:{sleep:0,workload:0,screen_time:0,breaks:0},
      fatigue_level_counts:{lower:0,moderate:0,frequent:0}
    };
    current.entry_count += delta;
    current.fatigue_score_sum += n(record.analysis?.fatigue_score) * delta;
    for (const key of ['sleep','workload','screen_time','breaks']) current.factor_score_sums[key] += n(record.analysis?.factor_scores?.[key]) * delta;
    const level = record.analysis?.fatigue_level;
    if (Object.prototype.hasOwnProperty.call(current.fatigue_level_counts, level)) current.fatigue_level_counts[level] += delta;
    return current;
  }
  async function saveRecord(record) {
    if (!record || !record.id || !record.responses || !record.analysis) return false;
    if (!(await getConsent())) return false;
    const createdAt = new Date(record.created_at);
    if (!Number.isFinite(createdAt.getTime())) throw new Error('The check-in date is invalid.');
    // Store the browser-local calendar key once. Recomputing it after a timezone
    // change could make a later delete modify the wrong daily summary.
    const summaryDate = record.summary_date || localDate(createdAt);
    if (!/^\d{4}-\d{2}-\d{2}$/.test(summaryDate)) throw new Error('The daily summary date is invalid.');
    const savedRecord = {...record, summary_date:summaryDate};
    const tx=db.transaction(['entries','summaries'],'readwrite');
    const done=transactionDone(tx);
    const entries=tx.objectStore('entries');
    const summaries=tx.objectStore('summaries');
    let saved=false;
    const lookup=entries.get(record.id);
    lookup.onsuccess=()=>{
      const existing=lookup.result;
      if (existing) {
        // The record is already persisted, even when no field needs updating.
        saved=true;
        // A confirmed next-step choice updates the existing check-in only.
        // The daily aggregates must not be incremented a second time.
        if (record.next_step_id && existing.next_step_id !== record.next_step_id) {
          entries.put({...existing, next_step_id:record.next_step_id});
        }
        return;
      }
      entries.put(savedRecord);
      const summaryLookup=summaries.get(summaryDate);
      summaryLookup.onsuccess=()=>{
        summaries.put(summaryWithDelta(summaryLookup.result,savedRecord,1));
        saved=true;
      };
    };
    await done;
    if (saved) window.dispatchEvent(new CustomEvent('fa-browser-history-updated'));
    return saved;
  }
  async function deleteRecord(id) {
    const tx=db.transaction(['entries','summaries'],'readwrite');
    const done=transactionDone(tx);
    const entries=tx.objectStore('entries');
    const summaries=tx.objectStore('summaries');
    let deletedRecord=null;
    const lookup=entries.get(id);
    lookup.onsuccess=()=>{
      const record=lookup.result;
      if (!record) return;
      deletedRecord=record;
      entries.delete(id);
      // Legacy 0.3.5 rows do not have summary_date. Keep their old fallback;
      // new rows always use the calendar key persisted at creation time.
      const date=record.summary_date || localDate(new Date(record.created_at));
      const summaryLookup=summaries.get(date);
      summaryLookup.onsuccess=()=>{
        if (!summaryLookup.result) return;
        const updated=summaryWithDelta(summaryLookup.result,record,-1);
        if (updated.entry_count<=0) summaries.delete(date);
        else summaries.put(updated);
      };
    };
    await done;
    if (deletedRecord) window.dispatchEvent(new CustomEvent('fa-browser-history-updated'));
  }
  async function clearAll() {
    // A single transaction guarantees entries, summaries and last-visit
    // metadata are cleared together or none of them are committed.
    const tx = db.transaction(['entries','summaries','meta'], 'readwrite');
    const done = transactionDone(tx);
    tx.objectStore('entries').clear();
    tx.objectStore('summaries').clear();
    tx.objectStore('meta').delete('lastVisitAt');
    // historyConsent is intentionally preserved: clearing records is not
    // the same action as opting out of future local history.
    await done;
    window.dispatchEvent(new CustomEvent('fa-browser-history-updated'));
  }
  async function previousVisit(consent) {
    if (!consent) return null;
    try {
      if (sessionStorage.getItem('fatigue-analysis-visit-seen') === '1') return await getOne('meta','lastVisitAt');
      const previous = await getOne('meta','lastVisitAt');
      await putOne('meta', {key:'lastVisitAt', value:new Date().toISOString()});
      sessionStorage.setItem('fatigue-analysis-visit-seen','1');
      return previous;
    } catch (_) { return null; }
  }
  function donut(values, labels, center, colors) {
    const total = values.reduce((a,b)=>a+n(b),0);
    if (!total) return `<div class="fa-chart-empty">${esc(data.labels.noData)}</div>`;
    let cursor = 0;
    const stops = values.map((value,i)=>{ const start=cursor; cursor += n(value)/total*100; return `${colors[i]} ${start.toFixed(2)}% ${cursor.toFixed(2)}%`; }).join(',');
    const legend = labels.map((label,i)=>`<div class="fa-legend-row"><i class="fa-dot" style="background:${colors[i]}"></i><span>${esc(label)}</span><strong>${esc(values[i])}</strong></div>`).join('');
    return `<div class="fa-donut-wrap"><div class="fa-donut" style="background:conic-gradient(${stops})"><span class="fa-donut-center">${esc(center)}</span></div><div class="fa-legend">${legend}</div></div>`;
  }
  function lineSvg(items, series, maxValue=4) {
    if (!items || items.length < 2) return `<div class="fa-chart-empty">${esc(data.labels.trendInsufficient)}</div>`;
    const w=540,h=160,left=32,right=12,top=10,bottom=28,plotW=w-left-right,plotH=h-top-bottom;
    const x=i=>left+(items.length===1?plotW/2:i/(items.length-1)*plotW);
    const y=v=>top+plotH-(Math.max(0,Math.min(maxValue,n(v)))/maxValue)*plotH;
    const colors=['var(--fa-chart-1)','var(--fa-chart-2)','var(--fa-chart-3)','var(--fa-chart-4)'];
    const grid=Array.from({length:maxValue+1},(_,v)=>v).map(v=>`<line x1="${left}" y1="${y(v)}" x2="${w-right}" y2="${y(v)}" stroke="var(--fa-border,#e9efeb)" stroke-width="1"/><text x="${left-9}" y="${y(v)+4}" text-anchor="end" font-size="11" fill="var(--fa-muted,#8a9891)">${v}</text>`).join('');
    const paths=series.map((s,si)=>{
      const points=items.map((item,i)=>`${x(i)},${y(s.get(item))}`).join(' ');
      const dots=items.map((item,i)=>`<circle cx="${x(i)}" cy="${y(s.get(item))}" r="3.5" style="fill:${colors[si]}"/>`).join('');
      return `<polyline points="${points}" fill="none" style="stroke:${colors[si]}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>${dots}`;
    }).join('');
    const ticks=items.map((item,i)=>i===0||i===items.length-1||i%Math.ceil(items.length/5)===0?`<text x="${x(i)}" y="${h-7}" text-anchor="middle" font-size="11" fill="var(--fa-muted,#819088)">${esc(item.date.slice(5))}</text>`:'').join('');
    const legend=series.length>1?`<div class="fa-chart-legend">${series.map((item,i)=>`<span class="fa-chart-legend-item"><i class="fa-chart-legend-dot" style="background:${colors[i%colors.length]}"></i>${esc(item.label||'')}</span>`).join('')}</div>`:'';
    return `<svg class="fa-chart-svg" viewBox="0 0 ${w} ${h}" role="img" aria-label="${esc(data.labels.trendChart)}">${grid}${paths}${ticks}</svg>${legend}`;
  }
  function barChart(labels, values, maxValue=2) {
    if (!values || !values.length) return `<div class="fa-chart-empty">${esc(data.labels.noData)}</div>`;
    // Responsive HTML rows instead of a fixed-width SVG. The factor name and
    // the numeric value are real text; the bar itself is decorative.
    const rows=values.map((value,i)=>{
      const v=Math.max(0,Math.min(maxValue,n(value)));
      const pct=maxValue?Math.max(0,Math.min(100,v/maxValue*100)):0;
      return `<li class="fa-bar-row"><span class="fa-bar-label">${esc(labels[i])}</span><span class="fa-bar-track" aria-hidden="true"><span class="fa-bar-fill" style="width:${pct.toFixed(2)}%;background:var(--fa-chart-${(i%4)+1})"></span></span><span class="fa-bar-value">${v.toFixed(1)}/2</span></li>`;
    }).join('');
    return `<figure class="fa-bar-figure" role="group" aria-label="${esc(data.labels.factorComparison)}"><ul class="fa-bar-list">${rows}</ul></figure>`;
  }
  function metric(label,value,note='') {
    return `<div class="fa-card"><div class="fa-metric-label">${esc(label)}</div><div class="fa-metric-value">${esc(value)}</div><div class="fa-metric-note">${esc(note)}</div></div>`;
  }
  function consentPanel(enabled) {
    if (enabled) {
      return `<div class="fa-consent"><div><strong>✓ ${esc(data.labels.consentEnabled)}</strong><p>${esc(data.labels.browserPrivacyNote)}</p><p class="fa-note">${esc(data.labels.consentPrivacy)}</p></div><button class="fa-button" data-action="disable-saving">${esc(data.labels.consentDisable)}</button></div>`;
    }
    return `<div class="fa-consent"><div><strong>${esc(data.labels.consentTitle)}</strong><p>${esc(data.labels.consentBody)}</p><p class="fa-note">${esc(data.labels.consentPrivacy)}</p></div><button class="fa-button" data-action="enable-saving">${esc(data.labels.consentAccept)}</button></div>`;
  }
  function getLabelsForAnswer(field, value) {
    const map = data.labels.answerOptions?.[field] || {};
    return map[String(value)] ?? String(value ?? '—');
  }
  function latestSummary(summaries) { return [...summaries].sort((a,b)=>a.date.localeCompare(b.date)).at(-1); }
  function recommendationLibraryHtml() {
    const ids=Object.keys(data.labels.recommendationTitles||{});
    const items=ids.map(id=>`<details class="fa-library-item"><summary>${esc(data.labels.recommendationTitles[id])}</summary><div class="fa-library-step"><strong>${esc(data.labels.recommendationStepLabel)}</strong><p>${esc(data.labels.recommendationFirstSteps?.[id]||'')}</p></div><p>${esc(data.labels.recommendationTexts?.[id]||'')}</p></details>`).join('');
    return `<details class="fa-library"><summary>${esc(data.labels.recommendationLibraryHeading)} · ${ids.length}</summary><div class="fa-library-grid">${items}</div></details>`;
  }
  function nextStepHtml(id) {
    if (!id || !data.labels.recommendationTitles?.[id]) return '';
    return `<section class="fa-next-step-card"><div class="fa-mini-kicker">${esc(data.labels.nextStepHeading)}</div><h4>${esc(data.labels.recommendationTitles[id])}</h4><div class="fa-library-step"><strong>${esc(data.labels.recommendationStepLabel)}</strong><p>${esc(data.labels.recommendationFirstSteps?.[id]||'')}</p></div><p>${esc(data.labels.recommendationTexts?.[id]||'')}</p></section>`;
  }
  async function renderOverview() {
    const [entries,summaries,consent] = await Promise.all([getAll('entries'),getAll('summaries'),getConsent()]);
    const lastVisit = consent ? await previousVisit(consent) : null;
    const records=[...entries].sort((a,b)=>new Date(b.created_at)-new Date(a.created_at));
    const sortedSummaries=[...summaries].sort((a,b)=>a.date.localeCompare(b.date));
    const last=records[0]; const currentRecord=data.record || last; const latestDay=latestSummary(sortedSummaries);
    const total=summaries.reduce((sum,row)=>sum+n(row.entry_count),0);
    const scoreSum=summaries.reduce((sum,row)=>sum+n(row.fatigue_score_sum),0);
    const avg=total ? (scoreSum/total).toFixed(1)+'/4' : '—';
    const score=currentRecord?.analysis?.fatigue_score ?? (latestDay && latestDay.entry_count ? (latestDay.fatigue_score_sum/latestDay.entry_count).toFixed(1) : '—');
    const level=currentRecord?.analysis?.fatigue_level || '—';
    const levelText=data.labels.levels[level] || (latestDay ? data.labels.dailyAverage : data.labels.noData);
    const date=currentRecord?.created_at || (latestDay ? latestDay.date : null);
    const factorScores=currentRecord?.analysis?.factor_scores || {};
    const factorAnswers=currentRecord?.responses || {};
    const factorInfo=[
      ['sleep',data.labels.factorSleep,'sleep_band','sleep.png'],
      ['workload',data.labels.factorWorkload,'workload_level','workload.png'],
      ['screen_time',data.labels.factorScreen,'screen_band','screen.png'],
      ['breaks',data.labels.factorBreaks,'break_frequency','breaks.png']
    ];
    const factorKeys=['sleep','workload','screen_time','breaks'];
    const factorLabels=[data.labels.factorSleep,data.labels.factorWorkload,data.labels.factorScreen,data.labels.factorBreaks];
    const levelCounts=['lower','moderate','frequent'].map(key=>summaries.reduce((sum,row)=>sum+n(row.fatigue_level_counts?.[key]),0));
    const recent=records.slice(0,3).map(row=>`<div class="fa-recent-row"><span class="fa-recent-date">${esc(fmtDate(row.created_at))}</span><strong>${esc(row.analysis?.fatigue_score)}/4</strong><span class="fa-badge">${esc(data.labels.levels[row.analysis?.fatigue_level] || '—')}</span></div>`).join('');
    const factorTiles=factorInfo.map(([key,label,answer,image])=>`<div class="fa-card fa-factor"><div class="fa-factor-image"><img src="app/static/factors/${image}" alt="" loading="lazy"></div><span class="fa-factor-name">${esc(label)}</span><span class="fa-factor-score">${factorScores[key]===undefined?'—':esc(factorScores[key])+'/2'}</span><span class="fa-factor-answer">${currentRecord?esc(getLabelsForAnswer(answer,factorAnswers[answer])):esc(data.labels.noAnswerYet)}</span></div>`).join('');
    const hero=`<section class="fa-hero"><div><div class="fa-eyebrow">${esc(data.labels.eyebrow)}</div><h2 class="fa-title">${esc(data.labels.welcome)}</h2><p class="fa-copy">${esc(data.labels.intro)}</p><div class="fa-visit"><i class="fa-visit-dot"></i><span><b>${esc(data.labels.lastVisit)}:</b> ${esc(lastVisit?.value ? fmtDate(lastVisit.value) : data.labels.firstVisit)}</span></div><div class="fa-status-pill">● ${esc(consent ? data.labels.consentEnabled : data.labels.consentDisabled)}</div></div><div class="fa-hero-art"><img src="app/static/calm-study-space.jpg" alt="A calm, sunlit study space" fetchpriority="high"></div></section>`;
    const chosenStep=currentRecord?.next_step_id;
    const factorMeans=factorKeys.map(key=>total?sortedSummaries.reduce((sum,row)=>sum+n(row.factor_score_sums?.[key]),0)/total:0);
    const factorSeries=factorKeys.map((key,i)=>({label:factorLabels[i],get:item=>item.entry_count?n(item.factor_score_sums?.[key])/n(item.entry_count):0}));
    const factorTrend=sortedSummaries.length>=2?lineSvg(sortedSummaries,factorSeries,2):`<div class="fa-chart-empty">${esc(data.labels.trendInsufficient)}</div>`;
    contentEl.innerHTML=hero+consentPanel(consent)+
      `<h3 class="fa-section-title">${esc(data.labels.overviewMetrics)}</h3><div class="fa-metrics">${metric(data.labels.metricFatigue,score==='—'?'—':`${score}/4`,levelText)}${metric(data.labels.metricEntries,total,data.labels.retention30)}${metric(data.labels.metricAverage,avg,data.labels.weightedAverage)}${metric(data.labels.metricLast,date?fmtDate(date):'—',data.labels.lastCheckin)}</div>`+
      `<h3 class="fa-section-title">${esc(data.labels.factorHeading)}</h3><p class="fa-copy">${esc(data.labels.factorHint)}</p><div class="fa-factor-grid">${factorTiles}</div>`+
      `<div class="fa-chart-grid"><div class="fa-chart-card"><h4 class="fa-chart-title">${esc(data.labels.fatigueRing)}</h4>${currentRecord?donut([n(score),Math.max(0,4-n(score))],[data.labels.fatigueScore,data.labels.remaining],`${score}/4`,['var(--fa-chart-1)','var(--fa-soft)']):`<div class="fa-chart-empty">${esc(data.labels.noData)}</div>`}</div><div class="fa-chart-card"><h4 class="fa-chart-title">${esc(data.labels.distributionRing)}</h4>${donut(levelCounts,[data.labels.levels.lower,data.labels.levels.moderate,data.labels.levels.frequent],total,['var(--fa-chart-2)','var(--fa-chart-3)','var(--fa-chart-1)'])}</div></div>`+
      `<div class="fa-chart-grid"><div class="fa-chart-card"><h4 class="fa-chart-title">${esc(data.labels.trendHeading)}</h4>${lineSvg(sortedSummaries,[{label:data.labels.fatigueScore,get:item=>item.entry_count?n(item.fatigue_score_sum)/n(item.entry_count):0}],4)}<p class="fa-note">${esc(data.labels.chartSampleNote.replace('{entries}',String(total)).replace('{days}',String(sortedSummaries.length)))}</p></div><div class="fa-chart-card"><h4 class="fa-chart-title">${esc(data.labels.factorComparison)}</h4>${total?barChart(factorLabels,factorMeans,2):`<div class="fa-chart-empty">${esc(data.labels.noData)}</div>`}<p class="fa-note">${esc(data.labels.chartSampleNote.replace('{entries}',String(total)).replace('{days}',String(sortedSummaries.length)))}</p></div></div>`+
      `<div class="fa-chart-card"><h4 class="fa-chart-title">${esc(data.labels.factorTrend)}</h4>${factorTrend}<p class="fa-note">${esc(data.labels.factorHintHistory)}</p></div>`+
      nextStepHtml(chosenStep)+recommendationLibraryHtml()+
      `<h3 class="fa-section-title">${esc(data.labels.recentHeading)}</h3><div class="fa-recent-list">${recent || `<div class="fa-empty"><div class="fa-empty-icon">🌱</div><div class="fa-empty-title">${esc(data.labels.noRecordsTitle)}</div><p class="fa-empty-copy">${esc(data.labels.noRecordsBody)}</p></div>`}</div><p class="fa-note">${esc(data.labels.browserPrivacyNote)}</p>`;
  }
  async function renderHistory() {
    const [entries,summaries,consent]=await Promise.all([getAll('entries'),getAll('summaries'),getConsent()]);
    const records=[...entries].sort((a,b)=>new Date(b.created_at)-new Date(a.created_at));
    const filter=root.querySelector('[data-role="period"]');
    const days=filter ? Number(filter.value) : 7;
    const cutoff=new Date(); cutoff.setHours(0,0,0,0); cutoff.setDate(cutoff.getDate()-(days-1));
    const filtered=[...summaries].filter(row=>new Date(`${row.date}T12:00:00`)>=cutoff).sort((a,b)=>a.date.localeCompare(b.date));
    const total=filtered.reduce((sum,row)=>sum+n(row.entry_count),0);
    const sumScore=filtered.reduce((sum,row)=>sum+n(row.fatigue_score_sum),0);
    const average=total?(sumScore/total).toFixed(1)+'/4':'—';
    const counts=['lower','moderate','frequent'].map(key=>filtered.reduce((sum,row)=>sum+n(row.fatigue_level_counts?.[key]),0));
    const maxCount=Math.max(...counts,0);
    const common=maxCount?['lower','moderate','frequent'].filter((key,i)=>counts[i]===maxCount).map(key=>data.labels.levels[key]).join(' / '):'—';
    const factorKeys=['sleep','workload','screen_time','breaks'];
    const factorMeans=factorKeys.map(key=>total?filtered.reduce((sum,row)=>sum+n(row.factor_score_sums?.[key]),0)/total:0);
    const factorMax=Math.max(...factorMeans,0);
    const topFactors=factorMax?factorKeys.filter((key,i)=>Math.abs(factorMeans[i]-factorMax)<1e-8).map(key=>data.labels.factorMap[key]).join(' / '):'—';
    const visibleRecords=records;
    const recordHtml=visibleRecords.map(row=>{
      const answers=row.responses||{}; const scores=row.analysis?.factor_scores||{};
      const answerItems=[
        ['sleep_band',data.labels.questionSleep],['workload_level',data.labels.questionWorkload],['screen_band',data.labels.questionScreen],['break_frequency',data.labels.questionBreaks],['fatigue_frequency',data.labels.questionFatigue]
      ];
      const answerHtml=answerItems.map(([key,label])=>`<div class="fa-answer"><div class="fa-answer-label">${esc(label)}</div><div class="fa-answer-value">${esc(getLabelsForAnswer(key,answers[key]))}</div></div>`).join('');
      const factorHtml=factorKeys.map((key,i)=>`<div class="fa-answer"><div class="fa-answer-label">${esc(data.labels.factorMap[key])}</div><div class="fa-answer-value">${esc(scores[key]??'—')} / 2</div></div>`).join('');
      const stepId=row.next_step_id;
      const nextStep=stepId&&data.labels.recommendationTitles?.[stepId]?`<div class="fa-next-step-card"><div class="fa-mini-kicker">${esc(data.labels.nextStepHeading)}</div><h4>${esc(data.labels.recommendationTitles[stepId])}</h4><div class="fa-library-step"><strong>${esc(data.labels.recommendationStepLabel)}</strong><p>${esc(data.labels.recommendationFirstSteps?.[stepId]||'')}</p></div><p>${esc(data.labels.recommendationTexts?.[stepId]||'')}</p></div>`:'';
      return `<details class="fa-record"><summary><span>${esc(fmtDate(row.created_at))}</span><b>${esc(row.analysis?.fatigue_score)}/4</b><span class="fa-badge">${esc(data.labels.levels[row.analysis?.fatigue_level]||'—')}</span></summary><div class="fa-record-detail">${answerHtml}${factorHtml}</div>${nextStep}<div class="fa-record-actions"><button class="fa-button fa-button-danger" data-action="delete" data-id="${esc(row.id)}">${esc(data.labels.deleteEntry)}</button></div></details>`;
    }).join('');
    const chartData=filtered;
    const factorsChart=lineSvg(chartData,factorKeys.map(key=>({label:data.labels.factorMap[key],get:item=>item.entry_count?n(item.factor_score_sums?.[key])/n(item.entry_count):0})),2);
    const comparisonValues=factorKeys.map(key=>total?filtered.reduce((sum,row)=>sum+n(row.factor_score_sums?.[key]),0)/total:0);
    const comparisonChart=total?barChart(factorKeys.map(key=>data.labels.factorMap[key]),comparisonValues,2):`<div class="fa-chart-empty">${esc(data.labels.noData)}</div>`;
    contentEl.innerHTML=`<div class="fa-eyebrow">${esc(data.labels.eyebrow)}</div><h2 class="fa-title">${esc(data.labels.historyTitle)}</h2><p class="fa-copy">${esc(data.labels.historyIntro)}</p>`+consentPanel(consent)+`<div class="fa-warning">${esc(data.labels.browserPrivacyNote)} ${esc(data.labels.retentionNotice)}</div>`+
      `<div class="fa-toolbar"><label for="fa-period">${esc(data.labels.periodFilter)}</label><select id="fa-period" class="fa-select" data-role="period"><option value="7" ${days===7?'selected':''}>${esc(data.labels.last7)}</option><option value="30" ${days===30?'selected':''}>${esc(data.labels.last30)}</option></select><button class="fa-button" data-action="export">${esc(data.labels.exportCsv)}</button><button class="fa-button fa-button-danger" data-action="clear">${esc(data.labels.clearAll)}</button></div>`+
      (total?`<div class="fa-metrics">${metric(data.labels.metricEntries,total,data.labels.periodStats)}${metric(data.labels.metricAverage,average,data.labels.weightedAverage)}${metric(data.labels.commonCategory,common,data.labels.categoryCaption)}${metric(data.labels.topFactor,factorMax.toFixed(1)+'/2',topFactors)}</div>`:`<div class="fa-empty"><div class="fa-empty-icon">🌿</div><div class="fa-empty-title">${esc(data.labels.noRecordsTitle)}</div><p class="fa-empty-copy">${esc(data.labels.noRecordsBody)}</p></div>`)+
      `<div class="fa-chart-grid"><div class="fa-chart-card"><h3 class="fa-chart-title">${esc(data.labels.distributionRing)}</h3>${donut(counts,[data.labels.levels.lower,data.labels.levels.moderate,data.labels.levels.frequent],total,['var(--fa-chart-2)','var(--fa-chart-3)','var(--fa-chart-1)'])}<p class="fa-note">${esc(data.labels.chartSampleNote.replace('{entries}',String(total)).replace('{days}',String(filtered.length)))}</p></div><div class="fa-chart-card"><h3 class="fa-chart-title">${esc(data.labels.trendHeading)}</h3>${lineSvg(chartData,[{label:data.labels.fatigueScore,get:item=>item.entry_count?n(item.fatigue_score_sum)/n(item.entry_count):0}],4)}<p class="fa-note">${esc(data.labels.chartSampleNote.replace('{entries}',String(total)).replace('{days}',String(filtered.length)))}</p></div></div>`+
      `<div class="fa-chart-grid"><div class="fa-chart-card"><h3 class="fa-chart-title">${esc(data.labels.factorComparison)}</h3>${comparisonChart}</div><div class="fa-chart-card"><h3 class="fa-chart-title">${esc(data.labels.factorTrend)}</h3>${factorsChart}<p class="fa-note">${esc(data.labels.factorHint)}</p></div></div>`+
      `<h3 class="fa-section-title">${esc(data.labels.recentEntries)} <span class="fa-metric-note">(${esc(visibleRecords.length)})</span></h3><div class="fa-records">${recordHtml||`<div class="fa-empty"><div class="fa-empty-copy">${esc(data.labels.noRecentDetails)}</div></div>`}</div>`+
      `<p class="fa-note">${esc(data.labels.detailsRetention)}</p>`;
    const periodEl=root.querySelector('[data-role="period"]');
    if(periodEl) periodEl.addEventListener('change',()=>renderHistory().catch(showError));
  }
  function exportCsv(records) {
    const cols=['created_at','fatigue_score','fatigue_level','next_step_id','sleep_band','workload_level','screen_band','break_frequency','fatigue_frequency','sleep_score','workload_score','screen_time_score','breaks_score'];
    const rows=records.map(r=>[r.created_at,r.analysis?.fatigue_score,r.analysis?.fatigue_level,r.next_step_id,r.responses?.sleep_band,r.responses?.workload_level,r.responses?.screen_band,r.responses?.break_frequency,r.responses?.fatigue_frequency,r.analysis?.factor_scores?.sleep,r.analysis?.factor_scores?.workload,r.analysis?.factor_scores?.screen_time,r.analysis?.factor_scores?.breaks]);
    const csv=[cols,...rows].map(row=>row.map(v=>'"'+String(v??'').replace(/"/g,'""')+'"').join(',')).join('\r\n');
    const blob=new Blob(['\ufeff'+csv],{type:'text/csv;charset=utf-8'}); const url=URL.createObjectURL(blob);
    const a=document.createElement('a'); a.href=url; a.download='fatigue-browser-history.csv'; a.click(); URL.revokeObjectURL(url);
  }
  function showError(error) {
    statusEl.innerHTML=`<div class="fa-error">${esc(data.labels.storageError)} ${esc(error?.message||'')}</div>`;
  }
  async function refresh() {
    if (disposed || !db) return;
    if (data.mode==='overview') await renderOverview(); else await renderHistory();
  }
  async function handleClick(event) {
    const button=event.target.closest('button[data-action]'); if(!button) return;
    const action=button.dataset.action;
    try {
      if(action==='enable-saving') {
        await setConsent(true);
        // F-10: enabling consent from either Overview or History saves the
        // current unsaved check-in exactly once (saveRecord is idempotent).
        if (data.record) {
          const saved=await saveRecord(data.record);
          if (saved) setTriggerValue('saved', data.record.id);
        }
        setTriggerValue('consent_updated', true);
        await refresh();
      } else if(action==='disable-saving') {
        await setConsent(false);
        setTriggerValue('consent_updated', false);
        await refresh();
      } else if(action==='delete') {
        if (!window.confirm(data.labels.confirmDelete)) return;
        await deleteRecord(button.dataset.id); await refresh();
      } else if(action==='clear') {
        if(!window.confirm(data.labels.confirmClear)) return;
        await clearAll(); await refresh();
      } else if(action==='export') {
        exportCsv([...(await getAll('entries'))].sort((a,b)=>new Date(b.created_at)-new Date(a.created_at)));
      }
    } catch(error) { showError(error); }
  }
  const onUpdate=()=>{ clearTimeout(refreshTimer); refreshTimer=setTimeout(()=>refresh().catch(showError),80); };
  if (root.__faCleanup) root.__faCleanup();
  root.addEventListener('click',handleClick);
  window.addEventListener('fa-browser-history-updated',onUpdate);
  root.__faCleanup=()=>{ root.removeEventListener('click',handleClick); window.removeEventListener('fa-browser-history-updated',onUpdate); clearTimeout(refreshTimer); };
  async function initialize() {
    try {
      db=await openDatabase();
      await pruneExpired();
      const consent = await getConsent();
      if (data.record) {
        if (consent) {
          const saved=await saveRecord(data.record);
          if (saved) setTriggerValue('saved', data.record.id);
        } else if (data.mode==='overview') {
          setTriggerValue('not_saved', data.record.id);
        }
      }
      await refresh();
    } catch(error) { showError(error); }
  }
  initialize();
  return () => { disposed=true; if(root.__faCleanup) root.__faCleanup(); if(db) db.close(); };
}
"""


BROWSER_HISTORY_COMPONENT = None


def _get_component():
    """Register the v2 component lazily so pure Python tests can import app helpers."""
    global BROWSER_HISTORY_COMPONENT
    if BROWSER_HISTORY_COMPONENT is None:
        components_v2 = getattr(getattr(st, "components", None), "v2", None)
        if components_v2 is None:
            raise RuntimeError(
                "Browser history requires Streamlit 1.56 or newer with Components v2. "
                "Install the versions listed in requirements.txt and restart the app."
            )
        BROWSER_HISTORY_COMPONENT = components_v2.component(
            name="fatigue_analysis_browser_history",
            html=COMPONENT_HTML,
            css=COMPONENT_CSS,
            js=COMPONENT_JS,
            isolate_styles=True,
        )
    return BROWSER_HISTORY_COMPONENT


def _string_key_map(options: dict[Any, Any]) -> dict[str, str]:
    return {str(key): str(value) for key, value in options.items()}


def build_browser_labels(language: str) -> dict[str, Any]:
    """Build a small, static translation payload; no user data is included."""
    text = TEXT[language]
    dash = DASHBOARD_TEXT[language]
    if language == "ru":
        labels = {
            "locale": "ru-RU", "eyebrow": dash["eyebrow"], "welcome": dash["welcome"],
            "intro": dash["intro"], "lastVisit": dash["last_visit"], "firstVisit": dash["first_visit"],
            "browserSaved": "История сохраняется в этом браузере", "overviewMetrics": dash["overview_metrics"],
            "metricFatigue": dash["metric_fatigue"], "metricEntries": dash["metric_entries"],
            "metricCategory": dash["metric_category"], "metricAverage": "Средний балл за 30 дней",
            "metricLast": dash["metric_last_entry"], "weightedAverage": "Среднее по всем заполнениям",
            "retention30": "Сводки за последние 30 дней", "lastCheckin": "Последнее заполнение",
            "factorHeading": dash["factor_heading"], "factorHint": dash["factor_hint"],
            "factorSleep": dash["factor_sleep"], "factorWorkload": dash["factor_workload"],
            "factorScreen": dash["factor_screen"], "factorBreaks": dash["factor_breaks"],
            "fatigueRing": dash["fatigue_ring"], "distributionRing": dash["distribution_ring"],
            "fatigueScore": text["fatigue_score"], "remaining": dash["ring_remainder"],
            "trendHeading": dash["trend_heading"], "trendChart": dash["trend_heading"],
            "recentHeading": dash["recent_heading"], "noRecordsTitle": "Пока нет сохранённых заполнений",
            "noRecordsBody": "Завершите анализ во вкладке «Анкета». Чтобы сохранить заполнение и видеть личную историю, сначала включите сохранение в этом браузере.",
            "noData": dash["ring_empty"], "noAnswerYet": "Ответ появится после заполнения анкеты",
            "historyTitle": text["history_heading"], "historyIntro": text["history_caption"],
            "periodFilter": text["period_filter"], "last7": text["last_7_days"], "last30": text["last_30_days"],
            "commonCategory": text["summary_common_category"], "categoryCaption": "Наиболее частая категория за выбранный период",
            "topFactor": text["summary_top_factor"], "periodStats": "За выбранный период",
            "distributionRing": text["stats_distribution"], "factorTrend": text["factor_trend_heading"],
            "factorHintHistory": text["factor_trend_note"], "recentEntries": text["last_7_days"],
            "deleteEntry": text["delete_button"], "clearAll": text["clear_button"],
            "confirmDelete": "Удалить эту запись из истории браузера?", "confirmClear": "Удалить всю историю этого браузера? Это действие нельзя отменить.",
            "exportCsv": "Экспорт CSV", "noRecentDetails": text["no_recent_detail"],
            "retentionNotice": "Подробные ответы сохраняются до 7 дней, дневные сводки — до 30 дней.",
            "detailsRetention": "Подробные ответы доступны за последние 7 дней. Более старые записи остаются только в дневных сводках.",
            "browserPrivacyNote": "История хранится в IndexedDB этого браузера и не записывается в общую базу приложения. Она не синхронизируется с другими браузерами или устройствами. Другие люди с доступом к этому профилю браузера могут увидеть записи. Очистка данных браузера может удалить историю.",
            "consentTitle": "Сохранять историю в этом браузере?",
            "consentBody": "По желанию можно сохранять заполнения в этом профиле браузера, чтобы видеть личную историю при следующих посещениях. Аккаунт не нужен. Если вы включите историю, текущее несохранённое заполнение (если оно есть) будет сохранено один раз, а также будут сохраняться будущие подходящие заполнения. Подробные ответы хранятся до 7 дней, дневные сводки — до 30 дней.",
            "consentAccept": "Включить историю",
            "consentEnabled": "Сохранение включено в этом браузере",
            "consentDisable": "Выключить сохранение",
            "consentDisabled": "Сохранение выключено. Новые записи не будут добавляться, но прежнюю историю можно посмотреть или удалить.",
            "consentPrivacy": "Не включайте историю на общем школьном компьютере или в общем профиле браузера: другие люди с доступом к этому профилю могут увидеть сохранённые записи.",
            "storageUnsupported": "Этот браузер не поддерживает локальное хранилище IndexedDB.",
            "storageBlocked": "Хранилище заблокировано другой открытой вкладкой. Закройте другие вкладки приложения и обновите страницу.",
            "storageError": "Не удалось открыть историю браузера:", "trendInsufficient": "Нужно минимум два дня с заполнениями, чтобы показать динамику.",
            "dailyAverage": "Средний балл последнего дня", "questionSleep": text["sleep_question"],
            "factorComparison": "Сравнение оценок привычек", "factorTrend": text["factor_trend_heading"],
            "recommendationLibraryHeading": text["recommendation_catalogue_heading"], "nextStepHeading": text["next_step_heading"],
            "questionWorkload": text["workload_question"], "questionScreen": text["screen_question"],
            "questionBreaks": text["breaks_question"], "questionFatigue": text["fatigue_question"],
            "noRecords": text["no_history_title"], "storageStatus": "Сохранено в этом браузере",
        }
    else:
        labels = {
            "locale": "en-US", "eyebrow": dash["eyebrow"], "welcome": dash["welcome"],
            "intro": dash["intro"], "lastVisit": dash["last_visit"], "firstVisit": dash["first_visit"],
            "browserSaved": "History is saved in this browser", "overviewMetrics": dash["overview_metrics"],
            "metricFatigue": dash["metric_fatigue"], "metricEntries": dash["metric_entries"],
            "metricCategory": dash["metric_category"], "metricAverage": "30-day average score",
            "metricLast": dash["metric_last_entry"], "weightedAverage": "Weighted average across check-ins",
            "retention30": "Daily summaries for the last 30 days", "lastCheckin": "Last check-in",
            "factorHeading": dash["factor_heading"], "factorHint": dash["factor_hint"],
            "factorSleep": dash["factor_sleep"], "factorWorkload": dash["factor_workload"],
            "factorScreen": dash["factor_screen"], "factorBreaks": dash["factor_breaks"],
            "fatigueRing": dash["fatigue_ring"], "distributionRing": dash["distribution_ring"],
            "fatigueScore": text["fatigue_score"], "remaining": dash["ring_remainder"],
            "trendHeading": dash["trend_heading"], "trendChart": dash["trend_heading"],
            "recentHeading": dash["recent_heading"], "noRecordsTitle": "No saved check-ins yet",
            "noRecordsBody": "Complete an analysis in the Questionnaire tab. To keep this check-in and see your personal history later, enable browser history first.",
            "noData": dash["ring_empty"], "noAnswerYet": "Your answer will appear after the questionnaire",
            "historyTitle": text["history_heading"], "historyIntro": text["history_caption"],
            "periodFilter": text["period_filter"], "last7": text["last_7_days"], "last30": text["last_30_days"],
            "commonCategory": text["summary_common_category"], "categoryCaption": "Most common category in the selected period",
            "topFactor": text["summary_top_factor"], "periodStats": "For the selected period",
            "distributionRing": text["stats_distribution"], "factorTrend": text["factor_trend_heading"],
            "factorHintHistory": text["factor_trend_note"], "recentEntries": text["last_7_days"],
            "deleteEntry": text["delete_button"], "clearAll": text["clear_button"],
            "confirmDelete": "Delete this entry from this browser's history?", "confirmClear": "Delete all history in this browser? This cannot be undone.",
            "exportCsv": "Export CSV", "noRecentDetails": text["no_recent_detail"],
            "retentionNotice": "Detailed answers are kept for up to 7 days; daily summaries for up to 30 days.",
            "detailsRetention": "Detailed answers are available for the last 7 days. Older entries remain only in daily summaries.",
            "browserPrivacyNote": "History is stored in this browser's IndexedDB and is not written to the app's shared database. It does not sync to another browser or device. Anyone with access to this browser profile may see its history. Clearing browser data may delete it.",
            "consentTitle": "Save history in this browser?",
            "consentBody": "You can optionally save check-ins in this browser profile and revisit your personal history later. No account is needed. If you enable history, the current unsaved check-in (if any) will be saved once, and future eligible check-ins will also be saved. Detailed answers are kept for up to 7 days and daily summaries for up to 30 days.",
            "consentAccept": "Enable browser history",
            "consentEnabled": "Saving is enabled in this browser",
            "consentDisable": "Turn off saving",
            "consentDisabled": "Saving is off. New entries will not be added, but existing history remains available to review or delete.",
            "consentPrivacy": "Do not enable history on a shared school computer or shared browser profile: other people with access to this profile may see saved entries.",
            "storageUnsupported": "This browser does not support IndexedDB local storage.",
            "storageBlocked": "Storage is blocked by another open tab. Close other app tabs and refresh this page.",
            "storageError": "Could not open browser history:", "trendInsufficient": "At least two days with check-ins are needed to show a trend.",
            "dailyAverage": "Latest day's average score", "questionSleep": text["sleep_question"],
            "factorComparison": "Routine-factor comparison", "factorTrend": text["factor_trend_heading"],
            "recommendationLibraryHeading": text["recommendation_catalogue_heading"], "nextStepHeading": text["next_step_heading"],
            "questionWorkload": text["workload_question"], "questionScreen": text["screen_question"],
            "questionBreaks": text["breaks_question"], "questionFatigue": text["fatigue_question"],
            "noRecords": text["no_history_title"], "storageStatus": "Saved in this browser",
        }

    labels["recommendationTitles"] = {key: str(value) for key, value in text["recommendation_titles"].items()}
    labels["recommendationTexts"] = {key: str(value) for key, value in text["recommendation_text"].items()}
    labels["recommendationFirstSteps"] = {key: str(value) for key, value in text["recommendation_first_steps"].items()}
    labels["recommendationStepLabel"] = str(text["recommendation_step_label"])
    labels["chartSampleNote"] = str(text["chart_sample_note"])
    labels["trendInsufficient"] = labels.get("trendInsufficient", text.get("trend_insufficient", "At least two days are needed to show a trend."))
    labels["levels"] = {key: str(value) for key, value in text["fatigue_levels"].items()}
    labels["factorMap"] = {
        "sleep": str(text["factor_labels"]["sleep"]),
        "workload": str(text["factor_labels"]["workload"]),
        "screen_time": str(text["factor_labels"]["screen_time"]),
        "breaks": str(text["factor_labels"]["breaks"]),
    }
    labels["answerOptions"] = {
        "sleep_band": _string_key_map(text["sleep_options"]),
        "workload_level": _string_key_map(text["workload_values"]),
        "screen_band": _string_key_map(text["screen_options"]),
        "break_frequency": _string_key_map(text["breaks_values"]),
        "fatigue_frequency": _string_key_map(text["fatigue_values"]),
    }
    return labels


def render_browser_overview(language: str, record: dict[str, Any] | None = None, theme: str = "light") -> None:
    """Render the client-side overview and optionally persist one result."""
    payload = {"mode": "overview", "lang": language, "labels": build_browser_labels(language), "locale": language, "record": record, "theme": theme}
    _get_component()(
        data=payload,
        key="fatigue_browser_overview",
        on_saved_change=_on_saved,
        on_not_saved_change=_on_not_saved,
        on_consent_updated_change=lambda: None,
    )


def render_browser_history(
    language: str,
    record: dict[str, Any] | None = None,
    theme: str = "light",
) -> None:
    """Render local IndexedDB history entirely in the visitor's browser.

    ``record`` is the current unsaved check-in, if any. Passing it here lets the
    same consent action save it exactly once whether the visitor enables browser
    history from Overview or from History.
    """
    payload = {"mode": "history", "lang": language, "labels": build_browser_labels(language), "locale": language, "record": record, "theme": theme}
    _get_component()(
        data=payload,
        key="fatigue_browser_history",
        on_saved_change=_on_saved,
        on_consent_updated_change=lambda: None,
    )


def _on_saved() -> None:
    """Remember that the browser component has persisted the pending record."""
    entry_id = st.session_state.get("latest_entry_id")
    if entry_id:
        st.session_state["browser_saved_entry_id"] = entry_id
        st.session_state.pop("browser_save_skipped_entry_id", None)
        chosen_id = st.session_state.get("chosen_next_step")
        if chosen_id:
            st.session_state["browser_saved_next_step_id"] = chosen_id


def _on_not_saved() -> None:
    """Record that saving was intentionally skipped because history is off."""
    entry_id = st.session_state.get("latest_entry_id")
    if entry_id:
        st.session_state["browser_save_skipped_entry_id"] = entry_id
