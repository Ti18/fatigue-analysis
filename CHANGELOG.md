# Changelog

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
