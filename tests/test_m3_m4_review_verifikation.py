"""Verifikation rows for m3_anzeige.md in M3_M4_REVIEW.md (task m3-m4-rv-a1-m3)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "MARKETING" / "drafts" / "M3_M4_REVIEW.md"
AD = ROOT / "MARKETING" / "drafts" / "m3_anzeige.md"

RULES = [
    "no_private_address",
    "delivery_hamburg_only",
    "fixed_prices",
    "no_platform_automation",
    "external_publish",
    "ad_spend",
    "brand_voice",
]
CITE = re.compile(r"m3_anzeige\.md:(\d+)")


def verifikation():
    body = REVIEW.read_text(encoding="utf-8")
    start = body.index("## Verifikation")
    end = body.index("\n## ", start + 1)
    return body[start:end]


def ad_lines():
    return AD.read_text(encoding="utf-8").splitlines()


def m3_rows():
    rows = []
    for line in verifikation().splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if "m3_anzeige.md" in cells[1]:
            rows.append(cells)
    return rows


def test_header_reads_regel_id_without_hyphen():
    assert "| Regel ID |" in verifikation()
    assert "Regel-ID" not in verifikation()


def test_exactly_one_row_per_rule_for_m3():
    rows = m3_rows()
    assert len(rows) == 7
    assert sorted(r[0] for r in rows) == sorted(RULES)


def test_no_ok_row_contradicts_nicht_geprueft_section():
    # m3_anzeige.md:61 says no rule is marked ok, so every m3 row must say nicht geprüft
    assert "keine Regel als ok markiert" in ad_lines()[60]
    for row in m3_rows():
        assert row[3].startswith("nicht geprüft"), row


def test_rows_cite_the_line_that_names_the_rule():
    lines = ad_lines()
    for row in m3_rows():
        rule, cite = row[0], row[1]
        num = int(CITE.search(cite).group(1))
        target = lines[num - 1]
        assert rule in target or "keine Regel als ok markiert" in target, row


def test_every_quoted_line_exists_in_m3_anzeige():
    lines = ad_lines()
    text = verifikation()
    for m in re.finditer(r'm3_anzeige\.md:(\d+)[^"\n]*?"([^"]+)"', text):
        num, quote = int(m.group(1)), m.group(2)
        assert quote in lines[num - 1], (num, quote)


def test_line_9_entry_quotes_line_9_exactly():
    assert ad_lines()[8] == "3. Ort: Hamburg plus 25 km."
    assert 'm3_anzeige.md:9: Befund. Die Zeile lautet "3. Ort: Hamburg plus 25 km."' in verifikation()


def test_no_dashes_outside_table_rule():
    text = verifikation().replace("|---", "")
    assert not re.search(r"[-–—]", text)
