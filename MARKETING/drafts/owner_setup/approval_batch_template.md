# Vorlage Wochenbatch zur Freigabe

Diese Vorlage liegt bei dir, bevor etwas veröffentlicht, eingeplant oder gesendet wird. Den Ablauf der Woche beschreibt MARKETING/WEEKLY_CYCLE.md.

Nichts wird veröffentlicht, bevor du bei einem Beitrag A angekreuzt hast. Der Status wartet auf Freigabe von Gwen gilt, bis du entschieden hast oder das Freigabefenster schließt.

## Kopf des Wochenbatches

* Erscheinungswoche: KW JJJJ_WW
* Status: wartet auf Freigabe von Gwen
* Freigabefenster: Mittwoch bis Sonntag 20:00 Uhr
* Erlaubte Status: Entwurf, wartet auf Freigabe von Gwen, freigegeben, überarbeiten, abgelehnt, offen, eingeplant, veröffentlicht

## Beitrag 1 von 3 (Dienstag)

Format:
Text:
Hashtags:
Alt Text:
Termin:
Entscheidung: [ ] A freigeben   [ ] B überarbeiten   [ ] C ablehnen
Anmerkung von Gwen:

## Beitrag 2 von 3 (Donnerstag)

Format:
Text:
Hashtags:
Alt Text:
Termin:
Entscheidung: [ ] A freigeben   [ ] B überarbeiten   [ ] C ablehnen
Anmerkung von Gwen:

## Beitrag 3 von 3 (Samstag)

Format:
Text:
Hashtags:
Alt Text:
Termin:
Entscheidung: [ ] A freigeben   [ ] B überarbeiten   [ ] C ablehnen
Anmerkung von Gwen:

Ohne eine Entscheidung bleibt ein Beitrag offen. Ein offener Beitrag bleibt in der Warteschlange, wird nicht eingeplant und nicht veröffentlicht.

## Prüfung gegen die Regeln

Stand: Die Datei constraints.yaml ist im Worktree nicht vorhanden. Die Begriffsliste stammt aus tests/test_m2_calendar.py (FORBIDDEN_TERMS). Darum sind alle Einträge unverified, bis eine Prüfung gegen constraints.yaml läuft.

* no_private_address: unverified. Keine Angaben zum Wohnort, auch keine Stadtteile, die das Zuhause verraten. Quelle: leer, bis constraints.yaml geprüft ist.
* delivery_hamburg_only: unverified. Abgabe nur persönlich in Hamburg. Quelle: leer, bis constraints.yaml geprüft ist.
* fixed_prices: unverified. Nur veröffentlichte Konditionen, keine frei erfundenen Konditionen. Quelle: leer, bis constraints.yaml geprüft ist.
* no_platform_automation: unverified. Nur offizielle Anbindungen, keine Bots. Gwen sendet selbst. Quelle: leer, bis constraints.yaml geprüft ist.
* external_publish: unverified. Veröffentlichung und Kontakt nur nach einer beantworteten Freigabe durch Gwen. Quelle: leer, bis constraints.yaml geprüft ist.
* ad_spend: unverified. Keine Werbeausgabe über 10 EUR, Kampagnen werden pausiert angelegt. Quelle: leer, bis constraints.yaml geprüft ist.
* brand_voice: unverified. Deutsch, Ich Form, keine Striche als Satzzeichen. Quelle: leer, bis constraints.yaml geprüft ist.
