"""Current-session CSV and Unicode PDF report generation."""

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from ui.translations import TEXT
from ui.recommendations import recommendation_presentation


REPORT_VERSION = "0.4.0"


def _build_result_csv(
    analysis: dict[str, Any],
    responses: dict[str, Any],
    language: str,
    *,
    completed_at: str | None = None,
    next_step_id: str | None = None,
) -> bytes:
    """Create a CSV containing only the current session's result and answers."""
    import csv
    import io
    from datetime import datetime, timezone

    text = TEXT[language]
    factor_scores = analysis["factor_scores"]
    possible_factors = ", ".join(
        text["factor_labels"][item["key"]] for item in analysis["possible_factors"]
    ) or text["no_factors"]
    recommendation_rows: list[tuple[str, str]] = []
    for index, item in enumerate(analysis["recommendations"], start=1):
        details = recommendation_presentation(item["id"], responses, language)
        recommendation_rows.extend([
            (f"{text['recommendations']} {index}: {details['title']}", details["details"]),
            (f"{text['recommendation_reason_label']} {index}", details["why"]),
            (f"{text['recommendation_step_label']} {index}", details["first_step"]),
        ])
    completed_label = ""
    if completed_at:
        try:
            completed_label = datetime.fromisoformat(completed_at).astimezone().strftime(text["ui_date_format"])
        except (TypeError, ValueError):
            completed_label = completed_at
    next_step_label = text["recommendation_titles"].get(next_step_id, "") if next_step_id else ""
    rows = [
        (text["csv_exported_at"], datetime.now(timezone.utc).isoformat(timespec="seconds")),
        (text["csv_language"], "English" if language == "en" else "Русский"),
        (text["csv_completed_at"], completed_label),
        (text["csv_next_step"], next_step_label),
        (text["csv_sleep"], text["sleep_options"][responses["sleep_band"]]),
        (text["csv_workload"], text["workload_values"][responses["workload_level"]]),
        (text["csv_screen"], text["screen_options"][responses["screen_band"]]),
        (text["csv_breaks"], text["breaks_values"][responses["break_frequency"]]),
        (text["csv_frequency"], text["fatigue_values"][responses["fatigue_frequency"]]),
        (text["csv_score"], analysis["fatigue_score"]),
        (text["csv_level"], text["fatigue_levels"][analysis["fatigue_level"]]),
        (text["csv_factor_sleep"], factor_scores["sleep"]),
        (text["csv_factor_workload"], factor_scores["workload"]),
        (text["csv_factor_screen"], factor_scores["screen_time"]),
        (text["csv_factor_breaks"], factor_scores["breaks"]),
        (text["csv_possible_factors"], possible_factors),
        *recommendation_rows,
    ]
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer)
    writer.writerow([text["csv_field"], text["csv_value"]])
    writer.writerows(rows)
    return ("\ufeff" + buffer.getvalue()).encode("utf-8")


def _factor_answer_and_points(key: str, responses: dict[str, Any], language: str) -> tuple[str, int, str]:
    text = TEXT[language]
    if key == "sleep":
        value = responses["sleep_band"]
        return text["sleep_options"][value], {"under_7": 2, "7_to_under_8": 1, "8_to_10": 0, "over_10": 1}[value], text["sleep_over_10_note"] if value == "over_10" else text["factor_explanation"]
    if key == "workload":
        value = responses["workload_level"]
        return text["workload_values"][value], {1: 0, 2: 0, 3: 1, 4: 2, 5: 2}[value], text["factor_explanation"]
    if key == "screen_time":
        value = responses["screen_band"]
        return text["screen_options"][value], {"under_2": 0, "2_to_4": 1, "over_4": 2}[value], text["factor_explanation"]
    value = responses["break_frequency"]
    return text["breaks_values"][value], {1: 0, 2: 0, 3: 1, 4: 2, 5: 2}[value], text["factor_explanation"]


def _find_unicode_fonts() -> tuple[Path, Path] | None:
    candidates = [
        (Path("C:/Windows/Fonts/arial.ttf"), Path("C:/Windows/Fonts/arialbd.ttf")),
        (Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"), Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")),
        (Path("/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"), Path("/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf")),
        (Path("/System/Library/Fonts/Supplemental/Arial.ttf"), Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf")),
    ]
    for regular, bold in candidates:
        if regular.is_file():
            return regular, bold if bold.is_file() else regular
    return None


def _build_result_pdf(
    analysis: dict[str, Any],
    responses: dict[str, Any],
    language: str,
    *,
    completed_at: str | None = None,
    next_step_id: str | None = None,
) -> bytes:
    """Build a Unicode PDF report for the current result only."""
    try:
        from fpdf import FPDF
    except ImportError as error:
        raise RuntimeError("fpdf2 is not installed") from error
    fonts = _find_unicode_fonts()
    if fonts is None:
        raise FileNotFoundError("No supported Unicode font was found on this device")

    text = TEXT[language]
    regular_font, bold_font = fonts
    class ReportPDF(FPDF):
        def footer(self):
            self.set_y(-12)
            self.set_font("AppSans", "", 8)
            self.set_text_color(90, 112, 104)
            self.cell(
                0,
                5,
                f"Fatigue Analysis {REPORT_VERSION}  ·  {text['pdf_page']} {self.page_no()}",
                align="C",
            )

    pdf = ReportPDF(format="A4")
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.set_margins(16, 16, 16)
    pdf.add_font("AppSans", style="", fname=str(regular_font))
    pdf.add_font("AppSans", style="B", fname=str(bold_font))
    pdf.add_page()
    pdf.set_text_color(22, 65, 73)
    pdf.set_font("AppSans", "B", 19)
    pdf.multi_cell(0, 11, text["title"], new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("AppSans", "", 9)
    pdf.set_text_color(76, 105, 112)
    pdf.multi_cell(0, 6, text["pdf_educational_note"], new_x="LMARGIN", new_y="NEXT")
    created_label = datetime.now().astimezone().strftime(text["pdf_date_format"])
    pdf.set_font("AppSans", "", 9)
    pdf.multi_cell(0, 6, f"{text['pdf_created_at']}: {created_label}", new_x="LMARGIN", new_y="NEXT")
    pdf.multi_cell(0, 6, f"{text['pdf_app_version']}: {REPORT_VERSION}", new_x="LMARGIN", new_y="NEXT")
    if completed_at:
        try:
            completed_label = datetime.fromisoformat(completed_at).astimezone().strftime(text["ui_date_format"])
        except (TypeError, ValueError):
            completed_label = completed_at
        pdf.multi_cell(0, 6, f"{text['pdf_completed_at']}: {completed_label}", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    def section(heading: str, body: list[str]) -> None:
        pdf.set_text_color(8, 127, 140)
        pdf.set_font("AppSans", "B", 12)
        pdf.multi_cell(0, 8, heading, new_x="LMARGIN", new_y="NEXT")
        pdf.set_text_color(35, 54, 60)
        pdf.set_font("AppSans", "", 10)
        for line in body:
            pdf.multi_cell(0, 6, line, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)

    fatigue_level = text["fatigue_levels"][analysis["fatigue_level"]]
    section(text["result_heading"], [
        f"{text['fatigue_level']}: {fatigue_level}",
        f"{text['fatigue_score']}: {analysis['fatigue_score']} / 4",
        text["score_context"],
    ])
    response_lines = [
        f"{text['sleep_question']}: {text['sleep_options'][responses['sleep_band']]}",
        f"{text['workload_question']}: {text['workload_values'][responses['workload_level']]}",
        f"{text['screen_question']}: {text['screen_options'][responses['screen_band']]}",
        f"{text['breaks_question']}: {text['breaks_values'][responses['break_frequency']]}",
        f"{text['fatigue_question']}: {text['fatigue_values'][responses['fatigue_frequency']]}",
    ]
    section(text["pdf_answers_heading"], response_lines)
    factor_lines = []
    for key in ("sleep", "workload", "screen_time", "breaks"):
        answer, points, _ = _factor_answer_and_points(key, responses, language)
        factor_lines.append(f"{text['factor_labels'][key]}: {answer} — {points} / 2")
    section(text["factor_scores"], factor_lines)
    rec_lines: list[str] = []
    for index, item in enumerate(analysis["recommendations"], start=1):
        details = recommendation_presentation(item["id"], responses, language)
        rec_lines.extend([
            f"{index}. {details['title']}",
            f"{text['recommendation_reason_label']}: {details['why']}",
            f"{text['recommendation_step_label']}: {details['first_step']}",
            details["details"],
        ])
    section(text["recommendations"], rec_lines)
    if next_step_id and next_step_id in text["recommendation_titles"]:
        details = recommendation_presentation(next_step_id, responses, language)
        section(text["pdf_next_step"], [
            details["title"],
            f"{text['recommendation_reason_label']}: {details['why']}",
            f"{text['recommendation_step_label']}: {details['first_step']}",
            details["details"],
        ])
    section(text["method_heading"], [text["method_total"], text["method_factors"], text["method_no_causation"], text["sleep_over_10_note"]])
    section(text["disclaimer_heading"], [text["disclaimer"]])
    pdf.set_font("AppSans", "", 8)
    pdf.set_text_color(100, 115, 120)
    pdf.multi_cell(0, 5, text["pdf_private_note"], new_x="LMARGIN", new_y="NEXT")
    return bytes(pdf.output())
