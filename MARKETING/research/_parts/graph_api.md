# Graph API: Instagram Content Publishing (offene Aussagen)

## Vorbemerkung

Stand 01.12.2026: G1 bis G3, G7 und G11 bis G15 wurden nicht im Browser Wort für Wort geprüft. Es war kein Browser verfügbar, und eine Zusammenfassung der Seite zählt nicht als Prüfung. Es wurde nichts geprüft, der Rest bleibt offen. Alle Zeilen sind nicht verifiziert, Quelle, Zugriff und Zitat sind leer, nichts ist erfunden.

Nummerierung: G1 Foto (Bildformat), G2 Reels, G3 Karussell (Medienanzahl), G4 Stories, G5 Kontoart, G6 Veröffentlichungslimit pro 24 Stunden, G7 Berechtigungen, G11 Statusabfrage des Containers, G12 Rate Limit, G13 Hashtags, G14 Markierungen, G15 Thema offen. G9, G10 und der Widerspruch 100 gegen 50 gehören zur Aufgabe `graph-api-v3-limits` und werden hier nicht bearbeitet.

Übergabe: Die nächste Person mit Browser prüft zuerst G1 Foto, G2 Reels und G3 Karussell. Als erste Seite öffnet sie U1. Bei einem Treffer trägt sie Quelle, Zugriff (Datum des Abrufs, Format TT.MM.JJJJ) und ein wörtliches Zitat von höchstens 25 Wörtern ein und setzt den Status auf verifiziert. Wird der Satz nicht gefunden, bleibt die Zeile nicht verifiziert mit leeren Feldern. Danach folgen G7 und G11 bis G15 auf U1. U1m und U2m sind in dieser Datei leer, die Person trägt sie nur ein, wenn sie dort eine offizielle Meta Seite findet. Die Themen von G11 bis G14 sind aus dem Wortlaut der Aufgabe abgeleitet und müssen an der Seite bestätigt werden. G12 ist nur der eine Satz mit der Zahl in einem Abschnitt. G15 hat noch kein Thema, die Person legt es nach dem fest, was die Seite wirklich sagt.

## Quellen

| Nr | Quelle |
|---|---|
| U1 | https://developers.facebook.com/docs/instagram-platform/content-publishing |
| U1m | |
| U2m | |

U1m und U2m sind leer, weil die Datei keine weiteren offiziellen Meta Seiten nennt.

## Aussagen

| Nr | Aussage | Quelle | Zugriff | Zitat | Status |
|---|---|---|---|---|---|
| G1 | Foto: Bildformat ist nicht verifiziert | | | | nicht verifiziert |
| G2 | Reels: Veröffentlichung ist nicht verifiziert | | | | nicht verifiziert |
| G3 | Karussell: Medienanzahl ist nicht verifiziert | | | | nicht verifiziert |
| G4 | Stories: Veröffentlichung ist nicht verifiziert | | | | nicht verifiziert |
| G5 | Kontoart: Verfügbarkeit ist nicht verifiziert | | | | nicht verifiziert |
| G6 | Veröffentlichungslimit pro 24 Stunden: Grenze ist nicht verifiziert | | | | nicht verifiziert |
| G7 | Berechtigungen: benötigte Berechtigungen sind nicht verifiziert | | | | nicht verifiziert |
| G11 | Statusabfrage des Containers: Ablauf ist nicht verifiziert | | | | nicht verifiziert |
| G12 | Rate Limit: Satz mit der Zahl ist nicht verifiziert | | | | nicht verifiziert |
| G13 | Hashtags: Grenze ist nicht verifiziert | | | | nicht verifiziert |
| G14 | Markierungen: Grenze ist nicht verifiziert | | | | nicht verifiziert |
| G15 | Thema offen: Aussage ist nicht verifiziert | | | | nicht verifiziert |

## Planen und Grenzen

Stand 01.12.2026. Dieser Abschnitt belegt nichts. Eine Zusammenfassung der Seite durch ein Werkzeug zählt nicht als wörtliche Prüfung im Browser, deshalb sind alle Felder unten leer und nicht verifiziert.

Die beiden Werte aus G6 heißen hier L100 (100 Beiträge) und L50 (50 Beiträge).

| Nr | Aussage | Quelle | Zugriff | Zitat | Status |
|---|---|---|---|---|---|
| P1 | Planen über die API ist möglich | | | | nicht verifiziert |
| L100 | Grenze 100 Beiträge pro 24 Stunden | | | | nicht verifiziert |
| L50 | Grenze 50 Beiträge pro 24 Stunden | | | | nicht verifiziert |

Welche der beiden Grenzen aktuell ist: nicht entschieden, weil keine Seite im Browser gelesen wurde. Der Widerspruch zwischen L100 und L50 bleibt offen. Ein Datum oder Hinweis auf der Seite, der eine Zahl als aktuell ausweist, wurde nicht gefunden und nicht belegt.

Übergabe: Die Folgeaufgabe graph_api_s3_verify_limits (Verifikation im Browser, Karte an Gwen, falls kein Browser verfügbar ist) öffnet U1, zitiert die Stelle mit 100 und die Stelle mit 50 jeweils wörtlich mit URL und Zugriffsdatum, sucht auf der Seite ein Datum oder einen Hinweis zur Aktualität und prüft, ob die Seite Planen über die API ausdrücklich beschreibt. Danach füllt sie P1, L100 und L50 und G6 aus.

## Offener Punkt

Verweis: Der Widerspruch 100 gegen 50 bei der Grenze pro 24 Stunden (G6, L100, L50) wird in der Aufgabe `graph-api-v3-limits` geklärt, zusammen mit G9 und G10. Hier gibt es dazu keine Entscheidung.
