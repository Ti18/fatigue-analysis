"""Local SQLite storage for short-lived detailed records and daily summaries.

This module is imported by the app, but its database functions are called only
when local storage is explicitly configured and the visitor has consented.
Public mode must never call these helpers or create a database file.
"""

from contextlib import closing
from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
import sqlite3
from typing import Any

DB_PATH = Path(__file__).resolve().parent / "data" / "fatigue.db"
ALLOWED_SOURCES = {"user_entry"}
RAW_RETENTION_DAYS = 7
SUMMARY_RETENTION_DAYS = 30
FACTOR_KEYS = ("sleep", "workload", "screen_time", "breaks")
FATIGUE_LEVELS = ("lower", "moderate", "frequent")


def _path(db_path: str | Path | None) -> Path:
    return Path(db_path) if db_path is not None else DB_PATH


def _utc_now(now: datetime | None = None) -> datetime:
    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None:
        return current.replace(tzinfo=timezone.utc)
    return current.astimezone(timezone.utc)


def _local_summary_date(value: datetime) -> str:
    """Group a timestamp by the local calendar date on this device."""
    if value.tzinfo is None:
        value = value.replace(tzinfo=timezone.utc)
    return value.astimezone().date().isoformat()


def _decode_json(value: str | None, fallback: dict[str, Any]) -> dict[str, Any]:
    try:
        decoded = json.loads(value or "{}")
        return decoded if isinstance(decoded, dict) else fallback.copy()
    except (TypeError, json.JSONDecodeError):
        return fallback.copy()


def _ensure_schema(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            data_source TEXT NOT NULL
                CHECK(data_source IN ('user_entry', 'synthetic_demo')),
            responses_json TEXT NOT NULL,
            analysis_json TEXT NOT NULL
        )
        """
    )
    conn.execute(
        "CREATE INDEX IF NOT EXISTS idx_submissions_created_at ON submissions (created_at)"
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS daily_summaries (
            summary_date TEXT PRIMARY KEY,
            entry_count INTEGER NOT NULL DEFAULT 0,
            fatigue_score_sum REAL NOT NULL DEFAULT 0,
            factor_scores_sum_json TEXT NOT NULL DEFAULT '{}',
            fatigue_levels_json TEXT NOT NULL DEFAULT '{}'
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS app_metadata (
            metadata_key TEXT PRIMARY KEY,
            metadata_value TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
    )


def _analysis_values(analysis: dict[str, Any]) -> tuple[float, dict[str, float], dict[str, int]]:
    fatigue_score = float(analysis.get("fatigue_score", 0) or 0)
    source_scores = analysis.get("factor_scores", {})
    factor_sums = {key: float(source_scores.get(key, 0) or 0) for key in FACTOR_KEYS}
    level = analysis.get("fatigue_level")
    if level not in FATIGUE_LEVELS:
        level = "lower" if fatigue_score <= 1 else "moderate" if fatigue_score == 2 else "frequent"
    levels = {item: int(item == level) for item in FATIGUE_LEVELS}
    return fatigue_score, factor_sums, levels


def _adjust_daily_summary(
    conn: sqlite3.Connection,
    summary_date: str,
    analysis: dict[str, Any],
    delta: int,
) -> None:
    if delta not in (-1, 1):
        raise ValueError("delta must be -1 or 1")

    fatigue_score, factor_scores, levels = _analysis_values(analysis)
    row = conn.execute(
        "SELECT entry_count, fatigue_score_sum, factor_scores_sum_json, fatigue_levels_json "
        "FROM daily_summaries WHERE summary_date = ?",
        (summary_date,),
    ).fetchone()

    if row is None:
        if delta < 0:
            return
        conn.execute(
            """
            INSERT INTO daily_summaries
                (summary_date, entry_count, fatigue_score_sum, factor_scores_sum_json, fatigue_levels_json)
            VALUES (?, 1, ?, ?, ?)
            """,
            (
                summary_date,
                fatigue_score,
                json.dumps(factor_scores),
                json.dumps(levels),
            ),
        )
        return

    count = int(row[0]) + delta
    fatigue_sum = float(row[1]) + delta * fatigue_score
    factor_totals = _decode_json(row[2], {key: 0.0 for key in FACTOR_KEYS})
    level_totals = _decode_json(row[3], {key: 0 for key in FATIGUE_LEVELS})

    for key in FACTOR_KEYS:
        factor_totals[key] = float(factor_totals.get(key, 0)) + delta * factor_scores[key]
    for key in FATIGUE_LEVELS:
        level_totals[key] = int(level_totals.get(key, 0)) + delta * levels[key]

    if count <= 0:
        conn.execute("DELETE FROM daily_summaries WHERE summary_date = ?", (summary_date,))
        return

    conn.execute(
        """
        UPDATE daily_summaries
        SET entry_count = ?, fatigue_score_sum = ?, factor_scores_sum_json = ?, fatigue_levels_json = ?
        WHERE summary_date = ?
        """,
        (count, fatigue_sum, json.dumps(factor_totals), json.dumps(level_totals), summary_date),
    )


def _backfill_summaries_if_empty(conn: sqlite3.Connection) -> None:
    existing = conn.execute("SELECT COUNT(*) FROM daily_summaries").fetchone()[0]
    if existing:
        return
    rows = conn.execute(
        "SELECT created_at, data_source, analysis_json FROM submissions ORDER BY created_at"
    ).fetchall()
    for created_at, data_source, analysis_json in rows:
        if data_source != "user_entry":
            continue
        try:
            summary_date = _local_summary_date(datetime.fromisoformat(created_at))
            analysis = json.loads(analysis_json)
        except (ValueError, TypeError, json.JSONDecodeError):
            continue
        if isinstance(analysis, dict):
            _adjust_daily_summary(conn, summary_date, analysis, 1)


def _purge_expired(conn: sqlite3.Connection, now: datetime) -> dict[str, int]:
    raw_cutoff = (now - timedelta(days=RAW_RETENTION_DAYS)).isoformat()
    summary_cutoff = (now.astimezone().date() - timedelta(days=SUMMARY_RETENTION_DAYS - 1)).isoformat()
    raw_count = conn.execute(
        "DELETE FROM submissions WHERE created_at < ?", (raw_cutoff,)
    ).rowcount
    summary_count = conn.execute(
        "DELETE FROM daily_summaries WHERE summary_date < ?", (summary_cutoff,)
    ).rowcount
    return {"submissions_deleted": max(0, raw_count), "summaries_deleted": max(0, summary_count)}


def init_db(db_path: str | Path | None = None, *, now: datetime | None = None) -> None:
    """Create/migrate the schema, backfill summaries, and apply retention."""
    target = _path(db_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    current = _utc_now(now)
    with closing(sqlite3.connect(target)) as conn:
        with conn:
            _ensure_schema(conn)
            _backfill_summaries_if_empty(conn)
            _purge_expired(conn, current)


def purge_expired_data(
    db_path: str | Path | None = None,
    *,
    now: datetime | None = None,
) -> dict[str, int]:
    init_db(db_path, now=now)
    target = _path(db_path)
    with closing(sqlite3.connect(target)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT COUNT(*) AS count FROM submissions").fetchone()
        summaries = conn.execute("SELECT COUNT(*) AS count FROM daily_summaries").fetchone()
    return {"submissions_remaining": int(rows["count"]), "summaries_remaining": int(summaries["count"])}


def save_submission(
    responses: dict[str, Any],
    analysis: dict[str, Any],
    source: str = "user_entry",
    db_path: str | Path | None = None,
    *,
    created_at: datetime | None = None,
) -> int:
    if source not in ALLOWED_SOURCES:
        raise ValueError("source must be 'user_entry'.")

    init_db(db_path, now=created_at)
    created = _utc_now(created_at)
    created_text = created.isoformat()
    with closing(sqlite3.connect(_path(db_path))) as conn:
        with conn:
            cursor = conn.execute(
                """
                INSERT INTO submissions (created_at, data_source, responses_json, analysis_json)
                VALUES (?, ?, ?, ?)
                """,
                (
                    created_text,
                    source,
                    json.dumps(responses, ensure_ascii=False),
                    json.dumps(analysis, ensure_ascii=False),
                ),
            )
            if source == "user_entry":
                _adjust_daily_summary(conn, _local_summary_date(created), analysis, 1)
            return int(cursor.lastrowid)


def get_submissions_since(
    days: int = 7,
    db_path: str | Path | None = None,
) -> list[dict[str, Any]]:
    if type(days) is not int or days < 0 or days > RAW_RETENTION_DAYS:
        raise ValueError(f"days must be an integer from 0 to {RAW_RETENTION_DAYS}.")

    init_db(db_path)
    cutoff = (datetime.now(timezone.utc) - timedelta(days=days)).isoformat()
    with closing(sqlite3.connect(_path(db_path))) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT id, created_at, data_source, responses_json, analysis_json
            FROM submissions WHERE created_at >= ? ORDER BY created_at DESC
            """,
            (cutoff,),
        ).fetchall()

    return [
        {
            "id": row["id"],
            "created_at": row["created_at"],
            "data_source": row["data_source"],
            "responses": json.loads(row["responses_json"]),
            "analysis": json.loads(row["analysis_json"]),
        }
        for row in rows
    ]


def get_daily_summaries_since(
    days: int = 30,
    db_path: str | Path | None = None,
) -> list[dict[str, Any]]:
    if type(days) is not int or days < 1 or days > SUMMARY_RETENTION_DAYS:
        raise ValueError(f"days must be an integer from 1 to {SUMMARY_RETENTION_DAYS}.")
    init_db(db_path)
    cutoff = (datetime.now().astimezone().date() - timedelta(days=days - 1)).isoformat()
    with closing(sqlite3.connect(_path(db_path))) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT summary_date, entry_count, fatigue_score_sum,
                   factor_scores_sum_json, fatigue_levels_json
            FROM daily_summaries WHERE summary_date >= ? ORDER BY summary_date
            """,
            (cutoff,),
        ).fetchall()
    output = []
    for row in rows:
        count = int(row["entry_count"])
        factor_sums = _decode_json(row["factor_scores_sum_json"], {})
        output.append(
            {
                "date": row["summary_date"],
                "entry_count": count,
                "fatigue_score_average": float(row["fatigue_score_sum"]) / count if count else 0,
                "factor_score_averages": {
                    key: float(factor_sums.get(key, 0)) / count if count else 0
                    for key in FACTOR_KEYS
                },
                "fatigue_level_counts": _decode_json(row["fatigue_levels_json"], {}),
            }
        )
    return output


def delete_submission(
    submission_id: int,
    db_path: str | Path | None = None,
) -> bool:
    if type(submission_id) is not int or submission_id < 1:
        raise ValueError("submission_id must be a positive integer.")
    init_db(db_path)
    with closing(sqlite3.connect(_path(db_path))) as conn:
        with conn:
            row = conn.execute(
                "SELECT created_at, data_source, analysis_json FROM submissions WHERE id = ?",
                (submission_id,),
            ).fetchone()
            if row is None:
                return False
            cursor = conn.execute("DELETE FROM submissions WHERE id = ?", (submission_id,))
            if cursor.rowcount and row[1] == "user_entry":
                summary_date = _local_summary_date(datetime.fromisoformat(row[0]))
                analysis = json.loads(row[2])
                _adjust_daily_summary(conn, summary_date, analysis, -1)
            return cursor.rowcount > 0


def clear_history(db_path: str | Path | None = None) -> int:
    init_db(db_path)
    with closing(sqlite3.connect(_path(db_path))) as conn:
        with conn:
            cursor = conn.execute("DELETE FROM submissions")
            conn.execute("DELETE FROM daily_summaries")
            conn.execute("DELETE FROM app_metadata WHERE metadata_key = 'last_visit_at'")
            return cursor.rowcount

def get_app_metadata(
    key: str,
    db_path: str | Path | None = None,
) -> str | None:
    """Return a small local app-preference value, if one exists."""
    if not isinstance(key, str) or not key.strip():
        raise ValueError("key must be a non-empty string.")
    init_db(db_path)
    with closing(sqlite3.connect(_path(db_path))) as conn:
        row = conn.execute(
            "SELECT metadata_value FROM app_metadata WHERE metadata_key = ?",
            (key.strip(),),
        ).fetchone()
    return str(row[0]) if row else None


def set_app_metadata(
    key: str,
    value: str,
    db_path: str | Path | None = None,
) -> None:
    """Store a non-identifying local app value after the user has opted in."""
    if not isinstance(key, str) or not key.strip():
        raise ValueError("key must be a non-empty string.")
    if not isinstance(value, str):
        raise TypeError("value must be a string.")
    init_db(db_path)
    updated = datetime.now(timezone.utc).isoformat()
    with closing(sqlite3.connect(_path(db_path))) as conn:
        with conn:
            conn.execute(
                """
                INSERT INTO app_metadata (metadata_key, metadata_value, updated_at)
                VALUES (?, ?, ?)
                ON CONFLICT(metadata_key) DO UPDATE SET
                    metadata_value = excluded.metadata_value,
                    updated_at = excluded.updated_at
                """,
                (key.strip(), value, updated),
            )

