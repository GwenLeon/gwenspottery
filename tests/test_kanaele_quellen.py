"""Prüft MARKETING/research/kanaele_quellen.md (Aufgabe req-m6-kanal-quellen).

c1: jeder Kanal hat eine Zeile mit Kosten, Aufwand, Reichweite, Messgröße
und Quelle (URL mit Abrufdatum) oder dem Vermerk unverified.
c2: mindestens drei Hamburger Termine mit Datum, Standgebühr und Quelle,
oder der ausdrückliche Satz, dass keine Standgebühr gefunden wurde.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "MARKETING" / "research" / "kanaele_quellen.md"

CHANNELS = [
    "Instagram organisch",
    "Instagram Anzeige",
    "Google Business Profil",
    "Lokale Märkte",
    "Cafés und Läden",
    "Lokale Presse",
    "Newsletter",
    "TikTok",
    "Pinterest",
]
# Nur geöffnete Seiten zählen als Quelle: URL plus Abrufdatum.
SOURCE_RE = re.compile(r"https?://\S+ \(abgerufen \d{2}\.\d{2}\.\d{4}\)")
EFFORT_RE = re.compile(r"Einschätzung, unverified: ca\. \d|Kein Aufwand, .+schätze ich nichts")
DATE_RE = re.compile(r"\d{1,2}\.(?:\d{2}\.\d{4}| (?:und|bis) \d{1,2}\.)|\d{1,2}\. \w+ 20\d{2}")
NO_FEE_SENTENCE = "Für keinen dieser Hamburger Termine habe ich eine veröffentlichte Standgebühr gefunden."
ALLOWED_AMOUNTS = {"30"}  # Monatsgrenze ad_spend, keine Produktbeträge
PRICE_RE = re.compile(r"(\d+(?:[.,]\d+)?)\s*(?:€|EUR)")
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "rabatt",
    "prozent", "gutschein", "angebot", "adresse", "straße", "strasse",
    "olivgrün", "liefer", "preis", "reduziert",
]


def read_doc():
    return DOC.read_text(encoding="utf-8")


def section(text, prefix):
    match = re.search(rf"^## {re.escape(prefix)}[^\n]*$(.*?)(?=^## |\Z)", text, flags=re.M | re.S)
    assert match, f"Abschnitt fehlt: {prefix}"
    return match.group(1)


def rows(block):
    out = []
    for line in block.splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            continue
        out.append([c.strip() for c in line.strip()[1:-1].split("|")])
    return out[1:]  # Kopfzeile weg


def assert_channels(text):
    table = rows(section(text, "1. Kanäle"))
    for name in CHANNELS:
        hits = [r for r in table if r[0].startswith(name)]
        assert len(hits) == 1, f"Kanal fehlt oder doppelt: {name}"
        cells = hits[0]
        assert len(cells) == 6, f"Zeile braucht sechs Spalten: {name}"
        assert all(c for c in cells[:5]), f"Leere Zelle: {name}"
        assert EFFORT_RE.search(cells[2]), f"Aufwand ohne Einschätzung: {name}"
        source = cells[5]
        if source:
            assert SOURCE_RE.search(source), f"Quelle ohne URL und Abrufdatum: {name}"
        else:
            assert "unverified" in " ".join(cells[1:5]), f"Ohne Quelle fehlt unverified: {name}"


def assert_markets(text):
    block = section(text, "2. Märkte")
    table = rows(block)
    good = [
        r for r in table
        if len(r) == 5 and DATE_RE.search(r[0]) and r[3] and SOURCE_RE.search(r[4])
    ]
    assert len(good) >= 3, "Weniger als drei Termine mit Datum, Standgebühr und Quelle"
    fee_found = any(re.search(r"\d", r[3]) and "EUR" in r[3] for r in good)
    assert fee_found or NO_FEE_SENTENCE in block, "Weder Standgebühr noch Satz ohne Fund"


def assert_no_dashes(text):
    assert not re.search("[—–]", text), "Gedankenstrich gefunden"
    for number, line in enumerate(text.splitlines(), 1):
        body = line.lstrip()
        if body.startswith("- ") or body.startswith("|---"):
            body = body[2:] if body.startswith("- ") else ""
        words = [w for w in body.split() if "/" not in w and "@" not in w]
        joined = " ".join(words)
        assert not re.search(r"(?<=\w)-(?=\w)", joined), f"Bindestrich in Zeile {number}"
        assert not re.search(r"(?:^|\s)-(?=\s|$)", joined), f"Gedankenstrich in Zeile {number}"


def test_channels_complete():
    assert_channels(read_doc())


def test_channel_without_source_fails():
    text = read_doc()
    broken = text.replace(
        "(abgerufen 08.12.2026) |\n| Instagram Anzeige",
        "Suchauszug, nicht geöffnet |\n| Instagram Anzeige",
        1,
    )
    assert broken != text
    with pytest.raises(AssertionError, match="Quelle ohne URL"):
        assert_channels(broken)


def test_missing_channel_fails():
    text = read_doc()
    broken = "\n".join(l for l in text.splitlines() if not l.startswith("| TikTok"))
    with pytest.raises(AssertionError, match="TikTok"):
        assert_channels(broken)


def test_effort_estimate_required():
    text = read_doc()
    broken = text.replace("Einschätzung, unverified: ca. 3 Stunden für zwei", "unverified für zwei", 1)
    assert broken != text
    with pytest.raises(AssertionError, match="Aufwand"):
        assert_channels(broken)


def test_markets_c2():
    assert_markets(read_doc())


def test_markets_without_sentence_fails():
    text = read_doc()
    broken = text.replace(NO_FEE_SENTENCE, "", 1)
    assert broken != text
    with pytest.raises(AssertionError, match="Standgebühr"):
        assert_markets(broken)


def test_no_dashes():
    assert_no_dashes(read_doc())
    with pytest.raises(AssertionError, match="Bindestrich"):
        assert_no_dashes("Ein Pop-up Markt")


def test_amounts_and_terms():
    text = read_doc()
    found = {m.group(1) for m in PRICE_RE.finditer(text)}
    assert found <= ALLOWED_AMOUNTS, f"Betrag nicht erlaubt: {found - ALLOWED_AMOUNTS}"
    lowered = text.lower()
    hits = [t for t in FORBIDDEN_TERMS if t in lowered]
    assert not hits, f"Verbotener Begriff: {hits}"
