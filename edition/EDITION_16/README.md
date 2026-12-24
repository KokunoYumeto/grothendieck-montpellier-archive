# Edition 16 of the books (24 December 2026)

The release [edition-16](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/edition-16) holds every book of the edition in all four forms: a French reading form (`FR_lecture`), a French full form (`FR_complet`), an English reading form (`EN_reading`) and an English full form (`EN_full`), 32 PDFs in all. Edition 16 delivers **Batch 8 of Book VI's line-by-line single-read scan verification (`147_VI_F`–`156_VI_F`, 120 more pages -> 960 / 1,115 single-read pages completed; 155 remaining)**, completing all remaining single-read pages of **`157-4` (126/126)** plus `157-5/2`, **and resolves all 6 reader-reported Book VI places of 24 December** (`records/reader_corrections_20261224_b/`: `134-2/3`, `118/26`, `106/16`, `115/4`, `104/6`+`134-3/14`, and `134-6/50`). Book VI (4 PDFs) was rebuilt on 24 December 2026; Books D, I, II, III, IV, V, and W (28 PDFs) carry forward their verified Edition-15 PDFs unchanged.

| Book | Text | Date on the title page | PDFs | Pages (FR reading, FR full, EN reading, EN full) |
|---|---|---|---|---|
| The front door: *Esquisse d'un programme* | its run's final | 2026-12-04 | edition-2..15 files (unchanged) | 59, 59, 56, 57 |
| Book I: Elements, continued: schemes, groups and cohomology | finished + Ed-7 p. 2 cleanup + Ed-13 EN idiom fixes | 2026-12-22 | edition-13..15 files (unchanged) | 1,217, 1,401, 1,222, 1,409 |
| Book II: Cohomology and motives | finished + Ed-6 patches + Ed-13 EN idiom fix | 2026-12-22 | edition-13..15 files (unchanged) | 1,105, 1,238, 1,110, 1,256 |
| Book III: The Long March: Galois, Teichmüller and anabelian geometry | finished + Ed-13 EN idiom fixes | 2026-12-22 | edition-13..15 files (unchanged) | 1,410, 1,519, 1,422, 1,533 |
| Book IV: Maps and polyhedra | cp66 + Wave-1 + all 148/148 single-read pages verified | 2026-12-22 | edition-8..15 files (unchanged) | 968, 1,057, 976, 1,067 |
| Book V: Tame topology and the geometry of forms | cp103 + Ed-6 patches + Ed-13 EN idiom fix | 2026-12-22 | edition-13..15 files (unchanged) | 688, 757, 688, 762 |
| Book VI: Stacks and derivators | cp101 + Codex + 436 Tier-2 + `157-2` + `134-8/53` + `reader_corrections_20261224` + **Batches 1–8 (960/1,115 single-read pages)** | 2026-12-22 | all 4 rebuilt here from `pages/` | 1,808, 1,966, 1,811, 1,972 |
| The workshop: early work, documents and other writings | finished + Ed-5 fixes + Ed-13 EN idiom fix | 2026-12-22 | edition-13..15 files (unchanged) | 582, 620, 579, 621 |

## What changed since Edition 15

- **Book VI (*Stacks and derivators*) single-read pass — Batch 8 complete (960 / 1,115 single-read pages done; 155 remain):**
  - Completed line-by-line visual second reading of **120 more single-read pages** (finishing all remaining single-read pages of `157-4` [`126/126`] and covering `157-5/2`; 3,177 FR lines) across **10 packets** (`147_VI_F`–`156_VI_F`) against 3–4 overlapping horizontal strips per full-resolution Montpellier scan plus tight enlarged closeups (`<= 700 px`) for every change.
  - **Exact counts:** **854 scan-verified EXTRA fixes** (`737` high confidence, `117` medium, `0` low) across **119 French and 119 English pages** (854 FR and 831 EN change rows; exact 1:1 line counts; `10/10` packets verified `problems: 0` on `check_bookVI_return.py` + 10/10 S5 visual closeup spot-audit).
- **Book VI 24 December reader-reported places (`records/reader_corrections_20261224_b/`, 6 places independently verified on 400–1400 DPI Montpellier scan crops -> 0 open reader corrections):**
  - `134-2/3` L9 (`EXTRA-VI-R18`): `\margin{XI Abelianization (II)}` -> `\margin{\overtyped{XI}{VII} Abelianization (II)}` (VII written over XI between VI and VIII).
  - `118/26` L4, L16, L17 (`EXTRA-VI-R19`..`R21`): top-right `\deleted{\unsure{F\uline{outaise}}}` (EN `N\uline{onsense}`) -> `\deleted{\uline{Fukuda}}`; rotated left margin -> `\uline{NB} inutile, cf note marginale --- Ça marche \overtyped{\illegible{checked: mot recouvert}}{pour} catégorie $A$` (EN synced); lower struck-out marginal words -> settled `\deleted{\illegible{checked: trois mots rayés en marge}}` (EN synced).
  - `106/16` L21 (`EXTRA-VI-R22`): `$(\unsure{\gamma_2|*})$` -> `$(\unsure{**|*2})$` (first sign matches the bold star `(*)` on scan 6, ruling out `\gamma_2`).
  - `115/4` L60, L63, L67 (`EXTRA-VI-R23`..`R25`): all 24 blotted-out exponents previously transcribed as `\xi` replaced with `\deleted{\illegible{checked: exposant biffé}}` (EN `blotted-out exponent`), giving clean `L, L', M, M'` in reading forms and a single deduplicated pointer in full forms.
  - `104/6` and `134-3/14` (`EXTRA-VI-R26`..`R27`): text unchanged; verified that the crossed-out last line of `134-3/14` continues directly on the reused typescript strip of `104/6`, documented in `.tex` comments and clickable PDF archival cross-reference footers on both scans.
  - `134-6/50` L7 (`reader_20261224_b-RF01`): `17.6.` confirmed plain in ink between `16.7.` (scan 40) and `18.7.` (scan 57); preserved verbatim and logged in `AUTHORIAL_SLIPS.tsv` as a slip for `17.7.`.
  - **Records & ledgers:** `raw/clean_book/VI/records/FULL_READ.tsv` expanded from `840` to **`960`** rows (`155` single-read pages remain across `13` tasks `157_VI_F`–`169_VI_F`); all `86` privacy-scrubbed record files staged across `raw/clean_book/VI/records/gemini_s5/<task>/` (80 files) and `raw/clean_book/VI/records/reader_corrections_20261224_b/` (6 files); `raw/clean_book/VI/records/REMAINING.tsv` updated cleanly from `1101` to **`1239`** checked marks (`235` open, `1004` indecipherable; `28` resolved marks removed and `166` newly verified indecipherable marks added without altering unvisited Tier 3–5 places); **`168`** newly verified Book VI authorial ink slips (167 Batch 8 + 1 reader slip) logged in `raw/text_of_record/AUTHORIAL_SLIPS.tsv` (`2,228 -> 2,396` total).
  - **Master badge & checked-note updates:** flipped exactly the `120` verified Batch-8 pages' `\ArchiveContext{...}{1}` -> `{0}` across all 4 Book VI forms (leaving exactly `155` `{1}` flags and keeping Book VI's page-2 `première lecture` / `first reading` legend intact), and lifted all `\illegible{checked: ...}` descriptions in full forms cleanly to `\ArchiveCheckedPointer{n}` + end-of-scan notes.
- **Synchronized ledgers:** all `250` modified `clean_book` page files (125 FR, 125 EN) propagated across `raw/clean_book/`, `raw/text_of_record/`, and `raw/english_layer/`; all `125` touched FR page `french_sha256` hashes refreshed in `raw/english_layer/STATUS.tsv` (`13,957 / 13,957` `English, current`).

## How it was made and verified

- **Rebuilt here (Book VI — 4 PDFs):** compiled on 24 December 2026 by Gemini 4 Neon (Google) at extra high effort using MiKTeX LuaLaTeX (`-no-shell-escape --disable-installer`, 3–5 passes until `.aux`/`.toc`/`.out` settled) from block-spliced Edition-16 masters preserving all layout overrides. Every build log verifies **0 TeX errors**, **0 missing characters**, **0 undefined references**, **0 overfull boxes > 2 pt** (Book VI maximum `1.049 pt` in `VI_EN_full`), **0 unlinked archive markers**, and **0 private-data hits**. Full PyMuPDF inspection across all 32 PDFs verifies **0 physical page-edge clips**, **0 raw LaTeX title strings**, **0 blank pages**, **0 broken internal links**, `p2_has_first_reading = False` on **7 of 8 books** (`D, I, II, III, IV, V, W`) and `True` on Book VI, and embedded Type-1 `BBOLD10`/`BBOLD7` across all 24 `I–VI` PDFs; 16 rendered Book VI Edition-16 QA PNGs (12 Batch-8 + 4 reader-fix renders) were visually inspected before release.
- **Unchanged finals / Edition-15 carry-forwards (Books D, I, II, III, IV, V, W — 28 PDFs):** byte-identical to Edition 15.

## What still remains open

- **Finished books (5 of 8):** **D, I, II, III, W** (every listed doubtful place decided and every single-read page read twice against its scan).
- **Single-read pages complete (7 of 8):** **D, I, II, III, IV, V, W** (`0` single-read pages left); only **Book VI** has single-read pages left (**155**, across `13` tasks `157_VI_F`–`169_VI_F`).
- **Tier-1 and Tier-2 status across all 8 books:** **0 Tier-1 and 0 Tier-2 live mathematical doubt places remain anywhere in the archive.**
- **Stopped 15 December lower-tier (Tier 3–5) listed-place backlogs (Books IV, V, VI only):**
  - **Book IV:** **11,809** lower-tier listed places left; **0** single-read pages left.
  - **Book V:** **9,298** lower-tier listed places left; **0** single-read pages left.
  - **Book VI:** **24,954** lower-tier listed places and **155** single-read pages left (`13` tasks `157_VI_F`–`169_VI_F`).

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.
