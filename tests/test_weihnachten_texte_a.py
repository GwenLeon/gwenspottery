import os
import re

ROOT = os.path.join(os.path.dirname(__file__), "..")
PATH = os.path.join(ROOT, "MARKETING", "drafts", "weihnachten_texte_a.md")
RESEARCH = os.path.join(ROOT, "MARKETING", "research", "weihnachten_social.md")


def _text():
    with open(PATH, encoding="utf8") as f:
        return f.read()


def _research_hashtags():
    with open(RESEARCH, encoding="utf8") as f:
        return set(re.findall(r"^\| (#\S+) \|", f.read(), flags=re.M))


def _items(text):
    parts = re.split(r"^## ", text, flags=re.M)
    return [p for p in parts if re.match(r"\d+\. ", p)]


def _date(item):
    m = re.search(r"(\d{2})\.(\d{2})\.(?!\d)", item)
    return int(m.group(2)), int(m.group(1))  # (monat, tag)


def test_no_dashes_or_forbidden_words():
    text = _text()
    t = text.lower()
    assert "–" not in text and "—" not in text
    assert "-" not in text
    assert "versand" not in t and "etsy" not in t


def test_items_cover_feed_and_google_posts_between_0412_and_1712():
    items = _items(_text())
    assert len(items) == 5
    for item in items:
        assert (12, 4) <= _date(item) <= (12, 17)


def test_every_item_has_caption_hashtags_and_alt_text():
    allowed = _research_hashtags()
    assert allowed, "research file must list hashtags"
    for item in _items(_text()):
        assert "**Bildunterschrift:**" in item
        assert "**Alt Text:**" in item
        head, rest = item.split("**Hashtags:**", 1)
        tags = re.findall(r"#\S+", rest.split("**Alt Text:**")[0])
        assert 5 <= len(tags) <= 8
        assert set(tags) <= allowed
        alt = rest.split("**Alt Text:**", 1)[1]
        assert "geplant, nach foto prüfen" in alt.lower()


def test_no_placeholder_left_in_file():
    assert "[DATUM]" not in _text()


def test_prices_only_published_ones():
    prices = re.findall(r"(\d+)\s*EUR", _text())
    assert prices
    assert set(prices) <= {"350", "15", "20"}
