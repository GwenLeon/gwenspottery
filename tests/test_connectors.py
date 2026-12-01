import re
from pathlib import Path

DOC = Path(__file__).resolve().parent.parent / "MARKETING/research/connectors.md"
GRAPH_LINE = "Die Details zur Graph API sind nicht verifiziert."


def _text():
    return DOC.read_text(encoding="utf-8")


def _prose():
    text = re.sub(r"https?://\S+", "", _text())
    text = re.sub(r'"[^"\n]*"', "", text)
    return text


def test_graph_api_line_appears_exactly_once():
    assert _text().count(GRAPH_LINE) == 1


def test_no_graph_api_quotes_or_shell_dependency():
    text = _text()
    assert not re.search(r'Graph API[^\n]*"', text)
    assert not re.search(r"curl|shell", text, re.IGNORECASE)


def test_no_dashes_as_punctuation():
    text = _prose()
    assert "—" not in text and "–" not in text
    assert not re.search(r"\s[-‐-―]\s", text.replace("|---|", ""))
    assert not re.search(r"[A-Za-zÄÖÜäöüß]-[A-Za-zÄÖÜäöüß]", text)


def test_no_out_of_scope_topics():
    text = _text()
    for word in ["Etsy", "Pinterest", "Shop", "Versand", "Rabatt"]:
        assert word not in text
