"""Pin tests for handoffs/m3_m4_runner_ausgabe.txt.

These tests only read. They pin the run result, the single occurrence of the
c5 and Hinweis lines, the reviewer notes, and the git preconditions. The
reported conflict between c5 and Hinweis stays open and is checked as open.
"""

import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
HANDOFF = REPO_ROOT / "handoffs" / "m3_m4_runner_ausgabe.txt"
HANDOFF_REF = "cacb7f9:handoffs/m3_m4_runner_ausgabe.txt"
BASE_COMMIT = "cacb7f9"
ANCESTOR_COMMIT = "3bd7d81"

C5_PREFIX = "c5: git diff --exit-code HEAD -- tests Exit Code "
HINWEIS_LINE = (
    "Hinweis: git diff --exit-code HEAD -- tests Ausgabe leer, "
    "Exit Code nicht separat gemessen (Quelle cacb7f9)"
)


def _read_handoff_text() -> str:
    return HANDOFF.read_bytes().decode("utf-8")


def _lines() -> list[str]:
    return _read_handoff_text().splitlines()


def _lines_starting_with(prefix: str) -> list[str]:
    return [line for line in _lines() if line.startswith(prefix)]


def _git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )


def test_handoff_starts_with_cacb7f9_bytes():
    if _git("cat-file", "-e", BASE_COMMIT).returncode != 0:
        pytest.skip(f"{BASE_COMMIT} is missing from this repository")

    blob = subprocess.run(
        ["git", "show", HANDOFF_REF],
        cwd=REPO_ROOT,
        capture_output=True,
        check=True,
    ).stdout
    workspace = HANDOFF.read_bytes()

    assert workspace.startswith(blob), (
        f"workspace handoff does not start with the {BASE_COMMIT} bytes"
    )


def test_handoff_has_run_result():
    text = _read_handoff_text()

    assert "exit code: 0" in text
    assert "34 passed" in text
    assert "failing tests: keine" in text, (
        "run result line 'failing tests: keine' is missing from the handoff"
    )


def test_c5_line_once():
    matches = _lines_starting_with(C5_PREFIX)

    assert len(matches) == 1, (
        f"expected exactly one c5 line starting with {C5_PREFIX!r}, "
        f"found {len(matches)}"
    )


def test_hinweis_line_once():
    count = _lines().count(HINWEIS_LINE)

    assert count == 1, (
        f"expected exactly one exact Hinweis line, found {count}"
    )


def test_reviewer_notes_present():
    anmerkung_1_8 = _lines_starting_with("Anmerkung :1 und :8")
    anmerkung_24_25 = _lines_starting_with("Anmerkung :24 bis :25")
    anmerkung_27 = _lines_starting_with("Anmerkung :27")
    widerspruch = _lines_starting_with("Widerspruch c5 und Hinweis")

    assert len(anmerkung_1_8) == 1, (
        f"expected one 'Anmerkung :1 und :8' line, found {len(anmerkung_1_8)}"
    )
    assert len(anmerkung_24_25) == 1, (
        "expected one 'Anmerkung :24 bis :25' line, "
        f"found {len(anmerkung_24_25)}"
    )
    assert "historisch" in anmerkung_24_25[0], (
        "the 'Anmerkung :24 bis :25' line must mark the notes as historisch"
    )
    assert len(anmerkung_27) == 1, (
        f"expected one 'Anmerkung :27' line, found {len(anmerkung_27)}"
    )
    assert len(widerspruch) == 1, (
        "expected one 'Widerspruch c5 und Hinweis' line, "
        f"found {len(widerspruch)}"
    )
    assert widerspruch[0].rstrip().endswith("offen"), (
        "the 'Widerspruch c5 und Hinweis' line must still say the conflict is "
        "open (offen)"
    )


def test_git_preconditions():
    ancestor = _git("merge-base", "--is-ancestor", ANCESTOR_COMMIT, "HEAD")
    assert ancestor.returncode == 0, (
        f"{ANCESTOR_COMMIT} is not an ancestor of HEAD"
    )

    object_type = _git("cat-file", "-t", BASE_COMMIT)
    assert object_type.returncode == 0, f"{BASE_COMMIT} is not a git object"
    assert object_type.stdout.strip() == "commit", (
        f"{BASE_COMMIT} is not a commit"
    )
