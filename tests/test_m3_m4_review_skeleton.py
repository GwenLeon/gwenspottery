import re
from pathlib import Path

# c1 (file is in the git index) is checked by the factory with
# `git ls-files --error-unmatch MARKETING/drafts/M3_M4_REVIEW.md`, not here.

ROOT = Path(__file__).resolve().parent.parent
REVIEW = ROOT / "MARKETING" / "drafts" / "M3_M4_REVIEW.md"

# Source: same list as tests/test_m3_anzeige.py (FORBIDDEN_TERMS).
# constraints.yaml is not in the worktree, so this list stands in for it.
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "preis",
]

DASHES = re.compile(r"[-–—]")
PRICE = re.compile(r"\d+\s*(?:€|EUR)")
TABLE_HEADER = "| Regel ID | Datei und Zeile | Befehl | Status |"
TABLE_SEPARATOR = "|---|---|---|---|"
# The Verifikation Test requires this finding line inside the section, below the table.
FINDING_LINE = 'm3_anzeige.md:9: Befund. Die Zeile lautet "3. Ort: Hamburg plus 25 km."'
RULES = [
    "no_private_address",
    "delivery_hamburg_only",
    "fixed_prices",
    "no_platform_automation",
    "external_publish",
    "ad_spend",
    "brand_voice",
]


def text():
    return REVIEW.read_text(encoding="utf-8")


def lines():
    return text().splitlines()


def section(name):
    body = text()
    start = body.index(f"## {name}")
    rest = body[start + len(f"## {name}"):]
    end = rest.find("\n## ")
    return rest if end == -1 else rest[:end]


def test_title_and_purpose_are_present():
    assert lines()[0] == "# M3 und M4 Review"
    assert "constraints.yaml Version 2" in text()


def test_verification_has_header_separator_and_at_least_14_table_rows():
    rows = [l for l in section("Verifikation").splitlines() if l.strip()]
    assert rows[0] == TABLE_HEADER
    assert rows[1] == TABLE_SEPARATOR
    body = rows[2:]
    for line in body:
        assert line.startswith("|") or line == FINDING_LINE, line
    assert len([l for l in body if l.startswith("|")]) >= 14


def table_cells(section_text):
    cells_per_row = []
    for line in section_text.splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            continue
        cells_per_row.append([c.strip() for c in line.strip().strip("|").split("|")])
    return cells_per_row


def test_seven_m4_rows_cite_lines_65_to_71_in_rule_order():
    m4_lines = (ROOT / "MARKETING" / "drafts" / "m4_antworten.md").read_text(encoding="utf-8").splitlines()
    m4_rows = [r for r in table_cells(section("Verifikation")) if r[1].startswith("m4_antworten.md:")]
    assert [r[0] for r in m4_rows] == RULES
    assert [r[1] for r in m4_rows] == [f"m4_antworten.md:{65 + i}" for i in range(7)]
    for rule, row in zip(RULES, m4_rows):
        num = int(row[1].split(":")[1])
        assert rule in m4_lines[num - 1], row


def test_regel_with_hyphen_appears_nowhere_in_review():
    assert "Regel-" not in text()


def test_result_is_open_placeholder():
    assert section("Ergebnis").strip() == "offen"


def test_sections_come_in_order():
    body = text()
    assert body.index("## Verifikation") < body.index("## Ergebnis")


def prose_lines():
    # Fenced code blocks hold the exact pytest command, whose "-m" flag is not punctuation.
    prose, fenced = [], False
    for line in lines():
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced:
            prose.append(line)
    # Table lines carry the required header and separator syntax, so they are skipped.
    return [l for l in prose if not l.startswith("|") and not l.startswith("Nr |")]


def test_no_dashes_as_punctuation_in_prose():
    # Inline code spans hold command flags such as "-B", which are not punctuation.
    for line in prose_lines():
        assert not DASHES.search(re.sub(r"`[^`]*`", "", line)), line


def test_no_forbidden_terms():
    body = text().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in body, term


FENCE = re.compile(r"```.*?```", re.DOTALL)
TESTLAUF_HEADING = "## Testlauf"


def without_testlauf_fences(body=None):
    # Jeder eingezäunte Block im Abschnitt Testlauf ist ausgenommen, denn eingefügte pytest Ausgabe
    # kann einen Preis aus einer fehlgeschlagenen Prüfung zitieren. Der Rest der Datei wird geprüft.
    body = text() if body is None else body
    start = body.index(TESTLAUF_HEADING)
    end = body.find("\n## ", start + len(TESTLAUF_HEADING))
    end = len(body) if end == -1 else end
    return body[:start] + FENCE.sub("", body[start:end]) + body[end:]


def test_no_prices():
    assert not PRICE.search(without_testlauf_fences())


def test_testlauf_fences_exempt_from_price_scan():
    fenced = "## Testlauf\n\n```\nAusgabe: 15 EUR\n```\n"
    prose_only = "## Testlauf\n\nDer Betrag ist 15 EUR.\n"
    assert not PRICE.search(without_testlauf_fences(fenced))
    assert PRICE.search(without_testlauf_fences(prose_only))


SKELETON_TEST = "tests/test_m3_m4_review_skeleton.py"
PRUEFZEILEN_TEST = "tests/test_m3_m4_review_pruefzeilen.py"
SKELETON_CMD = f"python3 -B -m pytest -p no:cacheprovider {SKELETON_TEST}"
PRUEFZEILEN_CMD = f"python3 -B -m pytest -p no:cacheprovider {PRUEFZEILEN_TEST}"
IGNORED_PHRASES = ["ignoriert", "ignorierte", "ignorierten", "ignorierter", "__pycache__", ".pyc"]


def test_both_test_files_exist():
    # c2: existence is confirmed by reading only, the git index was not checked.
    assert (ROOT / SKELETON_TEST).exists()
    assert (ROOT / PRUEFZEILEN_TEST).exists()


def test_testlauf_has_one_shell_sentence_naming_both_commands():
    # Der Inhalt der eingefügten Vorher und Nachher Blöcke prüft vorher_nachher_problems in der
    # Testdatei Testlauf. Hier wird nur geprüft, dass beide Befehle genannt sind.
    sec = section("Testlauf")
    assert SKELETON_CMD in sec
    assert PRUEFZEILEN_CMD in sec
    if "Status: nicht ausgeführt" in sec:
        # Ein solcher Satz ist nicht verlangt. Wird einer geschrieben, solange der Status offen ist, nennt er beide Befehle.
        shell_lines = [l for l in sec.splitlines() if "Die Shell lief nicht" in l]
        assert len(shell_lines) <= 1
        for line in shell_lines:
            assert SKELETON_CMD in line
            assert PRUEFZEILEN_CMD in line


# Nur eine Zeile, die D335 mit einer Anzahl .pyc Dateien belegt, darf die .pyc Dateien nennen.
PYC_COUNT_LINE = re.compile(r"D335\b.*\b\d+ \.pyc")


def test_testlauf_claims_nothing_about_ignored_files_or_pycache():
    # Nur Prosa im Abschnitt Testlauf zählt, eingezäunte Blöcke werden übersprungen.
    for line in FENCE.sub("", section("Testlauf")).splitlines():
        counted = PYC_COUNT_LINE.search(line)
        for phrase in IGNORED_PHRASES:
            if counted and phrase in (".pyc", "__pycache__"):
                continue
            assert phrase not in line.lower(), (phrase, line)


def test_git_index_not_checked_is_stated_without_claiming_a_git_result():
    assert "Der Git Index ist nicht geprüft" in text()
    assert "getrackt" not in text().lower()
