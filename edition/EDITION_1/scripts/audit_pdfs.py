#!/usr/bin/env python3
"""Audit final or baseline PDFs: log diagnostics, links, source coverage, fill.

PDF visual review is a separate recorded human/model action. This script never
claims that producing a PNG constitutes viewing it.
"""
from __future__ import annotations

import argparse
import bisect
import collections
import csv
import hashlib
import json
from pathlib import Path
import re

import fitz


def rows(p):
    if not p.exists():
        return []
    with p.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def write_rows(path, data, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(data)


def tex_sources(tex):
    starts = []
    current = "front matter"
    for i, line in enumerate(tex.splitlines(), 1):
        if line.startswith("% BEGIN_SOURCE "):
            current = line.split()[2]
            starts.append((i, current))
        elif line.startswith("% END_SOURCE "):
            starts.append((i + 1, "between source scans"))
    return starts


def log_overflows(log, tex):
    starts = tex_sources(tex)
    lines = [x[0] for x in starts]
    found = []
    pattern = re.compile(r"Overfull \\([hv])box \(([\d.]+)pt too (wide|high)\)([^\n]*)(.*?)(?=\n\n|\nOverfull|\Z)", re.S)
    for n, match in enumerate(pattern.finditer(log), 1):
        chunk = match.group(4) + match.group(5)
        locator = re.search(r"at lines? (\d+)(?:--(\d+))?", chunk)
        if not locator:
            locator = re.search(r"l\.(\d+)", chunk)
        line = int(locator[1]) if locator else 0
        if locator and line == 0 and len(locator.groups()) > 1 and locator[2]:
            line = int(locator[2])
        index = bisect.bisect_right(lines, line) - 1
        source = starts[index][1] if index >= 0 else "front matter"
        if not line or source == "front matter":
            # TeX's output routine and boxed displays sometimes omit a source
            # line. Use the explicit source context in the preceding log,
            # rather than silently classing an authorial chart as frontmatter.
            contexts = list(re.finditer(r"ARCHIVE-SOURCE (\S+) scan (\d+)", log[:match.start()]))
            if contexts:
                context = contexts[-1]
                source = context[1] + "_scan" + f"{int(context[2]):03d}"
        found.append({"ordinal": n, "axis": match[1], "pt": float(match[2]), "tex_line": line, "source_page": source,
                      "excerpt": (match.group(0)[:1200]).replace("\x00", "")})
    return found


def meaningful_content(page):
    """Body-coordinate bounds, excluding folio/header and scan-margin metadata.

    A4 portrait body begins at x20mm and ends at x182mm. On a landscape page,
    use the analogous physical margins rather than treating the rotated body
    as a narrow strip. All vector drawings within the body are content.
    """
    w, h = page.rect.width, page.rect.height
    # PyMuPDF extracts text/drawing coordinates before the PDF /Rotate. The
    # requested measure uses the physical page as viewed, including landscape.
    def physical_rect(bounds):
        return fitz.Rect(bounds) * page.rotation_matrix
    # Header/footer are outside this band in edition-book.sty.
    band = fitz.Rect(49, 50, w - 70, h - 48)
    rects, words = [], 0
    for block in page.get_text("dict")["blocks"]:
        if block.get("type") == 1:
            r = physical_rect(block["bbox"])
            if r.intersects(band):
                rects.append(r & band)
            continue
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                if not span.get("text", "").strip():
                    continue
                r = physical_rect(span["bbox"])
                if r.intersects(band) and r.x0 < band.x1 - 1 and r.y0 >= band.y0:
                    rects.append(r & band)
                    words += len(span["text"].split())
    for drawing in page.get_drawings():
        r = physical_rect(drawing["rect"])
        if r.intersects(band) and r.y1 >= band.y0 and r.y0 <= band.y1:
            rects.append(r & band)
    if not rects:
        return 0.0, 0.0, 0, []
    top, bottom = min(r.y0 for r in rects), max(r.y1 for r in rects)
    return top, bottom, words, rects


def audit(pdf, output, phase):
    stem = pdf.stem
    tex = pdf.with_suffix(".tex").read_text(encoding="utf-8")
    log = pdf.with_suffix(".log").read_text(encoding="utf-8", errors="replace")
    manifest_path = pdf.parent / "reports" / (stem + ".json")
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    expected = rows(pdf.parent / "reports" / (stem + "_marks.tsv"))
    runtime = rows(pdf.with_suffix(".archive-links.tsv"))
    by_numeric = {r["marker"]: r for r in runtime}
    by_source = {r["source_id"]: r for r in runtime}
    doc = fitz.open(pdf)
    actual, link_errors, physical = set(), [], collections.defaultdict(set)
    page_rows, external_count, internal_count, arch_annotations = [], 0, 0, 0
    fonts = []
    for page in doc:
        for link in page.get_links():
            if link.get("kind") == fitz.LINK_URI:
                external_count += 1
            else:
                internal_count += 1
            xref = link.get("xref", 0)
            if not xref:
                continue
            key_type, key_value = doc.xref_get_key(xref, "NM")
            if key_type != "string" or not key_value.startswith("ARCH"):
                continue
            arch_annotations += 1
            for marker in key_value[4:].split(","):
                record = by_numeric.get(marker)
                if not record:
                    link_errors.append({"page": page.number + 1, "marker": marker, "error": "PDF marker absent from runtime ledger"})
                    continue
                actual.add(record["source_id"])
                physical[record["source_id"]].add(page.number + 1)
                if link.get("uri") != record["url"]:
                    link_errors.append({"page": page.number + 1, "marker": record["source_id"], "error": "PDF URI does not equal source URI", "pdf_uri": link.get("uri"), "source_uri": record["url"]})
                if "\\#" in (link.get("uri") or ""):
                    link_errors.append({"page": page.number + 1, "marker": record["source_id"], "error": "TeX escape backslash in URI"})
        top, bottom, words, rects = meaningful_content(page)
        page_rows.append({"pdf": stem, "physical_page": page.number + 1, "width_pt": round(page.rect.width, 3), "height_pt": round(page.rect.height, 3), "rotation_degrees": page.rotation,
                          "top_content_pt": round(top, 3), "bottom_content_pt": round(bottom, 3), "bottom_fraction": round(bottom / page.rect.height, 6),
                          "below_60_percent": int(bottom < .6 * page.rect.height), "word_fragments": words,
                          "role": "title" if page.number == 0 else "unclassified"})
        fonts.extend(page.get_fonts(full=True))
    expected_visible = {r["id"] for r in expected if r["visible"] == "1"}
    expected_suppressed = {r["id"] for r in expected if r["visible"] != "1"}
    missing = expected_visible - actual
    unexpected = actual & expected_suppressed
    unknown = actual - {r["id"] for r in expected}
    over = log_overflows(log, tex)
    source_to_physical = collections.defaultdict(set)
    for sid, physical_pages in physical.items():
        p = re.sub(r"-(?:unsure|illegible|scanpage|mspage)\d+$", "", sid)
        source_to_physical[p].update(physical_pages)
    for entry in over:
        entry.update(pdf=stem, physical_pages=",".join(map(str, sorted(source_to_physical.get(entry["source_page"], [])))))
    body_ids = re.findall(r"^% BEGIN_SOURCE (\S+) ", tex, re.M)
    duplicate = [p for p, n in collections.Counter(body_ids).items() if n != 1]
    coverage_missing = sorted(set(manifest.get("included_pages", [])) - set(body_ids))
    scales = rows(pdf.with_suffix(".archive-scales.tsv"))
    bad_scales = [r for r in scales if min(abs(float(r["scale_x"])), abs(float(r["scale_y"]))) < .7 - 1e-8]
    detail = {"pdf": stem, "phase": phase, "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(), "pages": len(doc),
              "source_pages": len(body_ids), "duplicate_sources": duplicate, "coverage_missing": coverage_missing,
              "local_scale_events": len(scales), "local_scales_below_70_percent": bad_scales,
              "minimum_local_scale": min([min(abs(float(r["scale_x"])), abs(float(r["scale_y"]))) for r in scales] or [1.0]),
              "over_2pt": sum(r["pt"] > 2 for r in over), "max_over_pt": max([r["pt"] for r in over] or [0]),
              "missing_characters": log.count("Missing character:"), "missing_character_lines": [x for x in log.splitlines() if "Missing character:" in x],
              "reference_warnings": len(re.findall(r"Label\(s\) may have changed|There were undefined references|Reference .+? undefined on input line", log)),
              "expected_visible_marks": len(expected_visible), "expected_suppressed_marks": len(expected_suppressed), "linked_logical_marks": len(actual),
              "archive_link_rectangles": arch_annotations, "external_links": external_count, "internal_links": internal_count,
              "unlinked_expected_marks": sorted(missing), "linked_suppressed_marks": sorted(unexpected), "unrecognized_mark_ids": sorted(unknown),
              "link_errors": link_errors, "low_fill_pages": [r["physical_page"] for r in page_rows if r["below_60_percent"]],
              "low_fill_count": sum(r["below_60_percent"] for r in page_rows), "low_fill_share": sum(r["below_60_percent"] for r in page_rows) / max(len(doc), 1),
              "font_types": dict(collections.Counter(f[2] for f in set(fonts))), "chapters": manifest.get("chapters", [])}
    output.mkdir(parents=True, exist_ok=True)
    (output / (stem + ".json")).write_text(json.dumps(detail, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_rows(output / (stem + "_fill.tsv"), page_rows, list(page_rows[0]))
    write_rows(output / (stem + "_overflows.tsv"), over, ["pdf", "ordinal", "axis", "pt", "tex_line", "source_page", "physical_pages", "excerpt"])
    write_rows(output / (stem + "_mark_coverage.tsv"), [{"source_id": r["id"], "kind": r["kind"], "expected_visible": r["visible"], "linked": int(r["id"] in actual), "physical_pages": ",".join(map(str, sorted(physical.get(r["id"], [])))), "reason": r["reason"]} for r in expected], ["source_id", "kind", "expected_visible", "linked", "physical_pages", "reason"])
    return detail


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--phase", default="after")
    parser.add_argument("--pdf", action="append")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    summaries = []
    files = [args.directory / p for p in args.pdf] if args.pdf else sorted(args.directory.glob("*.pdf"))
    for pdf in files:
        result = audit(pdf, args.output, args.phase)
        summaries.append(result)
        print(json.dumps({k: result[k] for k in ["pdf", "pages", "over_2pt", "max_over_pt", "missing_characters", "expected_visible_marks", "linked_logical_marks", "low_fill_count"]}, ensure_ascii=False), flush=True)
    (args.output / "SUMMARY.json").write_text(json.dumps(summaries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
