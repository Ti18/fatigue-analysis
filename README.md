# Fatigue Analysis

**Version:** 0.4.0 (Product & UX Evolution candidate)

Fatigue Analysis is an educational school project about self-reported sleep duration, perceived school workload, entertainment screen time, study-break frequency, and how often a student feels tired during the school day.

The app is a self-reflection tool. It is not a medical assessment, diagnosis, or method for identifying the causes of fatigue.

## Project files

```text
fatigue-analysis/
├── app.py
├── fatigue_logic.py
├── database.py
├── reporting.py
├── Start Fatigue Analysis.bat
├── start_local.sh
├── ui/
│   ├── __init__.py
│   ├── browser_history.py
│   ├── dashboard.py
│   ├── recommendations.py
│   ├── styles.py
│   ├── translations.py
│   └── assets/ (dashboard and factor illustrations)
├── static/ (Streamlit-served dashboard and factor images)
├── research_report.md
├── CHANGELOG.md
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
├── .streamlit/
│   └── config.toml
├── .github/
│   └── workflows/tests.yml
└── tests/
    ├── test_database.py
    ├── test_fatigue_logic.py
    ├── test_reporting.py
    ├── test_recommendations.py
    ├── test_browser_history_component.py
    ├── test_browser_history_playwright.py
    ├── test_frontend_javascript.py
    └── test_app_apptest.py
```

## Run the application

**Recommended local runtime for this build: CPython 3.14.x on Windows 11.** The CI workflow also checks Python 3.12. The complete dependency set must be installed before the first launch; an internet connection is needed for this one-time setup.

### Windows 11 / PowerShell — Python 3.14

1. Extract the ZIP into a normal folder.
2. Open PowerShell in that folder.
3. Run these commands once to create an isolated environment and install dependencies:

```powershell
py -3.14 --version
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

4. Start the app:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

5. In Overview or History, choose **Enable browser history** only on a trusted personal browser profile. You can still use the questionnaire without enabling history.

You can also double-click **`Start Fatigue Analysis.bat`**. The launcher checks for Python 3.14 and creates the `.venv` environment on first use.

### macOS or Linux

Extract the ZIP, open a terminal in the project folder, and run `./start_local.sh`. On first launch it creates a Python environment and installs dependencies; later launches start the app directly.

### Run tests

Install development tools and the Chromium browser once:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe -m pytest -q -rs
```

The development requirements add Playwright for browser-local IndexedDB integration tests. They are not needed just to run the application.

The same browser-history feature works for local runs and a hosted Streamlit site. There is no separate "local history" launcher mode.

## How answers are processed

The current questionnaire answers are sent to the Streamlit Python process so the app can calculate and display the result. If the visitor separately opts in to browser history, a copy of the result is then stored in IndexedDB in the current browser profile. Earlier saved history is read and displayed by the browser component; it is not sent back to Python just to render the History tab. This is not an account, shared response database, or cross-device sync.

## Browser history and privacy

The same IndexedDB feature is used during local development and after deployment; there is no separate launch flag or SQLite mode for visitor history. The first save requires explicit consent from the Overview or History tab. The consent choice is kept in the current browser profile.

The personal history is stored in **IndexedDB in the visitor's current browser profile**, after the visitor explicitly enables it in the Overview or History tab. The choice is kept in that browser profile. A Streamlit Components v2 frontend component reads, writes, displays, exports, and deletes the records directly in the browser. Historical records are not persisted to the Streamlit server filesystem or to a shared SQLite database.

- Saving is off until the visitor explicitly enables it. Turning saving off prevents future entries but does not delete existing history; use Clear history to delete it.
- Detailed questionnaire entries (the five core answers and their derived result) are kept for up to **7 days**.
- Daily aggregate summaries (counts, score totals, factor totals, and category counts; no full answers) are kept for up to **30 days**.
- Expired entries and summaries are removed when the app is opened and the browser history component runs.
- The user can delete an individual recent entry, clear the whole browser history, or export the available detailed entries as CSV. Turning saving off prevents future writes but does not silently erase existing history; Clear history performs deletion.
- The history belongs to that browser profile and exact site origin (scheme, hostname, and port). It does not sync to another browser or device. Opening the app through a different URL or custom domain creates a separate browser history. Clearing site data, using private browsing, or changing browsers may remove or make the history unavailable.
- Anyone with access to the same browser profile may be able to view its history. Do not use this feature on a shared browser profile for confidential personal information.

The browser component renders the history from IndexedDB without returning stored historical answers to Python. The currently submitted questionnaire is still sent to the Streamlit Python process for the existing scoring algorithm; it is not written to a persistent server database by this app. This distinction should be reflected in any school privacy review.

SQLite code remains in `database.py` only for legacy local installations and its regression tests. The main application no longer uses SQLite for questionnaire history. If an older local copy contains `data/fatigue.db`, keep a backup before replacing that folder; the new browser history does not automatically import legacy SQLite records.

## Automated checks

The GitHub Actions workflow checks Python compilation and the test suite on Python 3.12 and 3.14. It installs the development requirements and Chromium so Streamlit AppTest, JavaScript syntax, and browser-local IndexedDB checks can run in CI. A sandbox or local environment without Streamlit, Chromium, or local-origin access may skip the corresponding integration checks; those skips must be reviewed rather than treated as passes.

## Publishing on GitHub and Streamlit Community Cloud

The repository should contain application source, tests, documentation, and static assets only. Do not commit `data/`, `.db`/`.sqlite` files, `.streamlit/secrets.toml`, `.venv/`, or any real questionnaire answers. The `.gitignore` already excludes these local files.

For Streamlit Community Cloud, the browser-history model avoids the main problem with shared SQLite: visitors do not write their records into one app-server database. Streamlit Community Cloud does not guarantee persistence of files generated on the app filesystem, so server-side files must not be used as visitor history. The browser data remains in each visitor's browser profile instead. It does not sync to another browser or device. Anyone with access to the same browser profile may be able to view that profile's history. Clearing browser/site data can remove it.

This first public build does not provide cloud sync, user accounts, authentication, or cross-device history. A future cloud database would require a properly approved data-handling plan, a per-visitor identity design, and strict access controls. Do not add a shared database or collect real research responses until the school/project supervisor has approved the protocol and the required parent/guardian consent and student assent arrangements are in place.

Official documentation: [Streamlit Components v2](https://docs.streamlit.io/develop/concepts/custom-components/components-v2), [bidirectional component communication](https://docs.streamlit.io/develop/concepts/custom-components/components-v2/communicate), and [Streamlit Community Cloud data persistence notes](https://docs.streamlit.io/develop/concepts/connections/connecting-to-data).

## Application features

- Five-question core questionnaire with live progress, explicit choices, validation, editing, and reset.
- Three optional reflection prompts that are not scored, persisted, exported, or used in research analysis.
- Russian and English interfaces. The language choice is reflected in the `?lang=ru` or `?lang=en` URL parameter.
- Fatigue-frequency result and four separately explained routine-factor scores.
- A context-aware recommendation engine with a bilingual library of 19 practical suggestions; three are selected for each result.
- A personal next-step chooser that can use any item in the recommendation library. The chosen recommendation appears only after confirmation and is attached to the matching browser-history entry when history consent is enabled; otherwise it stays in the current session.
- Calm Wellness desktop dashboard with a study-space hero image, last-visit indicator, illustrated factor tiles, summary metrics, and circular score/category charts.
- Overview, Questionnaire, History, and About navigation; browser-based History works in both local and hosted deployments.
- Responsive desktop, presentation-screen, tablet, and phone layouts; wide desktop content expands on large screens and columns stack at smaller breakpoints.
- Overview charts include fatigue score, category distribution, fatigue trend, routine-factor comparison, and routine-factor trends. History includes category distribution, fatigue trend, and routine-factor trends. Trends require at least two recorded days; charts use real browser-history data only.
- The full bilingual recommendation library is available from Overview, and a confirmed next step appears alongside its matching entry in History when browser history is enabled.
- An in-app scoring table, expanded FAQ, and downloadable research outline.
- CSV export and a Unicode PDF report for the current result, including completion time and a selected next step when available.
- Automatic per-browser IndexedDB history: detailed entries for 7 days, daily summaries for 30 days, personal CSV export, and individual/all-entry deletion.
- Light/dark display theme, text-size option, and compact/balanced layout option.

The old user-facing Example tab has been removed. Synthetic values remain only in automated tests and must never be presented as real research responses.

## Scoring method

Each routine factor receives a separate rule-based score from 0 to 2:

| Factor | Answer | Score |
|---|---|---:|
| Sleep | Less than 7 hours | 2 |
| Sleep | 7 to less than 8 hours | 1 |
| Sleep | 8 to 10 hours | 0 |
| Sleep | More than 10 hours | 1 |
| Workload | 1–2 | 0 |
| Workload | 3 | 1 |
| Workload | 4–5 | 2 |
| Entertainment screen time | Less than 2 hours | 0 |
| Entertainment screen time | 2–4 hours | 1 |
| Entertainment screen time | More than 4 hours | 2 |
| Study breaks | Always or often (1–2) | 0 |
| Study breaks | Sometimes (3) | 1 |
| Study breaks | Rarely or never (4–5) | 2 |

The more-than-10-hours sleep category currently receives 1 point as a project design rule. Its rationale is not clinically validated and is identified as a point for supervisor review.

The fatigue-frequency score is calculated only from the fifth answer:

```text
fatigue_score = fatigue_frequency - 1
```

The result labels are `lower` (0–1), `moderate` (2), and `frequent` (3–4). This is a transformed self-report frequency answer, not a medical severity score.

The app may show up to two non-zero routine-factor scores as **possible factors to review**. These scores are not associations, predictors, or proven causes. Recommendations are chosen from the answer category and the two highest non-zero factor scores; they do not represent evidence that a factor caused fatigue. The app does not calculate correlations or statistical significance.

The three optional reflection prompts are separate from the research instrument. Their answers exist only within the current Streamlit session. They are not passed to `analyze_responses`, written to SQLite, included in CSV/PDF reports, or treated as research variables. The research questionnaire therefore remains the original five core questions unless the school supervisor approves a documented methodological amendment.

## Research and ethical limitations

Real student data collection has not started. Do not collect answers from students under 18 until the school and project supervisor have approved the protocol and the required parent/guardian consent and student assent are in place.

The exact age range, target sample size, inclusion criteria, recruitment plan, and study period are still to be confirmed with the school supervisor. The research outline proposes descriptive statistics and exploratory Spearman rank correlations on the original ordinal answers if an approved dataset becomes available. It does not claim findings in advance.

## Run the tests

From the project directory:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Or on macOS/Linux:

```bash
.venv/bin/python -m pytest -q
```

The tests cover the scoring rules, answer validation, legacy database operations and retention, browser-history payloads and client-component wiring, translation consistency, recommendation catalogue completeness, CSV and PDF generation. Streamlit AppTest integration tests require the Streamlit dependency to be installed; they are skipped in environments where it is unavailable.


## Design and interaction notes

The interface uses a Teal & White design system with a calm visual tone, editorial typography, and a wide desktop-first composition. The app expands to a wider content area on large desktop and presentation displays, uses two-column layouts on medium screens, and stacks content on phones. Browser-dashboard cards and buttons use subtle transitions; the app respects the device's `prefers-reduced-motion` setting.

The recommendation library contains 19 bilingual entries across sleep routine, study workload, entertainment-screen habits, study breaks, and general reflection/support. Each result still displays exactly three distinct recommendations. A personal next step is not previewed before confirmation. Once confirmed, it can be attached to the matching browser-history entry when history consent is enabled; otherwise it remains in the current session.

The Overview and History charts are based on saved browser records and daily summaries, not example data. Trend lines require at least two days with check-ins. If there is not enough data, the app displays an explanatory empty state instead of inventing a trend.

## Project architecture and responsibilities

- `app.py` — Streamlit page composition, navigation, session state, and interaction flow.
- `ui/translations.py` — centralized Russian and English interface copy and recommendation content.
- `ui/styles.py` — shared light/dark Teal & White design tokens and responsive interface styles.
- `fatigue_logic.py` — validation, the unchanged five-question scoring rules, factor ranking, and selection of three recommendations.
- `ui/browser_history.py` — IndexedDB browser storage, client-rendered Overview and History, aggregation, retention, and deletion.
- `database.py` — legacy local SQLite routines retained for backwards compatibility and regression tests; not used by the default app history.
- `reporting.py` — current-session CSV and Unicode PDF report generation.
- `research_report.md` — the research question, operational definitions, scoring table, ethics, analysis plan, and limitations.
- `CHANGELOG.md` — implementation history and version notes.
- `tests/` — logic, storage, reporting, and optional Streamlit integration coverage.

No real student research collection, public shared response database, account system, cloud-synced personal history, or participant-comparison feature is enabled.

## Dependencies

`requirements.txt` contains the application runtime dependencies. `requirements-dev.txt` adds pytest and Playwright for development checks. These files use supported version ranges rather than a fully resolved lockfile; record the exact versions used in the final school submission after a successful Python 3.14 installation and test run.
