"""Pinning test for handoffs/ig1214_social_crops.md.

The handoff only describes the crop for posting time. These checks read the file
and never run the commands it names.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HANDOFF = ROOT / "handoffs" / "ig1214_social_crops.md"


def _text():
    return HANDOFF.read_text(encoding="utf-8")


def _prose_outside_code():
    """Return the text without fenced code blocks and inline code spans."""
    without_fences = re.sub(r"```.*?```", "", _text(), flags=re.DOTALL)
    return re.sub(r"`[^`\n]*`", "", without_fences)


def test_names_becher_target_copy():
    assert "Bilder/social/2026-12-14-becher.jpg" in _text()


def test_contains_exact_sips_resample_command():
    assert "sips -s format jpeg --resampleWidth 1080" in _text()


def test_names_crop_command_for_1080x1350():
    assert "sips -c 1350 1080 Bilder/social/2026-12-14-becher.jpg" in _text()


def test_deferred_section_names_c1_c4_and_d380():
    text = _text()
    assert "## Zurückgestellt bis zum Posten" in text
    section = text.split("## Zurückgestellt bis zum Posten", 1)[1].split("\n## ", 1)[0]
    assert "c1" in section
    assert "c4" in section
    assert "D-380" in section


def test_cites_d380_for_deferral():
    assert "D-380" in _text()


def test_originals_section_present():
    assert "## Originale bleiben, wie sie sind" in _text()


def test_freigabe_keeps_owner_approved_false():
    text = _text()
    assert "## Freigabe" in text
    assert "owner_approved: false" in text
    assert "owner_approved: true" not in text


def test_prose_has_no_dash_punctuation():
    prose = _prose_outside_code()
    assert "–" not in prose
    assert "—" not in prose
    assert " - " not in prose


def test_prose_has_no_address_price_shipping_or_shop_words():
    prose = _prose_outside_code().lower()
    for word in ["straße", "adresse", "eur", "€", "versand", "etsy", "shop", "pinterest"]:
        assert word not in prose, word
