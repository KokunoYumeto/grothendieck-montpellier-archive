# ARCHIVE_READERS_3 — Final release

The edition covers **925 registered source pages in 14 cotes**, organized as **9 bilingual reader sets**: 18 annotated masters and 36 standalone edition sources/PDFs. The release gate is **passed**. Detailed, machine-readable evidence is in `validation/RELEASE_CHECKS.json`.

## What is included

| Item | Count / result |
| --- | ---: |
| Complete English page files | 925 |
| Newly written translations | 21 |
| Existing English pages modified | 439 |
| Supplied hunk rows |0 |
| Older pages without their prior French |48 |
| Protected already-English pages preserved byte for byte |5 |
| Translation/fidelity/layout change records | 590 |
| Terminology change records | 577 |
| Added terminology decisions | 60 |
| Suspected readings for a later scan pass | 444 |
| Actual mathematical check events | 357 |
| Original checker flags, all documented | 70 pages / 137 exception records |
| Final PDF pages | 5796 |
| Final rendered pages actually inspected | 1625 |
| First-reading source pages labeled | 62 |

The input HUNKS table contains no changes to apply. The change audit therefore records the direct comparison required for the 48 older pages, additional fidelity and line-alignment corrections found during the complete review, and related translation repairs under hunk 0. It does not invent an earlier French version. All 925 source/translation pairs were read; the independent final structural check reports zero issues.

## Reader sets

| Key | Cotes | Registered scans |
| --- | --- | ---: |
| AR37 |37 |92 |
| AR78 |78 |129 |
| AR79 |79 |293 |
| AR81 |81 |49 |
| AR103 |103 |16 |
| AR-STACKS |105,106,107 |89 |
| AR-QUILLEN |111,162-5 |79 |
| AR134-1 |134-1 |5 |
| AR161 |161-2,161-3,161-4 |173 |

For every key K, `K_FR_lecture.pdf` and `K_EN_reading.pdf` are the reading editions; `K_FR_complet.pdf` and `K_EN_full.pdf` retain the complete diplomatic apparatus. Their `.tex` files embed the exact current French or English annotated master and input only the shared `style.tex` from this deliverable. The reading form selects the first alternative of each doubt, integrates insertions, removes encoded deletions, and uses monochrome ink. A faint dotted underline and [...] link to the source scan. The full form retains alternatives, illegibility counts, deletions, insertions, marginal notes and a linked register.

## File map

- `english_new/`: all 925 English page files, with the same physical line counts as the corresponding current French files. Unchanged translations and the author’s own English are included as requested.
- `CHANGES_EN.tsv`, `TERMS_CHANGED.tsv`, `TERMS_ADDED.tsv`: the final combined translation and terminology audits. Large page-level layout comparisons are compacted to exact changed-line evidence and hashes.
- `EN_WRITTEN_HERE.tsv`: all 21 missing-page translations written in this run.
- `REPORT.tsv`: byte-for-byte output of the unchanged supplied checker. `REPORT_EXCEPTIONS.md` and `CHECKER_EXCEPTIONS.tsv` give exact explanations; `validation/REPORT_EXCEPTION_COVERAGE.tsv` joins every flag to that evidence.
- `SUSPECT_READINGS.tsv`: 444 candidates for the next manuscript-reading pass, with source line, reason, proposed reading or ?, attribution judgment and confidence. They are not asserted corrections.
- `CHECK_EVENTS.tsv`: 357 actual targeted check/computation events, with statement IDs, date, model/run attribution and bounded outcomes.
- `OPEN_DECISIONS.md`: consistently applied resolutions of conflicting or underspecified instructions, including provenance, third-party sheets, checker false positives, glossary families and typographic repairs.
- `K_FR_master.tex` / `K_EN_master.tex`, four corresponding edition `.tex` and `.pdf` files, and `style.tex`: the books.
- `VARIANTS.tsv`: all exact annotated full/reading forms and stable source IDs; per-book tables are also retained. Its optional line locator, also printed in full-edition registers, counts the processed edition fragment after local layout repairs. Original page-file line numbers are used in translation, terminology, exception and suspect-reading audits; see decision D29.
- `TYPESETTING.md`: per-PDF before/after log statistics, exact reviewed PDF page ranges, source-link/mark counts, physical bounds and scale decisions.
- `scripts/`: the shared generator/compiler and final verification/report scripts. `audit/` retains scoped review evidence, local patch records and supporting computations.
- `logs/`: final `*.current.log` / `*.current.stdout.txt` plus historical diagnostic logs. A failed historical log is evidence of an earlier state, never evidence that a final PDF passed.
- `validation/`: current build input hashes, source/edition coverage, marker/link tables, physical bounds tables, glossary concordances, manuscript integrity checks, release checks and the final file manifest.
- `rendered/` and `review/`: raster evidence used for the recorded visual inspections, including earlier diagnostic images when retained.
- `SOURCE_REFERENCES.md`: supplied-source identification and exact addresses/hashes of fetched software dependencies.

## Editorial and verification method

The supplied current French is the text of record. No archive scan was fetched and no manuscript reading was decided anew. Translation follows the supplied close-translation rules, retains alternatives and annotation structure, and preserves mathematical notation. The glossary audit searches all 107 archive entries and 221 family entries, yielding 7,861 occurrences in 6,507 aligned rows on 857 source pages; zero-hit entries are retained in the coverage report. Contextual family conventions and author-written English are explicit exceptions to mechanical global replacement.

The original checker reports 855 OK pages and 70 formula/diagram-parser flags. The retained flags arise from required expansions of prose shorthand, permitted translations of ordinary labels, non-nesting math parsing, or explicit source-syntax defects. All are documented by page and line. The final package does not call this an unqualified zero-result checker run. Its independent line-count, core mark-count, coverage and protected-English checks have zero issues.

All 925 PAGES records are represented in every applicable language/form. The 48 records that also appear in HELD are present and included; their stale hold reason is disclosed in the provenance table. The three genuinely absent held pages are 81_scan015, 81_scan054 and 81_scan055. Thirty-two clearly identified third-party printed sheets receive linked omission notices in the books. The institutional notice column on 105_scan026 is omitted while its timestamps and computing log remain. Complete requested English page translations are retained, including the omitted sheets.

Each source page contributes stable identifiers to the masters. The final audit checks expected selected source marks against runtime execution, emitted URI annotations and the exact registered scan URL. Deleted passages and nonselected alternatives are counted separately as suppressed in reading forms; they are not falsely reported as missing links. Large full-edition register entries link to the complete manuscript passage already printed above; exact full and selected contents also remain in the master and VARIANTS table.

Mathematical checking is limited to the recorded events: 354 targeted local proof/type/index checks and 3 computations or certificates. Reading, translation and typesetting are not counted as proof verification. No assertion is claimed to have received a comprehensive independent proof audit merely because it appears in a book. Suspected errors remain printed as transcribed.

## Rebuilding and verifying

The original attachment is an external input. Extract it as `../source` relative to this deliverable; do not copy it into the release ZIP. Python 3 is required for generation. Use LuaLaTeX with the listed TeX Live packages and installed Latin Modern Roman/Math fonts. Noto Serif is also required for three combining marks; this runtime resolves it to /usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf. A minimal TeX Live installation without that font was not tested. Python PDF/raster checks require PyMuPDF, pypdf and Pillow.

```sh
python scripts/build.py --source ../source --generate --compile --passes 2 --jobs 3
python scripts/build.py --source ../source --book AR78 --generate --compile --passes 2
python scripts/build.py --source ../source --cote 106 --generate --compile --passes 2
```

Existing standalone books can also be compiled directly from this directory:

```sh
lualatex -interaction=nonstopmode -halt-on-error AR78_EN_reading.tex
lualatex -interaction=nonstopmode -halt-on-error AR78_EN_reading.tex
```

Run the supplied checker without modifying it, then the supplementary audits:

```sh
python ../source/tools/check_pages.py ../source/french english_new REPORT.tsv
python scripts/check_pages_additional.py
python scripts/glossary_audit.py
python scripts/merge_audit.py --final
python scripts/check_books.py --book AR78
python scripts/release_check.py
```

Run `check_books.py --book K` for each of the nine keys before the aggregate release check. Actual visual inspection is a separate step, documented in `audit/*/VISUAL_REVIEW.tsv`; rendering alone never marks a page inspected. Recompiled PDF metadata may change hashes. Refresh inspection evidence only after looking at changed pages or establishing that a freshly rendered page is byte-identical to an already inspected raster. The release checker intentionally rejects stale hashes.

The canonical final data are the combined top-level audit tables, current masters/editions, final `*.current.log` files, and `validation/RELEASE_CHECKS.json`. Earlier per-language diagnostic tables and scripts are retained as work documentation. The build consumes the final scoped `layout_repairs.json` records directly; historical exploratory repair scripts need not be rerun.

## Scope of the package

The original attachment, untouched French page tree, input metadata/glossary files, example source files, downloaded dependency archives and prior checkpoint ZIPs are excluded. Explicitly requested translations, annotated editions, notes, programs, reports and rendered edition figures are included. The final ZIP contains the latest versions of the deliverables and work documentation preserved in the numbered checkpoints.
