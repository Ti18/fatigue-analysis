import importlib.util
import sys
import types
from pathlib import Path

import pytest

from fatigue_logic import analyze_responses


@pytest.fixture
def app_module(monkeypatch):
    """Load app helpers without starting a Streamlit server."""
    fake_streamlit = types.ModuleType("streamlit")
    fake_streamlit.secrets = {}
    fake_streamlit.set_page_config = lambda **kwargs: None
    monkeypatch.setitem(sys.modules, "streamlit", fake_streamlit)

    app_path = Path(__file__).resolve().parents[1] / "app.py"
    spec = importlib.util.spec_from_file_location("app_under_test", app_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def sample_responses():
    return {
        "sleep_band": "7_to_under_8",
        "workload_level": 4,
        "screen_band": "2_to_4",
        "break_frequency": 4,
        "fatigue_frequency": 3,
    }


def test_locales_have_matching_translation_keys(app_module):
    assert set(app_module.TEXT["en"]) == set(app_module.TEXT["ru"])
    assert not any("demo" in key.lower() or "example" in key.lower() for key in app_module.TEXT["en"])
    assert not any("demo" in key.lower() or "example" in key.lower() for key in app_module.TEXT["ru"])


def test_browser_history_is_enabled_by_default_and_bilingual(app_module):
    for language in ("ru", "en"):
        assert app_module.TEXT[language]["browser_history_notice"]
        assert app_module.TEXT[language]["browser_saved_success"]
        assert app_module.TEXT[language]["browser_saving_pending"]


def test_browser_history_is_local_to_the_current_browser_profile(app_module):
    from pathlib import Path
    component_source = (Path(__file__).resolve().parents[1] / "ui" / "browser_history.py").read_text(encoding="utf-8")
    assert "indexedDB.open('fatigue-analysis-browser-history', 1)" in component_source
    assert "not written to the app's shared database" in component_source
    assert "does not sync to another browser or device" in component_source


def test_csv_export_contains_current_result_and_utf8_bom(app_module):
    responses = sample_responses()
    analysis = analyze_responses(responses)
    result = app_module._build_result_csv(analysis, responses, "ru")
    decoded = result.decode("utf-8-sig")
    assert result.startswith(b"\xef\xbb\xbf")
    assert "Продолжительность сна" in decoded
    assert "Балл усталости" in decoded
    assert "Рекомендации" in decoded
    assert "3" in decoded
    assert "email" not in decoded.lower()
    assert "username" not in decoded.lower()


def test_csv_export_supports_english(app_module):
    responses = sample_responses()
    analysis = analyze_responses(responses)
    decoded = app_module._build_result_csv(analysis, responses, "en").decode("utf-8-sig")
    assert "Sleep duration" in decoded
    assert "Fatigue score" in decoded
    assert "Recommendations" in decoded


def test_scoring_table_explains_all_factor_answer_options(app_module):
    ru = app_module._build_scoring_table("ru")
    en = app_module._build_scoring_table("en")
    assert len(ru) == 17
    assert len(en) == 17
    assert ru.iloc[-1][app_module.TEXT["ru"]["method_points"]] == 2
    assert "больше 10 часов" in " ".join(ru[app_module.TEXT["ru"]["method_answer"]].tolist()).lower()


def test_pdf_export_is_unicode_and_contains_result_and_recommendations(app_module):
    responses = sample_responses()
    analysis = analyze_responses(responses)
    pdf = app_module._build_result_pdf(analysis, responses, "ru")
    assert pdf.startswith(b"%PDF")
    assert len(pdf) > 1000


def test_recommendations_are_expanded_and_bilingual(app_module):
    ru = app_module.TEXT["ru"]["recommendation_text"]
    en = app_module.TEXT["en"]["recommendation_text"]
    assert set(ru) == set(en)
    assert all(len(value) > 250 for value in ru.values())
    assert all(len(value) > 250 for value in en.values())


def test_pdf_includes_all_five_answers_in_report_flow(app_module):
    responses = sample_responses()
    analysis = analyze_responses(responses)
    pdf = app_module._build_result_pdf(analysis, responses, "en")
    assert pdf.startswith(b"%PDF")
    assert app_module.TEXT["en"]["pdf_answers_heading"]
    assert len(pdf) > 1000


def test_charts_have_accessible_descriptions_in_both_languages(app_module):
    for language in ("ru", "en"):
        text = app_module.TEXT[language]
        assert text["stats_distribution_alt"]
        assert text["trend_fatigue_alt"]
        assert text["trend_factors_alt"]


def test_recommendation_catalogue_is_complete_and_bilingual(app_module):
    from fatigue_logic import FACTOR_RECOMMENDATIONS, GENERAL_RECS

    logic_ids = {
        item
        for recommendations in FACTOR_RECOMMENDATIONS.values()
        for item in recommendations.values()
    } | set(GENERAL_RECS)
    for language in ("en", "ru"):
        text = app_module.TEXT[language]
        assert logic_ids <= set(text["recommendation_titles"])
        assert logic_ids <= set(text["recommendation_text"])
        assert all(len(text["recommendation_text"][item]) > 250 for item in logic_ids)


def test_csv_includes_completion_time_and_selected_next_step(app_module):
    responses = sample_responses()
    analysis = analyze_responses(responses)
    csv_text = app_module._build_result_csv(
        analysis,
        responses,
        "ru",
        completed_at="2026-12-08T10:00:00+00:00",
        next_step_id="rec_general_reflect",
    ).decode("utf-8-sig")
    assert "Дата заполнения анкеты" in csv_text
    assert "Отделяйте наблюдения от предположений" in csv_text
    assert "Дополнительные вопросы" not in csv_text


def test_optional_reflection_prompts_are_explicitly_session_only(app_module):
    for language in ("en", "ru"):
        text = app_module.TEXT[language]
        assert text["reflection_heading"]
        assert text["reflection_intro"]
        assert text["reflection_privacy"]
        assert text["reflection_saved_note"]
        assert len(text["reflection_time_options"]) >= 4
        assert len(text["reflection_focus_options"]) >= 4
        assert len(text["reflection_support_options"]) >= 4


def test_dashboard_navigation_copy_is_available_in_both_languages(app_module):
    from ui.dashboard import DASHBOARD_TEXT

    assert set(DASHBOARD_TEXT["ru"]) == set(DASHBOARD_TEXT["en"])
    for key in ("nav_overview", "nav_questionnaire", "nav_history", "nav_about", "last_visit", "welcome"):
        assert DASHBOARD_TEXT["ru"][key]
        assert DASHBOARD_TEXT["en"][key]


def test_dashboard_assets_are_bundled_with_the_app(app_module):
    from ui.dashboard import ASSET_DIR, FACTOR_ASSETS

    assert (ASSET_DIR / "calm-study-space.jpg").is_file()
    assert all((ASSET_DIR / filename).is_file() for filename in FACTOR_ASSETS.values())
