"""Presentation helpers for recommendations; scoring and selection stay in fatigue_logic."""

from __future__ import annotations

from typing import Any

from ui.translations import TEXT


RECOMMENDATION_FIELDS: dict[str, tuple[str, str]] = {
    "rec_sleep": ("sleep_band", "sleep"),
    "rec_sleep_consistency": ("sleep_band", "sleep"),
    "rec_sleep_evening": ("sleep_band", "sleep"),
    "rec_sleep_review": ("sleep_band", "sleep"),
    "rec_workload": ("workload_level", "workload"),
    "rec_workload_priorities": ("workload_level", "workload"),
    "rec_workload_review": ("workload_level", "workload"),
    "rec_screen_time": ("screen_band", "screen_time"),
    "rec_screen_transition": ("screen_band", "screen_time"),
    "rec_screen_awareness": ("screen_band", "screen_time"),
    "rec_breaks": ("break_frequency", "breaks"),
    "rec_break_transition": ("break_frequency", "breaks"),
    "rec_breaks_plan": ("break_frequency", "breaks"),
}

ANSWER_LABEL_KEYS = {
    "sleep_band": "sleep_options",
    "workload_level": "workload_values",
    "screen_band": "screen_options",
    "break_frequency": "breaks_values",
    "fatigue_frequency": "fatigue_values",
}


def recommendation_presentation(
    recommendation_id: str,
    responses: dict[str, Any],
    language: str,
) -> dict[str, str]:
    """Return localized reason, first step, and detail without implying causation."""
    if language not in TEXT:
        raise ValueError("language must be 'ru' or 'en'")

    text = TEXT[language]
    if recommendation_id not in text["recommendation_titles"]:
        raise KeyError(f"Unknown recommendation ID: {recommendation_id}")

    if recommendation_id in RECOMMENDATION_FIELDS:
        field, factor_key = RECOMMENDATION_FIELDS[recommendation_id]
        label_key = ANSWER_LABEL_KEYS[field]
        answer = text[label_key].get(responses.get(field), str(responses.get(field, "—")))
        why = text["recommendation_why_factor"].format(
            factor=text["factor_labels"][factor_key], answer=answer
        )
    elif recommendation_id == "rec_general_support":
        answer = text["fatigue_values"].get(
            responses.get("fatigue_frequency"), str(responses.get("fatigue_frequency", "—"))
        )
        why = text["recommendation_why_support"].format(answer=answer)
    else:
        why = text["recommendation_why_general"]

    return {
        "title": text["recommendation_titles"][recommendation_id],
        "why": why,
        "first_step": text["recommendation_first_steps"][recommendation_id],
        "details": text["recommendation_text"][recommendation_id],
    }
