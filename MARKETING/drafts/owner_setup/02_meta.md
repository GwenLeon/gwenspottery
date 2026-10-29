Die Fabrik fragt dich nie nach Passwörtern, Logins oder Codes.

# Owner Karten: Meta und Insights (Entwurf)

Dies ist ein Entwurf. Nichts davon wird veröffentlicht, gesendet, geplant oder mit jemandem Kontakt aufgenommen. Du entscheidest, ob und wann du eine Karte umsetzt. Alle drei Karten sind Human Gate Karten: Ich mache nichts davon für dich.

Alle Namen von Menüs, Knöpfen, Feldern und Bereichen sind nicht live geprüft. Jede Karte nennt sie deshalb mit dem Vermerk (bitte in der App prüfen).

## Karte E

**Titel:** Instagram in Meta Business Suite verbinden und eine eigene Meta App anlegen

**Human Gate:** Du entscheidest, ob du diese Karte umsetzt. Voraussetzung sind die Karten A und B aus 01_accounts_google.md.

**Warum:** Ich schlage vor, dein Instagram Konto in Meta Business Suite zu verbinden und in deinem eigenen Entwicklerkonto eine Meta App anzulegen. Die App liest später nur Zahlen aus den Insights, zum Beispiel Reichweite, Profilaufrufe und Follower. Annahme, bitte in der App prüfen: Meta Business Suite hält die Warteschlange für deine Beiträge, und die Meta Graph API liest die Insights mit einem App Token. Mit sicherer Ort meine ich hier einen Ort, der nur auf deinem eigenen Gerät liegt oder in einer Tresor App, die nur du öffnen kannst. Nicht der Projektordner, nicht ein Chat und nicht eine Datei, die wir lesen können. Diesen Begriff verwende ich in allen drei Karten nur in dieser Bedeutung.

**Dauer (Minuten):** 45 (Schätzung)

**Schritte:**
1. Melde dich mit deinem eigenen Konto bei Meta Business Suite an (bitte in der App prüfen).
2. Wähle „Einstellungen“ und danach „Konten“ (bitte in der App prüfen).
3. Wähle „Instagram Konto“ und verbinde @gwenspottery_official. Falls die Verbindung zur Facebook Seite aus Karte B fehlt, hole sie hier nach (bitte in der App prüfen).
4. Öffne den „Bereich für Entwickler“ auf Meta for Developers und melde dich mit deinem eigenen Konto an (bitte in der App prüfen).
5. Lege unter „Meine Apps“ eine neue App an. Als Typ wähle einen Typ, der Instagram Graph API erlaubt (bitte in der App prüfen). Als Name schlage ich „Gwens Pottery Insights“ vor (Vorschlag, bitte in der App prüfen).
6. Füge in der App das Produkt Instagram hinzu (bitte in der App prüfen). Wähle nur die Berechtigung für Insights als Leserecht aus. Der Name steht in der App, oft ist es instagram_manage_insights (bitte in der App prüfen). Keine Berechtigung zum Veröffentlichen anhaken.
7. Erzeuge einen langlebigen Zugriffstoken (Token) im Bereich „Token“ (bitte in der App prüfen). Ein langlebiger Token gilt rund 60 Tage. Den kurzlebigen Token aus dem „Graph API Explorer“ (bitte in der App prüfen) nimmst du nicht, er gilt nur wenige Stunden. Den langlebigen bekommst du, indem du einen Token erzeugst und ihn mit dem Knopf „Langlebigen Token erzeugen“ umwandelst (bitte in der App prüfen).
8. Bestätige die Berechtigung mit dem Knopf „Autorisieren“ oder „Weiter“ (bitte in der App prüfen). Die Geheimzahl der App, das App Secret, findest du unter „Grundeinstellungen“ (bitte in der App prüfen). Auch das App Secret bleibt nur an deinem sicheren Ort.
9. Lege Token und App Secret an deinem sicheren Ort ab. Füge sie nie in einen Chat ein und speichere sie nie in einer Datei im Projektordner.

**Fertig wenn:**
- Dein Instagram Konto ist in Meta Business Suite verbunden (bitte in der App prüfen).
- Die App hat nur Leserechte für Insights, keine Veröffentlichungsrechte (bitte in der App prüfen).
- Token und App Secret liegen an deinem sicheren Ort.
- Im Chat und in keiner Datei im Projektordner steht der Token oder das App Secret.

**Rückmeldung an uns:** Schreib mir im Chat: Karte E erledigt. Oder schreib mir: Karte E Frage, wenn ein Name oder Knopf anders aussieht. Nenn mir dabei nie den Token und nie das App Secret.

## Karte F

**Titel:** Token alle 50 Tage erneuern

**Human Gate:** Du entscheidest, ob du diese Karte umsetzt. Voraussetzung ist Karte E.

**Warum:** Ich schlage vor, den langlebigen Token alle 50 Tage zu erneuern, damit er nicht abläuft. Ein langlebiger Token gilt rund 60 Tage (bitte in der App prüfen). Die 50 Tage geben dir einen Puffer von etwa 10 Tagen. Den Kalendereintrag legst du selbst an, ich setze ihn nicht für dich. Wenn du den Termin vergisst und der Token abläuft, kann die Graph API keine Insights mehr lesen. Dann fehlen neue Zahlen, bis du den Token erneuerst. Karte G bleibt dann deine Rückfallebene. Deine Beiträge und dein Instagram Konto ändern sich dadurch nicht.

**Dauer (Minuten):** 20 pro Erneuerung (Schätzung)

**Schritte:**
1. Lege dir in deinem Kalender einen Eintrag an. Vorschlag für den Titel: „Meta Token erneuern“. Der erste Termin liegt 50 Tage nach der Erstellung des Tokens aus Karte E. Stell eine Erinnerung einen Tag vorher.
2. Schreib in den Eintrag: „Token erneuern, danach den Termin 50 Tage weiter setzen“.
3. Wenn der Termin kommt, öffne Meta for Developers und melde dich mit deinem eigenen Konto an. Öffne deine App unter „Meine Apps“ (bitte in der App prüfen).
4. Öffne den Bereich „Token“ (bitte in der App prüfen). Falls die App einen Knopf zum Verlängern zeigt, nimm ihn (bitte in der App prüfen). Sonst erzeuge einen neuen langlebigen Token wie in Karte E, Schritt 7.
5. Lege den neuen Token an deinem sicheren Ort ab, wie in Karte E definiert. Ersetze dort den alten Token. Der Token gehört nie in einen Chat und nie in eine Datei im Projektordner.
6. Setze den Kalendereintrag direkt auf 50 Tage später.
7. Prüfe die Gültigkeit, die die App anzeigt (bitte in der App prüfen). Notiere dir das Datum der Erneuerung, nicht den Token.

**Fertig wenn:**
- Dein Kalender zeigt den nächsten Termin 50 Tage nach der letzten Erneuerung.
- Der neue Token liegt an deinem sicheren Ort, der alte ist dort ersetzt.
- Im Chat und in keiner Datei im Projektordner steht ein Token.

**Rückmeldung an uns:** Schreib mir im Chat: Karte F erledigt, mit dem Datum der Erneuerung. Schreib mir: Karte F Frage, wenn die App eine andere Gültigkeit anzeigt.

## Karte G

**Titel:** Wöchentliche Insights Screenshots als Rückfallebene

**Human Gate:** Du entscheidest, ob du diese Karte umsetzt. Die Karte gilt auch ohne Karte E und Karte F.

**Warum:** Ich schlage vor, jede Woche Screenshots von deinen Instagram Insights zu machen. Das ist der Plan B, falls der Token abläuft oder die Anbindung nicht läuft. Die Screenshots zeigen Reichweite, Profilaufrufe und Follower. Du legst die Dateien selbst im Ordner MARKETING/assets/insights_screenshots/ ab. Dieser Ordner folgt der Ablage aus den anderen Karten und wartet auf deine Bestätigung (siehe Offene Fragen).

**Dauer (Minuten):** 15 pro Woche (Schätzung)

**Schritte:**
1. Öffne die Instagram App und dein Profil @gwenspottery_official (bitte in der App prüfen).
2. Öffne die Insights über „Professional Dashboard“ oder „Insights“ (bitte in der App prüfen).
3. Stelle den Zeitraum auf „Letzte 7 Tage“ ein (bitte in der App prüfen).
4. Screenshot 1, Reichweite: Speichere ihn als 01_reichweite.png.
5. Screenshot 2, Profilaufrufe: Speichere ihn als 02_profilaufrufe.png.
6. Screenshot 3, Follower: Speichere ihn als 03_follower.png.
7. Schick die drei Dateien vom Handy auf deinen Computer, zum Beispiel per Kabel oder über einen Dienst, den du schon nutzt. Stelle jedem Namen das Datum des Tages voran, im Format JJJJMMTT, zum Beispiel 20261102_01_reichweite.png. Lege alle drei im Ordner MARKETING/assets/insights_screenshots/ ab.
8. Prüfe vor dem Ablegen den Hintergrund: keine Hausnummern, keine Verkehrsschilder mit Ortsnamen, keine E Mail Adresse und keine Telefonnummer.

**Fertig wenn:**
- Im Ordner MARKETING/assets/insights_screenshots/ liegen für jede Woche die drei Dateien 01_reichweite.png, 02_profilaufrufe.png und 03_follower.png, jeweils mit Datum vorn im Namen.
- Jeder Screenshot zeigt den Zeitraum „Letzte 7 Tage“ (bitte in der App prüfen).
- Alle Dateien sind PNG Bilder.
- Auf keinem Screenshot ist eine Hausnummer, eine E Mail Adresse oder eine Telefonnummer zu sehen.

**Rückmeldung an uns:** Schreib mir im Chat: Karte G erledigt, mit dem Datum der Woche. Schreib mir: Karte G Frage, wenn ein Screenshot nicht möglich ist, und sag mir, welcher.

## Offene Fragen

- **Gültigkeit des Tokens:** Die Gültigkeit von rund 60 Tagen kann ich nicht prüfen, ohne dass die App sie anzeigt. Owner: Gwen. Human Gate: Kannst du mir bestätigen, welche Gültigkeit die App für deinen langlebigen Token angibt (bitte in der App prüfen)?
- **Warteschlange in Meta Business Suite:** Die Annahme aus Karte E ist noch nicht geprüft. Owner: Gwen. Human Gate: Bestätigst du, dass Meta Business Suite die Warteschlange für deine Beiträge hält (bitte in der App prüfen)?
- **Ordner für Screenshots:** Passt MARKETING/assets/insights_screenshots/ für dich? Owner: Gwen. Human Gate: Bestätigst du den Ordner, bevor du Karte G umsetzt?
- **Dauer der Karten:** Die Zeiten 45, 20 und 15 Minuten sind Schätzungen. Owner: Gwen. Human Gate: Passen die Zeiten zu deinem Alltag, oder soll ich sie anpassen?
