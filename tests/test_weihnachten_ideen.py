import re
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "MARKETING/drafts/weihnachten_ideen.md"
FIELDS = ["**Format:**", "**Kernaussage:**", "**Material:**", "**Handlungsaufforderung:**", "**Hinweis:**"]
FORBIDDEN = [
    "versand", "etsy", "shop", "pinterest", "rabatt", "reduziert", "preis",
    "[termin", "termin offen", "bis weihnachten", "olivgrün", "straße", "adresse",
]
XMAS = ["weihnacht", "advent", "geschenk", "schenk", "winter", "festessen",
        "zwischen den jahren", "plätzchen", "punsch", "wichtel"]
CARE = ["backofen", "ofenfest", "gefrier", "frostfest", "handwäsche", "kratzfest",
        "bruchfest", "lebensmittelecht", "spülmaschinenfest"]


def text():
    return PATH.read_text(encoding="utf-8")


def ideas():
    parts = re.split(r"^## Idee \d+:", text(), flags=re.M)[1:]
    return [p.split("\n## ")[0] for p in parts]


def test_at_least_ten_ideas_with_all_fields():
    blocks = ideas()
    assert len(blocks) >= 10
    for b in blocks:
        for f in FIELDS:
            assert b.count(f) == 1, (f, b[:60])


def test_every_idea_has_christmas_or_winter_link():
    for b in ideas():
        low = b.lower()
        assert any(k in low for k in XMAS), b[:60]


def test_no_dashes_or_hyphens():
    t = text()
    assert "–" not in t and "—" not in t
    assert "-" not in t


def test_forbidden_words():
    low = text().lower()
    for w in FORBIDDEN:
        assert w not in low, w


def test_no_prices_or_dates():
    t = text()
    assert "€" not in t
    assert not re.search(r"\beur\b|\beuro\b", t, re.I)
    assert not re.search(r"\d+\.\s*(dezember|januar|november)", t, re.I)


def test_only_sourced_care_claim():
    low = text().lower()
    for w in CARE:
        assert w not in low, w
    assert low.count("spülmaschinen und mikrowellengeeignet") == 1
    claim = [b for b in ideas() if "mikrowellengeeignet" in b][0]
    assert "produkte.html:30" in claim


def test_place_and_voice():
    t = text()
    assert "Hamburg" in t and "Sylt" not in t
    assert "Schilfgrün" in t
    assert " euch " not in t and " ihr " not in t


def test_rule_note_and_trailing_newline():
    t = text()
    for rule in ["brand_voice", "fixed_prices", "delivery_hamburg_only", "no_private_address"]:
        assert f"{rule}: ok" in t
    assert t.endswith("\n")
