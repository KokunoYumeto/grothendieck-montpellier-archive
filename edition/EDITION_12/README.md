# Edition 12 of the books (24 December 2026)

The release [edition-12](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/edition-12) holds every book of the edition in all four forms: a French reading form (`FR_lecture`), a French full form (`FR_complet`), an English reading form (`EN_reading`) and an English full form (`EN_full`), 32 PDFs in all. Edition 12 delivers **Batch 4 of Book VI's line-by-line single-read scan verification (`107_VI_F`–`116_VI_F`, 120 more pages -> 480 / 1,115 single-read pages completed; 635 remaining)**, completing all remaining single-read pages of cote `134-6` (`124/124`) and opening `134-7/2–16`. Book VI (4 PDFs) was rebuilt on 24 December 2026; Books D, I, II, III, IV, V, and W (28 PDFs) carry forward their verified Edition-11 PDFs unchanged.

| Book | Text | Date on the title page | PDFs | Pages (FR reading, FR full, EN reading, EN full) |
|---|---|---|---|---|
| The front door: *Esquisse d'un programme* | its run's final | 2026-12-04 | edition-2..11 files (unchanged) | 59, 59, 56, 57 |
| Book I: Elements, continued: schemes, groups and cohomology | finished + Edition-7 p. 2 legend cleanup | 2026-12-22 | edition-7..11 files (unchanged) | 1,217, 1,401, 1,222, 1,409 |
| Book II: Cohomology and motives | finished + Edition-6 Wave-1 crop-verified patches | 2026-12-22 | edition-6..11 files (unchanged) | 1,105, 1,238, 1,110, 1,256 |
| Book III: The Long March: Galois, Teichmüller and anabelian geometry | finished (11,440/11,440 places + 258/258 single-read pages) | 2026-12-22 | edition-7..11 files (unchanged) | 1,410, 1,519, 1,422, 1,533 |
| Book IV: Maps and polyhedra | cp66 + Wave-1 + all 148/148 single-read pages verified | 2026-12-22 | edition-8..11 files (unchanged) | 968, 1,057, 976, 1,067 |
| Book V: Tame topology and the geometry of forms | cp103 + Edition-6 Wave-1 crop-verified patches | 2026-12-22 | edition-6..11 files (unchanged) | 688, 757, 688, 762 |
| Book VI: Stacks and derivators | cp101 + Codex + 436 Tier-2 + `157-2` + `134-8/53` + **Batches 1–4 (480/1,115 single-read pages)** | 2026-12-22 | rebuilt here from `pages/` | 1,807, 1,951, 1,811, 1,956 |
| The workshop: early work, documents and other writings | finished + Edition-5 fixes | 2026-12-22 | edition-5..11 files (unchanged) | 582, 620, 579, 621 |

## What changed since Edition 11

- **Book VI (*Stacks and derivators*) single-read pass — Batch 4 complete (480 / 1,115 single-read pages done; 635 remain):**
  - Completed line-by-line visual second reading of **120 more single-read pages** (finishing all remaining single-read pages of `134-6` [`134-6/21–125`, all `124/124` complete] and covering `134-7/2–16`; 5,518 FR lines) across **10 packets** (`107_VI_F`–`116_VI_F`) against 3–4 overlapping horizontal strips per full-resolution Montpellier scan plus tight enlarged closeups (`<= 700 px`) for every change.
  - **Exact counts:** **1,429 scan-verified EXTRA fixes** (`1,380` high confidence, `49` medium, `0` low) across **120 French and 120 English pages** (1,429 FR and 1,427 EN change rows; exact 1:1 line counts; `10/10` packets verified `problems: 0` on `check_bookVI_return.py` + 10/10 S5 visual closeup spot-audit).
  - **Records & ledgers:** `raw/clean_book/VI/records/FULL_READ.tsv` expanded from `360` to **`480`** rows (`635` single-read pages remain across `53` tasks `117_VI_F`–`169_VI_F`); all `80` privacy-scrubbed Batch-4 packet records staged in `raw/clean_book/VI/records/gemini_s5/<task>/`; `raw/clean_book/VI/records/REMAINING.tsv` updated cleanly from `583` to **`752`** checked marks (`311` open, `441` indecipherable; `16` resolved marks removed and `185` newly verified indecipherable marks added without altering unvisited Tier 3–5 places); **`331`** newly verified Book VI authorial ink slips logged in `raw/text_of_record/AUTHORIAL_SLIPS.tsv` (`978 -> 1309` total).
  - **Master badge & checked-note updates:** flipped exactly the `120` verified Batch-4 pages' `\ArchiveContext{...}{1}` -> `{0}` across all 4 Book VI forms (leaving exactly `635` `{1}` flags and keeping Book VI's page-2 `première lecture` / `first reading` legend intact), and lifted all `\illegible{checked: ...}` descriptions in full forms cleanly to `\ArchiveCheckedPointer{n}` + end-of-scan notes.
- **Synchronized ledgers:** all `240` modified `clean_book` page files (120 FR, 120 EN) propagated across `raw/clean_book/`, `raw/text_of_record/`, and `raw/english_layer/`; all `120` touched FR page `french_sha256` hashes refreshed in `raw/english_layer/STATUS.tsv` (`13,957 / 13,957` `English, current`).

## How it was made and verified

- **Rebuilt here (Book VI — 4 PDFs):** compiled on 24 December 2026 by Gemini 4 Neon (Google) at extra high effort using MiKTeX LuaLaTeX (`-no-shell-escape --disable-installer`, 3–5 passes until `.aux`/`.toc`/`.out` settled) from block-spliced Edition-12 masters preserving all layout overrides. Every build log verifies **0 TeX errors**, **0 missing characters**, **0 undefined references**, **0 overfull boxes > 2 pt** (Book VI maximum `1.929 pt` in `VI_EN_full`), **0 unlinked archive markers**, and **0 private-data hits**. Full PyMuPDF inspection across all 32 PDFs verifies **0 physical page-edge clips**, **0 raw LaTeX title strings**, **0 blank pages**, **0 broken internal links**, `p2_has_first_reading = False` on **7 of 8 books** (`D, I, II, III, IV, V, W`) and `True` on Book VI, and embedded Type-1 `BBOLD10`/`BBOLD7` across all 24 `I–VI` PDFs; 12 rendered Book VI Batch-4 QA PNGs were visually inspected before release.
- **Unchanged finals / Edition-11 carry-forwards (Books D, I, II, III, IV, V, W — 28 PDFs):** byte-identical to Edition 11.

## What still remains open

- **Finished books (5 of 8):** **D, I, II, III, W** (every listed doubtful place decided and every single-read page read twice against its scan).
- **Single-read pages complete (7 of 8):** **D, I, II, III, IV, V, W** (`0` single-read pages left); only **Book VI** has single-read pages left (**635**, across `53` tasks `117_VI_F`–`169_VI_F`).
- **Tier-1 and Tier-2 status across all 8 books:** **0 Tier-1 and 0 Tier-2 live mathematical doubt places remain anywhere in the archive.**
- **Stopped 15 December lower-tier (Tier 3–5) listed-place backlogs (Books IV, V, VI only):**
  - **Book IV:** **11,809** lower-tier listed places left; **0** single-read pages left.
  - **Book V:** **9,298** lower-tier listed places left; **0** single-read pages left.
  - **Book VI:** **24,954** lower-tier listed places and **635** single-read pages left (`53` tasks `117_VI_F`–`169_VI_F`).

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.
