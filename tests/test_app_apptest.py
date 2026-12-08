"""Optional Streamlit integration checks for browser-local history mode."""

from pathlib import Path

import pytest


def test_browser_history_mode_does_not_create_server_sqlite(tmp_path, monkeypatch):
    """The primary browser-history app must not create server-side response storage."""
    pytest.importorskip("streamlit.testing.v1")
    import database
    from streamlit.testing.v1 import AppTest

    database_path = tmp_path / "must_not_be_created.sqlite"
    monkeypatch.setattr(database, "DB_PATH", database_path)
    monkeypatch.delenv("PUBLIC_MODE", raising=False)
    monkeypatch.setenv("LOCAL_STORAGE_ENABLED", "true")

    app_file = Path(__file__).resolve().parents[1] / "app.py"
    app_test = AppTest.from_file(str(app_file), default_timeout=15).run()

    assert not app_test.exception
    assert not database_path.exists()



def test_legacy_storage_flags_do_not_enable_server_sqlite(tmp_path, monkeypatch):
    """Old SQLite flags must not change the new browser-local storage architecture."""
    pytest.importorskip("streamlit.testing.v1")
    import database
    from streamlit.testing.v1 import AppTest

    database_path = tmp_path / "consent_not_given.sqlite"
    monkeypatch.setattr(database, "DB_PATH", database_path)
    monkeypatch.setenv("PUBLIC_MODE", "false")
    monkeypatch.setenv("LOCAL_STORAGE_ENABLED", "true")

    app_file = Path(__file__).resolve().parents[1] / "app.py"
    app_test = AppTest.from_file(str(app_file), default_timeout=15).run()

    assert not app_test.exception
    assert not database_path.exists()


def test_questionnaire_tab_executes_before_browser_overview():
    """The submitted result must be passed to the browser store in the same run."""
    import ast

    app_file = Path(__file__).resolve().parents[1] / "app.py"
    tree = ast.parse(app_file.read_text(encoding="utf-8"))
    main_function = next(
        node for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "main"
    )
    questionnaire_block_line = next(
        node.lineno for node in main_function.body
        if isinstance(node, ast.With)
        and any(
            isinstance(item.context_expr, ast.Name)
            and item.context_expr.id == "questionnaire_tab"
            for item in node.items
        )
    )
    overview_block_line = next(
        node.lineno for node in main_function.body
        if isinstance(node, ast.With)
        and any(
            isinstance(item.context_expr, ast.Name)
            and item.context_expr.id == "overview_tab"
            for item in node.items
        )
    )
    history_block_line = next(
        node.lineno for node in main_function.body
        if isinstance(node, ast.With)
        and any(
            isinstance(item.context_expr, ast.Name)
            and item.context_expr.id == "history_tab"
            for item in node.items
        )
    )
    assert questionnaire_block_line < overview_block_line < history_block_line

    calls = [
        node.func.id for node in ast.walk(main_function)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    ]
    assert "render_browser_overview" in calls
    assert "render_browser_history" in calls
    assert "get_submissions_since" not in calls
    assert "save_submission" not in calls
