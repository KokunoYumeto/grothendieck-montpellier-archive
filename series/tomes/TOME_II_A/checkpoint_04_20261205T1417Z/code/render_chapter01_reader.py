#!/usr/bin/env python3
"""Render a frozen reader-edition PDF and record page hashes for visual review."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

import fitz
from PIL import Image, ImageDraw


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--dpi", type=int, default=110)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(args.pdf)
    prefix = args.out / "reader"
    poppler = shutil.which("pdftoppm")
    if poppler:
        subprocess.run([poppler, "-r", str(args.dpi), "-png", str(args.pdf), str(prefix)], check=True)
        raw = sorted(args.out.glob("reader-*.png"))
        for i, path in enumerate(raw, 1):
            path.rename(args.out / f"page_{i:03}.png")
    else:
        for i, page in enumerate(doc, 1):
            page.get_pixmap(matrix=fitz.Matrix(args.dpi / 72, args.dpi / 72)).save(args.out / f"page_{i:03}.png")
    pages = []
    for i, page in enumerate(doc, 1):
        path = args.out / f"page_{i:03}.png"
        text = page.get_text()
        pages.append({"pdf_page": i, "printed_label": page.get_label(), "image": path.name,
                      "image_sha256": sha(path), "text_sha256": hashlib.sha256(text.encode()).hexdigest(),
                      "text_start": text[:250]})
    sheets = []
    thumb_w, thumb_h, pad, caption_h = 504, 720, 8, 24
    per_sheet = 8
    for start in range(0, len(doc), per_sheet):
        sheet = Image.new("RGB", (2 * (thumb_w + pad) + pad, 4 * (thumb_h + caption_h + pad) + pad), "#d2d2d2")
        draw = ImageDraw.Draw(sheet)
        for offset, page_index in enumerate(range(start, min(start + per_sheet, len(doc)))):
            x = pad + (offset % 2) * (thumb_w + pad)
            y = pad + (offset // 2) * (thumb_h + caption_h + pad)
            draw.text((x, y + 3), f"Reader PDF {page_index + 1}; printed {pages[page_index]['printed_label']}", fill="black")
            with Image.open(args.out / pages[page_index]["image"]) as im:
                im = im.convert("RGB")
                im.thumbnail((thumb_w, thumb_h))
                sheet.paste(im, (x, y + caption_h))
        path = args.out / f"sheet_{start // per_sheet + 1:02}.png"
        sheet.save(path)
        sheets.append({"image": path.name, "sha256": sha(path), "pages": list(range(start + 1, min(start + per_sheet, len(doc)) + 1))})
    manifest = {"input_pdf": str(args.pdf), "pdf_sha256": sha(args.pdf), "pdf_bytes": args.pdf.stat().st_size,
                "page_count": len(doc), "dpi": args.dpi, "renderer": poppler or "PyMuPDF",
                "pages": pages, "contact_sheets": sheets}
    (args.out / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({k: manifest[k] for k in ["pdf_sha256", "pdf_bytes", "page_count", "dpi", "renderer"]}))


if __name__ == "__main__":
    main()
