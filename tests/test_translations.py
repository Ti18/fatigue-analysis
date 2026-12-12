"""Regression checks for localized UI copy used by the Streamlit app."""

import ast
from pathlib import Path

from ui.translations import TEXT

ROOT = Path(__file__).resolve().parents[1]


def test_questionnaire_integrity_note_exists_in_both_languages():
    for language in ("en", "ru"):
        assert TEXT[language]["questionnaire_integrity_note"].strip()


def test_all_literal_text_keys_used_by_app_exist_in_both_languages():
    """Catch missing translation keys before a user reaches the affected screen."""
    tree = ast.parse((ROOT / "app.py").read_text(encoding="utf-8"))
    required_keys = {
        node.slice.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Subscript)
        and isinstance(node.slice, ast.Constant)
        and isinstance(node.slice.value, str)
        and isinstance(node.value, ast.Name)
        and node.value.id == "text"
    }
    for language in ("en", "ru"):
        missing = required_keys - TEXT[language].keys()
        assert not missing, f"Missing {language} translation keys: {sorted(missing)}"
