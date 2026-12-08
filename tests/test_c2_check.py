"""Spezifikation für scripts/c2_check.py.

Alle Fixtures entstehen in tmp_path. Die constraints.yaml der Tests ist eine
Testfassung mit dem erwarteten Schema (top level 'rules', je Regel 'id' und
'patterns'). Die echte Datei wird nicht gelesen.
"""

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "c2_check.py"

CONSTRAINTS = """\
rules:
  - id: fixed_prices
    patterns:
      - "Rabatt"
  - id: delivery_hamburg_only
    patterns:
      - "Versand"
"""


def write(tmp_path, name, text):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


def run_check(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


def test_exit_nonzero_on_hit(tmp_path):
    constraints = write(tmp_path, "constraints.yaml", CONSTRAINTS)
    draft = write(tmp_path, "m3_anzeige.md", "Ich töpfere in Hamburg.\nMit Rabatt diese Woche.\n")

    result = run_check("--constraints", str(constraints), str(draft))

    assert result.returncode == 1
    assert result.stdout.splitlines() == [f"{draft}:2:fixed_prices"]
    assert "Rabatt" not in result.stdout


def test_exit_zero_when_clean(tmp_path):
    constraints = write(tmp_path, "constraints.yaml", CONSTRAINTS)
    draft = write(tmp_path, "m4_antworten.md", "Ich töpfere in Hamburg.\nKommen Sie gern vorbei.\n")

    result = run_check("--constraints", str(constraints), str(draft))

    assert result.returncode == 0
    assert result.stdout == ""


@pytest.mark.parametrize("missing", ["draft", "constraints"])
def test_exit_two_on_missing_input(tmp_path, missing):
    constraints = write(tmp_path, "constraints.yaml", CONSTRAINTS)
    draft = write(tmp_path, "m4_bewertungsanfrage.md", "Ich töpfere in Hamburg.\n")
    if missing == "draft":
        draft = tmp_path / "gibt_es_nicht.md"
    else:
        constraints = tmp_path / "gibt_es_nicht.yaml"

    result = run_check("--constraints", str(constraints), str(draft))

    assert result.returncode == 2
    assert result.stdout == ""


def test_accepts_single_string_pattern(tmp_path):
    constraints = write(
        tmp_path,
        "constraints.yaml",
        "rules:\n  - id: delivery_hamburg_only\n    patterns: \"Versand\"\n",
    )
    draft = write(tmp_path, "draft.md", "Der Versand ist neu.\n")

    result = run_check("--constraints", str(constraints), str(draft))

    assert result.returncode == 1
    assert result.stdout.splitlines() == [f"{draft}:1:delivery_hamburg_only"]
