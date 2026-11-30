import re
from pathlib import Path

PART = Path(__file__).resolve().parent.parent / "MARKETING/research/_parts/metricool.md"


def _prose():
    text = PART.read_text(encoding="utf-8")
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r'"[^"\n]*"', "", text)
    return text


def test_no_dashes_as_punctuation():
    text = _prose()
    assert "—" not in text and "–" not in text
    assert not re.search(r"\s[-‐-―]\s", text.replace("|---|", ""))
    # hyphen between letters in prose (outside URLs and quotes)
    assert not re.search(r"[A-Za-zÄÖÜäöüß]-[A-Za-zÄÖÜäöüß]", text)


def test_no_invented_test_runs():
    text = PART.read_text(encoding="utf-8")
    assert "nicht ausgeführt" in text
    assert "keine Testläufe in Metricool" in text
