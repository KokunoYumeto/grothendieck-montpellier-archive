# ARCHIVE_READERS_5 — completed edition

Build date: **2 December 2026**. Author of the underlying archive manuscripts: **Alexander Grothendieck**.

This package completes the requested English review and reader editions for all **1,086 source pages in 13 cotes**. It contains **246 newly written English pages**, **22 annotated masters**, and **44 compiled books totaling 7,588 PDF pages**. The supplied French transcription is the text of record. No scan was available, no manuscript reading was resettled, and no proposed suspect reading was silently substituted into the text.

## Opening the package and reviewing images

All 44 PDFs, all TeX files, the complete English pages, reports, programs and logs are ordinary ZIP entries and can be opened immediately after extraction. To keep the requested single ZIP within the available transfer limit, the 2,876 rendered review-image paths are stored in the lossless `qa_bundle/` directory.

To restore the original PNG files to their original `qa/` paths, run from the extracted package root:

```sh
python scripts/restore_qa.py
```

To verify reconstruction without writing the images:

```sh
python scripts/restore_qa.py --verify-only
```

The restoration checks every original PNG SHA-256; the image pixels and encoded PNG bytes are unchanged. `qa_bundle/DELIVERY_RESTORATION_RECEIPT.json` and `audit/delivery_compression/` contain the verification evidence. `PACKAGE_MANIFEST.json` lists ordinary stored files separately from the losslessly encoded image paths. This packaging does not alter any PDF, TeX, translation or editorial reading. The transfer failures and packaging decision are recorded in `audit/DELIVERY_TRANSPORT.md`.

## Completion counts

| Item | Final count |
|---|---:|
| Complete English page files | 1,086 |
| Newly written English pages | 246 |
| Physical lines in newly written pages | 7,343 |
| Source change hunks / CHANGES_EN rows | 0 / 0 |
| English/French line-count mismatches | 0 |
| Logged wording and terminology edit events | 296 |
| Additional terminology choices | 74 |
| Suspect-reading locations | 462 |
| Recorded targeted local check events | 401 |
| Source files verified against original manifest | 1,940 |
| Changed source files | 0 |
| Annotated masters / compiled book PDFs | 22 / 44 |
| Final PDF pages | 7,588 |
| Actual archive URI annotations | 46,088 |
| Registered source markers with no PDF coverage | 0 |
| Final overfull boxes above 2pt | 0 |
| Missing PDF characters | 0 |
| Final physical pages with visual evidence | 928 |

The unmodified supplied checker reports **42 pages to review**, each explicitly explained by page, line and exact difference in `REPORT_EXCEPTIONS.md`. These are required word-sign/abbreviation translations and lexical-parser boundary limitations, not 42 undisclosed translation errors or 42 alleged defects in the French. All genuine inherited mark/formula/layout differences found in review were restored to the supplied French. The original checker is not altered or repackaged.

## The books

Each row below has two annotated master files, ending `_FR_master.tex` and `_EN_master.tex`. The four reader stems are `_FR_lecture`, `_FR_complet`, `_EN_reading` and `_EN_full`; each has a `.tex` and `.pdf` file. Counts below are one-based PDF physical pages, including front and back matter.

| Book key | Cotes | Source pages | FR lecture | FR complet | EN reading | EN full |
|---|---|---:|---:|---:|---:|---:|
| AR34 | 34 | 203 | 216 | 535 | 216 | 539 |
| AR-SGA-EGA | 21, 41, 102 | 52 | 63 | 116 | 63 | 117 |
| AR43 | 43 | 194 | 227 | 412 | 227 | 413 |
| AR55 | 55 | 16 | 24 | 42 | 24 | 44 |
| AR70 | 70 | 117 | 135 | 260 | 135 | 260 |
| AR77 | 77 | 157 | 169 | 342 | 169 | 343 |
| AR83 | 83 | 213 | 234 | 487 | 234 | 487 |
| AR109 | 109 | 34 | 42 | 84 | 42 | 84 |
| AR121 | 121 | 64 | 81 | 159 | 82 | 158 |
| AR160 | 160 | 21 | 31 | 55 | 31 | 55 |
| AR161-1 | 161-1 | 15 | 25 | 51 | 24 | 51 |

The reading forms omit deletions, integrate insertions, print the first supplied alternative under a faint dotted underline and use a small `[...]` for an illegible place. Full forms retain every alternative, deletion, insertion, count and marginal note, with manuscript/text/kind apparatus entries. Both languages use matching source IDs, and each book is generated from its language master by the same `\var` switch. `audit/APPARATUS_COVERAGE.tsv` and the master/book comparison certify that the variants do not drift.

Every book includes the requested title/author/archive dates, four-book guide, exact credits, native-language rights notice, scan/manuscript-page links, first-reading labels, omitted-material list and page-provenance table. Provenance wording comes from the supplied record. The 246 first-reading labels mean those pages have not yet been checked a second time against their scans; this run does not claim that missing scan verification.

Twenty-four clearly identified printed sheets or substrates are excluded from the book bodies as instructed. Sixteen have linked placeholders only; eight preserve separately identified manuscript text or annotations. This is not a loss of records: every source scan retains its place and viewer link. The complete diplomatic English page remains in `english_new/`. Uncertain attribution is labeled rather than guessed. The original 8,137 doubt/illegible marks reconcile to 8,132 represented edition marks plus 5 marks confined to excluded printed substrates; exact accounting is in `audit/SOURCE_MARK_ACCOUNTING.tsv`.

## Files and reports

| File or directory | Purpose |
|---|---|
| `english_new/<cote>/<page>.tex` | All 1,086 complete English pages, including unchanged and original-English pages, with physical line counts matching French. |
| `CHANGES_EN.tsv` | Hunk reconciliation register. It has a header and 0 data rows because the supplied hunk file has 0 rows. |
| `TERMS_CHANGED.tsv` | Every logged wording/terminology correction, with source line, French, before/after English and rule. Repeated edits to one line remain separate historical events. |
| `TERMS_ADDED.tsv` | The 74 additional French/English terminology choices, pages and reasons. |
| `REPORT.tsv` | Output of the unmodified supplied page checker for all 1,086 pages. |
| `REPORT_EXCEPTIONS.md` | Exact explanations of all 42 remaining lexical/parser flags, plus inherited source-syntax cases preserved in English. |
| `CHECK_EVENTS.tsv` | The 401 explicitly recorded targeted local checks and small exact computations. No full theorem-proof or scan-verification claim is implied. |
| `OPEN_DECISIONS.md` | Resolved instruction conflicts, opaque alternatives, attribution choices, link policy, source-preserving syntax repairs and layout choices. |
| `SUSPECT_READINGS.tsv` | The 462 places whose supplied wording or mathematics appears inconsistent, with proposed reading or `?`, classification and confidence. Proposals are not applied. |
| `EN_WRITTEN_HERE.tsv` | The 246 missing pages written here and their physical line counts. |
| `TYPESETTING.md` | Complete before/after box counts, missing-character counts, links versus source marks and final visual evidence for every PDF. |
| `style.tex` | Shared typography and presentation of every mark in both languages/forms. |
| `scripts/` | Rebuild, merge, validation and packaging programs; exact layout patches, page-fit settings, localized editorial labels and Lua hyperlink/box audit. |
| `audit/` | Reviewer concordances, exact checker differences, source hashes, coverage, proof-event details, computations, PDF/mark/geometry receipts and visual-review records. |
| `logs/` | Final build logs and complete no-layout baseline, plus clearly separated developmental log history. |
| `qa_bundle/` → `qa/` | Losslessly stored rendered pages and contact sheets. The restoration script recreates every original PNG byte and path; final coverage remains identified by final PDF hash. |
| `PACKAGE_MANIFEST.json` | Paths, sizes and SHA-256 digests of stored ZIP members and losslessly encoded image paths, written at packaging. |

## What was reviewed and what was checked

Three parallel review scopes cover all 1,086 pages. Every supplied French page was read; every existing English page was reviewed, and all 246 missing English pages were translated. The extra review of 50 existing later cote 83 pages and 49 existing cote 121 pages was consolidated by the owning reviewer; those findings/checks are not double-counted in the global tables.

Each scope searched all 107 archive-glossary entries and all 74 supplied family-glossary entries, including French forms and zero-hit terms, with French/English concordances. Context and grammatical use remain important: *fiber product*, *fibered* and *bundle* are not treated as interchangeable; the glossary’s EGA/SGA and category-family limit conventions remain distinct. American spelling applies to translations. The 21 records explicitly marked already English, and additional wholly English source pages identified during review, retain their original wording and spelling. Opaque alternatives remain opaque rather than being silently normalized.

The 462 suspect locations are a review list for the next scan pass. Confidence concerns the inconsistency in the supplied text; it does not claim confidence about unavailable handwriting. The 401 mathematical check events are limited to the exact local statement, substitution, type/index comparison or small computation described in each row. Reading a statement is not counted as proving it. The exact-computation programs and results are retained in the reviewer audit directories.

No outside mathematical paper or scan was consulted. The source manifest was rechecked after all editorial work: all 1,940 listed files still match. Only standard typesetting runtime packages were obtained to repair this execution environment; their names, URLs and hashes are documented in `audit/RUNTIME_SETUP.md` and `audit/runtime_packages.json`.

## Rebuild or compile

A complete standard TeX Live with LuaLaTeX is required. The style uses Latin Modern fonts, standard AMS mathematics, unicode-math, TikZ/tikz-cd, lua-ul, geometry, hyperref and the other standard packages listed in `audit/RUNTIME_SETUP.md`. Python 3 and PyMuPDF are used for generation and verification; the existing books themselves compile directly without the source archive or Python.

From the package root, compile one book twice:

```sh
lualatex -interaction=nonstopmode -halt-on-error AR34_EN_reading.tex
lualatex -interaction=nonstopmode -halt-on-error AR34_EN_reading.tex
```

To regenerate all masters/books from the original supplied archive, provide its already extracted directory as `--source`:

```sh
python scripts/build_readers.py --source /absolute/path/to/source --generate --compile --passes 2 --jobs 4
```

Select a whole set with `--book AR34`, one language with `--language EN`, or a single cote with `--cote 21`. The generator reads the source records and the delivered `english_new/`; it never modifies the French. All four editions contain the generated master verbatim and differ only in the reading/full switch and their front-matter form label. The generator exits nonzero if any requested compilation fails.

To reproduce the supplied-checker report, use its original file from the input archive:

```sh
python /absolute/path/to/source/tools/check_pages.py /absolute/path/to/source/french english_new REPORT.tsv
```

For the PDF/coverage audit:

```sh
python scripts/verify_delivery.py --source /absolute/path/to/source
```

The reviewer scripts preserve the translation/edit audit trail; some are historical append-only work logs and should not be rerun onto existing audit tables without following their scope’s reproduction notes. The delivered `english_new/` is the authoritative completed English output.

## Source fidelity and presentation

The supplied French and diplomatic English page files retain malformed source formulas rather than silently correcting mathematics. Necessary compilation repairs appear only in the masters and are logged. Four run-in metadata comments that accidentally suppressed transcribed source text were removed from the master work at 34_scan058:24, 77_scan038:25, 70_scan099:5 and 83_scan092:13; all already supplied words/marks now print, without changing either page file.

Forty-three source pages receive local layout treatment; six of them use A3 foldouts. No book is blanket-scaled and no formula or drawing is newly reduced below 70%. Long or unfit marginal notes move inline with a label. The final geometry, typography, source-mark linkage and rendered-page review results are in TYPESETTING.md.

The input attachments, unchanged source trees, scans, third-party fetched papers and earlier checkpoint ZIPs are not embedded in this ZIP. Requested complete English pages and derived editions are included, as required. The rights notice is reproduced as supplied; no additional rights or legal permission are claimed.
