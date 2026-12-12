"""Regression checks for the authorised v0.4.0 remediation findings F-01 to F-10."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STYLES = (ROOT / "ui" / "styles.py").read_text(encoding="utf-8")
COMPONENT = (ROOT / "ui" / "browser_history.py").read_text(encoding="utf-8")
APP = (ROOT / "app.py").read_text(encoding="utf-8")
CONFIG = (ROOT / ".streamlit" / "config.toml").read_text(encoding="utf-8")


def test_f01_dark_theme_targets_rendered_streamlit_surfaces():
    # The theme must override real Streamlit containers, not only design tokens.
    for selector in (
        'div[data-testid="stAlertContainer"]',
        'div[data-testid="stExpander"] summary',
        '[data-testid="stSidebarCollapseButton"] [data-testid="stIconMaterial"]',
        'div[data-testid="stTabs"] [role="tab"] p',
        '[data-testid="stSelectbox"] [role="group"]',
    ):
        assert selector in STYLES
    assert "!important" in STYLES
    assert '"control_border": "#6B7F75"' in STYLES
    assert '"control_border": "#66857A"' in STYLES
    assert "--app-control-border" in STYLES
    assert "--fa-control-border" in COMPONENT


def test_f02_root_language_uses_a_validated_allowlist():
    assert "const pageLanguage = data.lang === 'ru' ? 'ru' : 'en';" in COMPONENT
    assert "document.documentElement.lang !== pageLanguage" in COMPONENT
    assert "document.documentElement.lang = pageLanguage" in COMPONENT


def test_f03_collapsed_sidebar_content_is_inert_and_restored():
    assert "sidebar.getAttribute('data-collapsed') === 'true'" in COMPONENT
    assert "content.setAttribute('inert', '')" in COMPONENT
    assert "content.removeAttribute('inert')" in COMPONENT
    assert "stSidebarContent" in COMPONENT


def test_f04_factor_chart_is_responsive_html_not_a_fixed_svg():
    assert "function barChart(labels, values, maxValue=2)" in COMPONENT
    assert "function barSvg(" not in COMPONENT
    assert 'class="fa-bar-row"' in COMPONENT
    assert 'class="fa-bar-label"' in COMPONENT
    assert 'class="fa-bar-track"' in COMPONENT
    assert 'class="fa-bar-value"' in COMPONENT


def test_f05_metric_labels_wrap_instead_of_being_ellipsized():
    assert '[data-testid="stMetricLabel"] .stMarkdownEllipsis' in STYLES
    assert "white-space: normal !important" in STYLES
    assert "text-overflow: clip !important" in STYLES


def test_f06_content_clearance_uses_the_streamlit_header_height():
    assert "calc(3.75rem + .55rem)" in STYLES
    assert "calc(3.75rem + .9rem)" in STYLES


def test_f07_toolbar_is_viewer_mode():
    assert '[client]' in CONFIG
    assert 'toolbarMode = "viewer"' in CONFIG


def test_f08_brand_mark_has_a_dedicated_accessible_token():
    assert '"brand": "#146F73"' in STYLES
    assert "color:var(--app-brand)" in STYLES


def test_f09_headings_are_hierarchical_without_empty_headings():
    assert 'st.markdown(f"### {text[\'research_question\']}")' in APP
    assert 'st.markdown(f"### {text[\'about_method_title\']}")' in APP
    assert 'st.markdown(f"### {text[\'about_faq\']}")' in APP
    history = COMPONENT.split("async function renderHistory", 1)[1].split(
        "async function", 1
    )[0]
    assert '<h3 class="fa-chart-title">' in history
    assert '<h4 class="fa-chart-title">' not in history


def test_f10_history_receives_the_current_unsaved_record():
    assert "render_browser_history(language, record=record_to_save, theme=theme)" in APP
    assert "if (data.mode==='overview' && data.record)" not in COMPONENT
    assert "if (data.record) {\n        if (consent) {" in COMPONENT


def test_f10_enable_saving_is_idempotent_from_overview_or_history():
    enable_body = COMPONENT.split("if(action==='enable-saving')", 1)[1].split(
        "} else if(action==='disable-saving')", 1
    )[0]
    assert "if (data.record)" in enable_body
    assert "await saveRecord(data.record)" in enable_body
    save_body = COMPONENT.split("async function saveRecord(record)", 1)[1].split(
        "async function deleteRecord", 1
    )[0]
    assert "entries.get(record.id)" in save_body
    assert "if (existing) {" in save_body
    assert "summaries.put(summaryWithDelta(summaryLookup.result,savedRecord,1))" in save_body


def test_f10_consent_copy_mentions_the_current_unsaved_checkin_in_both_languages():
    from ui.translations import TEXT

    assert "current unsaved check-in" in TEXT["en"]["storage_opt_in_notice"]
    assert "текущее несохранённое заполнение" in TEXT["ru"]["storage_opt_in_notice"]
    assert "Streamlit" in TEXT["en"]["storage_opt_in_notice"]
    assert "Streamlit" in TEXT["ru"]["storage_opt_in_notice"]
    assert "current unsaved check-in" in TEXT["en"]["storage_consent_help"]
    assert "текущее несохранённое заполнение" in TEXT["ru"]["storage_consent_help"]
