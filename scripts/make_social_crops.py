"""Zuschnitt der Fotos für die Beiträge der Woche 14.12. auf 1080x1350 (4:5).

Handoff: Gwen führt dieses Skript beim Posten aus. Es läuft nicht automatisch.
Die Anleitung steht in scripts/README_social_crops.md.

Pro Foto:
1. Das Foto wird so skaliert, dass es das Ziel ganz bedeckt (fill).
2. Danach wird mittig auf genau 1080x1350 zugeschnitten (centre crop).
   Es entstehen keine Ränder.

Lesen: nur die Fotos aus dem Wochenplan, die dem Muster SOURCE_PATTERN
entsprechen, und der Wochenplan selbst.
Schreiben: nur JPEG Dateien direkt in Bilder/social/. Sonst nichts.
"""

import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEDULE = ROOT / "MARKETING" / "schedule" / "2026-12-14.json"
OUT_DIR = ROOT / "Bilder" / "social"
WEEK = "2026-12-14"
TARGET_SIZE = (1080, 1350)  # 4:5 Hochformat
JPEG_QUALITY = 90
SOURCE_PATTERN = r"Bilder/(keramik-[a-z0-9-]+\.jpeg|hero_keramik\.jpg)"


def cover_size(src_w, src_h, dst_w, dst_h):
    """Kleinste Größe, die das Ziel ganz bedeckt. Nie kleiner als das Ziel."""
    scale = max(dst_w / src_w, dst_h / src_h)
    return max(dst_w, math.ceil(src_w * scale)), max(dst_h, math.ceil(src_h * scale))


def centre_box(width, height, dst_w, dst_h):
    """Box für den mittigen Zuschnitt (left, top, right, bottom)."""
    left = (width - dst_w) // 2
    top = (height - dst_h) // 2
    return left, top, left + dst_w, top + dst_h


def is_source_allowed(media):
    """Nur ganze Treffer des Musters gelten. ../ und Unterordner werden abgelehnt."""
    return re.fullmatch(SOURCE_PATTERN, media) is not None


def output_path(post_id, n):
    """Zielpfad Bilder/social/<WEEK>-<post_id>-<n>.jpg, mit Prüfung gegen Ausbrechen."""
    target = OUT_DIR / f"{WEEK}-{post_id}-{n}.jpg"
    if target.resolve().parent != OUT_DIR.resolve():
        raise ValueError(f"Ziel liegt nicht in Bilder/social: {target}")
    return target


def main():
    try:
        from PIL import Image, ImageOps
    except ImportError:
        print("Pillow fehlt. Bitte vorher installieren: python3 -m pip install Pillow")
        return 1

    with SCHEDULE.open(encoding="utf-8") as handle:
        schedule = json.load(handle)

    exit_code = 0
    for post in schedule.get("posts", []):
        post_id = post["id"]
        n = 0
        for media in post.get("media", []):
            if not is_source_allowed(media):
                print(f"Übersprungen, nicht im erlaubten Muster: {media}")
                continue
            source = ROOT / media
            if not source.is_file():
                print(f"Quelle fehlt, bitte prüfen: {media}", file=sys.stderr)
                exit_code = 1
                continue

            n += 1
            target = output_path(post_id, n)
            with Image.open(source) as opened:
                # Kamerafotos tragen die Drehung in den EXIF Daten. Erst drehen, dann in RGB wandeln.
                image = ImageOps.exif_transpose(opened).convert("RGB")
                width, height = image.size
                if width < TARGET_SIZE[0] or height < TARGET_SIZE[1]:
                    print(f"Hinweis, Quelle ist kleiner als das Ziel und wird vergrößert: {media}")
                fill_w, fill_h = cover_size(width, height, *TARGET_SIZE)
                filled = image.resize((fill_w, fill_h), Image.Resampling.LANCZOS)
                cropped = filled.crop(centre_box(fill_w, fill_h, *TARGET_SIZE))

            OUT_DIR.mkdir(parents=True, exist_ok=True)
            cropped.save(target, "JPEG", quality=JPEG_QUALITY)
            print(f"geschrieben: {target.relative_to(ROOT)}")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
