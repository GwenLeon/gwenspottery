import re
from datetime import date, timedelta
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "MARKETING/research/weihnachten_social.md"
FORBIDDEN = ["versand", "etsy", "shop", "pinterest", "rabatt"]
KNOWN_PRICES = {"350", "15", "20"}
FACT_MARKERS = ["350 EUR", "15 EUR", "20 EUR", "in Hamburg"]


def text():
    return PATH.read_text(encoding="utf-8")


def tables():
    """Split the file into tables: each block of consecutive '|' lines."""
    blocks, cur = [], []
    for l in text().splitlines():
        if l.startswith("|"):
            cur.append([c.strip() for c in l.strip().strip("|").split("|")])
        elif cur:
            blocks.append(cur)
            cur = []
    if cur:
        blocks.append(cur)
    return [(b[0], b[2:]) for b in blocks]


def table_by_header(first):
    for header, body in tables():
        if header[0] == first:
            return header, body
    raise AssertionError(f"no table with first column {first!r}")


def rows():
    """The original xmas-rs-a-table table is the first table in the file."""
    return tables()[0]


def test_table_columns():
    header, body = rows()
    assert header[:3] == ["Aussage", "Quelle", "Status"]
    assert 9 <= len(body) <= 11
    assert all(len(r) == len(header) for r in body)


def test_empfehlung_column():
    header, body = rows()
    assert header == ["Aussage", "Quelle", "Status", "Empfehlung für Gwen"]
    with_fact = 0
    for r in body:
        assert len(r) == 4, r
        emp = r[3]
        assert emp, r[0]
        low = emp.lower()
        if "bestelltermin" in r[0].lower():
            # open question to Gwen, no invented date for the last delivery day
            assert "offene frage an gwen" in low and "?" in emp, emp
            assert "hamburg" in low and "selbst fest" in low, emp
            assert not re.search(r"\b(1[5-9]|2[0-3])\.12\.", emp), emp
        # exactly one recommendation: one draft marker per cell
        assert low.count("entwurf") == 1, emp
        if any(m in emp for m in FACT_MARKERS):
            with_fact += 1
    assert with_fact >= 3, with_fact


def test_only_known_prices():
    t = text()
    found = re.findall(r"(\d+(?:[.,]\d+)?)\s*(?:EUR|€|Euro)\b", t) + re.findall(
        r"(?:EUR|€)\s*(\d+(?:[.,]\d+)?)", t
    )
    assert found
    assert set(found) <= KNOWN_PRICES, set(found) - KNOWN_PRICES
    assert KNOWN_PRICES <= set(found)
    assert "%" not in t


def test_bestelltermin_row():
    _, body = rows()
    assert any("bestelltermin" in r[0].lower() for r in body)


def test_forbidden_words():
    low = text().lower()
    for w in FORBIDDEN:
        assert w not in low, w
    no_urls = re.sub(r"https?://\S+", "", low)
    no_table_sep = "\n".join(l for l in no_urls.splitlines() if not re.fullmatch(r"\|[-| ]+\|", l.strip()))
    for ch in "-–—":
        assert ch not in no_table_sep, repr(ch)


def test_verified_rows_have_url_and_date():
    _, body = rows()
    for aussage, quelle, status, *_ in body:
        assert status in ("verifiziert", "unverified"), status
        if status == "verifiziert":
            assert re.search(r"https://\S+", quelle)
            assert re.search(r"\d{2}\.\d{2}\.\d{4}", quelle)
        else:
            assert quelle == ""


def test_hashtags_min_8():
    header, body = table_by_header("Hashtag")
    assert header == ["Hashtag", "Quelle", "Status"]
    tags = {r[0].lower() for r in body if re.fullmatch(r"#\w+", r[0])}
    assert len(tags) >= 8, tags
    for tag, quelle, status in body:
        assert status in ("verifiziert", "unverified"), status
        if status == "verifiziert":
            assert re.search(r"https://\S+", quelle) and "04.12.2026" in quelle
        else:
            assert quelle == ""


def _advent_sundays(year):
    christmas = date(year, 12, 25)
    last = christmas - timedelta(days=(christmas.weekday() + 1) % 7 or 7)
    return [last - timedelta(weeks=k) for k in (3, 2, 1, 0)]


WEEKDAYS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]


def test_december_dates_min_4():
    header, body = table_by_header("Datum")
    assert header == ["Datum", "Anlass", "Quelle", "Status"]
    assert _advent_sundays(2026) == [
        date(2026, 11, 29), date(2026, 12, 6), date(2026, 12, 13), date(2026, 12, 20)
    ]
    a1, a2, a3, a4 = _advent_sundays(2026)
    expected = {
        a1: "1. Advent",
        a2: "2. Advent",
        a3: "3. Advent",
        a4: "4. Advent",
        date(2026, 12, 24): "Heiligabend",
        date(2026, 12, 25): "1. Weihnachtstag",
        date(2026, 12, 26): "2. Weihnachtstag",
    }
    seen = []
    for datum, anlass, quelle, status in body:
        if status == "berechnet":
            m = re.fullmatch(r"(\d{2})\.(\d{2})\.(\d{4})", datum)
            assert m, datum
            d = date(int(m[3]), int(m[2]), int(m[1]))
            assert quelle == "berechnet, siehe Test"
            assert d in expected, d
            assert expected[d] in anlass
            assert WEEKDAYS[d.weekday()] in anlass, (d, anlass)
            if d == date(2026, 12, 6):
                assert "Nikolaus" in anlass
            seen.append(d)
        elif status == "verifiziert":
            assert re.search(r"https://\S+", quelle) and "04.12.2026" in quelle
        else:
            assert status == "unverified" and quelle == "", (datum, status)
    assert len(seen) == len(set(seen)), "duplicate date rows"
    assert set(seen) == set(expected)
    december_rows = {d for d in seen if d.month == 12}
    assert len(december_rows) >= 4
    assert any(r[0].startswith("27.12.2026") and "zwischen den jahren" in r[1].lower() for r in body)
