"""Check that the browser component JavaScript parses in a modern JS runtime."""

import ast
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _component_javascript() -> str:
    module = ast.parse((ROOT / "ui" / "browser_history.py").read_text(encoding="utf-8"))
    for node in module.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "COMPONENT_JS"
            for target in node.targets
        ):
            if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                return node.value.value
    raise AssertionError("COMPONENT_JS source was not found")


def test_browser_component_javascript_syntax():
    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js is not installed; CI installs Node 22 for this check.")
    with tempfile.TemporaryDirectory() as folder:
        source = Path(folder) / "browser_component.mjs"
        source.write_text(_component_javascript(), encoding="utf-8")
        completed = subprocess.run(
            [node, "--check", str(source)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert completed.returncode == 0, completed.stderr or completed.stdout
