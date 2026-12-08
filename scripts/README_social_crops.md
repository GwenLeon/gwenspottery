# Zuschnitt der Fotos für Woche 14.12. (Handoff)

Dieser Schritt ist ein Handoff. Gwen führt ihn beim Posten aus. Er läuft nicht automatisch und veröffentlicht nichts.

## Was das Skript macht

Ich habe das Skript so gebaut, dass es nur die Fotos aus dem Wochenplan liest, die dort als Bild stehen und im Ordner Bilder liegen. Das sind die Keramikfotos und das Hero Bild. Jedes Foto wird so groß skaliert, dass es das Format 1080x1350 ganz füllt. Danach wird mittig auf genau dieses Format geschnitten. Es entstehen keine weißen Ränder.

Die fertigen Fotos landen als JPEG mit Qualität 90 im Ordner Bilder/social. Die Originale in Bilder bleiben unverändert, und der Wochenplan wird nicht angefasst. Außerhalb von Bilder/social schreibt das Skript nichts.

Fotos, die Gwen noch aufnimmt, liefert dieses Skript nicht. Sie stehen im Wochenplan unter needs_from_gwen.

## So geht es

Gwen startet das Skript im Hauptordner des Projekts mit diesem Befehl:

```
python3 scripts/make_social_crops.py
```

Dafür braucht es das Paket Pillow. Falls es fehlt, installiert man es vorher mit:

```
python3 -m pip install Pillow
```

Ist eine Quelle kleiner als 1080x1350, wird sie vergrößert, und das Skript meldet das. Fehlt eine Quelle, meldet es sie und endet mit Fehlercode 1.

## Danach prüfen

Danach läuft dieser Test:

```
python3 -m pytest tests/test_social_jpegs_2026_12_14.py
```

Er prüft, dass jedes Bild genau 1080x1350 groß und ein JPEG ist und dass keine Ränder entstanden sind. Genau das fängt einen schlechten Zuschnitt auf. Das Skript selbst importiert der Test nicht, deshalb ist dieser Test der eigentliche Check für die Maße.
