# Graph API: Instagram Content Publishing (offene Aussagen)

## Vorbemerkung

Stand 01.12.2026: G1 bis G3, G7 und G11 bis G15 wurden nicht im Browser Wort für Wort geprüft. Auch G4 und G16 wurden nicht im Browser geprüft, weil die Referenz zum Container Endpunkt und die Seite zu media_publish ohne Browser nicht gelesen werden konnten. Es war kein Browser verfügbar, und eine Zusammenfassung der Seite zählt nicht als Prüfung. Es wurde nichts geprüft, der Rest bleibt offen. Alle Zeilen sind nicht verifiziert, Quelle, Zugriff und Zitat sind leer, nichts ist erfunden.

Nummerierung: G1 Foto (Bildformat), G2 Reels, G3 Karussell (Medienanzahl), G4 Foto Parameter (wie ein Einzelbild als Container angelegt wird, Parameter und Wert), G8 Stories (vorher G4, auf die freie Nummer G8 verschoben, damit G4 das Thema der Aufgabe trägt), G16 media_publish (Endpunkt, der einen Container veröffentlicht), G5 Kontoart, G6 Veröffentlichungslimit pro 24 Stunden, G7 Berechtigungen, G11 Statusabfrage des Containers, G12 Rate Limit, G13 Hashtags, G14 Markierungen, G15 Thema offen. G9, G10 und der Widerspruch 100 gegen 50 gehören zur Aufgabe `graph-api-v3-limits` und werden hier nicht bearbeitet.

Übergabe: Die nächste Person mit Browser prüft zuerst G1 Foto, G2 Reels und G3 Karussell. Als erste Seite öffnet sie U1. Bei einem Treffer trägt sie Quelle, Zugriff (Datum des Abrufs, Format TT.MM.JJJJ) und ein wörtliches Zitat von höchstens 25 Wörtern ein und setzt den Status auf verifiziert. Wird der Satz nicht gefunden, bleibt die Zeile nicht verifiziert mit leeren Feldern. Danach folgen G7 und G11 bis G15 auf U1. U1m und U2m sind in dieser Datei leer, die Person trägt sie nur ein, wenn sie dort eine offizielle Meta Seite findet. Die Themen von G11 bis G14 sind aus dem Wortlaut der Aufgabe abgeleitet und müssen an der Seite bestätigt werden. G12 ist nur der eine Satz mit der Zahl in einem Abschnitt. G15 hat noch kein Thema, die Person legt es nach dem fest, was die Seite wirklich sagt.

Übergabe G4 und G16 (Folgeaufgabe mit Browser): Die Person öffnet auf developers.facebook.com die offizielle Referenz zum Container Endpunkt (IG User media) und trägt deren Adresse erst danach als U2 ein. Dort sucht sie den Satz, der sagt, mit welchem Parameter und welchem Wert ein Einzelbild angelegt wird, und füllt G4. Dann öffnet sie die Referenz zu media_publish, trägt die Adresse als U3 ein und füllt G16 mit dem Satz, der den Endpunkt zum Veröffentlichen eines Containers nennt. Zugriff ist das Datum des Abrufs. Keine Drittseiten. Wird ein Satz nicht gefunden, bleibt die Zeile nicht verifiziert mit leeren Feldern.

## Quellen

| Nr | Quelle |
|---|---|
| U1 | https://developers.facebook.com/docs/instagram-platform/content-publishing |
| U1m | |
| U2m | |
| U2 | |
| U3 | |

U1m und U2m sind leer, weil die Datei keine weiteren offiziellen Meta Seiten nennt. U2 (Referenz IG User media) und U3 (Referenz media_publish) sind leer, weil keine der beiden Seiten im Browser geöffnet wurde. Die Adressen trägt erst die Folgeaufgabe ein, nachdem sie die Seiten geöffnet hat.

## Hinweise G4 und G16

G4: offen, der Beleg fehlt noch. Quelle, Zugriff und Zitat sind leer, bis die Referenz IG User media im Browser gelesen ist.

G16: offen, der Beleg fehlt noch. Quelle, Zugriff und Zitat sind leer, bis die Referenz media_publish im Browser gelesen ist.

Sobald eine der beiden Zeilen belegt ist, ersetzt die Folgeaufgabe den Hinweis durch den Satz: belegt, siehe Zitat in der Tabelle.

## Aussagen

| Nr | Aussage | Quelle | Zugriff | Zitat | Status |
|---|---|---|---|---|---|
| G1 | Foto: Bildformat ist nicht verifiziert | | | | nicht verifiziert |
| G2 | Reels: Veröffentlichung ist nicht verifiziert | | | | nicht verifiziert |
| G3 | Karussell: Medienanzahl ist nicht verifiziert | | | | nicht verifiziert |
| G4 | Foto Parameter: wie ein Einzelbild als Container angelegt wird, Parameter und Wert sind nicht verifiziert | | | | nicht verifiziert |
| G5 | Kontoart: Verfügbarkeit ist nicht verifiziert | | | | nicht verifiziert |
| G6 | Veröffentlichungslimit pro 24 Stunden: Grenze ist nicht verifiziert | | | | nicht verifiziert |
| G7 | Berechtigungen: benötigte Berechtigungen sind nicht verifiziert | | | | nicht verifiziert |
| G8 | Stories: Veröffentlichung ist nicht verifiziert | | | | nicht verifiziert |
| G11 | Statusabfrage des Containers: Ablauf ist nicht verifiziert | | | | nicht verifiziert |
| G12 | Rate Limit: Satz mit der Zahl ist nicht verifiziert | | | | nicht verifiziert |
| G13 | Hashtags: Grenze ist nicht verifiziert | | | | nicht verifiziert |
| G14 | Markierungen: Grenze ist nicht verifiziert | | | | nicht verifiziert |
| G15 | Thema offen: Aussage ist nicht verifiziert | | | | nicht verifiziert |
| G16 | media_publish: Endpunkt, der einen Container veröffentlicht, ist nicht verifiziert | | | | nicht verifiziert |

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
