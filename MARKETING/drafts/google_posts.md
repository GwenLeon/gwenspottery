# Google Unternehmensprofil: vier Beiträge (Entwurf)

Status: Entwurf, nicht veröffentlicht. Veröffentlicht wird erst, wenn Gwen jeden Text gelesen und mit einer beantworteten Human Gate Karte freigegeben hat.

Die vier Beiträge stehen in den Codeblöcken. Alles andere in dieser Datei sind Notizen für Gwen.

---

## Beitrag 1: Kollektion An der Nordsee

Button: Mehr erfahren, Link https://gwenspottery.de
Foto: Bilder/keramik-schalen-schilfgruen-leinen.jpeg

```
Meine neue Kollektion heißt An der Nordsee. Sie ist von meinem Großvater inspiriert, von den Dünen, dem Schilf und der stürmischen See. Ich glasiere alles in Schilfgrün, und jedes Stück forme ich in Hamburg von Hand. Schau gern auf gwenspottery.de vorbei, oder schreib mir per Mail an info@gwenspottery.de, ruf unter +49 162 6425430 an oder schick mir eine Nachricht auf Instagram bei @gwenspottery_official.
```

Zeichenzahl des Textes: 411 Zeichen

Messung: Website Klicks aus den Insights des Google Unternehmensprofils, pro Monat. Anfragen per Mail oder Instagram zählst du von Hand in einer Liste mit Datum und dem Vermerk "Beitrag 1". Keine Namen notieren.

---

## Beitrag 2: Set für vier Personen, 16 Teile, 350 €

Button: Mehr erfahren, Link https://gwenspottery.de
Foto: Bilder/keramik-set-16-teilig-nordsee.jpeg

```
Das Set mit 16 Teilen ist für vier Personen gedacht und kostet 350 €. Ich töpfere jedes Teil von Hand und glasiere es in Schilfgrün. Du willst wissen, ob es zu deinem Tisch passt? Schreib mir per Mail an info@gwenspottery.de, ruf unter +49 162 6425430 an oder schick mir eine Nachricht auf Instagram bei @gwenspottery_official.
```

Zeichenzahl des Textes: 326 Zeichen

Messung: Website Klicks aus den Insights des Google Unternehmensprofils, pro Monat. Anfragen per Mail oder Instagram zählst du von Hand in einer Liste mit Datum und dem Vermerk "Beitrag 2". Keine Namen notieren.

---

## Beitrag 3: Zwei Becher, 15 € und 20 €

Button: Anrufen, Nummer +49 162 6425430
Foto: Bilder/keramik-becher-schilfgruen.jpeg

```
Meine Becher gibt es in zwei Größen, der kleine kostet 15 €, der große 20 €. Jeder Becher ist ein Unikat, von Hand gemacht und in Schilfgrün glasiert. Du willst einen davon? Dann melde dich per Mail an info@gwenspottery.de, ruf unter +49 162 6425430 an oder per Nachricht auf Instagram bei @gwenspottery_official.
```

Zeichenzahl des Textes: 316 Zeichen

Messung: Anrufe aus den Insights des Google Unternehmensprofils, pro Monat. Anfragen per Mail oder Instagram zählst du von Hand in einer Liste mit Datum und dem Vermerk "Beitrag 3". Keine Namen notieren.

---

## Beitrag 4: Anfrage und Lieferung in Hamburg

Button: Anrufen, Nummer +49 162 6425430
Foto: Bilder/keramik-set-schilfgruen-hamburg.jpeg

```
Du hast Lust auf ein Stück oder willst wissen, was zu dir passt? Schreib mir per Mail an info@gwenspottery.de, ruf unter +49 162 6425430 an oder schick mir eine Nachricht auf Instagram bei @gwenspottery_official. Ich liefere nur persönlich in Hamburg. Wohnst du außerhalb von Hamburg, kann ich dir leider nicht liefern.
```

Zeichenzahl des Textes: 319 Zeichen

Messung: Anrufe aus den Insights des Google Unternehmensprofils, pro Monat. Anfragen per Mail oder Instagram zählst du von Hand in einer Liste mit Datum und dem Vermerk "Beitrag 4". Keine Namen notieren.

---

## Zur Messung

- Die Website erfasst keine Besuche und setzt keine Analysedienste ein (datenschutz.html:387). Deshalb hängen wir keine UTM Parameter an die Links, denn sie würden nirgends ausgewertet.
- Die Zahlen für Klicks und Anrufe kommen aus den Insights von Google. Sie sind aggregiert und ohne Personenbezug.
- Anfragen zählst du nur als Zahl mit Datum und Beitragsnummer. Namen oder Nachrichteninhalte legst du nicht ab.

## Selbstprüfung

Geprüft gegen die Regeln aus dem Auftrag. Eine Datei constraints.yaml gibt es im Repository nicht, deshalb nenne ich hier die Regel IDs aus dem Auftrag.

- no_private_address: ok, nur Hamburg genannt
- delivery_hamburg_only: ok, nur persönliche Lieferung in Hamburg
- fixed_prices: ok, nur 350 €, 15 € und 20 €, keine Nachlässe
- no_platform_automation: ok, nur Entwurf, keine Automatisierung
- external_publish: ok, nichts veröffentlicht oder gesendet
- ad_spend: ok, keine Werbeausgaben
- brand_voice: ok, Ich und du Form, keine Striche als Satzzeichen in den Texten
- forbidden_terms: ok, Wortliste aus dem Auftrag in den Texten nicht enthalten
- Telefon: ok, Nummer +49 162 6425430 steht auf index.html:1212 und impressum.html:329

Vor dem Veröffentlichen prüfen: Die Telefonnummer im Google Unternehmensprofil muss +49 162 6425430 sein, sonst zeigt der Button Anrufen eine andere Nummer.

Zeichenzahlen sind von Hand gezählt. Der Test tests/test_google_posts.py prüft sie mit len(). Der Test ist in diesem Lauf noch nicht ausgeführt worden. Übergabe an einen Runner: `python3 -m pytest tests/test_google_posts.py -q` aus dem Projektordner.
