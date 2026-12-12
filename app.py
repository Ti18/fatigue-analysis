import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st

from fatigue_logic import analyze_responses
from reporting import _build_result_csv, _build_result_pdf, _factor_answer_and_points
from ui.styles import apply_styles
from ui.translations import TEXT
from ui.recommendations import recommendation_presentation
from ui.dashboard import DASHBOARD_TEXT
from ui.browser_history import render_browser_history, render_browser_overview

st.set_page_config(page_title="Fatigue Analysis", page_icon="🌿", layout="wide")

APP_VERSION = "0.4.0"


def _build_scoring_table(language: str) -> pd.DataFrame:
    text = TEXT[language]
    rows: list[dict[str, Any]] = []
    mappings = [
        ("sleep", [(text["sleep_options"][key], score) for key, score in (("under_7", 2), ("7_to_under_8", 1), ("8_to_10", 0), ("over_10", 1))]),
        ("workload", [(text["workload_values"][key], score) for key, score in text["workload_score_values"].items()]),
        ("screen_time", [(text["screen_options"][key], score) for key, score in (("under_2", 0), ("2_to_4", 1), ("over_4", 2))]),
        ("breaks", [(text["breaks_values"][key], score) for key, score in text["break_score_values"].items()]),
    ]
    for factor, values in mappings:
        for answer, points in values:
            note = text["sleep_over_10_note"] if factor == "sleep" and answer == text["sleep_options"]["over_10"] else ""
            rows.append({text["method_factor"]: text["factor_labels"][factor], text["method_answer"]: answer, text["method_points"]: points, text["method_note"]: note})
    return pd.DataFrame(rows)


def show_result(analysis: dict[str, Any], language: str, responses: dict[str, Any]) -> None:
    """Render a scan-friendly result view without changing the scoring method."""
    text = TEXT[language]
    st.subheader(text["result_heading"])
    st.caption(text["result_intro"])

    # Keep the self-reported fatigue-frequency score visually separate from
    # the four descriptive routine-factor mappings.
    score_col, explanation_col = st.columns([1, 1.65], gap="large")
    with score_col:
        with st.container(border=True):
            st.markdown(
                f"<div class='app-section-kicker'>{text['fatigue_level']}</div>",
                unsafe_allow_html=True,
            )
            st.markdown(
                f"<div class='result-level'>{text['fatigue_levels'][analysis['fatigue_level']]}</div>",
                unsafe_allow_html=True,
            )
            st.metric(text["fatigue_score"], f"{analysis['fatigue_score']} / 4")
            st.progress(analysis["fatigue_score"] / 4)
    with explanation_col:
        with st.container(border=True):
            st.markdown(f"#### {text['result_explanation_heading']}")
            st.write(text["score_context"])
            st.caption(text["factor_scores_note"])
            st.caption(text["method_no_causation"])

    st.markdown(f"#### {text['factor_scores']}")
    factor_keys = ("sleep", "workload", "screen_time", "breaks")
    factor_columns = st.columns(4, gap="medium")
    for column, factor_key in zip(factor_columns, factor_keys):
        answer, points, rule_note = _factor_answer_and_points(factor_key, responses, language)
        with column:
            with st.container(border=True):
                st.metric(text["factor_labels"][factor_key], f"{points} / 2")
                st.caption(answer)
                with st.expander(text["factor_details"]):
                    st.write(f"**{text['factor_rule']}:** {points} / 2")
                    st.write(rule_note)

    st.markdown(f"#### {text['possible_factors']}")
    with st.container(border=True):
        if analysis["possible_factors"]:
            for factor in analysis["possible_factors"]:
                st.markdown(
                    f"**{text['factor_labels'][factor['key']]}** · {factor['score']} / 2"
                )
        else:
            st.info(text["no_factors"])
        st.caption(text["method_no_causation"])

    st.markdown(f"#### {text['recommendations']}")
    recommendation_columns = st.columns(3, gap="medium")
    for column, recommendation in zip(recommendation_columns, analysis["recommendations"]):
        rec_id = recommendation["id"]
        presentation = recommendation_presentation(rec_id, responses, language)
        with column:
            with st.container(border=True):
                st.markdown(f"**{presentation['title']}**")
                st.caption(text["recommendation_reason_label"])
                st.write(presentation["why"])
                st.markdown(f"**{text['recommendation_step_label']}**")
                st.write(presentation["first_step"])
                with st.expander(text["recommendation_details_label"]):
                    st.write(presentation["details"])

    with st.container(border=True):
        st.markdown(f"#### {text['next_step_heading']}")
        st.caption(text["next_step_intro"])
        st.caption(text["recommendation_catalogue_intro"])
        selected_id = st.selectbox(
            text["recommendation_library_label"],
            options=list(text["recommendation_titles"]),
            format_func=lambda value: text["recommendation_titles"][value],
            key="next_step_choice",
        )
        confirmed_id = st.session_state.get("chosen_next_step")
        # Changing the dropdown invalidates the previous confirmation.
        if confirmed_id and confirmed_id != selected_id:
            st.session_state.pop("chosen_next_step", None)
            st.session_state.pop("next_step_tried", None)
            confirmed_id = None
        if confirmed_id != selected_id:
            if st.button(text["next_step_save"], key="save_next_step", type="primary"):
                st.session_state["chosen_next_step"] = selected_id
                st.session_state["next_step_tried"] = False
                st.rerun()
        else:
            presentation = recommendation_presentation(selected_id, responses, language)
            st.markdown(
                f"<div class='app-next-step'><div class='app-section-kicker'>{text['next_step_confirmed']}</div>"
                f"<h4>{presentation['title']}</h4>"
                f"<p><strong>{text['recommendation_step_label']}</strong><br>{presentation['first_step']}</p>"
                f"<p>{presentation['details']}</p></div>",
                unsafe_allow_html=True,
            )
            st.caption(text["next_step_saved"])
            if st.button(text["next_step_tried"], key="mark_next_step_tried"):
                st.session_state["next_step_tried"] = True
            if st.session_state.get("next_step_tried"):
                st.success(text["next_step_marked"])

    with st.expander(text["method_heading"]):
        st.write(text["method_intro"])
        st.markdown(f"- {text['method_total']}")
        st.markdown(f"- {text['method_factors']}")
        st.dataframe(_build_scoring_table(language), hide_index=True, use_container_width=True)
        st.caption(text["sleep_over_10_note"])
        st.caption(text["method_limits"])

    st.caption(text["disclaimer"])
    st.caption(text["reflection_saved_note"])
    export_col, pdf_col = st.columns(2)
    completed_at = st.session_state.get("latest_completed_at")
    chosen_next_step = st.session_state.get("chosen_next_step")
    export_time = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    with export_col:
        st.download_button(
            label=text["download_csv"],
            data=_build_result_csv(
                analysis, responses, language,
                completed_at=completed_at,
                next_step_id=chosen_next_step,
            ),
            file_name=f"fatigue-result-{export_time}.csv",
            mime="text/csv",
            key="download_current_result_csv",
            use_container_width=True,
        )
    with pdf_col:
        try:
            pdf_bytes = _build_result_pdf(
                analysis, responses, language,
                completed_at=completed_at,
                next_step_id=chosen_next_step,
            )
        except (RuntimeError, FileNotFoundError):
            st.caption(text["pdf_unavailable"])
        except Exception as error:
            st.caption(text["pdf_error"].format(error=error))
        else:
            st.download_button(
                label=text["pdf_download"],
                data=pdf_bytes,
                file_name=f"fatigue-result-{export_time}.pdf",
                mime="application/pdf",
                key="download_current_result_pdf",
                use_container_width=True,
            )


def _reset_questionnaire() -> None:
    for key in (
        "question_sleep_band", "question_workload_level", "question_screen_band",
        "question_break_frequency", "question_fatigue_frequency",
        "reflection_time_choice", "reflection_focus_choice", "reflection_support_choice",
        "latest_responses", "latest_analysis", "latest_completed_at", "latest_entry_id",
        "browser_saved_entry_id", "browser_saved_next_step_id", "browser_save_skipped_entry_id", "chosen_next_step", "next_step_tried",
    ):
        st.session_state.pop(key, None)


def _clear_result_only() -> None:
    st.session_state.pop("latest_responses", None)
    st.session_state.pop("latest_analysis", None)
    st.session_state.pop("latest_completed_at", None)
    st.session_state.pop("latest_entry_id", None)
    st.session_state.pop("browser_saved_entry_id", None)
    st.session_state.pop("browser_saved_next_step_id", None)
    st.session_state.pop("browser_save_skipped_entry_id", None)
    st.session_state.pop("chosen_next_step", None)
    st.session_state.pop("next_step_tried", None)


def questionnaire(language: str) -> None:
    text = TEXT[language]
    st.header(text["questionnaire"])
    st.markdown(f"<p class='app-lead'>{text['questionnaire_subtitle']}</p>", unsafe_allow_html=True)
    st.caption(text["questionnaire_integrity_note"])

    sleep_band = st.session_state.get("question_sleep_band")
    workload_level = st.session_state.get("question_workload_level")
    screen_band = st.session_state.get("question_screen_band")
    break_frequency = st.session_state.get("question_break_frequency")
    fatigue_frequency = st.session_state.get("question_fatigue_frequency")
    current_values = [sleep_band, workload_level, screen_band, break_frequency, fatigue_frequency]
    answered_count = sum(value is not None for value in current_values)

    with st.container(border=True):
        progress_left, progress_right = st.columns([3, 1])
        progress_left.markdown(f"**{text['progress_title']}**")
        progress_right.markdown(
            f"<div style='text-align:right;color:var(--app-muted);font-size:.9rem'>{text['progress_label'].format(count=answered_count)}</div>",
            unsafe_allow_html=True,
        )
        st.progress(answered_count / 5)
        st.divider()

        first_row_left, first_row_right = st.columns(2)
        with first_row_left:
            sleep_band = st.selectbox(
                text["sleep_question"], options=list(text["sleep_options"]), index=None,
                placeholder=text["select_placeholder"], format_func=text["sleep_options"].__getitem__,
                help=text["sleep_help"], key="question_sleep_band",
            )
        with first_row_right:
            workload_level = st.selectbox(
                text["workload_question"], options=list(text["workload_values"]), index=None,
                placeholder=text["select_placeholder"], format_func=text["workload_values"].__getitem__,
                help=text["workload_help"], key="question_workload_level",
            )
        st.divider()

        second_row_left, second_row_right = st.columns(2)
        with second_row_left:
            screen_band = st.selectbox(
                text["screen_question"], options=list(text["screen_options"]), index=None,
                placeholder=text["select_placeholder"], format_func=text["screen_options"].__getitem__,
                help=text["screen_help"], key="question_screen_band",
            )
        with second_row_right:
            break_frequency = st.selectbox(
                text["breaks_question"], options=list(text["breaks_values"]), index=None,
                placeholder=text["select_placeholder"], format_func=text["breaks_values"].__getitem__,
                help=text["breaks_help"], key="question_break_frequency",
            )
        st.divider()
        fatigue_frequency = st.selectbox(
            text["fatigue_question"], options=list(text["fatigue_values"]), index=None,
            placeholder=text["select_placeholder"], format_func=text["fatigue_values"].__getitem__,
            help=text["fatigue_help"], key="question_fatigue_frequency",
        )

        with st.expander(text["reflection_heading"], expanded=False):
            st.caption(text["reflection_intro"])
            reflection_left, reflection_right = st.columns(2, gap="large")
            with reflection_left:
                st.selectbox(
                    text["reflection_time"],
                    options=list(text["reflection_time_options"]),
                    index=None,
                    placeholder=text["select_placeholder"],
                    format_func=text["reflection_time_options"].__getitem__,
                    key="reflection_time_choice",
                )
                st.selectbox(
                    text["reflection_focus"],
                    options=list(text["reflection_focus_options"]),
                    index=None,
                    placeholder=text["select_placeholder"],
                    format_func=text["reflection_focus_options"].__getitem__,
                    key="reflection_focus_choice",
                )
            with reflection_right:
                st.selectbox(
                    text["reflection_support"],
                    options=list(text["reflection_support_options"]),
                    index=None,
                    placeholder=text["select_placeholder"],
                    format_func=text["reflection_support_options"].__getitem__,
                    key="reflection_support_choice",
                )
                st.caption(text["reflection_privacy"])

        submit_col, reset_col = st.columns([3, 1])
        with submit_col:
            submitted = st.button(text["analyze"], type="primary", use_container_width=True, key="analyze_questionnaire")
        with reset_col:
            st.button(text["reset_answers"], use_container_width=True, on_click=_reset_questionnaire, key="reset_questionnaire")

    if submitted:
        if any(value is None for value in [sleep_band, workload_level, screen_band, break_frequency, fatigue_frequency]):
            st.error(text["unanswered_error"])
        else:
            responses = {
                "sleep_band": sleep_band, "workload_level": workload_level,
                "screen_band": screen_band, "break_frequency": break_frequency,
                "fatigue_frequency": fatigue_frequency,
            }
            try:
                analysis = analyze_responses(responses)
            except (TypeError, ValueError) as error:
                st.error(text["analysis_error"].format(error=error))
            else:
                st.session_state.pop("chosen_next_step", None)
                st.session_state.pop("next_step_tried", None)
                st.session_state["latest_responses"] = responses
                st.session_state["latest_analysis"] = analysis
                st.session_state["latest_completed_at"] = datetime.now(timezone.utc).isoformat()
                st.session_state["latest_entry_id"] = uuid.uuid4().hex
                # The Overview browser component writes the record to this browser's
                # IndexedDB. The unique entry ID makes the operation idempotent.
                st.session_state.pop("browser_saved_entry_id", None)
                st.session_state.pop("browser_saved_next_step_id", None)

    latest_responses = st.session_state.get("latest_responses")
    latest_analysis = st.session_state.get("latest_analysis")
    current_responses = {
        "sleep_band": sleep_band, "workload_level": workload_level,
        "screen_band": screen_band, "break_frequency": break_frequency,
        "fatigue_frequency": fatigue_frequency,
    }
    if latest_analysis and latest_responses:
        if current_responses == latest_responses:
            st.divider()
            show_result(latest_analysis, language, latest_responses)
            st.button(text["edit_answers"], on_click=_clear_result_only, key="edit_questionnaire_answers")
        else:
            st.info(text["result_outdated"])




def about_section(language: str) -> None:
    text = TEXT[language]
    st.markdown(f"<div class='app-section-kicker'>{text['about_kicker']}</div>", unsafe_allow_html=True)
    st.header(text["about_heading"])
    st.markdown(f"<p class='app-lead'>{text['about_text']}</p>", unsafe_allow_html=True)

    info_left, info_right = st.columns(2, gap="large")
    with info_left:
        with st.container(border=True):
            st.markdown(f"### {text['research_question']}")
            st.write(text["research_question_text"])
            st.caption(text["about_scope_note"])
    with info_right:
        with st.container(border=True):
            st.markdown(f"### {text['about_method_title']}")
            st.write(text["about_method_text"])
            st.caption(text["app_version"].format(version=APP_VERSION))

    st.markdown(f"### {text['about_faq']}")
    faq_items = (
        (text["faq_storage_q"], text["faq_storage_a"]),
        (text["faq_method_q"], text["faq_method_a"]),
        (text["faq_scope_q"], text["faq_scope_a"]),
        (text["faq_team_q"], text["faq_team_a"]),
        *text["faq_items"],
    )
    for question, answer in faq_items:
        with st.expander(question):
            st.write(answer)

    report_path = Path(__file__).with_name("research_report.md")
    if report_path.exists():
        st.download_button(
            text["research_plan_download"],
            data=report_path.read_bytes(),
            file_name="fatigue-analysis-research-outline.md",
            mime="text/markdown",
            use_container_width=True,
        )
    st.info(text["research_plan_note"])


def main() -> None:
    if "language_choice" not in st.session_state:
        preferred_language = st.query_params.get("lang", "ru")
        st.session_state["language_choice"] = "English" if preferred_language == "en" else "Русский"
    current_language = st.session_state["language_choice"]
    current_locale = "ru" if current_language == "Русский" else "en"
    selected_language = st.sidebar.selectbox(
        TEXT[current_locale]["language"], options=["Русский", "English"], key="language_choice"
    )
    language = "ru" if selected_language == "Русский" else "en"
    language_query_value = "ru" if language == "ru" else "en"
    if st.query_params.get("lang") != language_query_value:
        st.query_params["lang"] = language_query_value
    text = TEXT[language]
    dash_text = DASHBOARD_TEXT[language]

    with st.sidebar.expander(text["settings_heading"], expanded=False):
        theme = st.selectbox(text["theme_setting"], ["light", "dark"], format_func=lambda value: text["theme_light"] if value == "light" else text["theme_dark"], key="display_theme")
        text_size = st.selectbox(text["text_setting"], ["standard", "large"], format_func=lambda value: text["text_standard"] if value == "standard" else text["text_large"], key="display_text_size")
        density = st.selectbox(text["density_setting"], ["balanced", "compact"], format_func=lambda value: text["density_balanced"] if value == "balanced" else text["density_compact"], key="display_density")
    apply_styles(theme="Dark" if theme == "dark" else "Light", text_size="Large" if text_size == "large" else "Standard", density="Compact" if density == "compact" else "Balanced")

    st.markdown(f"<div class='app-eyebrow'>{text['eyebrow']}</div>", unsafe_allow_html=True)
    header_left, header_right = st.columns([3, 1], vertical_alignment="center")
    with header_left:
        st.title(text["title"])
        st.markdown(f"<p class='app-lead'>{text['lead']}</p>", unsafe_allow_html=True)
    with header_right:
        st.markdown(
            "<div class='app-header-mark'><span class='app-header-mark-leaf'>✦</span>"
            "<span>FATIGUE<br>ANALYSIS</span></div>",
            unsafe_allow_html=True,
        )

    st.info(text["browser_history_notice"], icon="🔒")

    overview_tab, questionnaire_tab, history_tab, about_tab = st.tabs([
        dash_text["nav_overview"],
        dash_text["nav_questionnaire"],
        dash_text["nav_history"],
        dash_text["nav_about"],
    ])

    # Process questionnaire widgets before passing a newly completed record to
    # the browser component. Only the current result is sent to the same visitor's
    # browser; historical records are read/rendered entirely inside IndexedDB.
    with questionnaire_tab:
        questionnaire(language)

    latest_responses = st.session_state.get("latest_responses")
    latest_analysis = st.session_state.get("latest_analysis")
    latest_entry_id = st.session_state.get("latest_entry_id")
    record_to_save = None
    chosen_next_step_id = st.session_state.get("chosen_next_step")
    if latest_responses and latest_analysis and latest_entry_id:
        entry_is_new = st.session_state.get("browser_saved_entry_id") != latest_entry_id
        step_needs_sync = bool(chosen_next_step_id) and st.session_state.get("browser_saved_next_step_id") != chosen_next_step_id
        if entry_is_new or step_needs_sync:
            record_to_save = {
                "id": latest_entry_id,
                "created_at": st.session_state.get("latest_completed_at") or datetime.now(timezone.utc).isoformat(),
                "responses": latest_responses,
                "analysis": latest_analysis,
            }
            if chosen_next_step_id:
                record_to_save["next_step_id"] = chosen_next_step_id

    with overview_tab:
        render_browser_overview(language, record=record_to_save, theme=theme)
        if latest_entry_id and st.session_state.get("browser_saved_entry_id") == latest_entry_id:
            st.success(text["browser_saved_success"])
        elif record_to_save and st.session_state.get("browser_save_skipped_entry_id") != latest_entry_id:
            st.caption(text["browser_saving_pending"])

    with history_tab:
        render_browser_history(language, record=record_to_save, theme=theme)

    with about_tab:
        about_section(language)

    st.caption(text["footer"])


if __name__ == "__main__":
    main()
