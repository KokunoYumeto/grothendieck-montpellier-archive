# Edition 6 of the books (22 December 2026)

The release [edition-6](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/edition-6) holds every book of the edition in all four forms: a French reading form (`FR_lecture`), a French full form (`FR_complet`), an English reading form (`EN_reading`) and an English full form (`EN_full`), 32 PDFs in all. Edition 6 integrates a two-wave high-DPI scan-verification pass across Books I–VI (24 rebuilt PDFs): Wave 1 resolves independent-review, mechanical, and notebook-wide readings across Books I–VI, and Wave 2 completes all 436 remaining Tier-2 live mathematical doubt places in Book VI (`055_VI_P`–`077_VI_P`), bringing **all 8 books (D, I–VI, W) to 100% Tier-1 and 100% Tier-2 completion**. Books D (unchanged finished final from edition-2) and W (unchanged finished final from edition-5) carry forward their verified PDFs unchanged.

| Book | Text | Date on the title page | PDFs | Pages (FR reading, FR full, EN reading, EN full) |
|---|---|---|---|---|
| The front door: *Esquisse d'un programme* | its run's final | 2026-12-04 | edition-2 / 3 / 4 / 5 files (unchanged) | 59, 59, 56, 57 |
| Book I: Elements, continued: schemes, groups and cohomology | finished + Edition-6 Wave-1 crop-verified patches | 2026-12-22 | rebuilt here from `pages/` | 1,217, 1,401, 1,222, 1,409 |
| Book II: Cohomology and motives | finished + Edition-6 Wave-1 crop-verified patches | 2026-12-22 | rebuilt here from `pages/` | 1,105, 1,238, 1,110, 1,256 |
| Book III: The Long March: Galois, Teichmüller and anabelian geometry | cp93 + `144/003` + Edition-6 Wave-1 patch | 2026-12-22 | rebuilt here from `pages/` | 1,410, 1,515, 1,422, 1,529 |
| Book IV: Maps and polyhedra | cp66 + Edition-6 Wave-1 crop-verified patches | 2026-12-22 | rebuilt here from `pages/` | 968, 1,057, 976, 1,067 |
| Book V: Tame topology and the geometry of forms | cp103 + Edition-6 Wave-1 crop-verified patches | 2026-12-22 | rebuilt here from `pages/` | 688, 757, 688, 762 |
| Book VI: Stacks and derivators | cp101 + Codex + all 436 remaining Tier-2 places (`055`–`077_VI_P`) | 2026-12-22 | rebuilt here from `pages/` | 1,808, 1,940, 1,811, 1,945 |
| The workshop: early work, documents and other writings | finished + Edition-5 fixes | 2026-12-22 | edition-5 files (unchanged) | 582, 620, 579, 621 |

## What changed since Edition 5

- **Wave 1 — 192 high-DPI crop-verified patches across Books I–VI (7 FR/7 EN in I; 26/26 in II; 1/1 in III; 5/5 in IV; 31/36 in V; plus Wave-1 items in VI):**
  - **Book V (`156-5`–`156-9`, `71`, `150`, `154`; 97 patches across 31 FR / 36 EN pages + 12 logged authorial slips):**
    - **Refuted unconfirmed model note on `156-5` `\Phi`:** 29 high-DPI crops across all 17 pages of `156-5` (`s002–s014, s018, s020–s022`, 247 occurrences/language) confirm Grothendieck wrote Greek capital `\Phi` (contrasting on the same lines with cursive `L` in `\Phi \subset \mathcal{P}(L)`, paired with `\Psi, \Sigma`, and matching `156-6`–`156-9`). Zero `\Phi -> \mathscr{L}` edits were made.
    - **Notebook-wide `156-8` `magmien`/`magma` -> `magasin` sweep (38 patches across 22 files at 650 dpi):** fixed every misread `magmien(s)`/`magma(s)` -> `magasin(s)` (EN `store(s)`) across `156-8/083, 085, 088–091, 093–095`, resolved `156-8/090` `\unsure{\text{Magens}|\text{Magm}}` -> `\text{Magens}`, and fixed `156-9/005` (`le magasin`, `Mag 2,4 OK`) and `156-9/006` (`Mag 3, et Mag 4`). Confirmed `156-8/003` `Maq 1` under `Maquettes` is genuine in ink.
    - **Additional Book V crop-verified fixes:** `156-5/023` (`est maximal`), `156-5/026` (`de \deleted{F}G`), `156-5/041` (`pour \unsure{\tau'|\tau}`), `156-9/012` (`il f et s`), `156-9/090` (`\bar\alpha(A)`), `71/021` (`\unsure{faux|faut}`), `71/033` (`Lemme VIII`), `156-9/013–016` (`polygone` -> `préfigure`), `156-7` + `156-8/085` + `156-9/122` (`atlas` -> `atelier` + 3 EN duplicate cleanups), `156-7` (`\unsure{spacieux|spécieux}` -> `spacieux`), and Book V's 2 EN empty `\unsure{}` (`150/028`, `154/156`).
  - **Book II (66 patches across 26 FR / 26 EN pages in cotes `10–16`, `133` + 6 logged authorial slips incl. `16/051` `\zeta^i`):** resolved all flagged ink-verified readings across the motives notebooks and refreshed `records/REMAINING.tsv` (`14,336 -> 14,320`).
  - **Books I, III, IV, VI (29 Wave-1 patches across 27 files + 3 logged authorial slips on `I 63/100`, `IV 78/112`, `IV 83/144`):** resolved crop-verified readings across `I` (`26/007–009`, `29/080`, `57/071`, `63/100`, `133/051`, refreshing `records/REMAINING.tsv` `12,180 -> 12,177`), `III` (`147/002`), `IV` (`72/110`, `77/038`, `85/083, 088, 093`), and `VI` (`114/003`, `162-5/022`).
- **Wave 2 — 100% completion of all 436 remaining Book VI Tier-2 live mathematical doubt places (`055_VI_P`–`077_VI_P`, 12 packets):**
  - Every remaining undecided Tier-2 place in the 1,489-item post-cp63 Book VI mathematical doubt queue (`1,053` decided in checkpoint 101 [including the `78` from Codex `001_VI_P`/`003_VI_P`] + `436` strictly disjoint places decided here) is now verified against high-DPI Montpellier crops and recorded in `raw/clean_book/VI/records/gemini_s5/<task>/` (96 scrubbed record files across 12 packets).
  - **Decision breakdown across all 436 items:** `321` read, `82` inferred, `19` kept diplomatically open, `10` checked indecipherable, `2` not on the page, `2` already in the text; **430 French and 430 English line edits across 141 unique scan pairs** (cotes `135`, `157-2`, `157-3`).
  - **Diplomatic integrity & reading flags:** `35` reading flags recorded (`34` ink-verified `his slip` added to `AUTHORIAL_SLIPS.tsv`; `1` `our misreading` on `157-2/110–111` `\gamma` vs `\sigma` logged for follow-up without altering unflagged sites). Every packet passed `check_codex_return.py` (`12/12 problems: 0`), a macro/brace audit (fixing 7 glued control sequences, 1 `\over` macro error, 8 FR checked-illegible translations, and 2 unbraced `tikzcd` arrow labels on `135/036` and `157-2/198`), and a 60-crop visual spot audit.
- **Synchronized ledgers & clean records:** `428` modified `clean_book` page files synchronized across `raw/clean_book/`, `raw/text_of_record/`, and `raw/english_layer/`; `211` `french_sha256` hashes refreshed in `raw/english_layer/STATUS.tsv` (13,957 / 13,957 `English, current`); `raw/text_of_record/AUTHORIAL_SLIPS.tsv` expanded from `47` to **`102`** ink-verified authorial slips (`+55` new, with 6 legacy attribution phrasings standardized).

## How it was made and verified

- **Rebuilt here (Books I–VI, 24 PDFs):** compiled on 22 December 2026 by Gemini 4 Neon (Google) at extra high effort using MiKTeX LuaLaTeX (`-no-shell-escape --disable-installer`, 3–4 passes until `.aux`/`.toc`/`.out` settled) from block-spliced Edition-6 masters preserving all existing layout overrides (including `I 63/100` `samepage`, `I 26/009` display-equation splits, `IV_EN_full 85/088` `\ArchiveFitMath`, `VI 135/036` `\ArchiveFit`, and `VI 157-2/003–004` `\ArchiveWidePage`). Every build log verifies **0 TeX errors**, **0 missing characters**, **0 undefined references**, **0 overfull boxes > 2 pt** (global maximum `1.929 pt` in `VI_EN_full`), **0 unlinked archive markers**, and **0 private-data hits**. Full PyMuPDF inspection across all 32 PDFs verifies **0 physical page-edge clips**, **0 raw LaTeX title strings**, **0 blank pages**, **0 broken internal links**, and embedded Type-1 `BBOLD10`/`BBOLD7` across all 24 rebuilt PDFs; 22 rendered after-fix PNGs across Books I, II, IV, V, and VI were visually inspected before release.
- **Unchanged finals (Books D and W, 8 PDFs):** Book D is byte-identical to Edition 2–5 (`2026-12-04`); Book W is byte-identical to Edition 5 (`2026-12-22`).

## What still remains open

- **Tier-1 and Tier-2 status:** **0 Tier-1 and 0 Tier-2 live mathematical doubt places remain anywhere across all 8 books.**
- **Books D, I, II and W** are **Finished** (all listed places decided on the scans, all single-read pages read again in full; note Book I page 2 still carries its legacy `first reading` legend line despite 0 single-read page badges).
- **Stopped 15 December lower-tier and single-read backlogs (unchanged except Book VI's 436 completed Tier-2 places):**
  - **Book III:** 0 listed places left; **241** single-read pages left (`22` tasks `*_III_F`).
  - **Book IV:** **11,809** lower-tier (Tier 3–5) listed places and **148** single-read pages left.
  - **Book V:** **9,298** lower-tier listed places left; 0 single-read pages left.
  - **Book VI:** **24,954** lower-tier (Tier 3–5) listed places and **1,115** single-read pages left.
- **Logged non-blocking Book VI observations for optional future sweep:** unflagged `157-2/110–111` `\gamma` vs `\sigma` (`READING_FLAGS.tsv` in `071_VI_P`) and unflagged `157-2/418, 421, 422` `\underline{\mathrm{Tz}}` vs `\underline{\mathrm{Ty}}`.

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.
