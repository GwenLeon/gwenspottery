# Anzeige auf Instagram, Entwurf

Nur ein Entwurf. Nichts ist angelegt, geschaltet oder bezahlt. Die Anzeige wird pausiert angelegt und startet erst, wenn 9 Beiträge aus dem Redaktionskalender live sind und Gwen sie freigibt.

## Einstellungen

1. Budget: 10 EUR Gesamtbudget, Laufzeit 7 Tage.
2. Ziel: Nachrichten an Gwen per Direktnachricht auf Instagram.
3. Ort: Hamburg plus 25 km.
4. Alter: 28 bis 60.
5. Interessen: Keramik, Wohnen und Einrichten, Geschirr, Kochen, Nachhaltigkeit, Slow Living.
6. Platzierung: nur Instagram, also Feed und Reels. Alle anderen Platzierungen abwählen.
7. Status: pausiert angelegt.
8. Start: erst wenn 9 Beiträge live sind und Gwen die Freigabe gibt.

## Anzeigentext

Variante A (114 Zeichen):

> Ich töpfere Geschirr in Hamburg, in Schilfgrün wie die Nordsee. Set für vier, 16 Teile, 350 EUR. Schreib mir gern!

Variante B (120 Zeichen):

> Ich töpfere jedes Stück selbst, inspiriert von der Nordsee. Persönlich geliefert in Hamburg. Schreib mir eine Nachricht.

Die Zahlen sind von Hand gezählt. tests/test_m3_anzeige.py prüft sie mit len() auf dem genauen Text.

## Welcher Beitrag verstärkt wird

Slot 7 aus dem Redaktionskalender (m2_calendar.md, Woche 3): das Carousel "Das Set in 16 Teilen, was ist drin". Es zeigt das Set für vier und nennt 350 EUR, das passt zu beiden Varianten. Wenn die Anzeige startet, sind 9 Beiträge live, Slot 7 ist also schon veröffentlicht.

## Schritte zum pausierten Anlegen (macht Gwen selbst)

1. In der offiziellen Meta Business Suite eine neue Kampagne mit dem Ziel Nachrichten anlegen.
2. Die Einstellungen von oben eintragen: 10 EUR Gesamtbudget, Laufzeit 7 Tage, Hamburg plus 25 km, 28 bis 60, nur Instagram.
3. Slot 7 als Beitrag wählen und Variante A oder B als Text einsetzen.
4. Die Kampagne pausiert speichern, nicht veröffentlichen.
5. Erst nach 9 Beiträgen live und Gwens Freigabe auf Start drücken.

## Auswertung

Nach 7 Tagen in den eingebauten Berichten von Instagram und Meta nachsehen: Nachrichten, Kosten pro Nachricht, Profilbesuche, neue Follower. Es gibt kein zusätzliches Tracking und keinen Pixel. Ab 3 echten Nachrichten mit Interesse am Set lohnt es sich, den Test zu wiederholen.

## Karte für Gwen: Freigabe der Ausgabe

> Anzeige auf Instagram, Freigabe nötig
>
> 10 EUR Gesamtbudget, Laufzeit 7 Tage. Hamburg plus 25 km, 28 bis 60, Ziel Nachrichten, nur Instagram. Verstärkt wird Slot 7, das Carousel zum Set. Die Kampagne liegt pausiert bereit und startet erst, wenn 9 Beiträge live sind.
>
> Text A: Ich töpfere Geschirr in Hamburg, in Schilfgrün wie die Nordsee. Set für vier, 16 Teile, 350 EUR. Schreib mir gern!
>
> Text B: Ich töpfere jedes Stück selbst, inspiriert von der Nordsee. Persönlich geliefert in Hamburg. Schreib mir eine Nachricht.
>
> A) Freigabe mit Text A
> B) Freigabe mit Text B
> C) Noch nicht starten
> D) Eigener Vorschlag

## Prüfung der Regeln

constraints.yaml liegt nicht im Arbeitsordner. Den Befehl pytest tests/test_m3_anzeige.py konnte ich in dieser Sitzung nicht ausführen, er braucht eine Freigabe, die hier niemand geben kann. Deshalb ist keine Regel als ok markiert.

1. brand_voice: nicht geprüft, Test nicht gelaufen und constraints.yaml fehlt.
2. fixed_prices: nicht geprüft, Test nicht gelaufen und constraints.yaml fehlt.
3. delivery_hamburg_only: nicht geprüft, Test nicht gelaufen und constraints.yaml fehlt.
4. ad_spend: nicht geprüft, Test nicht gelaufen und constraints.yaml fehlt. Dieser Entwurf ist nicht als ad_spend markiert, die Ausgabe hängt an der Karte oben.
5. no_private_address: nicht geprüft, Test nicht gelaufen und constraints.yaml fehlt.

Zum Nachholen: pytest tests/test_m3_anzeige.py ausführen und danach die Muster aus constraints.yaml gegen diese Datei laufen lassen.
