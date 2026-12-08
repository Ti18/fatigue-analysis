"""Static regression checks for browser-local persistence and privacy boundaries."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "ui" / "browser_history.py"
APP = ROOT / "app.py"
REQUIREMENTS = ROOT / "requirements.txt"


def test_browser_history_uses_indexeddb_and_client_side_rendering():
    source = COMPONENT.read_text(encoding="utf-8")
    assert "indexedDB.open('fatigue-analysis-browser-history', 1)" in source
    assert "createObjectStore('entries'" in source
    assert "createObjectStore('summaries'" in source
    assert "renderHistory()" in source
    assert "renderOverview()" in source
    assert "data-role=\"content\"" in source
    assert "data.labels.answerOptions?.[field]" in source


def test_browser_history_retention_is_seven_and_thirty_days():
    source = COMPONENT.read_text(encoding="utf-8")
    assert "7*24*60*60*1000" in source
    assert "cutoff.setDate(cutoff.getDate()-(days-1))" in source
    assert "cutoff.setDate(cutoff.getDate()-29)" in source
    assert "30 days" in source or "30 дней" in source


def test_historical_records_are_not_sent_back_to_python():
    source = COMPONENT.read_text(encoding="utf-8")
    # The only backend trigger acknowledges an opaque entry ID, not response data.
    assert "setTriggerValue('saved', data.record.id)" in source
    assert "setStateValue" not in source
    assert "setTriggerValue('history_records'" not in source


def test_streamlit_version_supports_components_v2():
    requirements = REQUIREMENTS.read_text(encoding="utf-8")
    assert re.search(r"streamlit>=1\.56", requirements)


def test_main_uses_browser_history_and_not_sqlite_history():
    source = APP.read_text(encoding="utf-8")
    main = source.split("def main() -> None:", 1)[1]
    assert "render_browser_overview(language" in main
    assert "render_browser_history(language, theme=theme)" in main
    assert "render_history_unavailable(" not in main
    assert "get_submissions_since(" not in main
    assert "save_submission(" not in main


def test_record_payload_has_unique_idempotency_key():
    source = APP.read_text(encoding="utf-8")
    assert 'st.session_state["latest_entry_id"] = uuid.uuid4().hex' in source
    assert 'st.session_state.get("browser_saved_entry_id") != latest_entry_id' in source


def test_confirmed_next_step_is_persisted_without_double_counting():
    source = COMPONENT.read_text(encoding="utf-8")
    assert "record.next_step_id && existing.next_step_id !== record.next_step_id" in source
    assert "entries.put({...existing, next_step_id:record.next_step_id})" in source
    assert "const stepId=row.next_step_id" in source


def test_overview_exposes_the_recommendation_library_and_real_data_charts():
    source = COMPONENT.read_text(encoding="utf-8")
    assert "function recommendationLibraryHtml()" in source
    assert "recommendationTexts" in source
    assert "function barSvg(labels, values, maxValue=2)" in source
    assert "factorSeries" in source
    assert "sortedSummaries.length>=2" in source


def test_next_step_preview_is_not_rendered_before_confirmation():
    source = APP.read_text(encoding="utf-8")
    result_section = source.split("def show_result(", 1)[1].split("def _reset_questionnaire", 1)[0]
    assert 'st.write(text["recommendation_text"][selected_id])' not in result_section
    assert "if confirmed_id != selected_id:" in result_section
    assert 'st.session_state.pop("chosen_next_step", None)' in result_section
    assert 'st.session_state["chosen_next_step"] = selected_id' in result_section

