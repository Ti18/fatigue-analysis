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
    assert re.search(r"streamlit>=1\.68(?:\.0)?", requirements)


def test_main_uses_browser_history_and_not_sqlite_history():
    source = APP.read_text(encoding="utf-8")
    main = source.split("def main() -> None:", 1)[1]
    assert "render_browser_overview(language" in main
    assert "render_browser_history(language, record=record_to_save, theme=theme)" in main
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
    assert "function barChart(labels, values, maxValue=2)" in source
    assert 'class="fa-bar-row"' in source
    assert "overflow-wrap:anywhere" in source
    assert "factorSeries" in source
    assert "sortedSummaries.length>=2" in source


def test_next_step_preview_is_not_rendered_before_confirmation():
    source = APP.read_text(encoding="utf-8")
    result_section = source.split("def show_result(", 1)[1].split("def _reset_questionnaire", 1)[0]
    assert 'st.write(text["recommendation_text"][selected_id])' not in result_section
    assert "if confirmed_id != selected_id:" in result_section
    assert 'st.session_state.pop("chosen_next_step", None)' in result_section
    assert 'st.session_state["chosen_next_step"] = selected_id' in result_section



def test_indexeddb_clear_is_atomic_and_preserves_history_consent():
    source = COMPONENT.read_text(encoding="utf-8")
    clear_body = source.split("async function clearAll()", 1)[1].split("async function previousVisit", 1)[0]
    assert "db.transaction(['entries','summaries','meta'], 'readwrite')" in clear_body
    assert "tx.objectStore('entries').clear()" in clear_body
    assert "tx.objectStore('summaries').clear()" in clear_body
    assert "tx.objectStore('meta').delete('lastVisitAt')" in clear_body
    assert "historyConsent" in clear_body
    assert "await done" in clear_body


def test_new_records_store_their_original_browser_local_summary_date():
    source = COMPONENT.read_text(encoding="utf-8")
    save_body = source.split("async function saveRecord(record)", 1)[1].split("async function deleteRecord", 1)[0]
    delete_body = source.split("async function deleteRecord(id)", 1)[1].split("async function clearAll", 1)[0]
    assert "const summaryDate = record.summary_date || localDate(createdAt)" in save_body
    assert "const savedRecord = {...record, summary_date:summaryDate}" in save_body
    assert "record.summary_date || localDate(new Date(record.created_at))" in delete_body
    assert "saved=true;" in save_body  # Existing idempotency key is still acknowledged.


def test_processing_notice_discloses_streamlit_server_processing_in_both_languages():
    from ui.translations import TEXT

    assert "Streamlit" in TEXT["ru"]["processing_notice"]
    assert "IndexedDB" in TEXT["ru"]["processing_notice"]
    assert "Streamlit" in TEXT["en"]["processing_notice"]
    assert "IndexedDB" in TEXT["en"]["processing_notice"]


def test_browser_component_has_themes_from_the_shared_design_tokens():
    source = COMPONENT.read_text(encoding="utf-8")
    assert "--fa-bg:#F4F7F2" in source
    assert "--fa-ink:#20352F" in source
    assert "--fa-muted:#52685F" in source
    assert "--fa-bg:#14221F" in source
    assert "--fa-ink:#EDF5F0" in source
    assert "prefers-reduced-motion:reduce" in source


def test_ci_targets_python_314_and_installs_browser_test_dependencies():
    workflow = (ROOT / ".github" / "workflows" / "tests.yml").read_text(encoding="utf-8")
    dev_requirements = (ROOT / "requirements-dev.txt").read_text(encoding="utf-8")
    assert '"3.14"' in workflow
    assert "playwright install" in workflow
    assert "playwright" in dev_requirements
