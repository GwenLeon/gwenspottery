import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REVIEW = ROOT / "MARKETING" / "drafts" / "M3_M4_REVIEW.md"

TEST_PATHS = [
    "tests/test_m3_anzeige.py",
    "tests/test_m4_antworten.py",
    "tests/test_m4_bewertungsanfrage.py",
    "tests/test_m3_m4_review_skeleton.py",
]
COMMAND = "python3 -B -m pytest -p no:cacheprovider " + " ".join(TEST_PATHS)

COUNT_RESULT = re.compile(r"\d+\s*(?:passed|failed|errors?|skipped)", re.IGNORECASE)


def text():
    return REVIEW.read_text(encoding="utf-8")


def section(name):
    body = text()
    start = body.index(f"## {name}")
    rest = body[start + len(f"## {name}"):]
    end = rest.find("\n## ")
    return rest if end == -1 else rest[:end]


def test_testlauf_section_sits_between_verifikation_and_ergebnis():
    body = text()
    assert body.index("## Verifikation") < body.index("## Testlauf") < body.index("## Ergebnis")


def test_testlauf_status_is_not_run():
    # The pasted output comes from another worktree, so it does not count for this branch.
    assert "Status: nicht ausgeführt" in section("Testlauf")


def prose(body):
    # The fenced blocks hold the command and the pasted output from another worktree.
    return re.sub(r"```.*?```", "", body, flags=re.DOTALL)


def test_testlauf_names_all_four_test_paths():
    body = section("Testlauf")
    for path in TEST_PATHS:
        assert path in body, path


def test_testlauf_gives_the_exact_pytest_command():
    commands = [l for l in section("Testlauf").splitlines() if l.startswith("python3 -B -m pytest ")]
    assert commands == [COMMAND]


def test_testlauf_has_no_pass_or_fail_counts_and_no_ok_lines():
    body = prose(section("Testlauf"))
    assert not COUNT_RESULT.search(body)
    assert not any(l.strip().lower() == "ok" or l.strip().endswith(": ok") for l in body.splitlines())
