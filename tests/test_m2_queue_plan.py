import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "MARKETING" / "drafts" / "m2_queue_plan.md"
CALENDAR = ROOT / "MARKETING" / "drafts" / "m2_calendar.md"

# Source: copied from tests/test_m2_calendar.py (FORBIDDEN_TERMS).
# constraints.yaml is not in the worktree, so this list stands in for it.
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "liefer", "preis",
]

STATUSES = {"Entwurf", "wartet auf Foto", "wartet auf Freigabe", "freigegeben"}
TABLE_DELIMITER = re.compile(r"^\|(\s*:?-+:?\s*\|)+\s*$")


def text():
    return DRAFT.read_text(encoding="utf-8")


def prose():
    # Markdown table delimiter rows ("|---|---|") are syntax, not punctuation.
    return "\n".join(line for line in text().splitlines() if not TABLE_DELIMITER.match(line))


def rows():
    out = []
    for line in text().splitlines():
        if line.startswith("| ") and re.match(r"^\| \d+ \|", line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            out.append(cells)
    return out


def calendar_shots():
    return dict(re.findall(r"Slot (\d+)\. .*?Shot: (S\d)", CALENDAR.read_text(encoding="utf-8")))


def test_file_is_utf8():
    text()


def test_metricool_mentioned():
    assert "Metricool" in text()


def test_twelve_slots_in_table_with_status():
    table = rows()
    assert [int(r[0]) for r in table] == list(range(1, 13))
    assert all(r[-1] in STATUSES for r in table)


def test_status_column_is_header_named_status():
    header = [line for line in text().splitlines() if line.startswith("| Slot |")]
    assert len(header) == 1
    assert header[0].strip().strip("|").split("|")[-1].strip() == "Status"


def test_one_shot_code_per_slot_matching_calendar():
    table = rows()
    shot_col = [r[4] for r in table]
    assert all(re.fullmatch(r"S[1-7]", s) for s in shot_col)
    calendar = calendar_shots()
    for r in table:
        assert calendar[r[0]] == r[4], r[0]


def test_file_names_follow_pattern():
    pattern = re.compile(r"m2_slot\d{2}_w[1-4]_(reel|foto|story|carousel)_s[1-7](_\d{2})?\.(mp4|jpg)")
    for r in rows():
        assert pattern.fullmatch(r[5]), r[5]


def test_gate_sentence_present():
    assert "Nichts wird live geplant, solange keine beantwortete Freigabekarte vorliegt." in text()
    assert "to be assigned" in text()


def test_exactly_one_owner_card():
    assert text().count("## Owner Karte") == 1
    card = text().split("## Owner Karte")[1].split("## ")[0]
    assert "Metricool" in card
    assert "Business Konto" in card
    assert "unverified" in card


def test_measurement_section_present():
    body = text().split("## Messung")[1].split("## ")[0]
    for word in ["Speicherungen", "Geteilte", "Antworten", "einmal pro Woche", "Tracking Pixel"]:
        assert word in body, word


def test_no_forbidden_terms():
    lowered = text().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in lowered, term


def test_no_dashes_as_punctuation():
    for dash in ["-", "–", "—"]:
        assert dash not in prose(), repr(dash)


def test_only_allowed_prices():
    assert re.findall(r"\d+\s*(?:EUR|€)", text()) == []


def test_no_code_blocks_or_login_steps():
    body = text()
    assert "```" not in body
    for word in ["passwort", "password", "login", "token"]:
        assert word not in body.lower(), word


def test_rule_check_lists_all_rules_as_unverified():
    check = text().split("## Prüfung der Regeln")[1]
    for rule in [
        "no_private_address", "delivery_hamburg_only", "fixed_prices",
        "no_platform_automation", "external_publish", "ad_spend", "brand_voice",
    ]:
        line = [l for l in check.splitlines() if l.startswith(rule + ":") or f". {rule}:" in l]
        assert line and "unverified" in line[0], rule
    assert "tests/test_m2_calendar.py" in check
