import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "MARKETING" / "drafts" / "google_produkte.md"

LIMIT = 1000
EXPECTED_PRICES = ["350", "15", "20"]
DELIVERY = "persönlich geliefert in Hamburg"
CONTACT_END = "per E Mail, Telefon oder Instagram Nachricht."
CARE_CLAIM = "spülmaschinenfest"

# Terms from the owner's brief, checked in the whole file
FORBIDDEN_TERMS = [
    "shop", "versand", "versende", "verschick", "etsy", "pinterest",
    "rabatt", "prozent", "gutschein", "angebot", "adresse", "straße",
    "strasse", "olivgrün", "intern", "preis", "euro",
]

RULE_IDS = [
    "no_private_address",
    "delivery_hamburg_only",
    "fixed_prices",
    "no_platform_automation",
    "external_publish",
    "ad_spend",
    "brand_voice",
    "forbidden_terms",
]


def text():
    return DRAFT.read_text(encoding="utf-8")


def products():
    sections = re.split(r"^## Produkt ", text(), flags=re.M)[1:]
    result = []
    for section in sections:
        blocks = re.findall(r"^```\n(.*?)^```$", section, flags=re.M | re.S)
        assert len(blocks) == 1, "each product needs exactly one text block"
        result.append({"body": blocks[0].strip(), "section": section})
    return result


def test_exactly_three_products_with_expected_prices():
    found = []
    for product in products():
        m = re.search(r"^Kosten: (\d+) €$", product["section"], flags=re.M)
        assert m, "price line missing"
        found.append(m.group(1))
    assert found == EXPECTED_PRICES


def test_each_product_has_all_fields():
    for product in products():
        section = product["section"]
        assert re.search(r"^Name: \S", section, flags=re.M)
        assert re.search(r"^Kategorie: \S", section, flags=re.M)
        assert re.search(r"^Button: (Anfragen|Nachricht)$", section, flags=re.M)
        photo = re.search(r"^Foto: (.+)$", section, flags=re.M)
        assert photo, "photo placeholder missing"
        value = photo.group(1)
        if value.startswith("Bilder/"):
            assert (ROOT / value).is_file(), value


def test_character_count_within_limit_and_stated():
    for product in products():
        body = product["body"]
        assert len(body) <= LIMIT
        stated = re.search(r"Zeichenzahl des Textes: (\d+) Zeichen", product["section"])
        assert stated, "count line missing"
        assert int(stated.group(1)) == len(body), len(body)


def test_delivery_and_contact_wording():
    for product in products():
        body = product["body"]
        assert DELIVERY in body
        assert body.endswith(CONTACT_END), body[-60:]
        assert not re.search(r"\d{4,}|\[", body), "no number or placeholder in text"


def test_care_claim_only_for_set():
    bodies = [p["body"] for p in products()]
    assert CARE_CLAIM in bodies[0]
    assert all(CARE_CLAIM not in b and "mikrowelle" not in b.lower() for b in bodies[1:])


def test_no_prices_in_texts_other_than_allowed():
    for product in products():
        found = set(re.findall(r"(\d+)\s*€", product["body"]))
        assert found <= set(EXPECTED_PRICES), found


def test_no_dashes_or_hyphens_in_file():
    t = text()
    for ch in "-‐‑‒–—―":
        assert ch not in t, repr(ch)


def test_ich_and_du_voice_and_schilfgruen():
    for product in products():
        body = product["body"]
        assert re.search(r"\b(Ich|Mein|Meine)\b", body), body
        assert re.search(r"\b(du|dir|dich|dein|deinem|deine)\b", body), body
        assert not re.search(r"\b(Ihnen|Ihre[mnrs]?|Ihr)\b", body), body
        assert "Schilfgrün" in body


def test_whole_file_avoids_forbidden_terms():
    lower = text().lower()
    for term in FORBIDDEN_TERMS:
        assert term not in lower, term


def test_self_check_lists_rule_ids():
    t = text()
    for rule in RULE_IDS:
        assert f"{rule}: ok" in t, rule


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
    for i, p in enumerate(products(), 1):
        print("Produkt", i, len(p["body"]), "Zeichen")
