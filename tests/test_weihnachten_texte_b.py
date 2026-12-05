import os
import re

PATH = os.path.join(
    os.path.dirname(__file__), "..", "MARKETING", "drafts", "weihnachten_texte_b.md"
)


def _text():
    with open(PATH, encoding="utf8") as f:
        return f.read()


def _items(text):
    parts = re.split(r"^## ", text, flags=re.M)
    return [p for p in parts if re.match(r"\d+\. ", p)]


def test_no_dashes_or_forbidden_words():
    t = _text().lower()
    assert "–" not in t and "—" not in t
    assert "-" not in _text()
    assert "versand" not in t and "etsy" not in t


def test_every_post_has_caption_hashtags_alt_and_text():
    items = _items(_text())
    assert len(items) == 7
    for item in items:
        assert "**Bildunterschrift:**" in item
        assert "**Alt Text:**" in item
        assert "**Beitrag:**" in item
        tags = re.findall(r"#\w+", item.split("**Alt Text:**")[0])
        assert 5 <= len(tags) <= 8


def test_deadline_placeholder_and_prices_only():
    t = _text()
    assert "[DATUM]" in t
    prices = re.findall(r"(\d+)\s*EUR", t)
    assert set(prices) <= {"350", "15", "20"}
