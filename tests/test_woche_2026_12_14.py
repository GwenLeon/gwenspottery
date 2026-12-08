"""Checks for MARKETING/drafts/woche_2026_12_14.md.

Acceptance criterion c1 (the only one the task defines): the draft has three Feed entries,
each with 5 to 8 hashtags, a date in 14.12. to 20.12.2026 and a time, plus one Google post
(test_c1_counts_and_fields). All other tests have descriptive names.

The rule patterns for shipping, Etsy, shop and address come from constraints.yaml. That file
is not in this worktree, so the patterns below are hard-coded and unverified. They are settled
by a copy of constraints.yaml in the worktree, after which the tests should read it instead.
"""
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
RULE_IDS = [
    "brand_voice", "fixed_prices", "delivery_hamburg_only", "no_private_address",
    "external_publish", "no_platform_automation", "ad_spend",
]
DASHES = "-‐‑‒–—−"
# File names such as keramik-becher-schilfgruen.jpeg are not punctuation. Only this token is exempt.
FILE_NAME_RE = re.compile(r"\S+\.(?:jpe?g|png|mp4|mov)\b", re.IGNORECASE)
# Price forms: "15 EUR", "€ 15", "15€", "15 Euro", "EUR 350", "25,50 €". Umlaut-aware word boundary.
_LETTER = "A-Za-zÄÖÜäöüß"
PRICE_RE = re.compile(
    rf"(?:€|(?<![{_LETTER}])(?:EUR|Euro)(?![{_LETTER}]))\s*(\d+(?:[.,]\d+)?)"
    rf"|(\d+(?:[.,]\d+)?)\s*(?:€|(?<![{_LETTER}])(?:EUR|Euro)(?![{_LETTER}]))",
    flags=re.IGNORECASE,
)
# Street word followed by a house number, and a Hamburg postal code (20000 to 22999).
STREET_RE = re.compile(
    r"\w*(?:straße|strasse|str\.|weg|platz|gasse|allee|ring|damm|chaussee)\s+\d+",
    flags=re.IGNORECASE,
)
POSTAL_RE = re.compile(r"\b2[0-2]\d{3}\b")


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


def _prices_in(text):
    return {a or b for a, b in PRICE_RE.findall(text)}


def _street_hits(text):
    return STREET_RE.findall(text) + POSTAL_RE.findall(text)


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


def test_feed_entries_have_5_to_8_hashtags_from_gwens_list():
    for heading, body in _sections():
        if not heading.startswith("Feed "):
            continue
        tags = re.findall(r"#\S+", _field(body, "Hashtags") or "")
        assert 5 <= len(tags) <= 8, heading
        assert set(tags) <= HASHTAG_POOL, f"hashtag outside Gwen's list in {heading}"


def test_no_dashes_or_hyphens_between_words():
    for line in _text().splitlines():
        prose = FILE_NAME_RE.sub("", line)
        assert not any(ch in prose for ch in DASHES), f"dash or hyphen in: {line}"


def test_prices_only_allowed():
    assert _prices_in(_text()) <= ALLOWED_PRICES, _prices_in(_text())


def test_price_check_catches_disallowed_forms():
    for bad in ["25 EUR", "€ 25", "EUR 25", "25 Euro", "25,50 €", "Das kostet 40 Euro."]:
        assert _prices_in(bad) - ALLOWED_PRICES, f"not caught: {bad}"


def test_price_check_accepts_allowed_forms():
    assert _prices_in("Set für vier 350 EUR, Becher 15 EUR, 20 EUR") == {"350", "15", "20"}
    assert _prices_in("€ 15 oder 15€ oder 20 €") == {"15", "20"}


def test_banned_words_absent():
    lowered = _text().lower()
    for word in BANNED_WORDS:
        assert word not in lowered, word


def test_no_street_address_in_draft():
    assert _street_hits(_text()) == []


def test_street_check_catches_address_forms_and_ignores_text():
    for bad in ["Kastanienweg 4", "Hauptstr. 12", "Bahnhofstraße 7", "Am Platz 2", "20095 Hamburg"]:
        assert _street_hits(bad), f"not caught: {bad}"
    for fine in ["Das Set für vier", "Das Set mit 16 Teilen kostet 350 EUR", "Hamburg, persönlich"]:
        assert not _street_hits(fine), f"false positive: {fine}"


def test_pruefung_names_each_rule_and_how_it_was_checked():
    pruefung = dict(_sections())["Prüfung"]
    verdicts = dict(
        line.split(": ", 1) for line in pruefung.splitlines() if ": " in line
    )
    for rule_id in RULE_IDS:
        assert rule_id in verdicts, f"no verdict for {rule_id}"
        verdict = verdicts[rule_id]
        assert verdict.startswith(("ok", "nicht betroffen")), verdict
        assert "Test:" in verdict or "manuell" in verdict, f"{rule_id} names no check: {verdict}"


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
        if heading.startswith(("Notizen", "Prüfung", "Überblick")):
            continue
        caption = _field(body, "Bildunterschrift") or ""
        last_sentence = re.split(r"(?<=[.!?])\s+", caption.strip())[-1]
        assert "Schreib mir" in last_sentence, heading
