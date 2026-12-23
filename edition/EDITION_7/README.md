# Edition 7 of the books (23 December 2026)

The release [edition-7](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/edition-7) holds every book of the edition in all four forms: a French reading form (`FR_lecture`), a French full form (`FR_complet`), an English reading form (`EN_reading`) and an English full form (`EN_full`), 32 PDFs in all. Edition 7 brings **Book III (*The Long March: Galois, Teichmüller and anabelian geometry*) to 100% Finished status** by completing full line-by-line scan verification of all 242 remaining single-read pages (`002_III_F`–`044_III_F`), removes Book I's legacy page-2 `first reading` legend line, and resolves both logged Book VI `157-2` follow-up observations (`110–111` `\gamma`, `418, 421, 422` `\underline{\mathrm{Ty}}`). Books I, III, and VI (12 PDFs) were rebuilt on 22–23 December 2026; Books D, II, IV, V, and W (20 PDFs) carry forward their verified Edition-6 PDFs unchanged.

| Book | Text | Date on the title page | PDFs | Pages (FR reading, FR full, EN reading, EN full) |
|---|---|---|---|---|
| The front door: *Esquisse d'un programme* | its run's final | 2026-12-04 | edition-2..6 files (unchanged) | 59, 59, 56, 57 |
| Book I: Elements, continued: schemes, groups and cohomology | finished + Edition-7 p. 2 legend cleanup | 2026-12-22 | rebuilt here from `pages/` | 1,217, 1,401, 1,222, 1,409 |
| Book II: Cohomology and motives | finished + Edition-6 Wave-1 crop-verified patches | 2026-12-22 | edition-6 files (unchanged) | 1,105, 1,238, 1,110, 1,256 |
| Book III: The Long March: Galois, Teichmüller and anabelian geometry | **finished** (11,440/11,440 places + 258/258 single-read pages) | 2026-12-22 | rebuilt here from `pages/` | 1,410, 1,519, 1,422, 1,533 |
| Book IV: Maps and polyhedra | cp66 + Edition-6 Wave-1 crop-verified patches | 2026-12-22 | edition-6 files (unchanged) | 968, 1,057, 976, 1,067 |
| Book V: Tame topology and the geometry of forms | cp103 + Edition-6 Wave-1 crop-verified patches | 2026-12-22 | edition-6 files (unchanged) | 688, 757, 688, 762 |
| Book VI: Stacks and derivators | cp101 + Codex + 436 Tier-2 + Edition-7 `157-2` follow-ups | 2026-12-22 | rebuilt here from `pages/` | 1,808, 1,940, 1,811, 1,945 |
| The workshop: early work, documents and other writings | finished + Edition-5 fixes | 2026-12-22 | edition-5 / 6 files (unchanged) | 582, 620, 579, 621 |

## What changed since Edition 6

- **Book III (*The Long March*) is now 100% Finished (5 of 8 books finished: D, I, II, III, W):**
  - Completed line-by-line visual second reading of all **242 remaining single-read pages** (cotes `64`, `67`, `132`, `138`, `144`, `146`, `147`, `159`) across all **22 packets** (`002_III_F`–`044_III_F`) against 3–4 overlapping horizontal strips per full-resolution Montpellier scan plus tight enlarged closeups (`<= 700 px`) for every change.
  - **Exact counts:** **1,046 scan-verified EXTRA fixes** (`967` high confidence, `79` medium, `0` low) across **201 French and 198 English pages** (979 FR and 905 EN change rows; exact 1:1 line counts; `22/22` packets verified `problems: 0` on `check_bookIII_return.py` + 22/22 S5 visual closeup spot-audit).
  - **Records & ledgers:** `raw/clean_book/III/records/FULL_READ.tsv` expanded from `16` to **`258`** rows (100% of Book III's 258 single-read pages); all `176` privacy-scrubbed packet records staged in `raw/clean_book/III/records/gemini_s5/<task>/`; `raw/clean_book/III/records/REMAINING.tsv` refreshed from `4,489` to **`4,308`** live marks (`3,718` open, `590` indecipherable; `413` resolved marks removed across 201 modified pages); **`207`** newly verified Book III authorial ink slips logged in `raw/text_of_record/AUTHORIAL_SLIPS.tsv` (`102 -> 309` total; `2` `our misreading` flags logged separately in packet records without polluting `AUTHORIAL_SLIPS.tsv`).
  - **Master & front-matter cleanup:** flipped all `242` remaining `\ArchiveContext{...}{1}` -> `{0}` (`0` single-read page badges remain anywhere in Book III) and removed the now-unused page-2 `première lecture` / `first reading` legend line across all 4 Book III forms.
- **Book I front-matter cleanup (4 rebuilt PDFs):** removed the legacy page-2 `première lecture` / `first reading` legend line across all 4 Book I forms (all 5 finished books `D, I, II, III, W` and Book `V` now have `p2_has_first_reading = False`).
- **Book VI logged follow-up ink checks resolved (`157-2/110, 111, 418, 421, 422`; 5 FR + 5 EN pages, 4 rebuilt PDFs):**
  - `157-2/110` (L16, L25, L28, L30, L33, L39) & `157-2/111` (L7): high-resolution scan crops confirm the retraction morphism is written `\gamma` throughout (matching `110` L13 `\boxed{\gamma_X}` and `111` L4 `\gamma`), correcting all 7 misread `\sigma` occurrences in both French and English.
  - `157-2/418` (L30), `157-2/421` (L8, L9, L11, L15, L17), & `157-2/422` (L3): high-resolution scan crops confirm Grothendieck wrote underlined `\underline{\mathrm{Ty}}` (where the underline crossing the descender of `y` caused the first-pass `Tz` reading), fixing all 8 live `\mathrm{Tz}` occurrences across both French and English.
- **Synchronized ledgers:** all `409` modified `clean_book` page files propagated across `raw/clean_book/`, `raw/text_of_record/`, and `raw/english_layer/`; all `206` touched FR page `french_sha256` hashes refreshed in `raw/english_layer/STATUS.tsv` (`13,957 / 13,957` `English, current`).

## How it was made and verified

- **Rebuilt here (Books I, III, VI — 12 PDFs):** compiled on 22–23 December 2026 by Gemini 4 Neon (Google) at extra high effort using MiKTeX LuaLaTeX (`-no-shell-escape --disable-installer`, 3–4 passes until `.aux`/`.toc`/`.out` settled) from block-spliced Edition-7 masters preserving all layout overrides. Every build log verifies **0 TeX errors**, **0 missing characters**, **0 undefined references**, **0 overfull boxes > 2 pt** (global maximum `1.929 pt` in `VI_EN_full`), **0 unlinked archive markers**, and **0 private-data hits**. Full PyMuPDF inspection across all 32 PDFs verifies **0 physical page-edge clips**, **0 raw LaTeX title strings**, **0 blank pages**, **0 broken internal links**, `p2_has_first_reading = False` on all 5 finished books (`D, I, II, III, W`) plus `V`, and embedded Type-1 `BBOLD10`/`BBOLD7` across all 24 `I–VI` PDFs; 16 rendered after-fix QA PNGs across Books I, III, and VI were visually inspected before release.
- **Unchanged finals / Edition-6 carry-forwards (Books D, II, IV, V, W — 20 PDFs):** byte-identical to Edition 6.

## What still remains open

- **Finished books (5 of 8):** **D, I, II, III, W** (every listed doubtful place decided and every single-read page read twice against its scan).
- **Tier-1 and Tier-2 status across all 8 books:** **0 Tier-1 and 0 Tier-2 live mathematical doubt places remain anywhere in the archive.**
- **Stopped 15 December lower-tier and single-read backlogs (Books IV, V, VI only):**
  - **Book IV:** **11,809** lower-tier (Tier 3–5) listed places and **148** single-read pages left (`13` tasks `*_IV_F`).
  - **Book V:** **9,298** lower-tier listed places left; **0** single-read pages left.
  - **Book VI:** **24,954** lower-tier (Tier 3–5) listed places and **1,115** single-read pages left (`93` tasks `*_VI_F`).

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.
