"""Validated questionnaire scoring and context-aware recommendation selection.

The five core questionnaire fields and their scoring rules are the project's
research instrument. Optional reflection prompts live in the UI and never enter
this module, stored research fields, or the scoring algorithm.
"""

from collections.abc import Mapping
from typing import Any

SLEEP_SCORES = {
    "under_7": 2,
    "7_to_under_8": 1,
    "8_to_10": 0,
    "over_10": 1,
}

SCREEN_SCORES = {
    "under_2": 0,
    "2_to_4": 1,
    "over_4": 2,
}

LEVEL_SCORES = {
    1: 0,
    2: 0,
    3: 1,
    4: 2,
    5: 2,
}

FACTOR_ORDER = ("sleep", "workload", "screen_time", "breaks")

FACTOR_LABELS = {
    "sleep": "Sleep duration",
    "workload": "Perceived study workload",
    "screen_time": "Entertainment screen time",
    "breaks": "Study breaks",
}

# Multiple practical ideas are available for each factor. The selected ID is
# based on the original answer category, not on a new score or diagnosis.
FACTOR_RECOMMENDATIONS = {
    "sleep": {
        "under_7": "rec_sleep",
        "7_to_under_8": "rec_sleep_consistency",
        "8_to_10": "rec_sleep_evening",
        "over_10": "rec_sleep_review",
    },
    "workload": {
        1: "rec_workload_review",
        2: "rec_workload_review",
        3: "rec_workload_priorities",
        4: "rec_workload",
        5: "rec_workload",
    },
    "screen_time": {
        "under_2": "rec_screen_awareness",
        "2_to_4": "rec_screen_transition",
        "over_4": "rec_screen_time",
    },
    "breaks": {
        1: "rec_breaks_plan",
        2: "rec_breaks_plan",
        3: "rec_break_transition",
        4: "rec_breaks",
        5: "rec_breaks",
    },
}

GENERAL_RECS = {
    "rec_general_week": {"id": "rec_general_week"},
    "rec_general_change": {"id": "rec_general_change"},
    "rec_general_support": {"id": "rec_general_support"},
    "rec_general_prepare": {"id": "rec_general_prepare"},
    "rec_general_reflect": {"id": "rec_general_reflect"},
    "rec_general_ask_help": {"id": "rec_general_ask_help"},
}

GENERAL_RECOMMENDATION_ORDER = (
    "rec_general_week",
    "rec_general_change",
    "rec_general_prepare",
    "rec_general_reflect",
    "rec_general_ask_help",
)

REQUIRED_FIELDS = {
    "sleep_band",
    "workload_level",
    "screen_band",
    "break_frequency",
    "fatigue_frequency",
}


def _validate_responses(responses: Mapping[str, Any]) -> None:
    """Reject incomplete, unexpected, or out-of-range core answers."""
    if not isinstance(responses, Mapping):
        raise TypeError("responses must be a mapping.")

    missing = REQUIRED_FIELDS - set(responses)
    extra = set(responses) - REQUIRED_FIELDS

    if missing:
        raise ValueError(f"Missing response fields: {', '.join(sorted(missing))}.")
    if extra:
        raise ValueError(f"Unexpected response fields: {', '.join(sorted(extra))}.")

    sleep_band = responses["sleep_band"]
    if not isinstance(sleep_band, str) or sleep_band not in SLEEP_SCORES:
        raise ValueError(f"sleep_band must be one of: {', '.join(SLEEP_SCORES)}.")

    screen_band = responses["screen_band"]
    if not isinstance(screen_band, str) or screen_band not in SCREEN_SCORES:
        raise ValueError(f"screen_band must be one of: {', '.join(SCREEN_SCORES)}.")

    for field in ("workload_level", "break_frequency", "fatigue_frequency"):
        value = responses[field]
        if type(value) is not int or value not in LEVEL_SCORES:
            raise ValueError(f"{field} must be an integer from 1 to 5.")


def _recommendation_id_for_factor(key: str, responses: Mapping[str, Any]) -> str:
    if key == "sleep":
        answer = responses["sleep_band"]
    elif key == "workload":
        answer = responses["workload_level"]
    elif key == "screen_time":
        answer = responses["screen_band"]
    else:
        answer = responses["break_frequency"]
    return FACTOR_RECOMMENDATIONS[key][answer]


def _select_recommendations(
    possible_factors: list[dict[str, Any]],
    responses: Mapping[str, Any],
    fatigue_level: str,
) -> list[dict[str, str]]:
    """Return three distinct, relevant recommendations without changing scores."""
    selected: list[dict[str, str]] = []
    used_ids: set[str] = set()

    for factor in possible_factors:
        recommendation_id = _recommendation_id_for_factor(factor["key"], responses)
        if recommendation_id not in used_ids:
            selected.append({"id": recommendation_id})
            used_ids.add(recommendation_id)

    if fatigue_level == "frequent":
        selected.append({"id": "rec_general_support"})
        used_ids.add("rec_general_support")

    for recommendation_id in GENERAL_RECOMMENDATION_ORDER:
        if len(selected) >= 3:
            break
        if recommendation_id not in used_ids:
            selected.append({"id": recommendation_id})
            used_ids.add(recommendation_id)

    # The support recommendation is reserved for frequent self-reported fatigue.
    if len(selected) < 3 and fatigue_level != "frequent":
        selected.append({"id": "rec_general_ask_help"})

    return selected[:3]


def analyze_responses(responses: Mapping[str, Any]) -> dict[str, Any]:
    """Validate the five core answers and return rule-based educational feedback."""
    _validate_responses(responses)

    factor_scores = {
        "sleep": SLEEP_SCORES[responses["sleep_band"]],
        "workload": LEVEL_SCORES[responses["workload_level"]],
        "screen_time": SCREEN_SCORES[responses["screen_band"]],
        "breaks": LEVEL_SCORES[responses["break_frequency"]],
    }

    fatigue_score = responses["fatigue_frequency"] - 1
    if fatigue_score <= 1:
        fatigue_level = "lower"
    elif fatigue_score == 2:
        fatigue_level = "moderate"
    else:
        fatigue_level = "frequent"

    ranked_factors = sorted(FACTOR_ORDER, key=lambda key: -factor_scores[key])
    possible_factors = [
        {
            "key": key,
            "label": FACTOR_LABELS[key],
            "score": factor_scores[key],
        }
        for key in ranked_factors
        if factor_scores[key] > 0
    ][:2]

    recommendations = _select_recommendations(
        possible_factors, responses, fatigue_level
    )

    return {
        "factor_scores": factor_scores,
        "fatigue_score": fatigue_score,
        "fatigue_level": fatigue_level,
        "possible_factors": possible_factors,
        "recommendations": recommendations,
    }
