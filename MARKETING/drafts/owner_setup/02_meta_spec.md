# Meta Spec für die Owner Karten E, F und G (Entwurf)

Stand: 28.10.2026

Dies ist eine Arbeitsvorlage für die spätere Inhaltsaufgabe. Es ist noch kein Kartentext. Nichts wird angelegt, eingeloggt, veröffentlicht oder gesendet. Alle Schritte macht Gwen selbst in ihrem eigenen Meta Konto.

Quelle für Bildregeln und Labels: MARKETING/drafts/owner_setup/03_material.md.

## Token

Ziel: Ein langlebiges Token, mit dem die automatische Auslesung der Insights läuft. Das Token hat nur Lesezugriff. Gwen ist Inhaberin aller Konten.

Schritte in dieser Reihenfolge:

1. Instagram Konto in Meta Business Suite verknüpfen. Das Instagram Konto muss ein Professional Konto sein und mit einer Facebook Seite verbunden werden (bitte in der App prüfen).
2. In ihrem eigenen Meta Developer Konto eine neue App anlegen (bitte in der App prüfen).
3. Die App nur für Lesezugriff auf Insights autorisieren. Diese Berechtigungen auswählen und keine weiteren:
   * instagram_basic (bitte in der App prüfen)
   * instagram_manage_insights (bitte in der App prüfen)
   * pages_show_list (bitte in der App prüfen)
   * pages_read_engagement (bitte in der App prüfen)
4. Im Graph API Explorer die App wählen und ein kurzlebiges User Token erzeugen (bitte in der App prüfen).
5. Das kurzlebige Token im Access Token Debugger einfügen und den Button zum Verlängern des Tokens drücken (bitte in der App prüfen). Das Ergebnis ist ein langlebiges Token.
6. Das Ablaufdatum notieren, das der Access Token Debugger anzeigt (bitte in der App prüfen).

Speicherung:

* Gwen schreibt das Token nur an einem Ort auf, den nur sie nutzt, zum Beispiel in ihrem Passwortmanager oder auf einem Papierzettel zu Hause.
* Gwen fügt das Token nie in den Chat ein, nie in eine Projektdatei, nie in dieses Repository und nie in eine .env Datei oder einen Commit.

Erneuerung:

* Gwen erneuert das Token alle 50 Tage. Das Token läuft etwa 60 Tage, damit bleiben 10 Tage Puffer.
* Gwen setzt sich selbst eine Kalendererinnerung alle 50 Tage. Die Erinnerung legt Gwen selbst an, kein Agent legt sie an.
* Vergisst Gwen die Erneuerung, stoppt die automatische Auslesung der Insights für Karte G. Die Warteschlange in Meta Business Suite läuft weiter (Annahme, nicht geprüft).
* Nach jeder Erneuerung notiert Gwen das neue Ablaufdatum.

## UI Labels

Regel: In jedem Kartentext steht hinter jedem Label der Zusatz (bitte in der App prüfen). Das gilt auch für Labels, die in dieser Tabelle als gesichert gelten.

Karte E und Karte F sind noch nicht geschrieben. Ihre Zuordnung in der Tabelle ist deshalb eine Annahme aus diesem Spec.

| Label | Karte | Quelle oder Annahme |
|---|---|---|
| Meta Business Suite | E | Annahme, Name des Dienstes |
| Instagram Konto | E | Annahme, Verknüpfung nach Token Schritt 1 |
| Facebook Seite | E | Annahme, Verknüpfung nach Token Schritt 1 |
| Professional Konto | E | Annahme, Kontoart für Insights |
| Meta for Developers | F | Annahme, Name der Entwicklerseite |
| App erstellen | F | Annahme, Meta zeigt den Knopf eventuell auf Englisch als Create App |
| instagram_basic | F | Berechtigung aus Token Schritt 3 |
| instagram_manage_insights | F | Berechtigung aus Token Schritt 3 |
| pages_show_list | F | Berechtigung aus Token Schritt 3 |
| pages_read_engagement | F | Berechtigung aus Token Schritt 3 |
| Graph API Explorer | F | Annahme, Name des Werkzeugs |
| Access Token Debugger | F | Annahme, Name des Werkzeugs |
| Extend Access Token | F | Annahme, Button im Access Token Debugger (englische Bezeichnung) |
| Insights | G | 03_material.md, Karte I, Schritt 5 |
| Professional Dashboard | G | 03_material.md, Karte I, Schritt 5 (Zeile 49) |
| Letzte 30 Tage | G | 03_material.md, Karte I, Schritt 5 (Zeitraum) |
| Aufrufe | G | 03_material.md, Karte I, Schritt 5 |
| Interaktionen | G | 03_material.md, Karte I, Schritt 5 |
| Reichweite | G | Annahme, Kennzahl für das Bild |
| Profilaufrufe | G | Annahme, Kennzahl für das Bild |
| Follower | G | 03_material.md, Karte I, Schritt 5 (Follower Zahlen) |

## Ordner Karte G

Pfad: MARKETING/assets/insights_woche/

Dateinamen, je Woche drei Dateien:

* YYYY_KW_reichweite.png
* YYYY_KW_profilaufrufe.png
* YYYY_KW_follower.png

YYYY ist das Jahr mit vier Ziffern, KW ist die Kalenderwoche mit zwei Ziffern. Beispiel für die Woche 44 im Jahr 2026: 2026_44_reichweite.png.

Hintergrund Regel für alle Bilder dieser Karte:

* Quelle, 03_material.md: Achte auf Hausnummern und Verkehrsschilder mit Ortsnamen. Wenn du eins findest, schneide es weg oder nimm ein anderes Bild.
* Neu, von dieser Spec vorgeschlagen, bitte annehmen oder ablehnen: keine Straßenschilder, auch ohne Ortsnamen. Keine E Mail Adresse im Bild. Keine Telefonnummer im Bild.

## Offen für Gwen

1. Ordner: Passt dir der Ordner MARKETING/assets/insights_woche/ mit den drei Dateinamen? A) Ja B) Nein, ich nenne einen anderen Ordner. Owner: Gwen. Human Gate: Bestätigst du den Ordner?
2. Speicherort: Bist du einverstanden, dass das Token nur bei dir liegt und nie im Chat, in einer Projektdatei oder im Repository? A) Ja B) Nein, ich nenne einen anderen Ort. Owner: Gwen. Human Gate: Bestätigst du den Speicherort?
3. Bildregeln: Sollen Straßenschilder, E Mail Adresse und Telefonnummer als neue Regeln für alle Bilder gelten? A) Ja B) Nein. Owner: Gwen. Human Gate: Nimmst du die drei neuen Regeln an?

## Karte M0

**Titel:** Spec Meta bestätigen

**Warum:** Ich habe den Spec für die Karten E, F und G geschrieben. Bevor die Inhaltsaufgabe startet, brauche ich dein Ja zu den drei Fragen unter „Offen für Gwen“: der Ordner für die Insights Bilder, der Speicherort für das Token und die drei neuen Bildregeln. Erst nach deiner Antwort schreibe ich die Kartentexte für E, F und G. Nichts wird angelegt, eingeloggt oder gesendet.

**Human Gate:** Bestätigst du den Spec?

**Dauer (Minuten):** 10 (Schätzung, bitte selbst einschätzen)

**Schritte:**
1. Lies diesen Spec von oben nach unten. Achte besonders auf die Abschnitte „Token“ und „Speicherung“.
2. Lies den Abschnitt „UI Labels“. Alles mit dem Zusatz (bitte in der App prüfen) prüfst du später selbst in der App. Jetzt musst du in Meta nichts öffnen.
3. Beantworte die drei Fragen unter „Offen für Gwen“ im Chat mit A oder B. Bei B nennst du kurz, was stattdessen gelten soll.
4. Schreib kein Token und kein Passwort in den Chat. Das Token bleibt bei dir.

**Fertig wenn:**
- Du hast alle drei Fragen unter „Offen für Gwen“ mit A oder B beantwortet.
- Jede Antwort B nennt den anderen Ordner, Ort oder die andere Regel.

**Rückmeldung an uns:** Schreib uns im Chat „Spec Meta ok“, wenn alles passt. Schreib „Spec Meta Frage“, wenn ein Punkt offen ist, und nenne die Nummer der Frage.
