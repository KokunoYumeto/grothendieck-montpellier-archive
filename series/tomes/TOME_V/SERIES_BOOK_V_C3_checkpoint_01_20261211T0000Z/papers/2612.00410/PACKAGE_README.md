# Complete revision folder — 2612.00410

This folder is the completed autonomous revision, ready for deposit after the nonwriter review at 2026-12-10T19:37:02.232578+00:00. It performs no online submission. The exact current disposition is in `POSTING.json`; the complete nonwriter certificate is `PROOFREAD.md` with its original `FINAL_NONWRITER_RECEIPT.json`.

## Current files

| Purpose | File |
|---|---|
| Complete autonomous source | `PUBLICATION_SINGULAR_ALL_DIMENSIONS.tex` |
| Final 48-page PDF | `PUBLICATION_SINGULAR_ALL_DIMENSIONS.pdf` |
| Staged canonical derivative | `02i_SINGULAR_FIBER_ALL_DIMENSIONS_STAGED.tex` |
| Self-contained upload source and PDF | `upload/` |
| Equivalent complete bibliography | `REFERENCES.bib` and its identical upload copy |
| Nine-column statement provenance | `PROVENANCE.tsv` |
| Gates and deposit metadata | `GATES.md`, `DEPOSIT.md`, `POSTING.json` |
| Exact copy manifest | `FINAL_PACKAGE_MANIFEST.json` |

The manuscript and its canonical derivative reproduce from the numbered source units, the three canonical header/statement files, the retained A7 text and `assemble_publications.py`. The assembler reads its inputs from its own directory. The supplied retained A7 file prevents its historical fallback from being used. Run the assembler in a separate working copy when checking reproduction; its two output TeX files must match the certified hashes. `ASSEMBLY_REPRODUCTION_CHECK.json` records this check.

The standalone TeX contains its printed bibliography. Its compilation does not require a separate BibTeX run. `records/final_build/BUILD_COMMAND.txt` records the actual LuaLaTeX command and environment; the exact final source, PDF, log, auxiliary files and build check are preserved in that directory. A new compilation may change PDF metadata even when its source is identical. The final inspected PDF is supplied directly.

## Source and provenance scope

The numbered mathematical results, human imports, known criteria and source-step completions are individually credited. The generic proper corner-map criterion is a known human result, with the GIMM specialization and exact coordinate/flow maps recorded. The bibliography has nineteen nonprinted verification annotations at their actual reading scopes. The eight entries in `CANONICAL_BIBLIOGRAPHY_ADDITIONS.bib` intentionally have no such annotations: the root integration script adds them once from its separate authorization.

`SIX_ORIGINALS_SCOPE_COMPARISON.json` maps the six first-stage/posting statements. `THREE_ORIGINAL_WORKLIST_FULL_SCOPE.json` maps the three fuller original units, including the Cannon-face and completed-system clauses supplied by the separately reviewed C5 text. The autonomous paper does not claim to print the entire completed-system theorem. The low-dimensional statement has the smooth-page scope proved in the text.

No human primary PDF or source-page image is included. The only PDFs in this folder are the authored article and its preserved preceding version. The source-access ledgers record the exact external primary locations, reading limits and inherited receipts.

## Preserved chronology

The prior certified TeX/PDF remains under `records/frozen_534a2d10_read_snapshot/`. All pending deposit documents immediately before final readiness are preserved under `records/pending_documents_before_receipt_closure_193702/`. Earlier source-credit metadata and pending snapshots also remain in their original record directories. `DOCUMENTARY_CLOSURE.patch` records the final receipt attachment and readiness changes; no mathematical formula, TeX source or PDF changed during that closure.

The original final reviewer report is preserved in `records/nonwriter/FINAL_NONWRITER_REPORT.md`. Its presentation-only LaTeX derivative, exact patch and correction receipt accompany it. The same arrangement preserves the source-comparison notes and their formula-presentation derivatives. These records distinguish source reads, later document checks and all actual file hashes.

`FINAL_TEX_FREEZE_MANIFEST.json` is the earlier exact review freeze, and `BUILD_CHECK.json` records the build event before its later visual review. Their event wording and bytes remain intact. The final readiness receipt supplies their subsequent review outcome. The final package manifest, rather than a historical pending manifest, describes the current complete directory.

The authoring scripts `write_deposit_documents.py` and `finalize_metadata.py` are retained for history; they generated preliminary records. Do not rerun them over this completed folder. `close_deposit_documents.py` records the one-time closure and refuses to overwrite its preserved snapshot. Copy the folder intact before any future revision.
