# Edition 15 of the books (24 December 2026)

The release [edition-15](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/edition-15) holds every book of the edition in all four forms: a French reading form (`FR_lecture`), a French full form (`FR_complet`), an English reading form (`EN_reading`) and an English full form (`EN_full`), 32 PDFs in all. Edition 15 delivers **Batch 7 of Book VI's line-by-line single-read scan verification (`137_VI_F`–`146_VI_F`, 120 more pages -> 840 / 1,115 single-read pages completed; 275 remaining)**, completing all remaining single-read pages of **`157-2` (75/75)** and **`157-3` (99/99)**, plus 7 pages of `157-4`. Book VI (4 PDFs) was rebuilt on 24 December 2026; Books D, I, II, III, IV, V, and W (28 PDFs) carry forward their verified Edition-14 PDFs unchanged.

| Book | Text | Date on the title page | PDFs | Pages (FR reading, FR full, EN reading, EN full) |
|---|---|---|---|---|
| The front door: *Esquisse d'un programme* | its run's final | 2026-12-04 | edition-2..14 files (unchanged) | 59, 59, 56, 57 |
| Book I: Elements, continued: schemes, groups and cohomology | finished + Ed-7 p. 2 cleanup + Ed-13 EN idiom fixes | 2026-12-22 | edition-13..14 files (unchanged) | 1,217, 1,401, 1,222, 1,409 |
| Book II: Cohomology and motives | finished + Ed-6 patches + Ed-13 EN idiom fix | 2026-12-22 | edition-13..14 files (unchanged) | 1,105, 1,238, 1,110, 1,256 |
| Book III: The Long March: Galois, Teichmüller and anabelian geometry | finished + Ed-13 EN idiom fixes | 2026-12-22 | edition-13..14 files (unchanged) | 1,410, 1,519, 1,422, 1,533 |
| Book IV: Maps and polyhedra | cp66 + Wave-1 + all 148/148 single-read pages verified | 2026-12-22 | edition-8..14 files (unchanged) | 968, 1,057, 976, 1,067 |
| Book V: Tame topology and the geometry of forms | cp103 + Ed-6 patches + Ed-13 EN idiom fix | 2026-12-22 | edition-13..14 files (unchanged) | 688, 757, 688, 762 |
| Book VI: Stacks and derivators | cp101 + Codex + 436 Tier-2 + `157-2` + `134-8/53` + `reader_corrections_20261224` + **Batches 1–7 (840/1,115 single-read pages)** | 2026-12-22 | all 4 rebuilt here from `pages/` | 1,808, 1,962, 1,811, 1,970 |
| The workshop: early work, documents and other writings | finished + Ed-5 fixes + Ed-13 EN idiom fix | 2026-12-22 | edition-13..14 files (unchanged) | 582, 620, 579, 621 |

## What changed since Edition 14

- **Book VI (*Stacks and derivators*) single-read pass — Batch 7 complete (840 / 1,115 single-read pages done; 275 remain):**
  - Completed line-by-line visual second reading of **120 more single-read pages** (finishing all remaining single-read pages of `157-2` [`75/75`] and `157-3` [`99/99`], and covering `7` pages of `157-4`; 3,845 FR lines) across **10 packets** (`137_VI_F`–`146_VI_F`) against 3–4 overlapping horizontal strips per full-resolution Montpellier scan plus tight enlarged closeups (`<= 700 px`) for every change.
  - **Exact counts:** **750 scan-verified EXTRA fixes** (`652` high confidence, `98` medium, `0` low) across **115 French and 115 English pages** (751 FR and 724 EN change rows; exact 1:1 line counts; `10/10` packets verified `problems: 0` on `check_bookVI_return.py` + 10/10 S5 visual closeup spot-audit).
  - **Records & ledgers:** `raw/clean_book/VI/records/FULL_READ.tsv` expanded from `720` to **`840`** rows (`275` single-read pages remain across `23` tasks `147_VI_F`–`169_VI_F`); all `80` privacy-scrubbed Batch-7 packet records staged in `raw/clean_book/VI/records/gemini_s5/<task>/`; `raw/clean_book/VI/records/REMAINING.tsv` updated cleanly from `996` to **`1101`** checked marks (`263` open, `838` indecipherable; `11` resolved marks removed and `116` newly verified indecipherable marks added without altering unvisited Tier 3–5 places); **`205`** newly verified Book VI authorial ink slips logged in `raw/text_of_record/AUTHORIAL_SLIPS.tsv` (`2,023 -> 2,228` total).
  - **Master badge & checked-note updates:** flipped exactly the `120` verified Batch-7 pages' `\ArchiveContext{...}{1}` -> `{0}` across all 4 Book VI forms (leaving exactly `275` `{1}` flags and keeping Book VI's page-2 `première lecture` / `first reading` legend intact), and lifted all `\illegible{checked: ...}` descriptions in full forms cleanly to `\ArchiveCheckedPointer{n}` + end-of-scan notes.
- **Synchronized ledgers:** all `230` modified `clean_book` page files (115 FR, 115 EN) propagated across `raw/clean_book/`, `raw/text_of_record/`, and `raw/english_layer/`; all `115` touched FR page `french_sha256` hashes refreshed in `raw/english_layer/STATUS.tsv` (`13,957 / 13,957` `English, current`).

## How it was made and verified

- **Rebuilt here (Book VI — 4 PDFs):** compiled on 24 December 2026 by Gemini 4 Neon (Google) at extra high effort using MiKTeX LuaLaTeX (`-no-shell-escape --disable-installer`, 3–5 passes until `.aux`/`.toc`/`.out` settled) from block-spliced Edition-15 masters preserving all layout overrides. Every build log verifies **0 TeX errors**, **0 missing characters**, **0 undefined references**, **0 overfull boxes > 2 pt** (Book VI maximum `1.049 pt` in `VI_EN_full`), **0 unlinked archive markers**, and **0 private-data hits**. Full PyMuPDF inspection across all 32 PDFs verifies **0 physical page-edge clips**, **0 raw LaTeX title strings**, **0 blank pages**, **0 broken internal links**, `p2_has_first_reading = False` on **7 of 8 books** (`D, I, II, III, IV, V, W`) and `True` on Book VI, and embedded Type-1 `BBOLD10`/`BBOLD7` across all 24 `I–VI` PDFs; 12 rendered Book VI Batch-7 QA PNGs were visually inspected before release.
- **Unchanged finals / Edition-14 carry-forwards (Books D, I, II, III, IV, V, W — 28 PDFs):** byte-identical to Edition 14.

## What still remains open

- **Finished books (5 of 8):** **D, I, II, III, W** (every listed doubtful place decided and every single-read page read twice against its scan).
- **Single-read pages complete (7 of 8):** **D, I, II, III, IV, V, W** (`0` single-read pages left); only **Book VI** has single-read pages left (**275**, across `23` tasks `147_VI_F`–`169_VI_F`).
- **Tier-1 and Tier-2 status across all 8 books:** **0 Tier-1 and 0 Tier-2 live mathematical doubt places remain anywhere in the archive.**
- **Stopped 15 December lower-tier (Tier 3–5) listed-place backlogs (Books IV, V, VI only):**
  - **Book IV:** **11,809** lower-tier listed places left; **0** single-read pages left.
  - **Book V:** **9,298** lower-tier listed places left; **0** single-read pages left.
  - **Book VI:** **24,954** lower-tier listed places and **275** single-read pages left (`23` tasks `147_VI_F`–`169_VI_F`).

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.
