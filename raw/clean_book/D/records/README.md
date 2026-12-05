# CLEAN_BOOK_D — corrected Book D

Run date: 4 December 2026. **Complete: the four editions have passed the supplied finish checker and the independent source, English, link, layout and actual rendered-page controls.**

The book contains the two witnesses of *Esquisse d’un programme*, cote119: scans003–060 and079–136. All116 supplied pages were first-only readings at the start. All116 have now been compared visually, line by line, with their own full-resolution scans. The two witnesses remain distinct.

## Contents and counts

| File or directory | Purpose |
|---|---|
| `books/D_FR_lecture.pdf`, `books/D_FR_complet.pdf` | French reading and full editions. |
| `books/D_EN_reading.pdf`, `books/D_EN_full.pdf` | Aligned English reading and full editions. |
| `books/*.tex`, `books/*.log`, `books/clean-book-status.sty` | Final masters, build logs and the small new presentation extension. |
| `pages/fr/119/`, `pages/en/119/` | All116 corrected page files per language, including unchanged requested deliverables. |
| `DECISIONS.tsv` | One decision for each of the75 TODO rows, with stroke description, exact current LaTeX reading, confidence, reasoning, mathematics and evidence. |
| `CHANGES_FR.tsv`, `CHANGES_EN.tsv` | 57 French changes and 57 individually paired English records on 35 French pages. These are final net edits. |
| `EXTRA.tsv` | 35 additional changes found during the full rereading, also present in the two change tables. |
| `FULL_READ.tsv` | 116 actual full-page reading records, with page-specific observations and counts. |
| `READING_FLAGS.tsv` | 192 flags distinguishing source slips, our earlier misreadings and qualified mathematical/convention issues. |
| `REMAINING.tsv` | 9 distinct remaining uncertainty places; nested unread marks remain inside their enclosing uncertainty and do not count as additional physical places. |
| `CHECK_EVENTS.tsv` | 4462 reading, re-proof, computation, propagation and refinement events. |
| `closeups/`, `CROPS.tsv` | 176 enlarged single-location JPEG evidence files, source coordinates, scales and checksums; some are explicit aliases of already-viewed crops. |
| `TYPESETTING.md`, `reports/` | Compilation, source integration, link, page-fill and actual visual review evidence. |
| `FEEDBACK.md`, `OPEN_DECISIONS.md` | Reading-aid feedback and explicit resolutions of scope/encoding cases. |
| `notes/`, `scripts/`, `ledger/` | Proofs, certificates, refinement history, reproducible controls and individual source records behind the TSV files. |

Decision statuses: already in the text: 6, inferred: 1, not on the page: 7, open: 10, read: 51. The seven **not on the page** decisions concern claims imported from other cotes: the alleged mathematical statements are absent from the assigned BookD pages. They were not declared false merely because their references were wrong.

The ten open TODO rows include repeated references to the same physical marks. The separate remaining inventory also includes two new uncertainties from the full reading: the damaged surname glyph on scan004 and the punctuation on scan010. Faint marginal numbers, the two marks on scan087, the e in Yves on scan088, and the d/c word on scans029/105 remain explicitly qualified. No second numeral was fabricated where surviving ink supplied no honest alternative (OD005).

## Method and editorial decisions

The601 manifest entries were verified by SHA-256 before reading; the final independent audit verifies the original inputs again. Parts A and B used the page’s own ink, with enlarged narrow evidence for mathematical changes and small marks. PartA decisions were taken in TODO order. PartB proceeded in ascending scan order within disjoint assigned ranges, after PartA. Every page was actually viewed and compared; the line-level events and page notes are evidence records, not automatically inferred from a successful compiler run. PartC accompanied each French change. PartD began only after all116 full readings were recorded.

Literal typescript errors are preserved. For example, visible trcuve/trcuvera, crcisements, résidual and quinzaire remain in French; ordinary English still conveys the word’s meaning where a French misspelling has no useful English analogue, and the paired English check is explicit. Where a French cancellation or inserted agreement letter has no natural English letter equivalent, the English full edition includes a short French-source footnote; its reading edition gives the effective English wording (OD006).

Scan087’s moved phrase has its former location recorded by `\movedfrom{...}`, while its inserted destination remains active. This avoids repeating the phrase in reading editions and preserves its history in full editions without inventing a strikeout (OD004). The two witnesses’ different handwritten layers remain separate.

The author’s scan-confirmed mathematical wording is kept even when a test exposes an error. `notes/MATH_FLAGS_REPROOF.md` proves the collapse of the first-copy group presentation, distinguishes literal based loops from conjugacy classes, and gives a nonabelian filling-kernel counterexample. `notes/MATH_FLAGS_SUPPLEMENT.md` distinguishes congruence level from subgroup index, proves that a nonnormal index-five congruence subgroup exists, checks the incidence diagram’s targets, and explains why a global target embedding is incompatible with strict incidences plus identities. These are original checks in this run, not copied papers. Their finite matrix/permutation assertions have executable certificates.

Refinements are transparent: the tentative plain exclamation on scan010 became an explicit comma/exclamation doubt; speculative dots on046/052 were withdrawn after comparison with normal typed periods. Their images and refuting events remain. Net change rows describe the final text, while the history remains in notes and events. Original AI/provenance comments in the page files describe the earlier transcription stage; current review status is supplied by FULL_READ and by the book’s scan-checked margin labels.

## Building and checking

The four accepted edition2 masters are the starting point. Only corrected source blocks, scan-check status, the corresponding guide/legend/credits and the documented small style extension are changed. All116 source blocks per form have explicit hashes. Original title matter, chapter structure, contents, scan index and rights notice are retained. The source layout’s diplomatic line-end hyphens are not globally rewritten.

Extract the two original input ZIPs together, then extract this deliverable there so the directory `out/` is beside `edition/`, `pages/`, `images/`, `records/` and `tools/`. The supplied source files and runtime dependencies are intentionally not duplicated in this ZIP. To reproduce using the prepared TeX environment, run from that merged input directory:

```bash
python out/scripts/record_work.py
python out/scripts/audit_deliverables.py
python out/scripts/book_pipeline.py assemble
python out/scripts/book_pipeline.py compile
python out/scripts/book_pipeline.py audit
python tools/check_clean_book.py out
```

Runtime bootstrap details and the eight restored standard TeX-package archive hashes/addresses are in `reports/EDITION_PREFLIGHT.md` and `reports/TEX_DEPENDENCY_ARCHIVES.tsv`. The finish checker is unchanged. Its word `complete` is a structural gate; independent controls additionally replay every final FR/EN edit from the originals, verify all page pairs, crop bounds/scales/checksums and current decision excerpts, and audit rendered-page observations and PDF scan links. Actual visual observations cannot be reproduced by merely rerunning a script.

## Checkpoints and telegrams

Work began at18:09UTC (19:09 Europe/Berlin). The first45-minute checkpoint was taken at18:54:00.596851UTC and its save succeeded. Checkpoints are saved only at the specified time interval, each under a new filename; none contains an earlier ZIP. The final package retains all checkpoint deliverables/documentation. Exact earlier bytes of files that subsequently changed or moved are retained under `checkpoint_history/`, clearly separated from the final deliverables. `reports/CHECKPOINT_RETENTION.json` maps every checkpoint member to its retained location; the earlier ZIP itself is not embedded.

No Google Drive file capability was available without a connection/review flow. As instructed, no such flow was opened. No incoming telegram has been accepted; the accepted-message number is **none**. Each timed checkpoint contains its outgoing `_out.md` message. The absence of Drive access did not pause the work.

Complete supplied scans, original ZIPs, unchanged edition tools/styles and external papers are excluded. All requested transcriptions, translations and editions are included even when a particular page needed no change, under the explicit deliverable exception (OD001). Evidence crops and all newly written programs, reports, notes and proofs are included.
