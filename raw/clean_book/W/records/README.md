# CLEAN_BOOK_W — completed edition

The four books are built from the checked French corpus and its line-aligned English. The supplied, unchanged checker printed `complete`; its saved output is [work/continuation_cp20/integrity/FINAL_CHECKER.stdout.txt](work/continuation_cp20/integrity/FINAL_CHECKER.stdout.txt). The final reports were prepared at 2026-12-06T21:11:25.409176+00:00. Final archive acceptance, file hashes and the exact payload are recorded in `work/FINAL_ACCEPTANCE.json` and `FINAL_PAYLOAD_INVENTORY.json`. Under telegrams 005–006, the complete payload is delivered in a few independent ZIP volumes, beginning with `CLEAN_BOOK_W_FINAL.zip` and followed by numbered evidence volumes. Extract every volume into the same directory: each member belongs to exactly one volume, and their union reconstructs the complete recorded payload. The per-volume seal and publication receipts accompany the saved volumes, outside the payload, to avoid recursive archive hashes.

## The four books

| Edition | PDF | Physical pages | Assigned pages reviewed |
| --- | --- | --- | --- |
| French reading | [books/W_FR_lecture.pdf](books/W_FR_lecture.pdf) | 582 | 164 |
| French full | [books/W_FR_complet.pdf](books/W_FR_complet.pdf) | 620 | 191 |
| English reading | [books/W_EN_reading.pdf](books/W_EN_reading.pdf) | 580 | 156 |
| English full | [books/W_EN_full.pdf](books/W_EN_full.pdf) | 621 | 203 |

The reading forms print the selected reading, faint dotted scan links at doubtful places and small unread-place marks. The full forms carry alternatives, deletions, insertions and apparatus. All forms contain the title and reading guidance, contents, scan index, credits and rights notice. Their exact final page inspections, overflow checks and link counts are in [TYPESETTING.md](TYPESETTING.md).

## Text and review coverage

The package contains all 1,039 French page files and all 1,039 English page files. All 5,343 listed places have their decision rows. All 628 required first-only pages have recorded completed full readings; `FULL_READ.tsv` contains 871 full-reading events across the wider review. The paired endpoint journals contain 1,963 French and English rows. Replaying all 2,639 preserved chronological transitions reproduces those endpoints exactly. `EXTRA.tsv` contains 596 entries and `READING_FLAGS.tsv` contains 1,400 flags.

| Decision status | Rows |
| --- | --- |
| already in the text | 12 |
| indecipherable | 727 |
| inferred | 453 |
| not on the page | 63 |
| open | 2340 |
| read | 1543 |
| superseded | 205 |

The continuation checked and preserved the completed checkpoint19 reading work. A documented metadata amendment supplied place-specific explanations for 92 repeated `decided_by` cells; all other decision cells, the 2,078 page files and the 51 figure assets remained byte-identical across that amendment. All 5,343 decision reasons are distinct. Its predecessor, exact cell mapping and successor freeze are retained under `work/continuation_cp20/integrity/`.

`FULL_READ.tsv` retains the record of pages actually read in full. Some early observations were entered after the supplied candidate text had already been read. The original observation chronology and the continuation's exact preservation and amendment records remain explicit; the final audits add only their documented computational or actual-view checks.

The current text contains 3,081 explicitly recorded uncertainty sites:

| Current uncertainty status | Sites |
| --- | --- |
| indecipherable | 716 |
| open | 2365 |

Each current site is located by its page, physical source line and exact mark in `REMAINING.tsv`; multiline and graphical sites have their own exact bindings. The decision table records the historical decision for each listed place, while the current uncertainty inventory is obtained through the preserved endpoint and inventory maps. The closeup audit verified 8,394 decision references to 6,908 distinct images, including the required paths and dimensions. `CHECK_EVENTS.tsv` contains 7,240 events at this final records audit.

## Files and evidence

| Path | Contents |
| --- | --- |
| `pages/fr/`, `pages/en/` | Every post-run transcription and translation, with line alignment preserved. |
| `DECISIONS.tsv`, `EXTRA.tsv`, `FULL_READ.tsv` | Decisions, additional corrections and full-reading records. |
| `CHANGES_FR.tsv`, `CHANGES_EN.tsv` | Paired published endpoint changes; their complete chronological history and reversible maps remain under `work/final_change_export_20261206*`. |
| `REMAINING.tsv`, `READING_FLAGS.tsv` | Current marked uncertainty and the recorded transcription or mathematical concerns. |
| `closeups/`, `figures/` | Required evidence closeups and edition figure assets. |
| `books/` | Four final PDFs, TeX masters, logs, runtime input manifests and strict PDF audits. |
| `work/final_visual_review/` | Assigned images, actual observations and exact-image transfers with their bound historical witnesses. |
| `work/reviewer_c/master_integration/` | Integration programs, inverse maps, bounded trials, preserved earlier builds and their diagnostic evidence. |
| `OPEN_DECISIONS.md`, `CHECK_EVENTS.tsv`, `FEEDBACK.md` | Recorded choices, checks and reading-method feedback. |
| `scripts/`, `work/continuation_cp20/` | Recovery, preservation, validation, checkpoint, transport and final packaging programs and receipts. |

## Source recovery and correspondence

All 1,039 required scan files were recovered and checked against the supplied manifest's exact sizes and SHA-256 values. The recorded routes include the original Drive package and deterministic reconstruction from the university's cote PDFs. Telegram003 supplied the split copy of the previously unavailable consolidated scan archive; its reconstructed bytes and all 765 contained images were verified. Addresses, hashes, selected pages and the exact attachment failures are recorded in `OPEN_DECISIONS.md` and `work/continuation_cp20/scan_recovery/`. After the final scan-dependent reading work, the temporary original-input scan cache was released under OD038 to provide archive memory. A fresh audit verified all 1,039 original JPEG sizes and SHA-256 values first; all 2,078 authored pages, 51 figures, current books and central ledgers remained byte-identical across the release. The original archive identities, exact member/transform routes, recorded metadata and executable restoration utility are preserved in `work/continuation_cp20/integrity/cp24_scan_cache_disposition/`. The current compiler, checker and source-guard input inventories establish their dependencies without that temporary cache.

Incoming telegrams through 006 have been read and recorded. Message 006 requires the complete final archive data on Drive as well. Each final ZIP volume has its whole-file identity and exact Drive reconstruction recorded in the external publication receipts; the individual saved PDFs supplement those complete archive copies. Outgoing checkpoint messages and publication receipts document the actual save results. The final volumes collectively contain every authored deliverable and work-evidence member selected by the audited payload rule. Supplied archives, whole source scans and external papers remain represented by their provenance records. The expressly requested post-run transcription and translation files are included in full, with exact identity or change mappings to their predecessors. Checkpoints 20 through 23 were completed and preserved. The attempted checkpoint 24 archive ended with exit 137 and the diagnostic `Killed`; its verified partial-file disposition and the complete failed-attempt records remain in this package. The final publication follows that delayed checkpoint attempt and includes the subsequent work.

## Reproducible final checks

The source audit is [work/continuation_cp20/integrity/FINAL_RECORDS_AUDIT.json](work/continuation_cp20/integrity/FINAL_RECORDS_AUDIT.json). The final image-evidence audit is [work/continuation_cp20/integrity/FINAL_ALL_FOUR_06_08_11_10_VISUAL_EVIDENCE.json](work/continuation_cp20/integrity/FINAL_ALL_FOUR_06_08_11_10_VISUAL_EVIDENCE.json). Its current images were independently rendered again with the recorded commands and matched byte for byte; every visual observation is bound to the exact PDF, assigned page, image and observation file. Exact-image transfers recursively preserve the earlier actual-view evidence and claim no new display.

The unchanged command `python tools/check_clean_book.py out` was run from the task package containing the supplied manifest and checker. The strong source freeze guards, endpoint replay, compile input capture, source coverage, marker-link audit, physical bounds checks and completed visual assignments are preserved with that result. The programs retain their original package context for reconstruction from this archive and the supplied inputs.
