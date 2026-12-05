#!/usr/bin/env python3
"""Render exact PDF versions for human-style visual review; not a proof test."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import fitz
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument("pdf", type=Path)
ap.add_argument("destination", type=Path)
ap.add_argument("--pages", default="")
args = ap.parse_args()
args.destination.mkdir(parents=True, exist_ok=True)
doc = fitz.open(args.pdf)
selected = sorted({int(x) for x in args.pages.split(",") if x}) or list(range(1, len(doc) + 1))
thumbs = []
for number in selected:
    page = doc[number - 1]
    pix = page.get_pixmap(matrix=fitz.Matrix(1.25, 1.25), alpha=False)
    path = args.destination / f"page_{number:03d}.png"
    pix.save(path)
    im = Image.open(path).convert("RGB")
    im.thumbnail((400, 565))
    thumbs.append((number, im.copy()))
sheets = []
for start in range(0, len(thumbs), 6):
    sheet = Image.new("RGB", (1240, 1200), "#dddddd")
    draw = ImageDraw.Draw(sheet)
    for j, (number, im) in enumerate(thumbs[start:start + 6]):
        x, y = 10 + (j % 3) * 410, 25 + (j // 3) * 590
        sheet.paste(im, (x, y))
        draw.text((x, y - 18), f"PDF page {number}", fill="black")
    path = args.destination / f"sheet_{start // 6 + 1:02d}.png"
    sheet.save(path)
    sheets.append(str(path))
receipt = {"pdf": str(args.pdf.resolve()), "sha256": hashlib.sha256(args.pdf.read_bytes()).hexdigest(),
           "page_count": len(doc), "rendered_pages": selected, "sheets": sheets,
           "created_utc": datetime.now(timezone.utc).isoformat(),
           "scope": "Rendered only. Actual visual observations must be recorded separately."}
(args.destination / "render_manifest.json").write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps(receipt))
