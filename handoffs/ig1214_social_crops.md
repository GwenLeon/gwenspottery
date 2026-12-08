# ig1214 Handoff, Zuschnitt der Fotos zum Posten

Ich habe diese Datei nur geschrieben. Ich habe keinen Befehl ausgeführt, nichts installiert und nichts unter `Bilder/` angefasst. Der Zuschnitt passiert erst beim Posten.

## Ziel

Die Kopie für den Bechermittwoch heißt:

`Bilder/social/2026-12-14-becher.jpg`

Sie entsteht aus dem Original `Bilder/keramik-becher-schilfgruen.jpeg`. Dieses Original ist das Foto des Beitrags `bechermittwoch` in `MARKETING/schedule/2026-12-14.json`.

## Befehle zum Posten

Diese Befehle führe ich nicht aus. Gwen führt sie beim Posten aus dem Projektordner aus.

```sh
sips -s format jpeg --resampleWidth 1080 Bilder/keramik-becher-schilfgruen.jpeg --out Bilder/social/2026-12-14-becher.jpg
sips -c 1350 1080 Bilder/social/2026-12-14-becher.jpg
```

Der erste Befehl macht eine JPEG Kopie, die 1080 px breit ist. Der zweite Befehl schneidet sie auf 1080x1350 zu, also im Format 4:5. Bei `sips -c` steht die Höhe vor der Breite. Ob `sips` dabei mittig schneidet, habe ich nicht geprüft. Ist das Foto nach dem ersten Schritt niedriger als 1350 px, bricht der zweite Befehl ab. Das muss Gwen beim Posten kurz prüfen.

Alternative mit Pillow: Das Skript `scripts/make_social_crops.py` skaliert das Foto so, dass es das Ziel ganz bedeckt, und schneidet danach mittig auf 1080x1350 zu. Es entstehen keine Ränder. Das Skript schreibt aber nach dem Muster `Bilder/social/2026-12-14-<post_id>-<n>.jpg`. Für den Becher wäre das `2026-12-14-bechermittwoch-1.jpg` und nicht `2026-12-14-becher.jpg`. Wer das Skript nutzt, gleicht den Namen vorher ab. Es läuft nur, wenn Gwen es startet.

## Originale bleiben, wie sie sind

Ich verändere die Originale nie. Die Fotos unter `Bilder/` bleiben, wie sie sind. Der Wochenplan zeigt weiter auf die Originale, bis Gwen den Beitrag postet. Erst dann kommt die Kopie aus `Bilder/social/` in den Beitrag.

## Zurückgestellt bis zum Posten

Diese beiden Punkte schiebe ich auf den Zeitpunkt des Postens. Sie sind bewusst offen und nicht vergessen. Die Zurückstellung folgt D-380.

- c1: Die Kopien sind 1080 px breite JPEG Dateien im Format 4:5 oder 1:1. Gwen prüft das beim Erstellen der Kopie.
- c4: Wenn der Beitrag gepostet wird, zeigt das Feld `media` in der JSON Datei auf `Bilder/social/2026-12-14-*.jpg`. Bis dahin steht dort das Original. Diese Umstellung passiert erst beim Posten.

## Freigabe

owner_approved: false

Nichts wird veröffentlicht, geplant oder hochgeladen. Der Vorschlagstext für Mittwoch, 16.12. ist noch nicht freigegeben. Erst wenn Gwen ihn freigibt, geht der Beitrag online.
