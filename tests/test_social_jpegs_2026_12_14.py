"""Checks for the 2026-12-14 social crops in Bilder/social/.

The crops are produced by a script that this test does not import or run.
Until the owner's photos are cropped, there are no files and every test skips.
"""

import struct
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
CROP_GLOB = "Bilder/social/2026-12-14-*.jpg"
SOCIAL_DIR = "Bilder/social/"
EXPECTED_SIZE = (1080, 1350)  # 4:5 portrait
SOF_MARKERS = {0xC0, 0xC2}  # baseline and progressive frame headers


def crop_files():
    return sorted(ROOT.glob(CROP_GLOB))


def jpeg_size(data):
    """Return (width, height) from the first SOF0 or SOF2 marker, using only the bytes."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing SOI bytes FF D8")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"expected a marker at offset {pos}")
        marker = data[pos + 1]
        if marker == 0xFF:  # fill byte, step over it
            pos += 1
            continue
        # Markers without a length field: TEM, RSTn, SOI, EOI
        if marker == 0x01 or 0xD0 <= marker <= 0xD9:
            pos += 2
            continue
        (segment_length,) = struct.unpack(">H", data[pos + 2:pos + 4])
        if marker in SOF_MARKERS:
            # Segment layout: length (2), precision (1), height (2), width (2)
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + segment_length
    raise ValueError("no SOF0 or SOF2 marker found")


def test_social_jpegs_are_1080x1350():
    files = crop_files()
    if not files:
        pytest.skip("no 2026-12-14 social crops yet")
    for path in files:
        width, height = jpeg_size(path.read_bytes())
        assert (width, height) == EXPECTED_SIZE, (path.name, width, height)


def test_no_padding_borders():
    files = crop_files()
    if not files:
        pytest.skip("no 2026-12-14 social crops yet")
    Image = pytest.importorskip("PIL.Image")
    for path in files:
        with Image.open(path) as image:
            rgb = image.convert("RGB")
            width, height = rgb.size
            corners = [
                rgb.getpixel((0, 0)),
                rgb.getpixel((width - 1, 0)),
                rgb.getpixel((0, height - 1)),
                rgb.getpixel((width - 1, height - 1)),
            ]
        # A padded crop shows one flat colour in every corner
        assert len(set(corners)) > 1, (path.name, corners)


def test_originals_unchanged():
    files = crop_files()
    if not files:
        pytest.skip("no 2026-12-14 social crops yet")
    try:
        result = subprocess.run(
            ["git", "diff", "--name-only", "--", "Bilder"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
    except (FileNotFoundError, OSError):
        pytest.skip("git is not available")
    assert result.returncode == 0, result.stderr
    changed = [line.strip() for line in result.stdout.splitlines() if line.strip()]
    outside = [path for path in changed if not path.startswith(SOCIAL_DIR)]
    assert not outside, outside
