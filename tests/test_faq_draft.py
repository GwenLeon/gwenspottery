import re
from pathlib import Path

FAQ = Path(__file__).resolve().parent.parent / "MARKETING" / "drafts" / "faq.md"

FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "die preise sind fest", "intern",
]

ALLOWED_PRICES = {"350", "15", "20"}


def text():
    return FAQ.read_text(encoding="utf-8")


def test_six_to_eight_questions():
    questions = re.findall(r"^## .+\?$", text(), flags=re.M)
    assert 6 <= len(questions) <= 8


def test_no_forbidden_terms():
    lower = text().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in lower, term


def test_no_dashes_or_hyphens():
    for ch in "-‐‑‒–—―":
        assert ch not in text(), repr(ch)


def test_only_published_prices():
    prices = re.findall(r"(\d+)\s*(?:€|EUR|Euro)", text())
    assert prices
    assert set(prices) <= ALLOWED_PRICES


def test_set_contents_from_repo():
    t = text()
    assert "16 Teile" in t
    for item in ["4 große Teller", "4 kleine Teller", "4 Pasta Bowls", "4 Müslischüsseln"]:
        assert item in t


def test_enquiry_channels_and_hamburg_only():
    t = text()
    assert "Info@gwenspottery.de" in t
    assert "Instagram" in t
    assert "ruf mich an" in t
    assert "persönlich in Hamburg" in t
    assert "außerhalb" in t


def test_missing_facts_marked_offen():
    assert text().count("OFFEN: Gwen fragen") == 3
