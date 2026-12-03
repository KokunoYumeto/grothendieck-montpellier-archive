#!/usr/bin/env python3
"""Write the per-PDF publication report from hash-bound measurements/reviews."""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import re
import fitz

ROOT = Path(__file__).resolve().parents[1]


def read_rows(path):
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def spans(values):
    values = sorted(set(map(int, values)))
    result = []
    for value in values:
        if result and value == result[-1][-1] + 1:
            result[-1].append(value)
        else:
            result.append([value])
    return ", ".join(str(r[0]) if len(r) == 1 else f"{r[0]}–{r[-1]}" for r in result) or "none"


def percent(n, d):
    return f"{n}/{d} ({100*n/d:.2f}%)"


def required_review_targets(pdf, after, before_dir, after_dir):
    """Recheck required coverage independently of the saved review-plan rows."""
    with fitz.open(pdf) as document:
        targets = {1, 2, max(1,len(document)-2), max(1,len(document)-1), len(document)}
        targets.update(after['low_fill_pages'])
        for level, title, first in document.get_toc():
            if level == 1 and any(title.startswith(key+' ') for key in after['chapters']):
                targets.update(range(first,min(first+3,len(document)+1)))
    affected = {r['source_page'] for r in read_rows(before_dir/(pdf.stem+'_overflows.tsv')) if float(r['pt'])>2}
    for row in read_rows(after_dir/(pdf.stem+'_mark_coverage.tsv')):
        source = re.sub(r'-(?:unsure|illegible|scanpage|mspage)\d+$','',row['source_id'])
        if source in affected:
            targets.update(int(p) for p in row['physical_pages'].split(',') if p)
    return targets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-complete", action="store_true")
    args = parser.parse_args()
    groups = [
        ("Complete books", ROOT / "books", ROOT / "reports/typesetting_before",
         ROOT / "reports/typesetting_after", ROOT / "reports/review_final"),
        ("Sample chapter I.0", ROOT / "SAMPLE", ROOT / "SAMPLE/reports/before",
         ROOT / "SAMPLE/reports/final", ROOT / "SAMPLE/review/final_review"),
    ]
    out = ["# Typesetting and publication checks", "",
           "The report distinguishes compilation, source accounting, PDF measurements, and actual rendered-page inspection. "
           "None is a mathematical proof check or a new reading of the manuscript scans.", "",
           "## Measurement and audit method", "",
           "The baseline is the first complete compilable build of each book or sample form, before the documented local layout repairs. "
           "The final measurements are bound to the delivered PDF by SHA-256. Overfull counts include horizontal and vertical boxes strictly above 2 pt; "
           "smaller rounding messages remain recorded. Missing-glyph and unsettled-reference warnings are separate gates.", "",
           "For page fill, the numerator is the number of physical pages whose last body ink ends above 60% of the physical page height. "
           "The denominator includes every physical page. Running heads, folios and scan-margin labels are excluded from body ink; authorial "
           "drawings count. Extraction coordinates are transformed by the PDF rotation before measurement. This is an endpoint measure, not "
           "a claim about the percentage of paper area covered by text. Natural chapter endings, closing metadata pages, and necessary chart "
           "transitions remain in the raw count and receive a recorded visual explanation.", "",
           "The link audit compares visible logical source IDs with actual PDF annotation IDs and exact URI strings. A source mark can occupy "
           "several rectangles; therefore rectangle counts are not substituted for logical-mark counts. Canceled reading branches, empty selected "
           "readings and genuinely nonprinting phantom copies are reported separately. Every full-form doubt with a visible question mark remains "
           "an expected linked mark.", "",
           "Graphicx reductions are measured at runtime; nested wrappers and TikZ transform-shape scales are inventoried separately. "
           "No entire book is scaled. The two inherently large classification charts use native mixed-size sheets (594×450mm and297×420mm). "
           "Other wide objects use local landscape pages, spacing changes or bounded fits. The ordinary 11-point body and source-specific "
           "script sizes are retained; compact editorial back matter uses 10-point text, with explicit 9.5-point metadata policies in BOOK_LAYOUT.tsv for Books I, II and III, and 9-point metadata for the French full forms of Books I and III. "
           "FRONT_LAYOUT.tsv separately sets a 9.5-point guide and 9-point contents in Book III, and a 9-point guide/contents in Books IV and W. "
           "Reduced heading and entry spacing removes twelve short contents continuations without scaling or changing manuscript body typography. "
           "Book VI retains its necessary two-page contents, which do not fit the same readable compact profile.", "",
           "## Local repairs and design decisions", "",
           "The principal repairs were explicit formula line breaks, reduced empty table/diagram spacing, local landscape/foldout leaves, "
           "corrected paragraph boundaries before full-width overlays, and long marginal notes promoted to the body at their enclosing block. "
           "The reading projection removes only provably empty display glue around entirely canceled blocks while retaining the full payload. "
           "Contents and metadata headings have their own destinations, and landscape leaves suppress the rotated running header that could "
           "cross a scan marker. Credits, rights, provenance and exclusions are all retained.", "",
           "Exact source changes are in `FIXES.tsv`; macro/projection contracts are in `MACROS.md`; exceptional decisions and the unverified "
           "inherited connector geometry on 26_scan003 are in `OPEN_DECISIONS.md`. The technical report directories retain baseline, intermediate "
           "and final evidence without presenting intermediate PDFs as deliverables.", ""]
    publication = []
    problems = []
    for title, pdf_dir, before_dir, after_dir, review_dir in groups:
        out += ["## " + title, "",
                "|PDF|Physical pages before→after|Boxes >2pt before→after|Missing-character warnings after|Linked / expected visible marks|Low-fill pages before→after|Minimum local fit|",
                "|---|---:|---:|---:|---:|---|---:|"]
        details = []
        for pdf in sorted(pdf_dir.glob("*.pdf")):
            before_path, after_path = before_dir / (pdf.stem + ".json"), after_dir / (pdf.stem + ".json")
            if not before_path.exists() or not after_path.exists():
                problems.append(f"Missing measurement: {title}/{pdf.name}")
                continue
            before, after = json.loads(before_path.read_text()), json.loads(after_path.read_text())
            digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
            if digest != after["pdf_sha256"]:
                problems.append(f"Stale audit: {title}/{pdf.name}")
            plan = read_rows(review_dir / (pdf.stem + "_review_plan.tsv"))
            required_targets = required_review_targets(pdf, after, before_dir, after_dir)
            missing_targets = sorted(required_targets - {int(r['physical_page']) for r in plan})
            if missing_targets:
                problems.append(f"Required rendered-review targets absent: {title}/{pdf.name}: {missing_targets}")
            viewed = [r for r in plan if r.get("viewed", "").lower() == "yes" and r["pdf_sha256"] == digest
                      and not r.get("review_status", "").startswith("needs_")
                      and not r.get("review_status", "").upper().startswith("BLOCK")
                      and not r.get("finding", "").upper().startswith(("BLOCK", "DEFECT", "NEEDS_"))]
            missing_review = [r for r in plan if r not in viewed]
            if not plan or missing_review:
                problems.append(f"Incomplete rendered review: {title}/{pdf.name}: {len(missing_review)} pending")
            for key in ("over_2pt", "missing_characters", "reference_warnings", "unlinked_expected_marks",
                        "linked_suppressed_marks", "unrecognized_mark_ids", "link_errors", "duplicate_sources",
                        "coverage_missing", "local_scales_below_70_percent"):
                if after.get(key):
                    problems.append(f"Publication gate {key}: {title}/{pdf.name}")
            out.append(f"|{pdf.stem}|{before['pages']}→{after['pages']}|{before['over_2pt']}→{after['over_2pt']}|"
                       f"{after['missing_characters']}|{after['linked_logical_marks']:,} / {after['expected_visible_marks']:,}|"
                       f"{percent(before['low_fill_count'], before['pages'])}→{percent(after['low_fill_count'], after['pages'])}|"
                       f"{100*after['minimum_local_scale']:.2f}%|")
            details.append((pdf, before, after, plan, viewed))
            publication.append({"group": title, "pdf": pdf.name, "sha256": digest,
                                "pages": after["pages"], "viewed_pages": [int(r["physical_page"]) for r in viewed],
                                "required_review_pages": [int(r["physical_page"]) for r in plan],
                                "independently_required_review_pages": sorted(required_targets),
                                "missing_required_review_pages": missing_targets,
                                "expected_visible_marks": after["expected_visible_marks"],
                                "linked_logical_marks": after["linked_logical_marks"]})
        out += ["", "### Pages inspected and low-fill dispositions", "",
                "Page numbers below are physical PDF pages, including the title page. Review plans select every formerly overflowing source, "
                "every final fill flag, three consecutive pages from every populated chapter, and front/back matter. Rendering alone never counts "
                "as inspection. Accepted pages were actually viewed, or have an exact raster identity proof to a previously viewed page. "
                "For the documented front-only renumbering, a separate proof allows only the verified numeric folio to differ; no source ink, "
                "running head, or margin label may intersect that narrowly bounded mask. Changed contents/index pages and every failed "
                "raster match receive fresh actual inspection. See OPEN_DECISIONS.md, OD-051, and the recorded per-page transfer proofs.", ""]
        for pdf, before, after, plan, viewed in details:
            out += [f"**{pdf.stem}.** Viewed: {spans(r['physical_page'] for r in viewed)}. "
                    f"Maximum final overfull amount: {after['max_over_pt']:.5f}pt. Actual archive annotation rectangles: "
                    f"{after['archive_link_rectangles']:,}. PDF SHA-256: `{after['pdf_sha256']}`.", ""]
            flags = set(after["low_fill_pages"])
            if flags:
                for r in viewed:
                    if int(r["physical_page"]) in flags:
                        disposition = r.get('low_fill_classification') or r.get('low_fill_reason')
                        finding = r.get('finding') or r.get('reason')
                        out += [f"- Physical page {r['physical_page']}: " +
                                ((disposition + '. ') if disposition else '') + finding]
                out.append("")
            else:
                out += ["No page is flagged by the 60% endpoint measure.", ""]
    if len(publication) != 32:
        problems.append(f"Expected 32 delivered PDFs, measured {len(publication)}")
    out += ["## Additional physical and content gates", "",
            "Clean compilation logs are necessary but do not prove that overlay ink is visible or that cancellation preserves every glyph. "
            "The independent release gate therefore binds all-ink page bounds, actual margin-label geometry, contents destinations, "
            "reading grayscale, full-form glyph controls, source reconstruction and corpus checks to the current files.", ""]
    global_path = ROOT / "reports/GLOBAL_PUBLICATION_GATES.json"
    if not global_path.exists():
        problems.append("Missing independent global publication gates")
    else:
        global_gate = json.loads(global_path.read_text())
        if not global_gate.get("pass"):
            problems.extend("Global gate: " + item for item in global_gate.get("problems", []))
        for name, digest in global_gate.get("pdfs", {}).items():
            if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
                problems.append("Stale global PDF binding: " + name)
        for name, digest in global_gate.get("evidence_sha256", {}).items():
            if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
                problems.append("Stale global evidence binding: " + name)
        out += ["|Independent check|Result|Evidence summary|", "|---|---|---|"]
        for item in global_gate.get("checks", []):
            detail = json.dumps(item["detail"], ensure_ascii=False, sort_keys=True)
            out.append("|" + item["check"] + "|" + ("PASS" if item["pass"] else "OPEN") + "|" + detail.replace("|", "\\|") + "|")
        out += ["", "The full-glyph controls retain the full manuscript payload while disabling only the cancellation rules. "
                "They test renderer preservation, not the accuracy of the transcription or the mathematics. Physical bounds use infinite-clip "
                "text extraction, page rotation and tight cubic-path extrema; the separate bounds gate prevents off-sheet glyphs from being "
                "mistaken for readable content. Gray-color validation rejects chromatic PDF operators while allowing the documented "
                "neutral conversion quantization. Exact report hashes are in `reports/GLOBAL_PUBLICATION_GATES.json`.", ""]
    out += ["## Status and scope", ""]
    if problems:
        out += ["The report is still in verification. The following gates remain open:", ""]
        out += ["- " + p for p in problems]
    else:
        out += ["All 32 delivered PDFs pass the numerical publication gates and have completed the required, hash-bound rendered-page review. "
                "The 28 complete books account for all 2,243 supplied scan faces in each form: 2,213 body inclusions and 30 explicitly documented "
                "foreign-print exclusions. Partial projections retain authorial annotations; the complete supplied corpus is separately "
                "accounted for by the 128 cote tests. No theorem has been certified by this editorial work."]
    out.append("")
    (ROOT / "TYPESETTING.md").write_text("\n".join(out))
    (ROOT / "reports/PUBLICATION_GATE.json").write_text(json.dumps({"complete": not problems, "problems": problems, "pdfs": publication}, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"pdfs": len(publication), "problems": len(problems), "complete": not problems}))
    if args.require_complete and problems:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
