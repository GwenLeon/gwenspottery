# Google Unternehmensprofil: drei Produkte (Entwurf)

Status: Entwurf, nicht veröffentlicht. Eingetragen wird erst, wenn Gwen jeden Text gelesen und mit einer beantworteten Human Gate Karte freigegeben hat.

Die drei Produkttexte stehen in den Codeblöcken. Alles andere in dieser Datei sind Notizen für Gwen.

## Produkt 1: Set für vier, 16 Teile

Name: Set für vier, 16 Teile
Kosten: 350 €
Kategorie: Geschirr
Button: Anfragen
Foto: Bilder/hero_keramik.jpg

```
Mein Set für vier hat 16 Teile: vier große Teller, vier kleine Teller, vier Pasta Bowls und vier Müslischüsseln. Ich töpfere jedes Teil in Hamburg von Hand und glasiere es in Schilfgrün, darum ist jedes Stück ein Unikat. Das Steinzeug ist spülmaschinenfest und mikrowellenfest. Die Kollektion An der Nordsee ist von meinem Großvater inspiriert, von den Dünen, dem Schilf und der stürmischen See. Ich wünsche mir, dass an deinem Tisch damit neue Geschichten entstehen. Das Set wird persönlich geliefert in Hamburg, ich bringe es dir selbst vorbei. Frag einfach bei mir an, per E Mail, Telefon oder Instagram Nachricht.
```

Zeichenzahl des Textes: 617 Zeichen

## Produkt 2: Becher klein

Name: Becher klein
Kosten: 15 €
Kategorie: Becher
Button: Nachricht
Foto: [Platzhalter: das Becherfoto aus Bilder/, siehe Notiz 3]

```
Mein kleiner Becher ist aus Steinzeug und in Schilfgrün glasiert. Ich töpfere ihn in Hamburg von Hand, deshalb gleicht keiner dem anderen. Er gehört zur Kollektion An der Nordsee, die von meinem Großvater und der stürmischen See erzählt. Vielleicht wird er dein Becher für den ersten Kaffee am Morgen. Er wird persönlich geliefert in Hamburg, ich bringe ihn dir selbst vorbei. Frag einfach bei mir an, per E Mail, Telefon oder Instagram Nachricht.
```

Zeichenzahl des Textes: 447 Zeichen

## Produkt 3: Becher groß

Name: Becher groß
Kosten: 20 €
Kategorie: Becher
Button: Nachricht
Foto: [Platzhalter: das Becherfoto aus Bilder/, siehe Notiz 3]

```
Mein großer Becher ist aus Steinzeug und in Schilfgrün glasiert. Ich töpfere ihn in Hamburg von Hand, jeder ist ein Unikat. Er gehört zur Kollektion An der Nordsee, inspiriert von den Dünen und dem Schilf, die ich von meinem Großvater kenne. Er ist für die langen Gespräche gemacht, bei denen du gern noch eine Weile am Tisch sitzen bleibst. Er wird persönlich geliefert in Hamburg, ich bringe ihn dir selbst vorbei. Frag einfach bei mir an, per E Mail, Telefon oder Instagram Nachricht.
```

Zeichenzahl des Textes: 487 Zeichen

## Notizen für Gwen

1. Nichts davon ist veröffentlicht. Du trägst die Produkte selbst im Google Profil ein, nachdem du sie freigegeben hast.
2. Die Angabe spülmaschinenfest und mikrowellenfest steht nur beim Set. Sie stammt von der Produktseite (produkte.html:30). Für die Becher nennt die Produktseite keine Pflegeangabe, darum steht in den Bechertexten auch keine.
3. Für die Becher liegt in Bilder/ ein Becherfoto, dessen Dateiname noch nicht zur Vorgabe für Fotonamen passt. Bitte speichere es vor dem Hochladen mit Unterstrichen, zum Beispiel als becher_schilfgruen.jpeg, und nimm es für beide Becher. Das Foto für das Set ist Bilder/hero_keramik.jpg.
4. Die Texte nennen Telefon als Weg für Anfragen, aber keine Nummer. Bitte prüfe vor dem Eintragen, dass im Google Profil deine Telefonnummer hinterlegt ist.
5. Messung: Aufrufe und Klicks der Produkte liest du monatlich in den Insights des Google Profils ab. Sie sind aggregiert und ohne Personenbezug. Anfragen zählst du von Hand mit Datum und Produktnummer. Keine Namen notieren.
6. Die Zeichenzahlen sind von Hand gezählt. Der Test tests/test_google_produkte.py prüft sie mit len(), lief in diesem Durchgang aber noch nicht. Übergabe an einen Runner: python3 tests/test_google_produkte.py aus dem Projektordner.

## Selbstprüfung

Eine Datei constraints.yaml gibt es im Repository nicht, deshalb nenne ich die Regel IDs aus dem Auftrag.

1. no_private_address: ok
2. delivery_hamburg_only: ok
3. fixed_prices: ok
4. no_platform_automation: ok
5. external_publish: ok
6. ad_spend: ok
7. brand_voice: ok
8. forbidden_terms: ok
