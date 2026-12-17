#!/usr/bin/env python3
"""Make small WebP thumbnails for the case gallery.

The gallery grid shows photos at roughly 200-300 px wide, but the originals are
up to 1400 px. The website loads assets/media/thumbs/<name>.webp in the grid
(falls back to the original automatically if a thumbnail is missing) and still
opens the full-size original in the lightbox.

Run after adding new photos:  python3 tools/make-thumbs.py
Needs Pillow (pip install pillow). Existing thumbnails are skipped.
"""
import os, sys
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = [os.path.join(ROOT, "assets/media", d) for d in ("cases", "gallery", "featured")]
OUT = os.path.join(ROOT, "assets/media/thumbs")
WIDTH = 480

os.makedirs(OUT, exist_ok=True)
made = 0
for d in SRC:
    for f in sorted(os.listdir(d)):
        if not f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            continue
        dst = os.path.join(OUT, os.path.splitext(f)[0] + ".webp")
        if os.path.exists(dst) and "--force" not in sys.argv:
            continue
        im = ImageOps.exif_transpose(Image.open(os.path.join(d, f))).convert("RGB")
        if im.width > WIDTH:
            im = im.resize((WIDTH, round(im.height * WIDTH / im.width)), Image.LANCZOS)
        im.save(dst, "WEBP", quality=80, method=6)
        made += 1
print(f"{made} thumbnail(s) written to assets/media/thumbs/")
