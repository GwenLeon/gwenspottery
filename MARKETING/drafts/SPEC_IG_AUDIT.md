# Spec Karte m1-spec-ig-audit: Instagram Audit

Stand: 28. Oktober 2026. Diese Karte ist intern und wird nicht veröffentlicht. Ich, Gwen, lege hier fest, woher der Audit für das Profil @gwenspottery_official seine Fakten nimmt, welche Punkte ich prüfe und wie ich mit fehlenden Fakten umgehe.

## 1. Erlaubte Quellen

Es gibt nur die drei Quellen unten. Alles andere ist verboten: kein Login, kein Scraping, keine Automatisierung.

1. Brief Fakten
Ort: Auftragstext der Factory Aufgabe m1-spec-ig-audit. Der Brief liegt nicht im Repository. Gelesen am 28. Oktober 2026.
Inhalt: etwa 11 Follower, 5 Beiträge, englische Bio, kein Call to Action (CTA).
Hinweis: Diese Werte sind nicht live geprüft. Der Audit weist sie als Stand aus dem Brief aus.

2. MARKETING/MARKETING_PLAN.md, Abschnitt 4 "Instagram auf den neuesten Stand bringen"
Ort: Datei MARKETING/MARKETING_PLAN.md im Repository, Kopfzeile "Stand 25. Oktober 2026". Gelesen am 28. Oktober 2026.
Verwendbar aus Abschnitt 4: Profil @gwenspottery_official, der Bio Vorschlag mit den Zeilen "Handgetöpfertes Geschirr aus Hamburg", "Kollektion An der Nordsee in Schilfgrün", "Anfragen per Nachricht" und dem Link gwenspottery.de, sowie die Highlights Kollektion, Über Gwen und Anfragen.
Alle anderen Abschnitte des Marketing Plans bleiben außen vor. Ich übernehme nichts aus ihnen in den Audit.

3. Owner Screenshot, nur falls vorhanden
Im Repository liegt am 28. Oktober 2026 keine Screenshot Datei unter MARKETING/drafts oder MARKETING/assets.
Ablageort Screenshot: Owner To do
Owner To do: In welchem Ordner liegt der Owner Screenshot des Instagram Profils, und von welchem Datum stammt er?

Constraint Prüfung: Ich habe am 28. Oktober 2026 nach der Datei constraints.yaml gesucht. Sie ist im Worktree nicht vorhanden. Deshalb prüfe ich die Karte und den Audit gegen den Brief und die Projektregeln in CLAUDE.md (keine Adresse, nur Hamburg, keine Lieferversprechen, keine Rabatte, nur die drei Preise, keine Bindestriche als Satzzeichen, Ich Form).
Owner To do: Wenn constraints.yaml an einem anderen Ort liegt, nenne mir bitte den Pfad.

## 2. Checkliste

Ich prüfe jeden Punkt unten. Ist ein Punkt im Profil nicht sichtbar oder fehlt ein Fakt, gilt die Logik aus Abschnitt 3.

UI Labels
1. Name Feld
2. Bio
3. Link in Bio
4. Kontoart (Business oder Creator)
5. Kontaktbuttons (E Mail, Anruf, Wegbeschreibung)

Stimme
1. Deutsch, Ich Form, warm, norddeutsch und zurückhaltend.
2. Nur Hamburg als Ort. Keine Adresse und kein Stadtteil.
3. Keine Lieferversprechen.
4. Keine Rabatte und keine Angebote.
5. Nur die Preise 350 EUR, 15 EUR und 20 EUR.
6. Schilfgrün, nie olivgrün.

## 3. Owner To do Logik

1. Jeder Fakt, der in keiner der drei Quellen steht, wird im Audit als "Owner To do: <Frage>" markiert. Ich rate nie.
2. Echter Profilname, Owner To do: Wie lautet der Name im Name Feld?
3. Linkziel, Owner To do: Wohin führt der Link in Bio?
4. Aktuelle Kontoart, Owner To do: Ist das Konto ein Business oder ein Creator Konto?
5. Sichtbare Buttons, Owner To do: Welche Kontaktbuttons sind im Profil sichtbar?
6. Ablageort Screenshot, Owner To do: siehe Abschnitt 1.
7. Kann ich einen Punkt ohne diesen Fakt nicht prüfen, lautet der Befund "nicht prüfbar".
8. Zu jedem Befund gehört ein Fix, der ohne den fehlenden Fakt auskommt. Beispiel: Fehlt der echte Profilname, schlage ich die Bio Zeilen aus Abschnitt 4 des Marketing Plans als Vorschlag vor und ändere den Namen nicht.
9. Du entscheidest, ob der Fix umgesetzt wird. Ich veröffentliche und ändere am Profil nichts.

Status: Entwurf
