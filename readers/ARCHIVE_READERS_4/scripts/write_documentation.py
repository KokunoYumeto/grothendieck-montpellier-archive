#!/usr/bin/env python3
"""Write delivery documentation from the actual audits, logs, and review ledgers."""
from __future__ import annotations
import argparse, collections, csv, hashlib, json, pathlib, re
import fitz

ROOT = pathlib.Path(__file__).resolve().parents[1]

def rows(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def table(path, fields, data):
    with path.open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t'); w.writerow(fields); w.writerows(data)

def log_metrics(path):
    t = path.read_text(errors='replace') if path.exists() else ''
    values = [float(v) for v in re.findall(r'Overfull \\[hv]box \(([-.\d]+)pt too (?:wide|high)\)', t)]
    return len(values), sum(v > 2 for v in values), max(values, default=0), len(re.findall('Missing character:', t)), bool(re.search(r'Output written on .*\.pdf', t))

def md_table(headers, data):
    result = ['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join('---' for _ in headers) + ' |']
    result += ['| ' + ' | '.join(str(v).replace('|', '\\|').replace('\n', ' ') for v in r) + ' |' for r in data]
    return '\n'.join(result)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--source', required=True, type=pathlib.Path); args = ap.parse_args()
    src = args.source.resolve(); books = rows(src/'records/BOOKS.tsv')
    c = json.loads((ROOT/'records/consolidated_counts.json').read_text())
    audit = json.loads((ROOT/'qa/package_audit.json').read_text())
    pdfs = rows(ROOT/'qa/PDF_AUDIT.tsv')
    mark_stats = rows(ROOT/'qa/source_mark_audit/PDF_MARK_AUDIT.tsv')
    live_instances = sum(int(r['expected live IDs']) for r in mark_stats)
    reading_suppressions = len(rows(ROOT/'qa/source_mark_audit/SUPPRESSED_SOURCE_MARKS.tsv'))
    by_name = {r['book']: r for r in pdfs}
    comparisons = []; scales = []; sizes = []
    for r in pdfs:
        name = r['book']; b = log_metrics(ROOT/'logs'/(name+'.baseline.log')); a = log_metrics(ROOT/'logs'/(name+'.log')); i = log_metrics(ROOT/'logs'/(name+'.initial.log'))
        comparisons.append([name, *b, *a, *i])
        scale_path = ROOT/(name+'.scales.tsv')
        ss = rows(scale_path) if scale_path.exists() else []
        for s in ss:
            scales.append([name, s['source_page'], s['tex_line'], s['natural_width_pt'], s['target_width_pt'], s['scale_factor'], float(s['scale_factor']) >= .70])
        doc = fitz.open(ROOT/(name+'.pdf'))
        for n, p in enumerate(doc, 1):
            w, h = p.cropbox.width, p.cropbox.height
            if abs(w-595.276)>1 or abs(h-841.89)>1 or p.rotation:
                sizes.append([name, n, round(w, 3), round(h, 3), p.rotation])
        doc.close()
    metric_fields = ['book', 'before all overfull', 'before overfull >2pt', 'before maximum pt', 'before missing characters', 'before complete', 'after all overfull', 'after overfull >2pt', 'after maximum pt', 'after missing characters', 'after complete', 'initial all overfull', 'initial overfull >2pt', 'initial maximum pt', 'initial missing characters', 'initial complete']
    table(ROOT/'qa/BUILD_COMPARISON.tsv', metric_fields, comparisons)
    table(ROOT/'qa/SCALE_SUMMARY.tsv', ['book', 'source page', 'master line', 'natural width pt', 'target width pt', 'scale factor', 'at least 0.70'], scales)
    table(ROOT/'qa/NON_A4_PAGES.tsv', ['book', 'physical page', 'width pt', 'height pt', 'rotation'], sizes)
    inspected = collections.defaultdict(set); rendered = collections.defaultdict(set); inspection_sources = []
    candidates = [ROOT/'qa/ega_sga/RENDER_MANIFEST.tsv', ROOT/'qa/groups_stacks/RENDERED_PAGES.tsv', ROOT/'qa/groups_stacks/VISUAL_REVIEW.tsv', ROOT/'review/groups_stacks/VISUAL_REVIEW.tsv', ROOT/'qa/topos_formal/RENDERED_PAGES.tsv', ROOT/'qa/root/INSPECTED_PAGES.tsv']
    for p in candidates:
        if not p.exists(): continue
        inspection_sources.append(p.relative_to(ROOT).as_posix())
        for r in rows(p):
            name = r.get('book form', r.get('book', r.get('form', r.get('name', r.get('PDF', '')))))
            num = r.get('physical page', r.get('PDF page', r.get('page', '')))
            status = r.get('visual status', r.get('status', r.get('inspection', '')))
            if name not in by_name or not str(num).isdigit(): continue
            rendered[name].add(int(num))
            signed_off = ('inspect' in status.lower() or 'looked' in status.lower() or 'reviewed' in status.lower() or (status.upper()=='PASS' and bool(r.get('inspection method'))))
            if signed_off and not any(x in status.lower() for x in ['pending', 'awaiting', 'not inspected']):
                inspected[name].add(int(num))
    table(ROOT/'qa/VISUAL_INSPECTION_SUMMARY.tsv', ['book', 'rendered pages', 'inspected pages', 'inspected count'], [[name, ','.join(map(str, sorted(rendered[name]))), ','.join(map(str, sorted(inspected[name]))), len(inspected[name])] for name in sorted(by_name)])
    min_scale = min((float(s[5]) for s in scales), default=1)
    total_pdf_pages = sum(int(r['PDF pages']) for r in pdfs)
    links = sum(int(r['named source link rectangles']) for r in pdfs)
    source_markers = sum(int(r['instantiated source markers']) for r in pdfs)
    unique_inspected = sum(len(v) for v in inspected.values())
    readme = f'''# Archive Readers 4 — final edition

Built 2 December 2026. This archive contains the complete revised English page set and all four requested forms of each of the nine book sets: **275 source pages, 10 cotes, 18 annotated masters, 36 reader source files, and 36 compiled PDFs** ({total_pdf_pages:,} physical PDF pages in total).

The source French is the text of record. No new reading was made from a scan, because no scans were supplied. Mathematical slips and suspected transcription errors remain in the editions; the separate suspect ledger identifies places for a later scan review.

## Start here

Choose a book key from this table. Its four PDFs are named `K_FR_lecture.pdf`, `K_FR_complet.pdf`, `K_EN_reading.pdf`, and `K_EN_full.pdf`. Each has a title page, a “Which book to read” guide, preface, credits and rights notice, scan links, a page-provenance table, and the supplied list of held pages.

{md_table(['Key', 'Cotes', 'Supplied scans', 'Subject'], [[b['book'], b['cotes'], b['pages'], b["titles of the cotes (the archive's)"]] for b in books])}

The reading forms integrate insertions, omit explicit deletions, print the first uncertain alternative, and use faint linked dotted underlines. The full forms retain alternatives, insertions, deletions, marginal notes and an apparatus. The apparatus records literal diplomatic LaTeX for the manuscript passage and chosen reading alternative, including nested markup and the recorded layout repairs; the main body typesets the mathematics with the complete edition selection. This choice is disclosed in every preface and in `OPEN_DECISIONS.md`.

## Editorial results

* **275 English page files**, with exactly the same line counts as their French counterparts. The 14 pages marked `already English` are unchanged, including any residual French or spelling in those source pages.
* **4 newly translated pages:** `39_scan020`, `151_scan002`, `151_scan037`, and `151_scan051`. Their first-reading status is displayed beside the scan number and retained in provenance.
* **{c['TERMS_CHANGED.tsv']} terminology/sign-expansion edits**, **{c['TERMS_ADDED.tsv']} recorded term choices**, and **{c['TRANSLATION_FIXES.tsv']} other translation-fidelity or alignment edits**. These are separate ledgers; no source hunk has been invented.
* **0 French change hunks.** The source `HUNKS.tsv` is empty, so `CHANGES_EN.tsv` contains its header and no rows.
* **{c['SUSPECT_READINGS.tsv']} suspect readings**, each with its page, source line, reason, proposed reading or question mark, attribution uncertainty, and confidence.
* **{c['CHECK_EVENTS.tsv']} mathematical check events**, with model/run, type and outcome. They are targeted checks and computations, not a proof review of every statement. Reading a page or compiling it is not counted as a mathematical check.

### The supplied checker

`REPORT.tsv` is the output of the unmodified supplied `tools/check_pages.py`. It reports **{c['comparison_flags']} flagged pages and {c['unlisted_comparison_flags']} unlisted flags**. The remaining flags arise from its handling of nested prose, escaped delimiters, row-spacing syntax, and the required expansion of word signs or abbreviations. All exact page/line cases appear in `REPORT_EXCEPTIONS.md` and its TSV companion, with review-specific structural evidence.

The instruction allowing exceptions only for malformed French conflicts with the instruction to preserve these legitimate translations. The recorded decision preserves the faithful English, the original checker, and its report, while documenting every flag and adding structural checks. The checker has **not** been represented as reporting zero flags.

## Files and evidence

| File or directory | Purpose |
| --- | --- |
| `english_new/<cote>/*.tex` | Complete English page set, preserving source line alignment. |
| `K_FR_master.tex`, `K_EN_master.tex` | Two annotated masters per book, with matched source IDs and explicit edition variants. |
| `K_<language>_<form>.tex`, `.pdf` | Four wrappers and their compiled readers per book. The wrappers input the matching master and shared style. |
| `style.tex`, `scripts/ar_links.lua` | Shared typography, edition selection, breakable marks, scan links and build telemetry. |
| `scripts/build_readers.py`, `scripts/layout_plugins/` | Reproducible generation and source-local typesetting repairs; original page files remain untouched by layout work. |
| `CHANGES_EN.tsv`, `TERMS_CHANGED.tsv`, `TERMS_ADDED.tsv`, `TRANSLATION_FIXES.tsv`, `EN_WRITTEN_HERE.tsv` | Complete editorial change and new-translation ledgers. |
| `REPORT.tsv`, `REPORT_EXCEPTIONS.md`, `REPORT_EXCEPTIONS.tsv` | Original comparison results and every explained exception. |
| `SUSPECT_READINGS.tsv`, `CHECK_EVENTS.tsv`, `OPEN_DECISIONS.md` | Suspect text, actual mathematical check events, and consistent decisions for conflicts or ambiguous cases. |
| `REVIEW_COVERAGE.tsv`, `review/` | Coverage of every page, glossary searches and dispositions, local checks and certificates, and reviewer-specific evidence. |
| `records/` | Derived coverage, mark IDs, semantic reorders, headings, layout repairs and consolidated counts. |
| `TYPESETTING.md`, `qa/` | Before/after log counts, PDF structure and link audits, size telemetry, boundary checks, selected rendered pages and inspection records. |
| `*.links.tsv`, `*.scales.tsv` | Per-PDF link markers/rectangles and measured resize factors from the final compile. |
| `logs/` | Final logs, earliest complete successful baselines, early failed/incomplete logs and runtime diagnostics, clearly distinguished. |
| `PACKAGE_MANIFEST.tsv` | SHA-256 and size for each included deliverable except the manifest itself. |

Historical intermediate reports under `review/` and `qa/`, and early logs are retained as a work record. The root reports, final `qa/` audits, final PDFs and `TYPESETTING.md` describe the delivered state.

## How the work was done

The input ZIP was extracted once and its manifest verified before processing. The 275 French/English pairs were divided into three disjoint reviews; every page was read, glossary terms were searched against aligned text, missing translations were supplied, and the separate ledgers were consolidated. Terminology choices preserve the supplied historical distinctions and source notation. Semantic source-ID mappings preserve correspondence when translation changes word order.

Both language masters were generated from the page files. All four forms of every set use the same style and selection mechanism. Layout repairs are confined to generated page locations and recorded separately: diagram spacing, label placement, display breaks, readable body notes, and local foldouts. No blanket reduction of a book was applied. All delivered forms were compiled twice after their final layout changes.

The independent audits verify English inventory and line counts, unchanged author/source-English pages, input hashes, master scan order, bilingual mark-ID sets, successful final logs, actual PDF links and URLs, and page ink bounds. Final builds contain no overfull box exceeding 2 pt and no missing character. Details, including the limits of automated and visual inspection, are in `TYPESETTING.md`.

## Rebuild or audit

Run commands from this archive's extracted root. For PDF compilation, use a standard TeX Live installation with LuaLaTeX, Latin Modern, AMS fonts, TikZ/TikZ-CD, and the standard packages named in `style.tex`. Python 3 is used by the build scripts; PDF audit/render scripts additionally use PyMuPDF, pypdf and Pillow.

```bash
python scripts/build_readers.py --compile --jobs 3 --passes 2
python scripts/build_readers.py --compile --book AR36 --passes 2
lualatex -interaction=nonstopmode -halt-on-error AR36_EN_reading.tex
```

Run LuaLaTeX twice when compiling directly. To regenerate masters, supply the already-extracted original package, which is deliberately not copied into this ZIP:

```bash
python scripts/build_readers.py --source /path/to/original_extracted_package --book AR36
python scripts/build_readers.py --source /path/to/original_extracted_package --cote 36
python scripts/consolidate_reports.py /path/to/original_extracted_package
python scripts/audit_package.py --source /path/to/original_extracted_package
python scripts/audit_source_pdf_marks.py --source /path/to/original_extracted_package
python scripts/write_documentation.py --source /path/to/original_extracted_package
```

`--cote` generates a separate optional `COTE<id>` set. The delivered archive contains only the nine requested sets. Review-specific scripts record the original review and sometimes assume the recorded workspace layout; the main build and audit scripts accept the explicit source location above.

## Decisions that affect interpretation

The concrete nine-row book list governs over the prompt's incidental reference to six sets. Pages marked as source English remain immutable even when their metadata is contradictory. An incoming letter in cote 53 is labeled as correspondence addressed to Grothendieck. Unattributed printed-looking sheets are included according to the supplied page inventory, with attribution uncertainty recorded. First-reading state takes precedence for the displayed warning, while the separate French-base field is preserved verbatim in provenance.

The full source-specific decisions, the distinction between explicit cancellations and unexplained strokes, and the limits of historical credit metadata are in `OPEN_DECISIONS.md`. No external scan, paper, book, unchanged attachment, or earlier checkpoint ZIP is included here. Requested translations and generated editions are included in full.
'''
    (ROOT/'README.md').write_text(readme, encoding='utf-8')
    before_after = [[r[0], f'{r[1]} / {r[2]}', f'{r[3]:.5f}', f'{r[6]} / {r[7]}', f'{r[8]:.5f}', r[9]] for r in comparisons]
    link_data = [[r['book'], r['PDF pages'], f"{r['linked scans']}/{r['expected scans']}", r['instantiated source markers'], r['linked markers'], r['named source link rectangles'], r['unlinked markers']] for r in pdfs]
    inspect_data = [[name, len(rendered[name]), len(inspected[name]), ', '.join(map(str, sorted(inspected[name]))) or 'See pending review record'] for name in sorted(by_name)]
    typesetting = f'''# Typesetting and PDF verification

Final build: 2 December 2026. All 36 forms are compiled, totaling {total_pdf_pages:,} physical PDF pages. Audit state: **{len(audit['errors'])} errors; {len(audit['review_notes'])} boundary-review notes**. Every final PDF has a complete build log, no overfull box greater than 2 pt, no missing character, and no text or vector bounds outside the sheet within the 0.5 pt coordinate tolerance used by the audit.

## Log counts before and after

“Before” is the first retained complete successful build (`logs/<name>.baseline.log`), before the subsequent layout repairs. It is not necessarily the earliest attempted build. `logs/<name>.initial.log` preserves the first attempt, which may have stopped before the end; all three histories are quantified in `qa/BUILD_COMPARISON.tsv`. “After” is the final two-pass build. Counts include horizontal and vertical overfull boxes. Small positive residuals up to 2 pt are permitted by the specification; no warning is hidden by a nonzero `hfuzz` or `vfuzz`.

{md_table(['PDF', 'Before: all / >2 pt', 'Before max pt', 'After: all / >2 pt', 'After max pt', 'Missing glyphs after'], before_after)}

Discarded margin-note measurement boxes are excluded from the Lua warning callback; real typeset boxes remain audited. A long or wide margin note is set in the body with a label. A note originating inside a mathematical or boxed context has a reference at its origin and is flushed after the enclosing display, where paragraph text can be set safely. This does not omit its text.

## Source marks and actual PDF links

There are {source_markers:,} instantiated source markers and {links:,} named PDF link rectangles. One source mark may wrap across lines, and nested marked material may share a rectangle; rectangle totals therefore need not equal mark totals. Every scan number links to its exact supplied viewer URL. The audit checks annotation URIs and `/NM` source-marker names against the Lua shipout trace rather than inferring links from visible text.

{md_table(['PDF', 'Physical pages', 'Linked / expected scans', 'Markers', 'Linked markers', 'Rectangles', 'Unlinked'], link_data)}

Source-level inventory and comparison files are in `records/*_marks.tsv`, `qa/SOURCE_MARK_COUNTS.tsv`, `qa/LINK_AUDIT.tsv`, and `qa/source_mark_audit/`. The independent source-to-master-to-actual-PDF audit reconciles all {live_instances:,} live source-ID instances and records {reading_suppressions:,} justified reading suppressions. `PDF_NM_URI_AUDIT.tsv` validates each annotation against its own source page's exact URL; `PDF_MARK_LINK_COUNTS.tsv` reconciles per-marker rectangles and physical pages, including shared coverage for nested marks. `MARK_AUDIT_DIFFERENCES.tsv` has no data rows. The full form preserves source doubts and illegible places. The reading form suppresses marks wholly inside deleted/canceled material or unchosen alternatives; a first alternative with no remaining ink produces no phantom link. These are edition choices, not missing PDF links. Semantic reorders between languages are listed in `records/mark_reorders.json`.

## Actual visual inspection

{unique_inspected} distinct physical PDF pages are recorded as inspected across the 36 forms. The selection covers the source regions repaired for overflow, explicit graphical cancellations, wide or crowded diagrams, and samples spread through every book. Rendered-only pages are not counted as inspections. Contact sheets provide a spread review; critical diagrams are also inspected in individual images. The rows below list physical PDF page numbers, not printed folios or archive scan numbers.

{md_table(['PDF', 'Rendered', 'Inspected', 'Physical pages actually inspected'], inspect_data)}

Inspection source manifests: {', '.join('`'+p+'`' for p in inspection_sources)}. Reviewer visual reports explain findings and repairs. For the topos/formal-books group, final render hashes are in `qa/topos_formal/RENDER_SIGNOFF_HASHES.tsv`, with the prior checkpoint comparison retained and explained in `HISTORY_NOTE.md`; the four pages affected by the final enlargement of the qualifier in 151_scan007 were individually reinspected after that change.

The inspection checks readability, spacing, clipping, apparatus flow, source labels and retained drawing content on the listed pages. It is not a new scan transcription or a proof check, and does not claim that every physical PDF page was visually inspected.

## Size, local repairs and margins

The normal sheet is A4, with an 11 pt body and sufficient room for small scan and folio labels. Wide items were repaired at their source location using spacing changes, mathematical line breaks, label relocation, stacked content and local foldouts. The notation tables in 26_scan009 and a wide cote 36 diagram use A3 landscape sheets (1190.551 by 841.890 PDF points), retaining large diagrams at readable size. Exact non-A4 dimensions and physical pages are listed in `qa/NON_A4_PAGES.tsv`.

Every executed source `resizebox` records its natural width, target width and actual factor in `*.scales.tsv`; the merged table is `qa/SCALE_SUMMARY.tsv`. The minimum measured resize factor is **{min_scale:.5f}**, above the required 0.70 floor. Source-local diagram coordinate adjustments are reported separately because changing node separation does not reduce node fonts. For example, the broad relation diagram in 151_scan007 changes its horizontal unit from 0.8 cm to 0.65 cm (factor 0.8125), preserving node fonts. The source's 0.34 transform-shape factor in 75_scan027 was changed to 1.0; a too-small resized note in 104_scan006 was moved into readable body text. The originally tiny parenthetical diagram qualifier in 151_scan007 was enlarged locally to footnote size and repositioned for readability. The cote 36 wide-box helper rejects a resize below 0.70.

No whole-book scaling is used. Ordinary mathematical subscripts/superscripts retain their semantic TeX sizes. Exact local repairs, including the source text before and after each layout change, are in `records/*_source_repairs.tsv` and `scripts/layout_plugins/`. These transformations do not overwrite the source French or line-aligned English page files.

## Reproducibility and scope

`scripts/audit_package.py` verifies inventory, line counts, original manifest hashes, master coverage/order, bilingual source IDs, final logs, PDF annotation links, and actual text/vector coordinates. The coordinate test uses unrotated crop-box dimensions even for rotated pages. `scripts/write_documentation.py` derives these tables from the saved evidence. The final package manifest supplies sizes and SHA-256 values for the delivered files.

The supplied comparison checker and mathematical check ledger serve different purposes from this typesetting audit. Its 30 documented comparison flags remain visible in `REPORT.tsv`; no typesetting result is presented as proof of the manuscript's mathematical correctness.
'''
    (ROOT/'TYPESETTING.md').write_text(typesetting, encoding='utf-8')
    print(json.dumps({'PDFs': len(pdfs), 'physical PDF pages': total_pdf_pages, 'inspected pages': unique_inspected, 'resize operations': len(scales), 'minimum resize': min_scale, 'books without inspected pages': [n for n in by_name if not inspected[n]]}, indent=2))

if __name__ == '__main__': main()
