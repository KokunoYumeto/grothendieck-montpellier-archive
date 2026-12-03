#!/usr/bin/env python3
"""Compare extracted manuscript-body glyph inventories without assuming pagination.

This is a review aid, not a proof of source or drawing fidelity.  It deliberately
does not fail merely because a counter differs: automatic hyphenation, stretchy
delimiters and PDF extraction can change counts after layout changes.
"""
from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import csv
import hashlib
import json
from pathlib import Path
import re
import unicodedata

import fitz


CHAPTER = re.compile(r"^(?:I|II|III|IV|V|VI|W)\.[A-Za-z0-9]+\s")
CHAPTER_MARK = re.compile(r"^(?:I|II|III|IV|V|VI|W)\.[A-Za-z0-9]+$")
INDEX_TITLES = {"Scan index", "Index des scans"}
LIGATURES = str.maketrans({
    "\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi",
    "\ufb04": "ffl", "\ufb05": "st", "\ufb06": "st",
})
METHOD = (
    "Whole manuscript-body nonspace character multiset, bounded by the first "
    "present chapter and the Scan-index heading (including body text above a "
    "same-page heading). Identified running author/chapter heads and printed "
    "folios excluded. Explicit Unicode typographic ligatures expanded; canonical "
    "NFD accent normalization applied. No compatibility folding of mathematical "
    "alphabets. Extraction uses an infinite clip, so off-canvas characters are "
    "counted; a separate ink-bounds audit must establish their visibility. "
    "Differences are review flags, not automatic failures."
)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalized(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", text.translate(LIGATURES))
                   if not c.isspace())


def bounds(doc: fitz.Document) -> dict:
    toc = doc.get_toc()
    starts = [row for row in toc if row[0] == 1 and CHAPTER.match(row[1])]
    ends = [row for row in toc if row[0] == 1 and row[1] in INDEX_TITLES]
    if not starts or not ends:
        raise ValueError("Cannot establish manuscript-body chapter/Scan-index boundaries")
    first = min(row[2] for row in starts)
    last = min(row[2] for row in ends if row[2] >= first)
    title = next(row[1] for row in ends if row[2] == last)
    rects = doc[last - 1].search_for(title)
    if not rects:
        raise ValueError(f"Cannot find the exact {title!r} heading on physical page {last}")
    # The final source may end on the same page as the index begins.
    stop_y = min(rect.y0 for rect in rects)
    return {"first_physical_page": first, "last_physical_page": last,
            "last_page_body_stop_y": stop_y, "back_matter_heading": title}


def is_running_span(span: dict, page: fitz.Page) -> str | None:
    text = "".join(char["c"] for char in span["chars"]).strip()
    x0, y0, x1, y1 = span["bbox"]
    if y1 < 52 and (text == "Alexander Grothendieck" or CHAPTER_MARK.fullmatch(text)):
        return "running_head"
    # Coordinates returned by text extraction are unrotated even on landscape
    # leaves. The edition geometry centers the footer 4 mm left of paper center.
    footer_x = page.mediabox.width / 2 - 4 * 72 / 25.4
    # The title is the only unnumbered opening leaf, so the Arabic folio equals
    # the zero-based physical page index. TeX's 9.5pt is 9.4645 PDF points;
    # editorial backmatter can set the preceding leaf's footer to 9 or 9.5pt.
    # Require the exact expected folio as well as its narrow geometric region.
    if (text == str(page.number) and abs((x0 + x1) / 2 - footer_x) < 4
            and y0 > page.mediabox.height - 55 and y1 < page.mediabox.height - 15
            and 8.8 <= span["size"] <= 10.5):
        return "printed_folio"
    return None


def inventory(path: Path) -> dict:
    with fitz.open(path) as doc:
        limits = bounds(doc)
        counter = Counter()
        raw_total = 0
        exclusions = Counter()
        ambiguous = []
        for physical in range(limits["first_physical_page"], limits["last_physical_page"] + 1):
            page = doc[physical - 1]
            for block in page.get_text("rawdict", clip=fitz.INFINITE_RECT())["blocks"]:
                for line in block.get("lines", []):
                    for span in line["spans"]:
                        reason = is_running_span(span, page)
                        if reason:
                            exclusions[reason] += 1
                            continue
                        chars = span["chars"]
                        if physical == limits["last_physical_page"]:
                            kept = [c for c in chars if c["bbox"][1] < limits["last_page_body_stop_y"] - .1]
                            if kept and len(kept) != len(chars):
                                ambiguous.append({"physical_page": physical,
                                                  "kind": "span crossing body/index boundary"})
                            chars = kept
                        text = "".join(c["c"] for c in chars)
                        raw_total += sum(not c.isspace() for c in text)
                        counter.update(normalized(text))
        return {"pdf": str(path), "sha256": digest(path), "physical_pages": len(doc),
                "body_bounds": limits, "excluded_spans": dict(exclusions),
                "raw_nonspace_extracted_chars": raw_total,
                "normalized_nonspace_chars": sum(counter.values()),
                "counter": counter, "extraction_notes": ambiguous}


def category(char: str) -> str:
    if char == "\ufffd" or unicodedata.category(char) == "Co":
        return "private-use/replacement: inspect font or stretchy-delimiter extraction"
    if char in "-\u00ad\u2010\u2011":
        return "hyphen: inspect line-breaking changes"
    if unicodedata.combining(char):
        return "combining mark: inspect accent extraction"
    return "text/math character: review"


def compare(pair: tuple[Path, Path, Path | None]) -> dict:
    before_path, after_path, reference_path = pair
    before, after = inventory(before_path), inventory(after_path)
    reference = inventory(reference_path) if reference_path else None
    bc, ac = before["counter"], after["counter"]
    expected = Counter()
    if reference:
        rc = reference["counter"]
        for c in bc.keys() | rc.keys():
            expected[c] = rc[c] - bc[c]
    differences = []
    for char in sorted(bc.keys() | ac.keys() | expected.keys(), key=ord):
        delta = ac[char] - bc[char]
        if delta or expected[char]:
            differences.append({"character": char, "codepoint": f"U+{ord(char):04X}",
                                "unicode_name": unicodedata.name(char, "UNNAMED"),
                                "before": bc[char], "after": ac[char], "delta": delta,
                                "reference_restoration_delta": expected[char],
                                "residual_delta": delta - expected[char],
                                "review_category": category(char)})
    for obj in (before, after, reference):
        if obj is not None:
            obj["counter"] = {f"U+{ord(c):04X}": count for c, count in sorted(obj["counter"].items())}
    residual_added = sum(max(row["residual_delta"], 0) for row in differences)
    residual_removed = sum(max(-row["residual_delta"], 0) for row in differences)
    status = "differences require review; not an automatic failure"
    if not residual_added and not residual_removed:
        status = ("same multiset after documented reference delta" if reference
                  else "identical normalized manuscript-body character multiset")
    return {"pdf": after_path.stem, "method": METHOD, "before": before, "after": after,
            "restoration_reference": reference,
            "added": sum(max(row["delta"], 0) for row in differences),
            "removed": sum(max(-row["delta"], 0) for row in differences),
            "residual_added": residual_added, "residual_removed": residual_removed,
            "status": status,
            "differences": differences}


def write_results(results: list[dict], output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    summaries, details = [], []
    for result in results:
        (output / (result["pdf"] + ".json")).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
        summaries.append({"pdf": result["pdf"], "before_sha256": result["before"]["sha256"],
                          "after_sha256": result["after"]["sha256"],
                          "before_pages": result["before"]["physical_pages"],
                          "after_pages": result["after"]["physical_pages"],
                          "before_body_chars": result["before"]["normalized_nonspace_chars"],
                          "after_body_chars": result["after"]["normalized_nonspace_chars"],
                          "added": result["added"], "removed": result["removed"],
                          "reference_pdf": result["restoration_reference"]["pdf"] if result["restoration_reference"] else "",
                          "residual_added": result["residual_added"], "residual_removed": result["residual_removed"],
                          "status": result["status"]})
        details.extend({"pdf": result["pdf"], **row} for row in result["differences"])
    for name, rows in (("GLYPH_COMPARISON_SUMMARY.tsv", summaries), ("GLYPH_COMPARISON_DIFFERENCES.tsv", details)):
        if not rows:
            continue
        with (output / name).open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    report = {"method": METHOD, "pairs": len(results),
              "results_requiring_review": [r["pdf"] for r in results if r["residual_added"] or r["residual_removed"]],
              "limitations": [
                  "Character multisets do not verify ordering, replacement by an equal character elsewhere, or placement.",
                  "PDF extraction does not certify source glyph identity, non-text drawing marks, cancellation strokes, or unreadable overlaps.",
                  "Infinite-clip extraction intentionally includes off-canvas text; visible ink containment is a separate publication gate.",
                  "Private-use glyphs, replacement characters, accents, and discretionary hyphens require contextual review.",
                  "A restoration reference is an observed comparison PDF, not permission to remove other glyphs.",
              ]}
    (output / "GLYPH_COMPARISON_METHOD.json").write_text(json.dumps(report, indent=2) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", type=Path, required=True)
    parser.add_argument("--after", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--stem", action="append", help="Restrict to named PDF stem; repeat as needed")
    parser.add_argument("--restoration-reference", type=Path,
                        help="Directory containing independently reviewed restoration PDFs with matching names")
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    stems = args.stem or sorted(path.stem for path in args.after.glob("*.pdf") if (args.before / path.name).exists())
    if not stems:
        raise SystemExit("No matching PDF pairs")
    pairs = []
    for stem in stems:
        before, after = args.before / (stem + ".pdf"), args.after / (stem + ".pdf")
        if not before.exists() or not after.exists():
            raise SystemExit(f"Missing PDF pair: {stem}")
        ref = args.restoration_reference / (stem + ".pdf") if args.restoration_reference else None
        pairs.append((before, after, ref if ref is not None and ref.exists() else None))
    with ProcessPoolExecutor(max_workers=max(1, args.jobs)) as executor:
        results = list(executor.map(compare, pairs))
    write_results(results, args.output)
    print(json.dumps({"pairs": len(results), "output": str(args.output),
                      "requiring_review": [r["pdf"] for r in results if r["residual_added"] or r["residual_removed"]]}))


if __name__ == "__main__":
    main()
