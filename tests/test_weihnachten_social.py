import re
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "MARKETING/research/weihnachten_social.md"
FORBIDDEN = ["versand", "etsy", "shop", "pinterest", "rabatt", "liefer"]


def text():
    return PATH.read_text(encoding="utf-8")


def rows():
    lines = [l for l in text().splitlines() if l.startswith("|")]
    cells = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
    return cells[0], [c for c in cells[2:]]


def test_table_columns():
    header, body = rows()
    assert header == ["Aussage", "Quelle", "Status"]
    assert 9 <= len(body) <= 11
    assert all(len(r) == 3 for r in body)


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
    for aussage, quelle, status in body:
        assert status in ("verifiziert", "unverified"), status
        if status == "verifiziert":
            assert re.search(r"https://\S+", quelle)
            assert re.search(r"\d{2}\.\d{2}\.\d{4}", quelle)
        else:
            assert quelle == ""
