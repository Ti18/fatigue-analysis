from itertools import product

import pytest

from fatigue_logic import analyze_responses


def answers(**changes):
    result = {
        "sleep_band": "7_to_under_8",
        "workload_level": 4,
        "screen_band": "over_4",
        "break_frequency": 4,
        "fatigue_frequency": 4,
    }
    result.update(changes)
    return result


def test_result_has_expected_scores_and_three_recommendations():
    result = analyze_responses(answers())

    assert set(result) == {
        "factor_scores",
        "fatigue_score",
        "fatigue_level",
        "possible_factors",
        "recommendations",
    }
    assert result["factor_scores"] == {
        "sleep": 1,
        "workload": 2,
        "screen_time": 2,
        "breaks": 2,
    }
    assert result["fatigue_score"] == 3
    assert result["fatigue_level"] == "frequent"
    assert [item["key"] for item in result["possible_factors"]] == [
        "workload",
        "screen_time",
    ]
    assert len(result["recommendations"]) == 3
    assert len({item["id"] for item in result["recommendations"]}) == 3


def test_fatigue_score_depends_only_on_fatigue_answer():
    result = analyze_responses(
        answers(
            sleep_band="8_to_10",
            workload_level=1,
            screen_band="under_2",
            break_frequency=1,
            fatigue_frequency=5,
        )
    )

    assert result["fatigue_score"] == 4
    assert result["fatigue_level"] == "frequent"
    assert set(result["factor_scores"].values()) == {0}


def test_zero_factor_scores_do_not_create_possible_factors():
    result = analyze_responses(
        answers(
            sleep_band="8_to_10",
            workload_level=2,
            screen_band="under_2",
            break_frequency=2,
            fatigue_frequency=1,
        )
    )

    assert result["possible_factors"] == []
    assert len(result["recommendations"]) == 3


def test_ties_keep_the_project_factor_order():
    result = analyze_responses(
        answers(
            sleep_band="under_7",
            workload_level=5,
            screen_band="over_4",
            break_frequency=5,
            fatigue_frequency=2,
        )
    )

    assert [item["key"] for item in result["possible_factors"]] == [
        "sleep",
        "workload",
    ]


def test_frequent_fatigue_includes_support_advice():
    result = analyze_responses(answers(fatigue_frequency=4))
    recommendation_ids = {item["id"] for item in result["recommendations"]}

    assert "rec_general_support" in recommendation_ids


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("sleep_band", "under_8"),
        ("sleep_band", []),
        ("screen_band", "over_6"),
        ("workload_level", 0),
        ("workload_level", 6),
        ("workload_level", True),
        ("workload_level", 3.5),
        ("break_frequency", 0),
        ("fatigue_frequency", 6),
    ],
)
def test_invalid_answers_are_rejected(field, value):
    with pytest.raises(ValueError):
        analyze_responses(answers(**{field: value}))


def test_missing_and_extra_fields_are_rejected():
    incomplete = answers()
    incomplete.pop("screen_band")
    with pytest.raises(ValueError, match="Missing"):
        analyze_responses(incomplete)

    with pytest.raises(ValueError, match="Unexpected"):
        analyze_responses(answers(extra="not allowed"))


def test_non_mapping_input_is_rejected():
    with pytest.raises(TypeError, match="mapping"):
        analyze_responses(None)


@pytest.mark.parametrize(
    ("band", "expected"),
    [
        ("under_7", 2),
        ("7_to_under_8", 1),
        ("8_to_10", 0),
        ("over_10", 1),
    ],
)
def test_sleep_score_for_each_range(band, expected):
    result = analyze_responses(answers(sleep_band=band))
    assert result["factor_scores"]["sleep"] == expected


@pytest.mark.parametrize(
    ("band", "expected"),
    [("under_2", 0), ("2_to_4", 1), ("over_4", 2)],
)
def test_screen_score_for_each_range(band, expected):
    result = analyze_responses(answers(screen_band=band))
    assert result["factor_scores"]["screen_time"] == expected


@pytest.mark.parametrize(
    ("level", "expected"),
    [(1, 0), (2, 0), (3, 1), (4, 2), (5, 2)],
)
def test_workload_and_break_scores(level, expected):
    result = analyze_responses(
        answers(workload_level=level, break_frequency=level)
    )
    assert result["factor_scores"]["workload"] == expected
    assert result["factor_scores"]["breaks"] == expected


@pytest.mark.parametrize(
    ("frequency", "expected_score", "expected_level"),
    [
        (1, 0, "lower"),
        (2, 1, "lower"),
        (3, 2, "moderate"),
        (4, 3, "frequent"),
        (5, 4, "frequent"),
    ],
)
def test_fatigue_levels(frequency, expected_score, expected_level):
    result = analyze_responses(answers(fatigue_frequency=frequency))
    assert result["fatigue_score"] == expected_score
    assert result["fatigue_level"] == expected_level


def test_result_rules_hold_for_every_valid_answer_combination():
    factor_order = ("sleep", "workload", "screen_time", "breaks")
    sleep_bands = ("under_7", "7_to_under_8", "8_to_10", "over_10")
    screen_bands = ("under_2", "2_to_4", "over_4")

    for sleep, workload, screen, breaks, fatigue in product(
        sleep_bands, range(1, 6), screen_bands, range(1, 6), range(1, 6)
    ):
        result = analyze_responses(
            {
                "sleep_band": sleep,
                "workload_level": workload,
                "screen_band": screen,
                "break_frequency": breaks,
                "fatigue_frequency": fatigue,
            }
        )
        scores = result["factor_scores"]
        expected_order = sorted(factor_order, key=lambda key: -scores[key])
        expected_order = [key for key in expected_order if scores[key] > 0][:2]
        recommendation_ids = [item["id"] for item in result["recommendations"]]

        assert set(scores) == set(factor_order)
        assert all(score in (0, 1, 2) for score in scores.values())
        assert [item["key"] for item in result["possible_factors"]] == expected_order
        assert result["fatigue_score"] == fatigue - 1
        assert len(recommendation_ids) == 3
        assert len(set(recommendation_ids)) == 3
        if fatigue >= 4:
            assert "rec_general_support" in recommendation_ids


def test_recommendation_library_offers_multiple_answer_specific_options():
    from fatigue_logic import FACTOR_RECOMMENDATIONS, GENERAL_RECS

    available = {
        recommendation_id
        for options in FACTOR_RECOMMENDATIONS.values()
        for recommendation_id in options.values()
    } | set(GENERAL_RECS)

    assert len(available) == 19
    assert len(FACTOR_RECOMMENDATIONS["sleep"]) == 4
    assert len(FACTOR_RECOMMENDATIONS["workload"]) == 5
    assert len(FACTOR_RECOMMENDATIONS["screen_time"]) == 3
    assert len(FACTOR_RECOMMENDATIONS["breaks"]) == 5


def test_recommendations_change_with_the_selected_answer_category():
    neutral_factors = {"workload_level": 1, "screen_band": "under_2", "break_frequency": 1}
    short_sleep = analyze_responses(answers(sleep_band="under_7", **neutral_factors))
    mid_sleep = analyze_responses(answers(sleep_band="7_to_under_8", **neutral_factors))
    short_ids = {item["id"] for item in short_sleep["recommendations"]}
    mid_ids = {item["id"] for item in mid_sleep["recommendations"]}

    assert "rec_sleep" in short_ids
    assert "rec_sleep_consistency" in mid_ids


def test_all_valid_responses_always_receive_three_unique_known_recommendations():
    from fatigue_logic import FACTOR_RECOMMENDATIONS, GENERAL_RECS

    known_ids = {
        recommendation_id
        for options in FACTOR_RECOMMENDATIONS.values()
        for recommendation_id in options.values()
    } | set(GENERAL_RECS)
    result = analyze_responses(answers())
    ids = [item["id"] for item in result["recommendations"]]

    assert len(ids) == 3
    assert len(ids) == len(set(ids))
    assert set(ids) <= known_ids


def test_research_instrument_still_contains_exactly_five_core_fields():
    from fatigue_logic import REQUIRED_FIELDS

    assert REQUIRED_FIELDS == {
        "sleep_band",
        "workload_level",
        "screen_band",
        "break_frequency",
        "fatigue_frequency",
    }
    assert len(REQUIRED_FIELDS) == 5
