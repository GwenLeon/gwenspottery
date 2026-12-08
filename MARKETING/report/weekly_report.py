"""Wochenbericht aus einer CSV Datei mit einer Zeile pro Woche.

Aufruf: python MARKETING/report/weekly_report.py eingabe.csv ausgabe.md

Die Zahlen stammen aus einem Export von Metricool oder Meta, den Gwen schon
hat. Das Skript liest nur diese Datei und schreibt den Bericht. Es verbindet
sich mit nichts und meldet sich bei keinem Dienst an.
"""
import argparse
import csv
import datetime
import math
import sys
from pathlib import Path

SPALTEN = ["week_start", "reach", "profile_visits", "followers", "dms", "enquiries", "ad_cost_eur"]
ZAHLSPALTEN = ["reach", "profile_visits", "followers", "dms", "enquiries"]

NAMEN = {
    "reach": "Reichweite",
    "profile_visits": "Profilbesuche",
    "followers": "Follower",
    "dms": "Direktnachrichten",
    "enquiries": "Anfragen",
    "ad_cost_eur": "Werbekosten",
}

# Striche, die im Bericht nicht vorkommen sollen (Dateinamen können sie enthalten)
STRICHE = ["-", "‐", "‑", "‒", "–", "—", "―", "−"]


class CsvFehler(ValueError):
    """Fehler mit einer deutschen Meldung, die direkt im Terminal stehen kann."""


def lies_zahl(zelle, zeile, spalte, ganz=True):
    """Liest eine Zahl aus einer Zelle. Akzeptiert '980.0' und '7,80'. Leere Zellen sind ein Fehler."""
    text = (zelle or "").strip()
    if not text:
        raise CsvFehler(f"Zeile {zeile}, Spalte {spalte}: Der Wert fehlt. Bitte eine Zahl eintragen.")
    try:
        wert = float(text.replace(",", "."))
    except (TypeError, ValueError):
        raise CsvFehler(f"Zeile {zeile}, Spalte {spalte}: '{text}' ist keine Zahl.")
    if not math.isfinite(wert) or wert < 0:
        raise CsvFehler(f"Zeile {zeile}, Spalte {spalte}: '{text}' muss eine Zahl ab 0 sein.")
    if ganz:
        if not wert.is_integer():
            raise CsvFehler(f"Zeile {zeile}, Spalte {spalte}: '{text}' ist keine ganze Zahl.")
        return int(wert)
    return round(wert, 2)


def lies_datum(zelle, zeile):
    """Akzeptiert 2026-11-09 und 09.11.2026."""
    text = (zelle or "").strip()
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        pass
    try:
        return datetime.datetime.strptime(text, "%d.%m.%Y").date()
    except ValueError:
        raise CsvFehler(
            f"Zeile {zeile}, Spalte week_start: '{text}' ist kein Datum. "
            "Bitte ein Datum wie 09.11.2026 eintragen."
        )


def lies_wochen(pfad):
    """Liest alle Wochen aus der CSV Datei, sortiert nach Wochenbeginn."""
    try:
        datei = pfad.open(encoding="utf-8-sig", newline="")
    except OSError:
        raise CsvFehler(f"Die Datei {pfad} kann nicht gelesen werden.")
    with datei:
        leser = csv.DictReader(datei)
        fehlend = [spalte for spalte in SPALTEN if spalte not in (leser.fieldnames or [])]
        if fehlend:
            raise CsvFehler("Diese Spalten fehlen in der Datei: " + ", ".join(fehlend) + ".")
        wochen = []
        for zeile in leser:
            nummer = leser.line_num
            woche = {"week_start": lies_datum(zeile.get("week_start"), nummer)}
            for spalte in ZAHLSPALTEN:
                woche[spalte] = lies_zahl(zeile.get(spalte), nummer, spalte)
            woche["ad_cost_eur"] = lies_zahl(zeile.get("ad_cost_eur"), nummer, "ad_cost_eur", ganz=False)
            wochen.append(woche)

    if len(wochen) < 2:
        raise CsvFehler("Es braucht mindestens zwei Wochen, damit ein Vergleich möglich ist.")
    wochen.sort(key=lambda woche: woche["week_start"])
    if len({woche["week_start"] for woche in wochen}) != len(wochen):
        raise CsvFehler("Eine Woche kommt in der Datei doppelt vor.")
    return wochen


def fmt_zahl(n):
    """1150 wird 1.150, mit Punkt als Tausendertrennzeichen."""
    return f"{n:,}".replace(",", ".")


def fmt_eur(betrag):
    """1234.5 wird 1.234,50 EUR, mit Komma als Dezimaltrennzeichen."""
    ganz, nachkomma = f"{betrag:.2f}".split(".")
    ganz_text = f"{int(ganz):,}".replace(",", ".")
    return f"{ganz_text},{nachkomma} EUR"


def fmt_prozent(anteil):
    """17.35 wird 17,3 %."""
    return f"{anteil:.1f}".replace(".", ",") + " %"


def fmt_datum(datum):
    return datum.strftime("%d.%m.%Y")


def ohne_striche(text):
    for strich in STRICHE:
        text = text.replace(strich, " ")
    return text


def vergleich(neu, alt, fmt):
    """Satz zur Veränderung gegenüber der Vorwoche."""
    wert = fmt(neu)
    if neu == alt:
        return f"{wert}, unverändert zur Vorwoche"
    diff = neu - alt
    richtung = "gestiegen" if diff > 0 else "gesunken"
    betrag = fmt(abs(diff))
    if alt == 0:
        return f"{wert}, {richtung} um {betrag}, Vorwoche 0 (kein Prozentwert)"
    prozent = fmt_prozent(abs(diff) / alt * 100)
    return f"{wert}, Vorwoche {fmt(alt)}, {richtung} um {betrag} ({prozent})"


def kosten_pro_anfrage(woche):
    if woche["enquiries"] == 0:
        return "keine Anfragen"
    return fmt_eur(woche["ad_cost_eur"] / woche["enquiries"])


# Regeln in fester Reihenfolge. Jede gibt einen Vorschlag oder None zurück.
def regel_reichweite_gesunken(neu, alt):
    if neu["reach"] < alt["reach"]:
        return "Die Reichweite ist gesunken. Ich plane diese Woche ein weiteres Reel, damit mehr Leute die Werkstatt sehen."


def regel_profil_ohne_besuche(neu, alt):
    if neu["reach"] > alt["reach"] and neu["profile_visits"] < alt["profile_visits"]:
        return "Mehr Leute sehen die Beiträge, aber weniger schauen ins Profil. Ich schreibe in die nächste Bildunterschrift einen klaren Satz, der zum Profil einlädt."


def regel_werbung_ohne_anfragen(neu, alt):
    if neu["enquiries"] == 0 and neu["ad_cost_eur"] > 0:
        return "Die Werbung hat diese Woche keine Anfrage gebracht. Ich schaue mir Motiv und Text an, bevor ich weiter Geld ausgebe."


def regel_nachrichten_gesunken(neu, alt):
    if neu["dms"] < alt["dms"]:
        return "Es kommen weniger Direktnachrichten. Ich antworte auf jede Nachricht noch am selben Tag und frage nach, was die Person sucht."


def regel_follower_gesunken(neu, alt):
    if neu["followers"] < alt["followers"]:
        return "Es kommen weniger neue Follower dazu. Ich zeige in einem Beitrag ein Stück aus der Kollektion mit der Geschichte dahinter."


def regel_anfragen_gestiegen(neu, alt):
    if neu["enquiries"] > alt["enquiries"]:
        return "Die Anfragen steigen. Ich halte den Ablauf bei, der diese Woche funktioniert hat, und notiere, welcher Beitrag die Anfragen gebracht hat."


REGELN = [
    regel_reichweite_gesunken,
    regel_profil_ohne_besuche,
    regel_werbung_ohne_anfragen,
    regel_nachrichten_gesunken,
    regel_follower_gesunken,
    regel_anfragen_gestiegen,
]

# Füllt auf drei auf, wenn weniger Regeln greifen
NOTVORSCHLAEGE = [
    "Ich schaue mir an, welcher Beitrag diese Woche die meiste Reichweite hatte, und plane etwas Ähnliches.",
    "Ich beobachte die Zahlen noch eine Woche, bevor ich größere Änderungen mache.",
    "Ich nehme mir einen festen Tag für Fotos aus der Werkstatt, damit die nächsten Beiträge nicht kurzfristig entstehen.",
]


def drei_aenderungen(neu, alt):
    vorschlaege = []
    for regel in REGELN:
        text = regel(neu, alt)
        if text:
            vorschlaege.append(text)
    for text in NOTVORSCHLAEGE:
        if len(vorschlaege) >= 3:
            break
        vorschlaege.append(text)
    return vorschlaege[:3]


def baue_bericht(wochen, datei):
    alt, neu = wochen[-2], wochen[-1]
    ende = neu["week_start"] + datetime.timedelta(days=6)
    zeilen = [
        "# Wochenbericht",
        "",
        f"Quelle: Export aus Metricool oder Meta, Datei {ohne_striche(datei)}. "
        f"Berichtet wird die Woche ab {fmt_datum(neu['week_start'])} bis {fmt_datum(ende)}, "
        f"verglichen mit der Vorwoche ab {fmt_datum(alt['week_start'])}.",
        "",
        "## Kennzahlen",
        "",
    ]
    for spalte in ZAHLSPALTEN:
        zeilen.append(f"* {NAMEN[spalte]}: {vergleich(neu[spalte], alt[spalte], fmt_zahl)}.")
    zeilen.append(f"* {NAMEN['ad_cost_eur']}: {vergleich(neu['ad_cost_eur'], alt['ad_cost_eur'], fmt_eur)}.")
    zeilen += [
        "",
        "## Kosten pro Anfrage",
        "",
        f"Werbekosten geteilt durch Anfragen: {kosten_pro_anfrage(neu)}.",
        "",
        "## Drei Änderungen für nächste Woche",
        "",
    ]
    for nummer, text in enumerate(drei_aenderungen(neu, alt), start=1):
        zeilen.append(f"{nummer}. {text}")
    return "\n".join(zeilen) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Wochenbericht aus einer CSV Datei erstellen.")
    parser.add_argument("eingabe", type=Path, help="CSV Datei mit einer Zeile pro Woche")
    parser.add_argument("ausgabe", type=Path, help="Markdown Datei für den Bericht")
    args = parser.parse_args(argv)

    try:
        wochen = lies_wochen(args.eingabe)
    except CsvFehler as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return 1

    try:
        args.ausgabe.write_text(baue_bericht(wochen, args.eingabe.name), encoding="utf-8")
    except OSError:
        print(f"Fehler: Die Datei {args.ausgabe} kann nicht geschrieben werden.", file=sys.stderr)
        return 1
    print(f"Bericht geschrieben: {args.ausgabe}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
