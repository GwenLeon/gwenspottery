import re
from pathlib import Path

# Specification for the Prüfzeilen section of MARKETING/drafts/M3_M4_REVIEW.md
# (task m3-m4-rv-fin-a2-pruefzeilen-scope). c3 (git status) is checked by the runner, not here.

ROOT = Path(__file__).resolve().parent.parent
REVIEW = ROOT / "MARKETING" / "drafts" / "M3_M4_REVIEW.md"

RULE_IDS = [
    "no_private_address",
    "delivery_hamburg_only",
    "fixed_prices",
    "no_platform_automation",
    "external_publish",
    "ad_spend",
    "brand_voice",
]
FILES = ["m3_anzeige.md", "m4_antworten.md", "m4_bewertungsanfrage.md"]
# The T8 line (:47) names 'Frage zu T8'. :52 is the single line the task asks for, :57 is the external_publish check in the draft.
SINGLE_LINES = [
    "m3_anzeige.md:9",
    "m4_antworten.md:47",
    "m4_bewertungsanfrage.md:52",
    "m4_bewertungsanfrage.md:57",
]
# Words the constraints.yaml patterns search for (owner direction): not even to deny them.
TRIGGER_WORDS = re.compile(
    r"günstig|rabatt|reduziert|versand|etsy|shop|pinterest|preis", re.IGNORECASE
)
DASHES = re.compile(r"[-–—]")
TABLE_SEPARATOR = re.compile(r"^\|?(\s*:?-+:?\s*\|)+\s*$")
PASSED_CLAIM = re.compile(r"\b(bestanden|passed|erfüllt)\b", re.IGNORECASE)


def text():
    return REVIEW.read_text(encoding="utf-8")


def section(name):
    body = text()
    start = body.index(f"## {name}")
    rest = body[start + len(f"## {name}"):]
    end = rest.find("\n## ")
    return rest if end == -1 else rest[:end]


def pruef_lines():
    return [l.strip() for l in section("Prüfzeilen").splitlines() if l.strip()]


def test_section_notes_that_it_was_rebuilt():
    assert "neu aufgebaut" in section("Prüfzeilen")


def test_no_dash_as_marker_or_punctuation_except_table_separator():
    for line in pruef_lines():
        if TABLE_SEPARATOR.match(line):
            continue
        assert not DASHES.search(line), line


def matching_rule_lines(rule, name):
    return [l for l in pruef_lines() if l.startswith(f"{rule}: {name},")]


def test_21_rule_lines_one_per_rule_and_file():
    rule_lines = [l for l in pruef_lines() if l.split(":", 1)[0] in RULE_IDS]
    assert len(rule_lines) == 21
    for rule in RULE_IDS:
        for name in FILES:
            lines = [l for l in rule_lines if l.startswith(f"{rule}: {name},")]
            assert len(lines) == 1, (rule, name)
            finding = lines[0][len(f"{rule}: {name},"):]
            assert finding.strip(), lines[0]


def test_rule_line_citations_exist_in_the_named_draft():
    drafts = ROOT / "MARKETING" / "drafts"
    rule_lines = [l for l in pruef_lines() if l.split(":", 1)[0] in RULE_IDS]
    for line in rule_lines:
        name = line.split(": ", 1)[1].split(",", 1)[0]
        draft_lines = (drafts / name).read_text(encoding="utf-8").splitlines()
        for num in re.findall(r"Zeile (\d+)", line):
            assert 1 <= int(num) <= len(draft_lines), line
            assert draft_lines[int(num) - 1].strip(), line
        for other, num in re.findall(r"(\S+\.md):(\d+)", line):
            other_lines = (drafts / other).read_text(encoding="utf-8").splitlines()
            assert 1 <= int(num) <= len(other_lines), line
            assert other_lines[int(num) - 1].strip(), line


def test_rule_lines_have_a_finding():
    for rule in RULE_IDS:
        for name in FILES:
            lines = matching_rule_lines(rule, name)
            assert len(lines) == 1, (rule, name)
            finding = lines[0].split(f"{name},", 1)[1]
            assert finding.strip(), lines[0]


def test_single_lines_have_their_own_line_with_evidence():
    for ref in SINGLE_LINES:
        assert sum(1 for l in pruef_lines() if l.startswith(f"{ref}:")) == 1, ref
    line = next(l for l in pruef_lines() if l.startswith("m4_antworten.md:47:"))
    assert "fixed_prices" in line
    evidence = line[len("m4_antworten.md:47:"):]
    # The evidence must be a real path:line reference, not only the prefix.
    assert re.search(r"m4_antworten\.md:\d+", evidence), line
    assert "m4_antworten.md:47" in evidence, line
    assert line.startswith("m4_antworten.md:47: fixed_prices, Frage zu T8"), line
    # No amount in the finding line itself, and not the heading word of T8.
    assert "EUR" not in line
    assert not re.search(r"\b(350|15|20)\b", line), line
    assert "günstiger" not in line.lower()


def test_t8_line_names_frage_zu_t8():
    line = next(l for l in pruef_lines() if l.startswith("m4_antworten.md:47:"))
    assert "Frage zu T8" in line


def test_pruefzeilen_count_sentence_is_present():
    assert "Prüfzeilen Zählung: HEAD 7, jetzt 21." in pruef_lines()


def test_m4_bewertungsanfrage_block_is_pinned_in_pruefzeilen():
    lines = [l for l in pruef_lines() if l.startswith("Datei m4_bewertungsanfrage.md:")]
    assert len(lines) == 1
    assert "Die Prüfungen 1 bis 10 in m4_bewertungsanfrage.md (Zeilen 51 bis 60) sind Angaben des Entwurfs" in lines[0]


def test_c1_to_c4_are_not_run_and_left_to_runner():
    for crit in ["c1", "c2", "c3", "c4"]:
        matches = [l for l in pruef_lines() if l.startswith(f"{crit}:")]
        assert matches == [f"{crit}: nicht ausgeführt, Runner prüft"], crit


def test_pytest_run_is_marked_not_run():
    assert any(l.startswith("Pytest Lauf: nicht ausgeführt") for l in pruef_lines())


def test_nothing_claims_that_c1_to_c4_passed():
    for line in pruef_lines():
        if re.search(r"\bc[1234]\b", line):
            assert not PASSED_CLAIM.search(line), line


def test_section_has_no_trigger_word_claims():
    for line in pruef_lines():
        assert not TRIGGER_WORDS.search(line), line


OK_STATUS = re.compile(r"\bok\b")
AMOUNT_FORMS = re.compile(r"\b(350|15|20)\s*EUR\b|\b(350|15|20)\s+Euro\b")


def test_pruefzeilen_has_no_ok_status():
    # c1: every rule line is 'nicht geprüft' or 'Befund', never 'ok' until a human has checked it.
    for line in section("Prüfzeilen").splitlines():
        assert not OK_STATUS.search(line), line


def test_pruefzeilen_has_no_amounts():
    # c1: prices are the owner's decision, so the section names only 'veröffentlichte Beträge'.
    # Bare 15 and 20 stay allowed, because 'Zeile 15' and 'Zeile 20' are legitimate citations.
    assert "EUR" not in section("Prüfzeilen")
    for line in pruef_lines():
        assert not re.search(r"\b350\b", line), line
        assert not AMOUNT_FORMS.search(line), line


def test_m3_fixed_prices_names_published_amount():
    # c2: the m3 fixed_prices line carries the status 'nicht geprüft' and names the published amount.
    lines = [l for l in pruef_lines() if l.startswith("fixed_prices: m3_anzeige.md, nicht geprüft,")]
    assert len(lines) == 1, lines
    assert "der veröffentlichte Betrag" in lines[0], lines[0]


def befunde_rows():
    rows = []
    for line in section("Befunde").splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) >= 3 and cells[1] in RULE_IDS:
            rows.append(line.strip())
    return rows


def test_befunde_m4_statuses_match_pruefzeilen():
    # c3 and c4: the Befunde rows agree with the Prüfzeilen statuses. Row 3 keeps the open T8 finding.
    rows = befunde_rows()
    assert len(rows) == 7, rows
    for line in rows:
        rule = line.split("|")[1].strip()
        if rule == "fixed_prices":
            assert "Befund zu T8" in line, line
        else:
            assert line.endswith("nicht geprüft"), line
