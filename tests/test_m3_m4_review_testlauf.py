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


CODE_BLOCK = re.compile(r"```[^\n]*\n(.*?)```", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`]*`")
D_ID = re.compile(r"D-\d+")
NO_BYTECODE_COMMAND = "PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest -p no:cacheprovider tests"


def subsection():
    body = section("Testlauf")
    return body[body.index("### Lauf nach D-335"):]


def test_lauf_nach_d335_subsection_sits_before_offene_punkte():
    body = text()
    assert body.index("## Testlauf") < body.index("### Lauf nach D-335") < body.index("## Offene Punkte")


def test_lauf_nach_d335_gives_the_no_bytecode_command_in_a_code_block():
    blocks = [b.strip() for b in CODE_BLOCK.findall(subsection())]
    assert NO_BYTECODE_COMMAND in blocks


def test_lauf_nach_d335_output_block_holds_only_offen():
    assert re.search(r"Ausgabe:\s*```[^\n]*\n\s*offen\s*\n```", subsection())


def test_lauf_nach_d335_note_follows_output_block():
    body = subsection()
    output = re.search(r"Ausgabe:\s*```[^\n]*\n.*?```", body, re.DOTALL)
    assert output, "Ausgabe block missing"
    after = [l.strip() for l in body[output.end():].splitlines() if l.strip()]
    note = after[0]
    assert note.startswith("Der Lauf am 8. Dezember 2026"), note
    assert note.endswith("offen."), note
    assert "-" not in note, note
    assert not re.search(r"\d+\s*(?:bestanden|gesammelt|fehlgeschlagen)", note), note


def test_git_status_block_is_the_recorded_output_under_its_label():
    assert re.search(r"git status vor dem Lauf:\s*```[^\n]*\nOn branch .*?```", subsection(), re.DOTALL)


def test_pyc_finding_cites_d335_and_states_the_count():
    lines = prose(subsection()).splitlines()
    pyc_lines = [l for l in lines if ".pyc" in l]
    assert any("D-335" in l and "0 .pyc" in l for l in pyc_lines)
    assert "schützen" not in section("Testlauf")


def test_three_handpruefung_lines_are_offen_and_d169_has_no_name():
    lines = [l.strip() for l in prose(section("Testlauf")).splitlines()]
    assert "D-165 Handprüfung: offen" in lines
    assert "D-166 Handprüfung: offen" in lines
    assert "D-169: offen" in lines


def test_testlauf_section_has_no_en_or_em_dash():
    body = section("Testlauf")
    assert "–" not in body
    assert "—" not in body


def test_testlauf_prose_has_no_hyphens_except_in_d_ids():
    stripped = INLINE_CODE.sub("", prose(section("Testlauf")))
    assert "-" not in D_ID.sub("", stripped)


def test_testlauf_has_no_shell_permission_or_denial_text():
    body = section("Testlauf").lower()
    for word in ["permission", "denied", "denial", "approv", "abgelehnt", "erlaubt"]:
        assert word not in body, word
