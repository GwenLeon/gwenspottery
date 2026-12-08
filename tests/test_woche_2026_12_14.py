"""Checks for MARKETING/drafts/woche_2026_12_14.md (acceptance c1, c2 and the reviewer fix list)."""
import re
from datetime import date
from pathlib import Path

DRAFT = Path(__file__).resolve().parents[1] / "MARKETING" / "drafts" / "woche_2026_12_14.md"
ALLOWED_PRICES = {"350", "15", "20"}
BANNED_WORDS = ["versand", "shop", "etsy", "pinterest", "rabatt", "angebot", "aktion", "herbst"]
HASHTAG_POOL = {
    "#handgemachtekeramik", "#keramikhamburg", "#töpfereihamburg", "#handgetöpfert",
    "#steinzeug", "#geschirrhandgemacht", "#slowliving", "#nordseeliebe",
}


def _text():
    return DRAFT.read_text(encoding="utf-8")


def _sections():
    """Split the file into (heading, body) pairs for each '## ' section."""
    parts = re.split(r"^## ", _text(), flags=re.MULTILINE)
    return [(p.splitlines()[0], "\n".join(p.splitlines()[1:])) for p in parts[1:]]


def _field(body, label):
    m = re.search(rf"^{label}:\s*(.+)$", body, flags=re.MULTILINE)
    return m.group(1).strip() if m else None


def _dates_in_range(heading):
    m = re.search(r"(\d{2})\.(\d{2})\.(\d{4})", heading)
    assert m, f"no date in heading: {heading}"
    d = date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    return date(2026, 12, 14) <= d <= date(2026, 12, 20)


def test_c1_counts_and_fields():
    sections = _sections()
    feeds = [s for s in sections if s[0].startswith("Feed ")]
    stories = [s for s in sections if s[0].startswith("Story ")]
    google = [s for s in sections if s[0].startswith("Google Beitrag")]
    assert len(feeds) == 3, "exactly three Feed entries"
    assert len(stories) >= 2, "at least two Stories"
    assert len(google) == 1, "exactly one Google post"
    for heading, body in feeds + stories + google:
        assert _dates_in_range(heading), heading
        assert re.search(r"\d{2}:\d{2} Uhr", heading), f"no time in {heading}"
        assert _field(body, "Bildunterschrift"), f"no caption in {heading}"
        assert _field(body, "Alt Text"), f"no alt text in {heading}"
        foto = _field(body, "Foto")
        assert foto and (foto.startswith("keramik-") or "[PLATZHALTER: Gwen" in foto), heading


def test_c2_hashtags_per_feed_entry():
    for heading, body in _sections():
        if not heading.startswith("Feed "):
            continue
        tags = re.findall(r"#\S+", _field(body, "Hashtags") or "")
        assert 5 <= len(tags) <= 8, heading
        assert set(tags) <= HASHTAG_POOL, f"hashtag outside Gwen's list in {heading}"


def test_c2_no_dashes_as_punctuation_in_texts():
    for line in _text().splitlines():
        if line.startswith("Foto:"):
            continue  # file names such as keramik-becher-schilfgruen.jpeg are not punctuation
        assert not re.search(r"[-–—]", line), f"dash in: {line}"


def test_c2_prices_only_allowed():
    prices = set(re.findall(r"(\d+(?:,\d+)?)\s*(?:EUR|€)", _text()))
    assert prices <= ALLOWED_PRICES, prices


def test_c2_banned_words_absent():
    lowered = _text().lower()
    for word in BANNED_WORDS:
        assert word not in lowered, word


def test_story_two_asks_for_message_about_cup():
    # Story 2 shows the two bowls (keramik-schalen-schilfgruen-leinen.jpeg), so the CTA names a bowl.
    body = dict(_sections())["Story 2: Do 17.12.2026, 12:30 Uhr: Glasur aus der Nähe"]
    assert "Schreib mir, welche Schale bei dir auf den Tisch kommt." in body
    assert "keramik-schalen-schilfgruen-leinen.jpeg" in body


def test_glasur_heading_renamed_in_overview_and_heading():
    text = _text()
    assert "Glasur aus der Nähe" in text
    assert "Glasur von nahe" not in text


def test_german_fixes_applied():
    text = _text()
    assert "Gwen dreht ein Reel von etwa 15 Sekunden" not in text
    assert "Das Reel und das Foto von dir am Tisch fehlen noch" not in text
    assert "die Google Beiträge folgen" not in text
    assert "der google beitrag folgt" in text.lower()


def test_gift_post_with_existing_photo_ends_with_message():
    feeds = [s for s in _sections() if s[0].startswith("Feed 3")]
    assert feeds, "Feed 3 missing"
    body = feeds[0][1]
    assert _field(body, "Foto") == "keramik-becher-schilfgruen.jpeg (Bilder/keramik-becher-schilfgruen.jpeg)"
    assert _field(body, "Bildunterschrift").endswith("Schreib mir, für wen der Becher sein soll, dann sage ich dir, welche Größe passt.")


def test_idee_11_stays_out_and_no_season_line():
    text = _text()
    assert "Idee 11" not in text
    assert "Einpacken" not in text
    assert "Herbst" not in text


def test_every_entry_ends_with_call_to_message():
    for heading, body in _sections():
        if heading.startswith("Notizen") or heading.startswith("Prüfung") or heading.startswith("Überblick"):
            continue
        caption = _field(body, "Bildunterschrift") or _field(body, "Text") or ""
        last_sentence = re.split(r"(?<=[.!?])\s+", caption.strip())[-1]
        assert "Schreib mir" in last_sentence, heading
