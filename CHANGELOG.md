# Changelog

## 0.4.0 remediation (F-01–F-10) — 11 December 2026

- Fixed rendered dark-theme contrast across the app shell, sidebar, tabs, labels, alerts, expanders, selects, metrics, buttons, and browser-history shadow UI. Added separate 3:1 control-boundary tokens (`--app-control-border`, `--fa-control-border`) and themed the Streamlit 1.68 React Aria select group and popover.
- Set `document.documentElement.lang` from a validated `ru`/`en` allowlist on launch, language switching, reruns, and tab navigation.
- Made the collapsed sidebar content inert while keeping the visible Expand control keyboard-accessible, and restored focusability when the sidebar opens.
- Replaced the fixed 540-unit history bar SVG with responsive HTML/CSS rows that show the full factor label, a visible bar, and the numeric value.
- Wrapped metric labels instead of ellipsizing them and verified all four factor names at 360, 390, 768, 1366, and 1920 px.
- Added clearance below the fixed Streamlit header using the 3.75 rem header height at mobile, tablet, and desktop sizes.
- Set `[client] toolbarMode = "viewer"` so the Deploy control is no longer exposed.
- Added a dedicated accessible brand token `#146F73` for the light-theme `FATIGUE ANALYSIS` mark while keeping the Teal & White identity.
- Corrected the About and History heading hierarchy to H1 → H2 → H3 without empty headings.
- Enabling browser history from either Overview or History now saves the current unsaved check-in exactly once, idempotently across component reruns, Streamlit reruns, refreshes, and repeated clicks. Daily summaries increment once; disabling stops future writes without deleting history; no backfill is performed.
- Updated RU/EN consent copy to state that enabling history saves the current unsaved check-in in this browser profile plus future eligible check-ins, while questionnaire scoring still runs in the Streamlit process.
- Added static F-01–F-10 regression checks and real-browser Playwright checks for root language, collapsed-sidebar focus, and cross-mode history idempotency. Final local suite: 111 passed, 1 skipped (Node.js unavailable); real-browser contrast scan: 64 states, 0 failures.

## 0.4.0 — Product & UX Evolution (local validation candidate, 10 December 2026)

- Reworked the result screen to separate the 0–4 self-reported fatigue-frequency score from the four 0–2 routine-factor mappings, with a clear explanation that factor scores do not establish causes.
- Added structured recommendation presentation: the answer/context behind a suggestion, one small first step, and expandable explanatory detail, in Russian and English. The existing deterministic selection and stable recommendation IDs remain unchanged.
- Expanded current-result CSV and PDF with the reason and first-step text for each recommendation; confirmed next steps are included only after confirmation.
- Clarified in-app privacy copy and FAQ that current answers are sent to the Streamlit Python process for scoring; browser history remains a separate opt-in IndexedDB feature.
- Made IndexedDB clear-all a single transaction across entries, daily summaries and last-visit metadata, while preserving the explicit history-consent preference.
- Persisted the browser-local `summary_date` on newly saved entries so deletion after a timezone change updates the original daily aggregate; legacy records retain a tested fallback path.
- Improved handling of idempotent saves, IndexedDB errors and visible contrast/focus states in the browser history component.
- Added a bilingual first-step catalogue for all 19 stable recommendation IDs and sample-size notes for personal history charts.
- Updated `research_report.md`, README, Python 3.14 launcher instructions, and CI matrix; added recommendation regression tests and Playwright browser integration tests.
- The current sandbox could not execute Streamlit AppTest or navigate Chromium to loopback due environment restrictions, and could not install Python 3.14 because external package downloads are blocked. This is a local validation candidate, not a fully verified final release.

## 0.3.1 — Calm Wellness dashboard and visible history navigation

- Added a dedicated Overview dashboard with an original calm study-space hero image, last-visit timestamp (only in consented local storage), illustrated routine-factor tiles, summary metrics, circular fatigue/category charts, and daily trend preview.
- Added persistent navigation for Overview, Questionnaire, History, and About. The History tab no longer disappears in the safe no-storage launch; it explains how to enable local history.
- Moved local-storage consent from the sidebar into a visible main-page panel above navigation.
- Added `Start Fatigue Analysis.bat` and `start_local.sh` as explicit local launchers that enable local storage configuration but still require an in-app consent checkbox before saving.
- Added local app metadata for last-visit display and remembered consent. It stores only the visit timestamp and a local consent flag, no account or identity; Clear History clears the visit timestamp but keeps the local-storage preference.
- Replaced the history category bar chart with an accessible circular distribution chart while preserving factual daily trend lines.
- Updated the color tokens to a warmer Calm Wellness sage/teal direction.
- Clarified README instructions for local history vs public/no-storage mode.
- Preserved the original five-question scoring method and the 19-recommendation library.

## 0.3.0

- Expanded recommendations and optional self-reflection prompts.
- Improved results, reporting, documentation, and modular architecture.


## 0.3.2 — 8 December 2026

- Fixed Overview refresh ordering: the questionnaire tab body is now executed before the Overview tab body, so a newly submitted result is available to the Overview metrics and factor tiles in the same Streamlit run, regardless of selected language. Visual tab order remains unchanged.
- Documented the deployment boundary: local SQLite is for one local installation only; it must not be used as shared per-visitor storage on Streamlit Community Cloud.
- Documented the recommended public-site path: keep public mode stateless initially; consider browser-local history only after a dedicated component and privacy tests. A cloud database is deferred until school approval and an appropriate per-visitor access model exist.


## 0.3.4 — Browser-local history

- Replaced the local SQLite/public-mode history switch with automatic browser-profile IndexedDB history; no launcher flag or account is required. Explicit opt-in is required before the first save.
- Added client-side Overview and History rendering, daily summary aggregation, 7-day detailed-record retention, 30-day summary retention, CSV export, individual deletion, and clear-all controls.
- Kept saved historical questionnaire records in the browser component; only an opaque save acknowledgement is returned to the Streamlit session.
- Made record creation and per-day summary updates transactional within IndexedDB to avoid partial writes and summary update races.
- Clarified that browser history does not sync across browsers/devices and may be visible to others using the same browser profile.
- Kept SQLite routines only for legacy regression compatibility; the primary UI no longer uses a shared server-side response database.
- Updated research and privacy documentation. Real student data collection remains disabled pending school approval and required consent/assent.


## 0.3.5 — Responsive UI and recommendation follow-through

- Fixed the personal next-step flow: the selected recommendation is no longer previewed before confirmation, and changing the selection clears the previous confirmation until the new choice is confirmed.
- Confirmed next-step choices are attached to the corresponding browser-history entry when browser history is enabled. Updating the choice does not create a duplicate check-in or double-count daily summaries. CSV history export includes the selected next-step ID.
- Added the full 19-item bilingual recommendation library to Overview and display of each check-in's confirmed next step in History.
- Expanded Overview with real-data charts for fatigue score, category distribution, daily fatigue trend, routine-factor comparison, and routine-factor trends; expanded History with category, fatigue-trend, and routine-factor charts. Trend lines require at least two recorded days.
- Improved About layout and added responsive styling for wide desktop/presentation displays, tablets, and phones. Added subtle transitions and respected `prefers-reduced-motion`.
- Added light/dark theme tokens to the browser dashboard and passed the selected app theme into Overview and History.
- Kept the existing hero image unchanged pending user approval of the remaining visual assets.
- Updated help copy to explain that browser history must be explicitly enabled before check-ins are persisted.

### 0.4.0 preview hotfix

- Fixed missing `questionnaire_integrity_note` translations in Russian and English, which caused a `KeyError` when opening the questionnaire.
- Added translation-key regression tests so literal UI keys used by `app.py` must exist in both supported languages.
