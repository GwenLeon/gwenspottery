import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "MARKETING" / "drafts" / "m2_calendar.md"

FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "liefer", "preis",
]


def text():
    return DRAFT.read_text(encoding="utf-8")


def slots():
    return re.findall(r"^\d+\. Slot (\d+)\. (\w+)\. Format: ([^.]+)\..*?Shot: (S\d)", text(), flags=re.M)


def test_file_is_utf8():
    text()


def test_twelve_slots_three_per_week():
    assert len(slots()) == 12
    weeks = re.split(r"^## Woche (\d)$", text(), flags=re.M)
    counts = [len(re.findall(r"Slot \d+\.", weeks[i + 1])) for i in range(1, 8, 2)]
    assert counts == [3, 3, 3, 3]


def test_formats_are_mixed():
    formats = " ".join(s[2] for s in slots())
    for f in ["Reel", "Carousel", "Foto", "Story"]:
        assert f in formats, f


def test_measurement_section_present():
    assert "## Messung" in text()


def test_no_forbidden_terms_or_dashes():
    lowered = text().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in lowered, term
    for dash in ["-", "–", "—"]:
        assert dash not in text(), repr(dash)


def test_only_allowed_prices():
    prices = set(re.findall(r"(\d+)\s*(?:EUR|€)", text()))
    assert prices <= {"350", "15", "20"}


def test_slot_one_names_only_s3():
    row = next(line for line in text().splitlines() if line.startswith("1. Slot 1."))
    assert "S3" in row
    assert "S4" not in row


def test_rule_check_uses_ids_only():
    check = text().split("## Prüfung der Regeln")[1]
    assert "delivery_hamburg_only: ok" in check
    assert "fixed_prices: ok" in check
