#!/usr/bin/env python3
"""Render a reproducible PDF review plan; never claim that images were viewed.

Select every low-fill page, every current overflow page, three consecutive
pages at each present chapter, and front/back matter.  With --before, include
the current positions of source pages which overflowed in the baseline.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import json
from pathlib import Path
import re

import fitz
from PIL import Image, ImageDraw


def rows(path):
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def render(pdf, audit_dir, output, before=None, explicit=None, repaired_sources=None):
    stem = pdf.stem
    doc = fitz.open(pdf)
    digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    details = json.loads((audit_dir / (stem + ".json")).read_text())
    if digest != details["pdf_sha256"]:
        raise ValueError(f"Audit belongs to an older PDF: {stem}")
    plan = collections.defaultdict(set)
    for p in (1, 2, max(1, len(doc) - 2), max(1, len(doc) - 1), len(doc)):
        if p <= len(doc):
            plan[p].add("front/back matter")
    for p in details["low_fill_pages"]:
        plan[p].add("below60percent fill")
    for level, title, first in doc.get_toc():
        if level == 1 and any(title.startswith(key + " ") for key in details["chapters"]):
            for p in range(first, min(first + 3, len(doc) + 1)):
                plan[p].add("consecutive chapter run: " + title)
    for row in rows(audit_dir / (stem + "_overflows.tsv")):
        if float(row["pt"]) > 2:
            for p in row["physical_pages"].split(","):
                if p:
                    plan[int(p)].add("current overflow: " + row["source_page"])
    if before:
        affected = {r["source_page"] for r in rows(before / (stem + "_overflows.tsv")) if float(r["pt"]) > 2}
        for row in rows(audit_dir / (stem + "_mark_coverage.tsv")):
            source = re.sub(r"-(?:unsure|illegible|scanpage|mspage)\d+$", "", row["source_id"])
            if source in affected:
                for p in row["physical_pages"].split(","):
                    if p:
                        plan[int(p)].add("formerly overflowing source: " + source)
    if repaired_sources:
        repaired_sources=set(repaired_sources)
        for row in rows(audit_dir / (stem + "_mark_coverage.tsv")):
            source=re.sub(r"-(?:unsure|illegible|scanpage|mspage)\d+$", "", row["source_id"])
            if source in repaired_sources:
                for p in row["physical_pages"].split(','):
                    if p:
                        for q in range(max(1,int(p)-1),min(len(doc),int(p)+1)+1):
                            plan[q].add('repaired ink and neighboring context: '+source)
    for p in explicit or []:
        if 1 <= p <= len(doc):
            plan[p].add("explicit detail review")
    output.mkdir(parents=True, exist_ok=True)
    results = []
    for p in sorted(plan):
        dest = output / f"{stem}_{p:04d}.png"
        page = doc[p - 1]
        page.get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False).save(dest)
        results.append({"pdf": stem, "pdf_sha256": digest, "physical_page": p,
                        "reason": "; ".join(sorted(plan[p])), "image": str(dest), "viewed": "not recorded"})
    # Four moderately sized pages per contact sheet; detail PNGs remain intact.
    for start in range(0, len(results), 4):
        subset = results[start:start + 4]
        sheet = Image.new("RGB", (1240, 1740), "#dddddd")
        draw = ImageDraw.Draw(sheet)
        for i, record in enumerate(subset):
            im = Image.open(record["image"]).convert("RGB")
            im.thumbnail((600, 835))
            x, y = 620 * (i % 2), 870 * (i // 2)
            sheet.paste(im, (x + (620 - im.width) // 2, y + 28))
            draw.text((x + 8, y + 7), f"{stem}: physical {record['physical_page']}", fill="black")
        sheet.save(output / f"{stem}_contact_{start//4+1:03d}.jpg", quality=88)
    with (output / (stem + "_review_plan.tsv")).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(results[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)
    return {"pdf": stem, "physical_pages": len(doc), "review_pages": len(results),
            "contacts": (len(results) + 3) // 4, "pdf_sha256": digest}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, nargs="+")
    parser.add_argument("--audit", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--before", type=Path)
    parser.add_argument("--page", type=int, action="append")
    parser.add_argument("--source", action="append")
    args = parser.parse_args()
    for pdf in args.pdf:
        print(json.dumps(render(pdf, args.audit, args.output, args.before, args.page, args.source)), flush=True)


if __name__ == "__main__":
    main()
