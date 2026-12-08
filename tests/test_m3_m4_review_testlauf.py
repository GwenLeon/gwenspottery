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


def _section_of(body, name):
    start = body.index(f"## {name}")
    rest = body[start + len(f"## {name}"):]
    end = rest.find("\n## ")
    return rest if end == -1 else rest[:end]


def section(name):
    return _section_of(text(), name)


def prose(body):
    # Eingezäunte Blöcke enthalten Befehl und eingefügte Ausgabe, sie zählen deshalb nicht als Prosa.
    return re.sub(r"```.*?```", "", body, flags=re.DOTALL)


def test_testlauf_section_sits_between_verifikation_and_ergebnis():
    body = text()
    assert body.index("## Verifikation") < body.index("## Testlauf") < body.index("## Ergebnis")


def test_testlauf_status_is_known():
    # Beide Stände sind erlaubt, solange die Ausgabe noch nicht eingefügt ist.
    sec = section("Testlauf")
    assert "Status: nicht ausgeführt" in sec or "Status: ausgeführt" in sec


def test_testlauf_names_all_four_test_paths():
    body = section("Testlauf")
    for path in TEST_PATHS:
        assert path in body, path


def test_testlauf_gives_the_exact_pytest_command():
    commands = [l for l in section("Testlauf").splitlines() if l.startswith("python3 -B -m pytest ")]
    assert commands == [COMMAND]


def test_testlauf_has_no_pass_or_fail_counts_and_no_ok_lines():
    # Geprüft wird nur Prosa außerhalb der eingezäunten Blöcke.
    body = prose(section("Testlauf"))
    assert not COUNT_RESULT.search(body)
    assert not any(l.strip().lower() == "ok" or l.strip().endswith(": ok") for l in body.splitlines())


CODE_BLOCK = re.compile(r"```[^\n]*\n(.*?)```", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`]*`")
NO_BYTECODE_COMMAND = "PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest -p no:cacheprovider tests"
SUBSECTION_HEADING = "### Lauf nach D335"


def subsection():
    body = section("Testlauf")
    return body[body.index(SUBSECTION_HEADING):]


def test_lauf_nach_d335_subsection_sits_before_offene_punkte():
    body = text()
    assert body.index("## Testlauf") < body.index(SUBSECTION_HEADING) < body.index("## Offene Punkte")


def test_lauf_nach_d335_gives_the_no_bytecode_command_in_a_code_block():
    blocks = [b.strip() for b in CODE_BLOCK.findall(subsection())]
    assert NO_BYTECODE_COMMAND in blocks


def test_lauf_nach_d335_output_block_holds_only_offen():
    # Nur der erste Ausgabe Block wird geprüft, spätere Vorher und Nachher Blöcke stören deshalb nicht.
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


PYC_FINDING = re.compile(r"Befund zu D335: (?:offen|\d+ \.pyc Dateien)")


def test_pyc_finding_cites_d335_and_is_offen_or_counted():
    # Der Befund ist offen oder trägt eine belegte Zahl. Eine nicht belegte Zahl ist nicht zulässig.
    lines = [l.strip() for l in prose(subsection()).splitlines() if l.strip().startswith("Befund zu D335")]
    assert len(lines) == 1, lines
    assert PYC_FINDING.fullmatch(lines[0]), lines[0]
    assert "schützen" not in section("Testlauf")


def test_three_handpruefung_lines_are_offen_and_d169_has_no_name():
    lines = [l.strip() for l in prose(section("Testlauf")).splitlines()]
    assert "D165 Handprüfung: offen" in lines
    assert "D166 Handprüfung: offen" in lines
    assert "D169: offen" in lines


def test_testlauf_section_has_no_en_or_em_dash():
    body = section("Testlauf")
    assert "–" not in body
    assert "—" not in body


def test_testlauf_prose_has_no_hyphens():
    # Code in Backticks ist ausgenommen, der übrige Text darf überhaupt keinen Bindestrich haben.
    stripped = INLINE_CODE.sub("", prose(section("Testlauf")))
    assert "-" not in stripped


def test_testlauf_has_no_shell_permission_or_denial_text():
    body = section("Testlauf").lower()
    for word in ["permission", "denied", "denial", "approv", "abgelehnt", "erlaubt"]:
        assert word not in body, word


VORHER = "### Vorher"
NACHHER = "### Nachher"
FENCE_AFTER = re.compile(r"\s*```[^\n]*\n(.*?)```", re.DOTALL)
PYTEST_SUMMARY = re.compile(r"=+ .*(?:passed|failed|error)")


def _block_after(sec, pos):
    # Zwischen Überschrift und eingezäuntem Block darf nur Leerraum stehen.
    match = FENCE_AFTER.match(sec, pos)
    return None if match is None else match.group(1)


def _block_is_ok(block):
    if block.strip() == "offen":
        return True
    lines = block.strip().splitlines()
    return bool(lines) and lines[0] == NO_BYTECODE_COMMAND and any(PYTEST_SUMMARY.search(l) for l in lines)


def vorher_nachher_problems(body):
    # Liefert eine Liste von Problemen. Eine leere Liste heißt: Die Blöcke sind in Ordnung
    # oder der Abschnitt Testlauf enthält noch keine.
    sec = _section_of(body, "Testlauf")
    vorher, nachher = sec.find(VORHER), sec.find(NACHHER)
    if vorher == -1 and nachher == -1:
        return []
    problems = []
    if vorher == -1:
        problems.append("### Vorher fehlt")
    if nachher == -1:
        problems.append("### Nachher fehlt")
    if problems:
        return problems
    if vorher > nachher:
        return ["Vorher must come before Nachher"]
    for heading, pos in ((VORHER, vorher), (NACHHER, nachher)):
        block = _block_after(sec, pos + len(heading))
        if block is None:
            problems.append(f"{heading} is not followed by a fenced block")
        elif not _block_is_ok(block):
            problems.append(f"{heading} block is neither offen nor a pytest run with summary")
    return problems


SAMPLE_HEAD = "## Testlauf\n\nStatus: nicht ausgeführt\n\n"
SAMPLE_VORHER_OFFEN = "### Vorher\n\n```\noffen\n```\n\n"
SAMPLE_NACHHER_RUN = (
    "### Nachher\n\n```\n"
    "PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest -p no:cacheprovider tests\n"
    "=== 3 passed in 0.12s ===\n"
    "```\n"
)
VALID_SAMPLE = SAMPLE_HEAD + SAMPLE_VORHER_OFFEN + SAMPLE_NACHHER_RUN
MISSING_NACHHER_SAMPLE = SAMPLE_HEAD + SAMPLE_VORHER_OFFEN
WRONG_COMMAND_SAMPLE = (
    SAMPLE_HEAD + SAMPLE_VORHER_OFFEN
    + "### Nachher\n\n```\npython3 -B -m pytest tests\n=== 3 passed in 0.12s ===\n```\n"
)
ORDER_SAMPLE = SAMPLE_HEAD + SAMPLE_NACHHER_RUN + SAMPLE_VORHER_OFFEN
NOT_FENCED_SAMPLE = SAMPLE_HEAD + "### Vorher\n\noffen\n\n" + SAMPLE_NACHHER_RUN


def test_vorher_nachher_blocks_when_present():
    assert vorher_nachher_problems(text()) == []


def test_vorher_nachher_helper_on_samples():
    assert vorher_nachher_problems(VALID_SAMPLE) == []
    assert vorher_nachher_problems(MISSING_NACHHER_SAMPLE) != []
    assert vorher_nachher_problems(WRONG_COMMAND_SAMPLE) != []
    assert vorher_nachher_problems(ORDER_SAMPLE) != []
    assert vorher_nachher_problems(NOT_FENCED_SAMPLE) != []
