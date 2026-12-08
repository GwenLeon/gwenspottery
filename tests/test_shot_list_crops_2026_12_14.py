import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHOT_LIST = ROOT / "MARKETING" / "drafts" / "m2_shot_list.md"

PLACEHOLDER_SOCIAL = "Foto folgt von Gwen: Bilder/social/"
# Same section regex as tests/test_schedule_2026_12_14.py
DASHES = ["-", "–", "—"]


def shot_text():
    return SHOT_LIST.read_text(encoding="utf-8")


def nachtrag():
    match = re.search(r"^## Nachtrag Woche 14\.12\.\n(.*?)(?=^## |\Z)", shot_text(), flags=re.M | re.S)
    assert match, "shot list has no 'Nachtrag Woche 14.12.' section"
    return match.group(1)


def test_nachtrag_has_crop_line():
    lines = nachtrag().splitlines()
    crop_lines = [line for line in lines if "1080x1350" in line and "ich" in line]
    # Exactly one Ich line about the crops at posting time (c1)
    assert len(crop_lines) == 1, crop_lines
    line = crop_lines[0]
    # No dashes or hyphens as punctuation in the line (c1, owner direction)
    for dash in DASHES:
        assert dash not in line, (repr(dash), line)
    # Every planned social photo line is still there (c2)
    social_lines = [line for line in lines if line.strip().startswith(PLACEHOLDER_SOCIAL)]
    assert len(social_lines) == 5, social_lines
