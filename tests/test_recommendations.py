"""Regression tests for bilingual, non-causal recommendation presentation."""

from fatigue_logic import FACTOR_RECOMMENDATIONS, GENERAL_RECS, analyze_responses
from ui.recommendations import recommendation_presentation
from ui.translations import TEXT


def _sample_responses():
    return {
        "sleep_band": "under_7",
        "workload_level": 4,
        "screen_band": "over_4",
        "break_frequency": 5,
        "fatigue_frequency": 4,
    }


def _all_recommendation_ids():
    return {
        recommendation_id
        for mapping in FACTOR_RECOMMENDATIONS.values()
        for recommendation_id in mapping.values()
    } | set(GENERAL_RECS)


def test_all_recommendations_have_bilingual_first_steps_and_details():
    recommendation_ids = _all_recommendation_ids()
    for language in ("ru", "en"):
        text = TEXT[language]
        assert recommendation_ids <= set(text["recommendation_titles"])
        assert recommendation_ids <= set(text["recommendation_text"])
        assert recommendation_ids <= set(text["recommendation_first_steps"])
        for recommendation_id in recommendation_ids:
            assert text["recommendation_titles"][recommendation_id].strip()
            assert text["recommendation_text"][recommendation_id].strip()
            assert text["recommendation_first_steps"][recommendation_id].strip()


def test_factor_recommendation_reason_uses_answer_without_claiming_causation():
    responses = _sample_responses()
    presentation = recommendation_presentation("rec_sleep", responses, "en")
    assert "Less than 7 hours" in presentation["why"]
    assert "does not mean" in presentation["why"]
    assert presentation["first_step"]


def test_general_recommendation_has_honest_general_reason():
    presentation = recommendation_presentation("rec_general_reflect", _sample_responses(), "ru")
    assert "общая идея" in presentation["why"]
    assert "диагноз" in presentation["why"]


def test_recommendation_selection_remains_deterministic_and_three_distinct():
    responses = _sample_responses()
    first = analyze_responses(responses)
    second = analyze_responses(responses)
    first_ids = [item["id"] for item in first["recommendations"]]
    second_ids = [item["id"] for item in second["recommendations"]]
    assert first_ids == second_ids
    assert len(first_ids) == 3
    assert len(set(first_ids)) == 3
