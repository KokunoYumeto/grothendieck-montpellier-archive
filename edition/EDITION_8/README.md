# Edition 8 of the books (23 December 2026)

The release [edition-8](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/edition-8) holds every book of the edition in all four forms: a French reading form (`FR_lecture`), a French full form (`FR_complet`), an English reading form (`EN_reading`) and an English full form (`EN_full`), 32 PDFs in all. Edition 8 completes full line-by-line visual scan verification of **all 148 remaining single-read pages of Book IV (*Maps and polyhedra*)** (`050_IV_F`–`074_IV_F`), bringing **7 of the 8 books (D, I, II, III, IV, V, W) to zero single-read pages** and removing all 148 `first reading` badges and the page-2 legend line from Book IV. Book IV (4 PDFs) was rebuilt on 23 December 2026; Books D, I, II, III, V, VI, and W (28 PDFs) carry forward their verified Edition-7 PDFs unchanged.

| Book | Text | Date on the title page | PDFs | Pages (FR reading, FR full, EN reading, EN full) |
|---|---|---|---|---|
| The front door: *Esquisse d'un programme* | its run's final | 2026-12-04 | edition-2..7 files (unchanged) | 59, 59, 56, 57 |
| Book I: Elements, continued: schemes, groups and cohomology | finished + Edition-7 p. 2 legend cleanup | 2026-12-22 | edition-7 files (unchanged) | 1,217, 1,401, 1,222, 1,409 |
| Book II: Cohomology and motives | finished + Edition-6 Wave-1 crop-verified patches | 2026-12-22 | edition-6 / 7 files (unchanged) | 1,105, 1,238, 1,110, 1,256 |
| Book III: The Long March: Galois, Teichmüller and anabelian geometry | finished (11,440/11,440 places + 258/258 single-read pages) | 2026-12-22 | edition-7 files (unchanged) | 1,410, 1,519, 1,422, 1,533 |
| Book IV: Maps and polyhedra | cp66 + Wave-1 + **all 148/148 single-read pages verified** | 2026-12-22 | rebuilt here from `pages/` | 968, 1,057, 976, 1,067 |
| Book V: Tame topology and the geometry of forms | cp103 + Edition-6 Wave-1 crop-verified patches | 2026-12-22 | edition-6 / 7 files (unchanged) | 688, 757, 688, 762 |
| Book VI: Stacks and derivators | cp101 + Codex + 436 Tier-2 + Edition-7 `157-2` follow-ups | 2026-12-22 | edition-7 files (unchanged) | 1,808, 1,940, 1,811, 1,945 |
| The workshop: early work, documents and other writings | finished + Edition-5 fixes | 2026-12-22 | edition-5..7 files (unchanged) | 582, 620, 579, 621 |

## What changed since Edition 7

- **Book IV (*Maps and polyhedra*) single-read pass 100% complete (7 of 8 books now at 0 single-read pages: D, I, II, III, IV, V, W):**
  - Completed line-by-line visual second reading of all **148 remaining single-read pages** (cotes `161-6, 45, 64, 69, 70, 72, 74, 76–79, 82–89`, 4,651 FR lines) across all **13 packets** (`050_IV_F`–`074_IV_F`) against 3–4 overlapping horizontal strips per full-resolution Montpellier scan plus tight enlarged closeups (`<= 700 px`) for every change.
  - **Exact counts:** **511 scan-verified EXTRA fixes** (`451` high confidence, `60` medium, `0` low) across **113 French and 111 English pages** (522 FR and 503 EN change rows; exact 1:1 line counts; `13/13` packets verified `problems: 0` on `check_bookIV_return.py` + 13/13 S5 visual closeup spot-audit).
  - **Records & ledgers:** `raw/clean_book/IV/records/FULL_READ.tsv` expanded from `0` to **`148`** rows (100% of Book IV's 148 single-read pages); all `104` privacy-scrubbed packet records staged in `raw/clean_book/IV/records/gemini_s5/<task>/`; `raw/clean_book/IV/records/REMAINING.tsv` updated cleanly from `363` to **`373`** checked marks (`293` open, `80` indecipherable; `35` resolved marks removed and `45` newly verified indecipherable marks added without altering unvisited Tier 3–5 places); **`111`** newly verified Book IV authorial ink slips logged in `raw/text_of_record/AUTHORIAL_SLIPS.tsv` (`309 -> 420` total).
  - **Master & front-matter cleanup:** flipped all `148` remaining `\ArchiveContext{...}{1}` -> `{0}` (`0` single-read page badges remain anywhere in Book IV) and removed the now-unused page-2 `première lecture` / `first reading` legend line across all 4 Book IV forms.
- **Synchronized ledgers:** all `224` modified `clean_book` page files propagated across `raw/clean_book/`, `raw/text_of_record/`, and `raw/english_layer/`; all `113` touched FR page `french_sha256` hashes refreshed in `raw/english_layer/STATUS.tsv` (`13,957 / 13,957` `English, current`).

## How it was made and verified

- **Rebuilt here (Book IV — 4 PDFs):** compiled on 23 December 2026 by Gemini 4 Neon (Google) at extra high effort using MiKTeX LuaLaTeX (`-no-shell-escape --disable-installer`, 3–5 passes until `.aux`/`.toc`/`.out` settled) from block-spliced Edition-8 masters preserving all layout overrides. Every build log verifies **0 TeX errors**, **0 missing characters**, **0 undefined references**, **0 overfull boxes > 2 pt** (Book IV maximum `1.693 pt` in `IV_FR_complet`), **0 unlinked archive markers**, and **0 private-data hits**. Full PyMuPDF inspection across all 32 PDFs verifies **0 physical page-edge clips**, **0 raw LaTeX title strings**, **0 blank pages**, **0 broken internal links**, `p2_has_first_reading = False` on **7 of 8 books** (`D, I, II, III, IV, V, W`), and embedded Type-1 `BBOLD10`/`BBOLD7` across all 24 `I–VI` PDFs; 12 rendered Book IV QA PNGs were visually inspected before release.
- **Unchanged finals / Edition-7 carry-forwards (Books D, I, II, III, V, VI, W — 28 PDFs):** byte-identical to Edition 7.

## What still remains open

- **Finished books (5 of 8):** **D, I, II, III, W** (every listed doubtful place decided and every single-read page read twice against its scan).
- **Single-read pages complete (7 of 8):** **D, I, II, III, IV, V, W** (`0` single-read pages left); only **Book VI** has single-read pages left (**1,115**, across `93` tasks `*_VI_F`).
- **Tier-1 and Tier-2 status across all 8 books:** **0 Tier-1 and 0 Tier-2 live mathematical doubt places remain anywhere in the archive.**
- **Stopped 15 December lower-tier (Tier 3–5) listed-place backlogs (Books IV, V, VI only):**
  - **Book IV:** **11,809** lower-tier listed places left; **0** single-read pages left.
  - **Book V:** **9,298** lower-tier listed places left; **0** single-read pages left.
  - **Book VI:** **24,954** lower-tier listed places and **1,115** single-read pages left (`93` tasks `*_VI_F`).

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.
