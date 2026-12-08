# Instagram Highlight Cover, Set Sylt Kollektion

Drei schlichte Highlight Cover für mein Instagram Profil: Kollektion, Über mich und Anfragen. Alle drei sind 1080 x 1080 px große SVG Dateien mit einem Symbol und einem Titel.

## Dateien

| Datei | Titel | Symbol | Untertitel |
|---|---|---|---|
| highlight_kollektion.svg | Kollektion | Schilfhalm | keiner |
| highlight_ueber_mich.svg | Über mich | Tasse | keiner |
| highlight_anfragen.svg | Anfragen | Brief | persönlich geliefert in Hamburg |

Der Untertitel "Sylt" ist bewusst weggelassen.

## Farben

Nur Farben aus `branding-plan.md` (Palette C, CSS Variablen):

| Verwendung | Name | Hex | Quelle |
|---|---|---|---|
| Hintergrund | Dünensand | #EDE8E1 | `--bg` |
| Symbol Striche | Schilfgrün | #6B7F6E | `--accent` |
| Titel und Untertitel | Wattbraun | #33302C | `--primary` |

Kontrast: Schilfgrün auf Dünensand liegt bei ca. 3,5 : 1 (für Symbole ausreichend, WCAG 3 : 1 für grafische Elemente). Wattbraun auf Dünensand liegt bei ca. 10,7 : 1.

## Aufbau und Sicherheitszone

- Mittelpunkt: 540, 540
- Sicherheitszone: alle Inhalte liegen innerhalb von 400 px Radius um den Mittelpunkt, damit beim Freistellen im Kreis nichts abgeschnitten wird.
- Symbol: Strichstärke 10 px, runde Enden, ohne Füllung, oberer Bereich der Mitte.
- Titel: Baseline bei y 640, Schriftgröße 96 px, zentriert.
- Untertitel (nur Anfragen): Baseline bei y 706, Schriftgröße 34 px, zentriert.

Geschätzte Abstände zum Mittelpunkt (manuell aus Schriftmetriken berechnet, nicht gerendert):

| Datei | Größter Abstand | Grenze |
|---|---|---|
| highlight_kollektion.svg | ca. 315 px | 400 px |
| highlight_ueber_mich.svg | ca. 315 px | 400 px |
| highlight_anfragen.svg | ca. 360 px (Untertitel) | 400 px |

## Schrift

- Font Stack: `Georgia, 'Times New Roman', serif`
- Geprüft wurde mit Georgia statt Cormorant Garamond, wie im Auftrag beschrieben. Die Titel sind Live Text im SVG und keine Umrisse.
- Wenn Georgia auf dem Gerät fehlt, greift Times New Roman. Die Breite kann sich dann etwas ändern. Die Schätzung oben nutzt bewusst großzügige Breiten, ist aber nicht gemessen.

## Status

| Prüfpunkt | Status | Notiz |
|---|---|---|
| c1 Drei SVG Dateien vorhanden | erfüllt | Alle drei Dateien liegen im Ordner. |
| c2 Markenpalette, im Kreis lesbar | not rendered, manual geometry check only | Keine PNG gerendert, Lesbarkeit im Kreis nur über die Geometrie geprüft. Gwen exportiert die PNGs. |
| PNG Render 1080 px | not rendered | Kein Renderer in dieser Sitzung. |
| Kreisfreistellung | not rendered | Nicht durchgeführt. Die Sicherheitszone wurde manuell berechnet. |
| Georgia Platzierung im Kreis | not rendered, manual geometry check only | Schätzung aus Schriftmetriken, siehe Tabelle oben. |
| Umrisse statt Live Text | offen | Nicht umgesetzt. Siehe Export. |

## Export (PNG für den Upload)

Gwen exportiert die PNGs selbst. Empfehlung:

1. Die SVG in Inkscape öffnen (Georgia muss auf dem Mac installiert sein).
2. Datei, Exportieren, PNG Bild, Breite 1080 px, Höhe 1080 px, Hintergrund sichtbar lassen.
3. Vor dem Upload die PNG im Kreis prüfen: Titel und Symbol müssen vollständig sichtbar sein.
4. Für eine feste Schrift vor dem Export den Text markieren und unter Pfad, Objekt zu Pfad in Umrisse umwandeln. Dann hängt das Ergebnis nicht mehr von Georgia ab.
5. Die PNGs bei Instagram als Highlight Cover hochladen (Instagram schneidet selbst im Kreis zu).

## Offene Punkte

- Umrisse der Titel sind nicht erstellt. Das geht nur mit einem Schriftwerkzeug, das in dieser Sitzung nicht zur Verfügung steht.
- Die PNG Prüfung im Kreis steht noch aus und wird durch den Export von Gwen erledigt.
