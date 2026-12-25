# Edition 17 of the books (25 December 2026)

The release [edition-17](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/edition-17) holds every book of the edition in all four forms: a French reading form (`FR_lecture`), a French full form (`FR_complet`), an English reading form (`EN_reading`) and an English full form (`EN_full`), 32 PDFs in all. Edition 17 delivers **Batch 9 — the final 155 single-read pages of Book VI** (`157_VI_F`–`169_VI_F`, completing all remaining single-read pages of `157-5` [`150/150`], `158`, `161-1`, `161-2`, and `19` -> **1,115 / 1,115 Book VI single-read pages done**), **bringing single-read pages remaining to 0 across ALL 8 BOOKS of the archive** and removing the now-unused `première lecture` / `first reading` legend from page 2 of all 4 Book VI PDFs (all 32/32 PDFs now carry zero `first reading` badges or legends). Book VI (4 PDFs) was rebuilt on 25 December 2026; Books D, I, II, III, IV, V, and W (28 PDFs) carry forward their verified Edition-16 PDFs unchanged.

| Book | Text | Date on the title page | PDFs | Pages (FR reading, FR full, EN reading, EN full) |
|---|---|---|---|---|
| The front door: *Esquisse d'un programme* | its run's final | 2026-12-04 | edition-2..16 files (unchanged) | 59, 59, 56, 57 |
| Book I: Elements, continued: schemes, groups and cohomology | finished + Ed-7 p. 2 cleanup + Ed-13 EN idiom fixes | 2026-12-22 | edition-13..16 files (unchanged) | 1,217, 1,401, 1,222, 1,409 |
| Book II: Cohomology and motives | finished + Ed-6 patches + Ed-13 EN idiom fix | 2026-12-22 | edition-13..16 files (unchanged) | 1,105, 1,238, 1,110, 1,256 |
| Book III: The Long March: Galois, Teichmüller and anabelian geometry | finished + Ed-13 EN idiom fixes | 2026-12-22 | edition-13..16 files (unchanged) | 1,410, 1,519, 1,422, 1,533 |
| Book IV: Maps and polyhedra | cp66 + Wave-1 + all 148/148 single-read pages verified | 2026-12-22 | edition-8..16 files (unchanged) | 968, 1,057, 976, 1,067 |
| Book V: Tame topology and the geometry of forms | cp103 + Ed-6 patches + Ed-13 EN idiom fix | 2026-12-22 | edition-13..16 files (unchanged) | 688, 757, 688, 762 |
| Book VI: Stacks and derivators | cp101 + Codex + 436 Tier-2 + `157-2` + `134-8/53` + `reader_corrections_20261224(_b)` + **all 1,115/1,115 single-read pages (Batches 1–9)** | 2026-12-22 | all 4 rebuilt here from `pages/` | 1,808, 1,968, 1,811, 1,974 |
| The workshop: early work, documents and other writings | finished + Ed-5 fixes + Ed-13 EN idiom fix | 2026-12-22 | edition-13..16 files (unchanged) | 582, 620, 579, 621 |

## What changed since Edition 16

- **Book VI (*Stacks and derivators*) single-read pass — FINAL Batch 9 complete (1,115 / 1,115 single-read pages done; 0 remain across all 8 books):**
  - Completed line-by-line visual second reading of the **final 155 single-read pages** (`157-5/3`..`662` [`150/150`], `158/35`, `161-1/17,19`, `161-2/58`, `19/50,52`; 4,139 FR lines) across **13 packets** (`157_VI_F`–`169_VI_F`) against 3–4 overlapping horizontal strips per full-resolution Montpellier scan plus tight enlarged closeups (`<= 700 px`) for every change.
  - **Exact Batch-9 counts:** **1,130 scan-verified EXTRA fixes** (`1,029` high confidence, `101` medium, `0` low) across **152 French and 152 English pages** (1,130 FR and 1,108 EN change rows; exact 1:1 line counts; `13/13` packets verified `problems: 0` on `check_bookVI_return.py` + 13/13 S5 visual closeup spot-audit).
  - **Cumulative Book VI single-read pass (`93` packets `076_VI_F`–`169_VI_F`, Batches 1–9):** **1,115 / 1,115 single-read pages verified** with **10,601 cumulative scan-verified EXTRA fixes**.
  - **Records & ledgers:** `raw/clean_book/VI/records/FULL_READ.tsv` expanded from `960` to **`1,115 / 1,115`** rows (**0 single-read pages remain**); all `104` privacy-scrubbed record files staged in `raw/clean_book/VI/records/gemini_s5/<task>/`; `raw/clean_book/VI/records/REMAINING.tsv` updated cleanly from `1239` to **`1349`** checked marks (`213` open, `1136` indecipherable; `22` resolved marks removed and `132` newly verified indecipherable marks added without altering unvisited Tier 3–5 places); **`158`** newly verified Book VI authorial ink slips logged in `raw/text_of_record/AUTHORIAL_SLIPS.tsv` (`2,396 -> 2,554` total).
  - **Master badge, wrapper & page-2 legend updates:** preserved `157-5_scan003`'s `\begin{ArchiveWidePage}{260mm}{210mm}` wrapper across all 4 Book VI forms, flipped the final `155` verified Batch-9 pages' `\ArchiveContext{...}{1}` -> `{0}` (leaving **0** `{1}` flags), **removed Book VI's page-2 `première lecture` / `first reading` legend** across all 4 forms, and lifted all `\illegible{checked: ...}` descriptions in full forms cleanly to deduplicated `\ArchiveCheckedPointer{n}` notes.
- **Synchronized ledgers:** all `304` modified `clean_book` page files (152 FR, 152 EN) propagated across `raw/clean_book/`, `raw/text_of_record/`, and `raw/english_layer/`; all `152` touched FR page `french_sha256` hashes refreshed in `raw/english_layer/STATUS.tsv` (`13,957 / 13,957` `English, current`).

## How it was made and verified

- **Rebuilt here (Book VI — 4 PDFs):** compiled on 25 December 2026 by Gemini 4 Neon (Google) at extra high effort using MiKTeX LuaLaTeX (`-no-shell-escape --disable-installer`, 3–5 passes until `.aux`/`.toc`/`.out` settled) from block-spliced Edition-17 masters preserving all layout overrides. Every build log verifies **0 TeX errors**, **0 missing characters**, **0 undefined references**, **0 overfull boxes > 2 pt** (Book VI maximum `1.049 pt` in `VI_EN_full`), **0 unlinked archive markers**, and **0 private-data hits**. Full PyMuPDF inspection across all 32 PDFs verifies **0 physical page-edge clips**, **0 raw LaTeX title strings**, **0 blank pages**, **0 broken internal links**, **`p2_has_first_reading = False` on all 32 / 32 PDFs across all 8 books**, and embedded Type-1 `BBOLD10`/`BBOLD7` across all 24 `I–VI` PDFs; 15 rendered Book VI Edition-17 QA PNGs (including page 2 FR & EN confirming legend removal, `157-5/3` wide-page layout, and representative pages across `157-5`, `158`, `161-1`, `161-2`, and `19`) were visually inspected before release.
- **Unchanged finals / Edition-16 carry-forwards (Books D, I, II, III, IV, V, W — 28 PDFs):** byte-identical to Edition 16.

## What still remains open

- **Finished books (5 of 8):** **D, I, II, III, W** (every listed doubtful place decided and every single-read page read twice against its scan).
- **Single-read pages complete (8 of 8 — 100%):** **D, I, II, III, IV, V, VI, W** (**0** single-read pages remain anywhere in the archive).
- **Tier-1 and Tier-2 status across all 8 books:** **0 Tier-1 and 0 Tier-2 live mathematical doubt places remain anywhere in the archive.**
- **Stopped 15 December lower-tier (Tier 3–5) listed-place backlogs (Books IV, V, VI only):**
  - **Book IV:** **11,809** lower-tier listed places left; **0** single-read pages left.
  - **Book V:** **9,298** lower-tier listed places left; **0** single-read pages left.
  - **Book VI:** **24,954** lower-tier listed places left; **0** single-read pages left.

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.
