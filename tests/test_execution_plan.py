"""Checks for MARKETING/EXECUTION_PLAN.md (Task req-execution-plan).

Acceptance c1: weekly plan with dates, a table "Agent macht" gegen "Gwen macht",
and the condition "9 Beiträge live" before the first mention of the ad.
The rule checks read the plan text itself, so they fail if a rule is broken.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "MARKETING" / "EXECUTION_PLAN.md"
CONDITION = "9 Beiträge live"
TABLE_SEPARATOR = re.compile(r"^\s*\|?[\s:|\-]+\|?\s*$")


def _text():
    return PLAN.read_text(encoding="utf-8")


def _section(text, num):
    pattern = re.compile(rf"^## {num}\. .*?$(.*?)(?=^## |\Z)", re.M | re.S)
    match = pattern.search(text)
    assert match, f"Abschnitt {num} fehlt"
    return match.group(1)


def _step_rows(text):
    """Map step id (S1, S2, ...) to its cells in section 5."""
    rows = {}
    for line in _section(text, 5).splitlines():
        if line.startswith("| S"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows[cells[0]] = cells
    return rows


def test_plan_exists():
    assert PLAN.is_file()


# --- acceptance c1 ---------------------------------------------------------

def test_weekly_plan_has_dates_for_all_slots():
    dates = re.findall(r"\b\d{2}\.\d{2}\.20\d{2}\b", _section(_text(), 2))
    assert len(set(dates)) >= 12


def test_table_has_agent_macht_and_gwen_macht_columns():
    header_rows = [
        line for line in _text().splitlines()
        if line.startswith("|") and "Agent macht" in line and "Gwen macht" in line
    ]
    assert header_rows, "Tabelle mit 'Agent macht' und 'Gwen macht' fehlt"


def test_condition_9_beitraege_live_is_named_in_weekly_plan():
    assert CONDITION in _section(_text(), 2)


def test_condition_comes_before_first_ad_mention():
    text = _text()
    cond = text.find(CONDITION)
    assert cond != -1
    first_ad = re.search(r"anzeige", text, re.I)
    assert first_ad is not None
    assert first_ad.start() > cond, "Die Bedingung muss vor der ersten Anzeige stehen"


# --- Human Gate and owner cards --------------------------------------------

def test_human_gate_sentence_is_plain_and_explicit():
    assert "Ich plane und bereite vor. Veröffentlichen, schalten und senden tue ich nie." in _section(_text(), 1)


def test_human_gate_points_to_owner_cards_section():
    assert "Abschnitt 5" in _section(_text(), 1)


def test_every_step_has_owner_card_or_input():
    text = _text()
    used = set(re.findall(r"\bS\d+\b", _section(text, 2) + _section(text, 3) + _section(text, 4)))
    rows = _step_rows(text)
    assert used, "keine Schritt IDs in den Abschnitten 2 bis 4"
    for step in sorted(used, key=lambda s: int(s[1:])):
        assert step in rows, f"{step} fehlt in Abschnitt 5"
        assert len(rows[step]) == 4, f"{step} hat nicht vier Spalten"
        card, status = rows[step][1], rows[step][3]
        assert card, f"{step} hat keine Owner Karte oder Eingabe"
        assert status, f"{step} hat keinen Status"


def test_cfo_budget_route_is_in_owner_cards():
    row = _step_rows(_text()).get("S10")
    assert row is not None
    joined = " ".join(row)
    assert "CFO Agent" in joined
    assert "10 EUR" in joined
    assert "CLAUDE.md" in joined


def test_owner_card_paths_exist():
    paths = re.findall(r"`(MARKETING/[^`]+)`", _text())
    assert paths
    missing = [p for p in paths if not (ROOT / p).exists()]
    assert not missing, f"Pfade existieren nicht: {missing}"


def test_open_questions_section_exists():
    assert "## 6. Offene Fragen" in _text()


# --- rule checks on the text itself ----------------------------------------

def test_brand_voice_no_dashes_as_punctuation():
    offenders = []
    for line in _text().splitlines():
        if TABLE_SEPARATOR.match(line):
            continue
        if re.search(r"[-–—]", line):
            offenders.append(line)
    assert not offenders, f"Bindestrich oder Gedankenstrich gefunden: {offenders}"


def test_brand_voice_uses_ich_form():
    assert re.search(r"\bIch\b", _text())


def test_fixed_prices_only_350_15_20_and_budget():
    for line in _text().splitlines():
        for amount in re.findall(r"(\d+(?:,\d+)?)\s*EUR", line):
            if amount in {"350", "15", "20"}:
                continue
            assert amount == "10" and re.search(r"Budget|Werbung", line), (
                f"fixed_prices/ad_spend: unerlaubter Betrag {amount} EUR in: {line}"
            )


def test_fixed_prices_no_discount_wording():
    lowered = _text().lower()
    for term in ["rabatt", "reduz", "aktion", "angebot", "gutschein", "prozent", "%", "sale"]:
        assert term not in lowered, f"fixed_prices: verbotenes Wort {term!r}"


def test_no_shipping_or_marketplace_wording():
    pattern = r"\b(Etsy|Shop|Pinterest|Versand|versend\w*|Paket|Porto)\b"
    assert not re.search(pattern, _text(), re.I)


def test_no_private_address():
    assert not re.search(
        r"\d+\s*\w*\s*(Straße|Strasse|Str\.|Weg|Allee|Gasse|Platz)\b", _text()
    )


def test_delivery_only_in_person_in_hamburg():
    text = _text()
    if re.search(r"\bgeliefert\b", text):
        assert "persönlich geliefert in Hamburg" in text


def test_no_platform_automation_wording():
    text = _text()
    assert "offizielle Werkzeuge" in text
    assert "keine automatischen Veröffentlichungen" in text


def test_external_publish_stays_with_gwen():
    assert "Gwen veröffentlicht jeden Beitrag selbst" in _text()


def test_ad_spend_is_paused_and_capped_at_10_eur():
    text = _text()
    assert "pausiert" in text
    assert "10 EUR" in text
