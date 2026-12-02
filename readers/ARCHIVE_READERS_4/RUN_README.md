# Archive Readers 4 — final edition

Built 2 December 2026. This archive contains the complete revised English page set and all four requested forms of each of the nine book sets: **275 source pages, 10 cotes, 18 annotated masters, 36 reader source files, and 36 compiled PDFs** (2,404 physical PDF pages in total).

The source French is the text of record. No new reading was made from a scan, because no scans were supplied. Mathematical slips and suspected transcription errors remain in the editions; the separate suspect ledger identifies places for a later scan review.

## Start here

Choose a book key from this table. Its four PDFs are named `K_FR_lecture.pdf`, `K_FR_complet.pdf`, `K_EN_reading.pdf`, and `K_EN_full.pdf`. Each has a title page, a “Which book to read” guide, preface, credits and rights notice, scan links, a page-provenance table, and the supplied list of held pages.

| Key | Cotes | Supplied scans | Subject |
| --- | --- | --- | --- |
| AR-EGA-PLANS | 26 48 | 15 | EGA VI. Plans, notations, problèmes ouverts[25] : notes manuscrites (s.d.). \| Plan EGA VII[41] : notes manuscrites (s.d.). |
| AR36 | 36 | 82 | SGA 7 (ma part)[35] : notes manuscrites (s.d.), tapuscrit annoté (s.d.). |
| AR53 | 53 | 32 | Groupes algébriques : notes manuscrites (s.d.), lettre (1973). |
| AR71 | 71 | 10 | Théorème de Jordan[62] : notes manuscrites (1976, s.d.). |
| AR75 | 75 | 30 | Cours C4, DEA : notes manuscrites (s.d.), lettre (1978), tapuscrit (1977-1978). |
| AR104 | 104 | 16 | [Champs (stacks) 1][92] : copies de notes manuscrites (s.d.). |
| AR141 | 141 | 11 | Théorie de Kumer ? + note Alexandre (bi tenseur…) : notes manuscrites (s.d.). |
| AR39 | 39 | 16 | Fonctions et structures " élémentaires" [Schémas formels, théorème de préparation] : notes manuscrites (s.d.). |
| AR151 | 151 | 63 | Topos stratifié (1981) : notes manuscrites (s.d.). |

The reading forms integrate insertions, omit explicit deletions, print the first uncertain alternative, and use faint linked dotted underlines. The full forms retain alternatives, insertions, deletions, marginal notes and an apparatus. The apparatus records literal diplomatic LaTeX for the manuscript passage and chosen reading alternative, including nested markup and the recorded layout repairs; the main body typesets the mathematics with the complete edition selection. This choice is disclosed in every preface and in `OPEN_DECISIONS.md`.

## Editorial results

* **275 English page files**, with exactly the same line counts as their French counterparts. The 14 pages marked `already English` are unchanged, including any residual French or spelling in those source pages.
* **4 newly translated pages:** `39_scan020`, `151_scan002`, `151_scan037`, and `151_scan051`. Their first-reading status is displayed beside the scan number and retained in provenance.
* **146 terminology/sign-expansion edits**, **51 recorded term choices**, and **38 other translation-fidelity or alignment edits**. These are separate ledgers; no source hunk has been invented.
* **0 French change hunks.** The source `HUNKS.tsv` is empty, so `CHANGES_EN.tsv` contains its header and no rows.
* **184 suspect readings**, each with its page, source line, reason, proposed reading or question mark, attribution uncertainty, and confidence.
* **139 mathematical check events**, with model/run, type and outcome. They are targeted checks and computations, not a proof review of every statement. Reading a page or compiling it is not counted as a mathematical check.

### The supplied checker

`REPORT.tsv` is the output of the unmodified supplied `tools/check_pages.py`. It reports **30 flagged pages and 0 unlisted flags**. The remaining flags arise from its handling of nested prose, escaped delimiters, row-spacing syntax, and the required expansion of word signs or abbreviations. All exact page/line cases appear in `REPORT_EXCEPTIONS.md` and its TSV companion, with review-specific structural evidence.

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
