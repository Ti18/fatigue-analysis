from datetime import datetime, timedelta, timezone
from pathlib import Path
import sqlite3

import pytest

from database import (
    DB_PATH,
    clear_history,
    delete_submission,
    get_daily_summaries_since,
    get_submissions_since,
    init_db,
    save_submission,
)


@pytest.fixture
def db_path(tmp_path: Path) -> Path:
    return tmp_path / "fatigue_test.db"


def sample_analysis(score=3, level="frequent", factors=None):
    return {
        "factor_scores": factors or {"sleep": 1, "workload": 2, "screen_time": 2, "breaks": 1},
        "fatigue_score": score,
        "fatigue_level": level,
        "possible_factors": [],
        "recommendations": [],
    }


def sample_responses():
    return {
        "sleep_band": "7_to_under_8",
        "workload_level": 4,
        "screen_band": "over_4",
        "break_frequency": 3,
        "fatigue_frequency": 4,
    }


def test_init_db_creates_tables_and_indexes(db_path):
    init_db(db_path)

    with sqlite3.connect(db_path) as conn:
        names = {
            row[0]
            for row in conn.execute(
                "SELECT name FROM sqlite_master WHERE type IN ('table', 'index')"
            )
        }

    assert "submissions" in names
    assert "daily_summaries" in names
    assert "idx_submissions_created_at" in names


def test_save_and_load_submission(db_path):
    responses = sample_responses()
    analysis = sample_analysis()
    submission_id = save_submission(responses, analysis, db_path=db_path)
    records = get_submissions_since(days=1, db_path=db_path)

    assert len(records) == 1
    assert records[0]["id"] == submission_id
    assert records[0]["data_source"] == "user_entry"
    assert records[0]["responses"] == responses
    assert records[0]["analysis"] == analysis


def test_save_rejects_unknown_source(db_path):
    with pytest.raises(ValueError, match="source must be"):
        save_submission({}, {}, source="external", db_path=db_path)


def test_recent_submissions_are_filtered_and_ordered(db_path):
    now = datetime.now(timezone.utc)
    for days_ago in (6, 3, 1):
        save_submission(
            sample_responses(),
            sample_analysis(score=days_ago % 4, level="moderate"),
            db_path=db_path,
            created_at=now - timedelta(days=days_ago),
        )
    week = get_submissions_since(days=7, db_path=db_path)
    assert len(week) == 3
    assert [item["created_at"] for item in week] == sorted(
        [item["created_at"] for item in week], reverse=True
    )


def test_raw_history_window_cannot_exceed_retention(db_path):
    with pytest.raises(ValueError, match="days"):
        get_submissions_since(days=14, db_path=db_path)
    with pytest.raises(ValueError, match="days"):
        get_submissions_since(days=True, db_path=db_path)


def test_raw_records_are_deleted_after_seven_days_but_daily_summary_remains(db_path):
    now = datetime.now(timezone.utc)
    save_submission(
        sample_responses(), sample_analysis(score=2, level="moderate"),
        db_path=db_path, created_at=now - timedelta(days=8)
    )

    assert get_submissions_since(days=7, db_path=db_path) == []
    summaries = get_daily_summaries_since(days=30, db_path=db_path)
    assert len(summaries) == 1
    assert summaries[0]["entry_count"] == 1
    assert summaries[0]["fatigue_score_average"] == 2


def test_daily_summaries_average_multiple_records_and_factor_scores(db_path):
    now = datetime.now(timezone.utc)
    save_submission(
        sample_responses(),
        sample_analysis(score=1, level="lower", factors={"sleep": 0, "workload": 1, "screen_time": 0, "breaks": 2}),
        db_path=db_path, created_at=now - timedelta(hours=2)
    )
    save_submission(
        sample_responses(),
        sample_analysis(score=3, level="frequent", factors={"sleep": 2, "workload": 2, "screen_time": 2, "breaks": 0}),
        db_path=db_path, created_at=now - timedelta(hours=1)
    )

    summary = get_daily_summaries_since(days=30, db_path=db_path)[-1]
    assert summary["entry_count"] == 2
    assert summary["fatigue_score_average"] == 2
    assert summary["factor_score_averages"] == {
        "sleep": 1.0, "workload": 1.5, "screen_time": 1.0, "breaks": 1.0
    }
    assert summary["fatigue_level_counts"] == {"lower": 1, "moderate": 0, "frequent": 1}


def test_deleting_submission_updates_daily_summary(db_path):
    first = save_submission(sample_responses(), sample_analysis(score=2, level="moderate"), db_path=db_path)
    save_submission(sample_responses(), sample_analysis(score=4, level="frequent"), db_path=db_path)
    assert delete_submission(first, db_path=db_path) is True
    summary = get_daily_summaries_since(days=30, db_path=db_path)[-1]
    assert summary["entry_count"] == 1
    assert summary["fatigue_score_average"] == 4
    assert delete_submission(first, db_path=db_path) is False


def test_summary_older_than_thirty_days_is_deleted(db_path):
    now = datetime.now(timezone.utc)
    save_submission(
        sample_responses(), sample_analysis(), db_path=db_path,
        created_at=now - timedelta(days=31)
    )
    assert get_submissions_since(days=7, db_path=db_path) == []
    assert get_daily_summaries_since(days=30, db_path=db_path) == []


def test_delete_returns_whether_a_row_was_removed(db_path):
    submission_id = save_submission(sample_responses(), sample_analysis(), db_path=db_path)
    assert delete_submission(submission_id, db_path=db_path) is True
    assert delete_submission(submission_id, db_path=db_path) is False


def test_clear_history_removes_records_and_summaries(db_path):
    save_submission(sample_responses(), sample_analysis(), db_path=db_path)
    assert clear_history(db_path) == 1
    assert get_submissions_since(days=7, db_path=db_path) == []
    assert get_daily_summaries_since(days=30, db_path=db_path) == []


def test_default_database_path_is_absolute_and_project_relative():
    assert DB_PATH.is_absolute()
    assert DB_PATH.name == "fatigue.db"
    assert DB_PATH.parent.name == "data"


def test_existing_raw_entries_are_backfilled_into_daily_summaries(db_path):
    init_db(db_path)
    now = datetime.now(timezone.utc)
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "INSERT INTO submissions (created_at, data_source, responses_json, analysis_json) VALUES (?, 'user_entry', '{}', ?)",
            (now.isoformat(), __import__('json').dumps(sample_analysis(score=3, level='frequent'))),
        )
    init_db(db_path)
    summaries = get_daily_summaries_since(days=30, db_path=db_path)
    assert len(summaries) == 1
    assert summaries[0]["entry_count"] == 1
    assert summaries[0]["fatigue_score_average"] == 3


def test_legacy_synthetic_rows_are_not_included_in_personal_daily_summaries(db_path):
    init_db(db_path)
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "INSERT INTO submissions (created_at, data_source, responses_json, analysis_json) "
            "VALUES (?, 'synthetic_demo', '{}', '{}')",
            (datetime.now(timezone.utc).isoformat(),),
        )
    init_db(db_path)
    assert get_daily_summaries_since(days=30, db_path=db_path) == []
    with pytest.raises(ValueError, match="user_entry"):
        save_submission({}, {}, source="synthetic_demo", db_path=db_path)


def test_daily_summary_uses_local_device_calendar_date(db_path):
    # A timestamp near midnight UTC is grouped by the local device's calendar date.
    local_midnight = datetime.now().astimezone().replace(hour=0, minute=15, second=0, microsecond=0)
    created = local_midnight.astimezone(timezone.utc)
    save_submission(
        sample_responses(), sample_analysis(score=2, level="moderate"),
        db_path=db_path, created_at=created
    )
    summary = get_daily_summaries_since(days=30, db_path=db_path)
    assert summary[-1]["date"] == local_midnight.date().isoformat()


def test_app_metadata_round_trips_without_storing_personal_identity(db_path):
    from database import clear_history, get_app_metadata, set_app_metadata

    assert get_app_metadata("last_visit_at", db_path) is None
    set_app_metadata("last_visit_at", "2026-12-08T10:00:00+00:00", db_path)
    assert get_app_metadata("last_visit_at", db_path) == "2026-12-08T10:00:00+00:00"
    set_app_metadata("last_visit_at", "2026-12-08T11:00:00+00:00", db_path)
    assert get_app_metadata("last_visit_at", db_path) == "2026-12-08T11:00:00+00:00"
    clear_history(db_path)
    assert get_app_metadata("last_visit_at", db_path) is None


def test_app_metadata_rejects_empty_keys(db_path):
    from database import get_app_metadata, set_app_metadata

    with pytest.raises(ValueError):
        get_app_metadata("", db_path)
    with pytest.raises(ValueError):
        set_app_metadata("  ", "value", db_path)


def test_clear_history_preserves_storage_consent_but_clears_last_visit(db_path):
    from database import clear_history, get_app_metadata, set_app_metadata

    set_app_metadata("local_storage_consent", "true", db_path)
    set_app_metadata("last_visit_at", "2026-12-08T10:00:00+00:00", db_path)
    clear_history(db_path)
    assert get_app_metadata("local_storage_consent", db_path) == "true"
    assert get_app_metadata("last_visit_at", db_path) is None


def test_legacy_database_migration_adds_metadata_without_losing_records(db_path):
    from database import get_app_metadata, set_app_metadata

    entry_id = save_submission(sample_responses(), sample_analysis(), db_path=db_path)
    with sqlite3.connect(db_path) as conn:
        conn.execute("DROP TABLE app_metadata")
    init_db(db_path)
    records = get_submissions_since(days=7, db_path=db_path)
    assert [record["id"] for record in records] == [entry_id]
    set_app_metadata("local_storage_consent", "true", db_path)
    assert get_app_metadata("local_storage_consent", db_path) == "true"
