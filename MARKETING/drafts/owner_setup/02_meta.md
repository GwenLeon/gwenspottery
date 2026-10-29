Ich frage dich nie nach Passwörtern, Logins oder Codes.

# Owner Karten: Meta und Insights (Entwurf)

Dies ist ein Entwurf. Nichts davon wird veröffentlicht, gesendet, geplant oder mit jemandem Kontakt aufgenommen. Du entscheidest, ob und wann du eine Karte umsetzt. Alle drei Karten sind Human Gate Karten: Ich mache nichts davon für dich.

Alle Namen von Menüs, Knöpfen, Feldern und Bereichen sind nicht live geprüft. Jeder solche Name steht in Anführungszeichen und hat direkt danach den Vermerk (bitte in der App prüfen). Produktnamen wie Meta Business Suite oder Instagram bekommen keinen Vermerk.

## Karte E

**Titel:** Instagram in Meta Business Suite verbinden und eine eigene Meta App anlegen

**Human Gate:** Du entscheidest, ob du diese Karte umsetzt. Voraussetzung sind die Karten A und B aus 01_accounts_google.md.

**Warum:** Ich schlage vor, dein Instagram Konto in Meta Business Suite zu verbinden und in deinem eigenen Entwicklerkonto eine Meta App anzulegen. Die App liest später nur Zahlen aus den Insights, zum Beispiel Reichweite, Profilaufrufe und Follower. Die Meta Graph API ist die Schnittstelle, über die diese Zahlen kommen. Die Entscheidung steht fest, dass Meta Business Suite die Warteschlange für deine Beiträge hält. Ob die App das so zeigt, ist eine Annahme (bitte in der App prüfen, siehe Offene Fragen). Mit sicherer Ort meine ich in dieser Datei immer einen Ort, der nur auf deinem eigenen Gerät liegt oder in einer Tresor App, die nur du öffnen kannst. Nicht der Projektordner, nicht ein Chat und nicht eine Datei, die wir lesen können. Karte F verweist auf diese Erklärung.

**Dauer (Minuten):** 45 (Schätzung)

**Schritte:**
1. Melde dich mit deinem eigenen Konto bei Meta Business Suite an (bitte in der App prüfen).
2. Öffne „Einstellungen“ und danach „Konten“ (bitte in der App prüfen).
3. Wähle „Instagram Konto“ und verbinde @gwenspottery_official (bitte in der App prüfen). Fehlt die Verbindung zur Facebook Seite aus Karte B, hole sie hier nach.
4. Öffne den „Bereich für Entwickler“ (bitte in der App prüfen) auf Meta for Developers und melde dich dort mit deinem eigenen Konto an.
5. Lege unter „Meine Apps“ (bitte in der App prüfen) eine neue App an. Als Typ wähle einen Typ, der die Instagram Graph API erlaubt (bitte in der App prüfen). Als Name schlage ich „Gwens Pottery Insights“ vor (bitte in der App prüfen).
6. Füge in der App das Produkt Instagram hinzu (bitte in der App prüfen). Wähle nur das Leserecht für Insights. Der Name dieser Berechtigung lautet oft instagram_manage_insights (unverifiziert, bitte in der App prüfen). Setze keinen Haken bei Berechtigungen zum Veröffentlichen.
7. Du brauchst einen langlebigen Token, nicht den kurzlebigen aus dem „Graph API Explorer“ (bitte in der App prüfen). Der kurzlebige gilt nur wenige Stunden. Den langlebigen bekommst du, indem du den kurzlebigen gegen einen langlebigen tauschst. Oft findest du dafür den Bereich „Token“ oder einen Knopf „Langlebigen Token erzeugen“ (bitte in der App prüfen). Wie das bei dir genau läuft, ist unverifiziert, siehe Offene Fragen.
8. Bestätige die Berechtigung mit dem Knopf „Weiter“ (bitte in der App prüfen). Das App Secret, die Geheimzahl deiner App, findest du unter „Grundeinstellungen“ (bitte in der App prüfen). Auch das App Secret bleibt nur an deinem sicheren Ort.
9. Lege Token und App Secret an deinem sicheren Ort ab. Füge sie nie in einen Chat ein und speichere sie nie in einer Datei im Projektordner. Gib sie auch uns nicht weiter.

**Fertig wenn:**
- Dein Instagram Konto ist in Meta Business Suite verbunden (bitte in der App prüfen).
- Die App hat nur das Leserecht für Insights, keine Berechtigung zum Veröffentlichen (bitte in der App prüfen).
- Token und App Secret liegen an deinem sicheren Ort.
- Im Chat und in keiner Datei im Projektordner stehen der Token oder das App Secret.

**Rückmeldung an uns:** Schreib mir im Chat: Karte E erledigt. Oder schreib mir: Karte E Frage, wenn ein Name oder Knopf anders aussieht. Nenn mir dabei nie den Token und nie das App Secret.

## Karte F

**Titel:** Token alle 50 Tage erneuern

**Human Gate:** Du entscheidest, ob du diese Karte umsetzt. Voraussetzung ist Karte E.

**Warum:** Ich schlage vor, den langlebigen Token alle 50 Tage zu erneuern, bevor er abläuft. Ein langlebiger Token gilt nach meinem Stand rund 60 Tage (unverifiziert, bitte in der App prüfen). Die 50 Tage geben dir etwa 10 Tage Puffer. Den Kalendereintrag legst du selbst an, ich setze ihn nicht für dich. Vergisst du den Termin und läuft der Token ab, kann die Graph API keine Insights mehr lesen. Dann fehlen neue Zahlen, bis du einen neuen Token hast. Der Token liest nur Insights, deine Beiträge und dein Instagram Konto ändern sich dadurch nicht. In dem Fall greift Karte G als Rückfallebene. Wo du den Token ablegst, steht in Karte E unter „sicherer Ort“.

**Dauer (Minuten):** 20 pro Erneuerung (Schätzung)

**Schritte:**
1. Lege dir in deinem Kalender einen Eintrag an. Vorschlag für den Titel: Meta Token erneuern. Der erste Termin liegt 50 Tage nach dem Tag, an dem du den Token in Karte E erzeugt hast. Stell dir eine Erinnerung einen Tag vorher.
2. Schreib in den Eintrag: Token erneuern, danach den Termin 50 Tage weiter setzen.
3. Wenn der Termin kommt, öffne Meta for Developers und melde dich mit deinem eigenen Konto an. Öffne deine App unter „Meine Apps“ (bitte in der App prüfen).
4. Öffne den Bereich „Token“ (bitte in der App prüfen). Zeigt die App einen Knopf zum Verlängern, nimm ihn (bitte in der App prüfen). Sonst tausche den Token wie in Karte E, Schritt 7 beschrieben.
5. Lege den neuen Token an deinem sicheren Ort ab, wie in Karte E definiert. Ersetze dort den alten Token. Der Token gehört nie in einen Chat und nie in eine Datei im Projektordner.
6. Setze den Kalendereintrag auf 50 Tage nach heute.
7. Prüfe die Gültigkeit, die die App anzeigt (bitte in der App prüfen). Notiere dir das Datum der Erneuerung, nicht den Token.

**Fertig wenn:**
- Dein Kalender zeigt den nächsten Termin 50 Tage nach der letzten Erneuerung.
- Der neue Token liegt an deinem sicheren Ort, der alte ist dort ersetzt.
- Im Chat und in keiner Datei im Projektordner steht ein Token.

**Rückmeldung an uns:** Schreib mir im Chat: Karte F erledigt, mit dem Datum der Erneuerung. Schreib mir: Karte F Frage, wenn die App eine andere Gültigkeit anzeigt.

## Karte G

**Titel:** Wöchentliche Insights Screenshots als Rückfallebene

**Human Gate:** Du entscheidest, ob du diese Karte umsetzt. Die Karte gilt auch ohne Karte E und Karte F.

**Warum:** Ich schlage vor, jede Woche drei Screenshots deiner Instagram Insights zu machen. Das ist der Plan B, falls der Token abläuft oder die Anbindung aus Karte E nicht läuft. Die Screenshots zeigen Reichweite, Profilaufrufe und Follower der letzten 7 Tage. Du legst die Dateien selbst im Ordner MARKETING/assets/insights_screenshots/ ab. Der Ordner folgt der Ablage der Assets und wartet auf deine Bestätigung (siehe Offene Fragen).

**Dauer (Minuten):** 15 pro Woche (Schätzung)

**Schritte:**
1. Öffne die Instagram App und dein Profil @gwenspottery_official.
2. Öffne deine Insights über „Professional Dashboard“ oder „Insights“ (bitte in der App prüfen).
3. Stelle den Zeitraum auf „Letzte 7 Tage“ ein (bitte in der App prüfen).
4. Mach den ersten Screenshot mit der Reichweite. Benenne ihn so: JJJJMMTT_01_reichweite.png. JJJJMMTT ist das Datum des Tages, zum Beispiel 20261102_01_reichweite.png.
5. Mach den zweiten Screenshot mit den Profilaufrufen. Benenne ihn so: JJJJMMTT_02_profilaufrufe.png.
6. Mach den dritten Screenshot mit den Followern. Benenne ihn so: JJJJMMTT_03_follower.png.
7. Bring die drei Dateien vom Handy auf deinen Computer, über einen Weg, den du schon nutzt, etwa ein Kabel oder ein Dienst, bei dem du angemeldet bist. Lege alle drei im Ordner MARKETING/assets/insights_screenshots/ ab.
8. Prüfe vor dem Ablegen jeden Screenshot. Keine Hausnummer, keine Verkehrsschilder mit Ortsnamen, keine E Mail Adresse und keine Telefonnummer dürfen zu sehen sein. Wenn doch, schneide den Bereich weg oder lass den Screenshot weg.

**Fertig wenn:**
- Im Ordner MARKETING/assets/insights_screenshots/ liegen für jede Woche die drei Dateien JJJJMMTT_01_reichweite.png, JJJJMMTT_02_profilaufrufe.png und JJJJMMTT_03_follower.png, mit dem Datum vorn.
- Jeder Screenshot zeigt den Zeitraum „Letzte 7 Tage“ (bitte in der App prüfen).
- Alle Dateien sind PNG Bilder.
- Auf keinem Screenshot ist eine Hausnummer, eine E Mail Adresse oder eine Telefonnummer zu sehen.

**Rückmeldung an uns:** Schreib mir im Chat: Karte G erledigt, mit dem Datum der Woche. Schreib mir: Karte G Frage, wenn ein Screenshot nicht möglich ist, und sag mir, welcher.

## Offene Fragen

- **Gültigkeit des Tokens:** Die rund 60 Tage sind unverifiziert. Owner: Gwen. Human Gate: Kannst du mir bestätigen, welche Gültigkeit die App für deinen langlebigen Token angibt (bitte in der App prüfen)?
- **Weg zum langlebigen Token:** Ob die App einen Knopf zum Tauschen anbietet und wie er heißt, ist unverifiziert. Owner: Gwen. Human Gate: Kannst du mir sagen, welcher Weg bei dir funktioniert, ohne den Token zu nennen (bitte in der App prüfen)?
- **Warteschlange in Meta Business Suite:** Die Entscheidung steht, die Funktion in der App ist unverifiziert. Owner: Gwen. Human Gate: Bestätigst du, dass Meta Business Suite die Warteschlange für deine Beiträge hält (bitte in der App prüfen)?
- **Ordner für Screenshots:** Passt MARKETING/assets/insights_screenshots/ für dich? Owner: Gwen. Human Gate: Bestätigst du den Ordner, bevor du Karte G umsetzt?
- **Dauer der Karten:** Die Zeiten 45, 20 und 15 Minuten sind Schätzungen. Owner: Gwen. Human Gate: Passen die Zeiten zu deinem Alltag, oder soll ich sie anpassen?
