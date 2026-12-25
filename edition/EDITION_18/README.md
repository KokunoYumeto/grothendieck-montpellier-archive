# Edition 18 of the books and standalone major works (25 December 2026)

The release [edition-18](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/edition-18) holds **48 audited PDFs**:
1. **All 8 books** in all four forms (`FR_lecture`, `FR_complet`, `EN_reading`, `EN_full` — 32 PDFs), now 100% synchronized with `raw/clean_book/<book>/pages/` across all 15,597 pages.
2. **16 standalone major-work PDFs** extracted directly from the Edition-18 book masters (`La Longue Marche`, independent Montpellier-scan `Les Dérivateurs`, `Pursuing Stacks`, and `Nouveau EGA V` × 4 forms each; *Esquisse d'un programme* already stands alone as Book D), also mirrored into `grothendieck-longue-marche` (`edition-2026-12-25`) and `grothendieck-derivateurs` (`v2026-12-25`).

## What changed since Edition 17

- **Book II (`12_scan021`, GitHub Issue #2 — *Théorie des motifs*):** Spliced live `raw/clean_book/II/pages/{fr,en}/12/12_scan021.tex` (from commit `f7e89060c5`, Claude Opus 5.6) into all 4 Book II LaTeX masters and rebuilt all 4 Book II PDFs (`II_FR_lecture.pdf`, `II_FR_complet.pdf`, `II_EN_reading.pdf`, `II_EN_full.pdf`). Line 8 of scan 21 now prints `pol. car.` (FR) / `characteristic polynomials` (EN) in every PDF, eliminating the last `pl. con.` PDF-vs-`pages/` drift across all 8 books.
- **16 standalone Major Work PDFs (4 works × 4 forms):**
  - **La Longue Marche à travers la théorie de Galois** (Book III, ch. III.3, cotes `140-1`–`140-4`, 1,583 scans): `723` pp. EN reading (`10.8 MB`), `793` pp. EN full (`12.7 MB`), `716` pp. FR lecture (`10.7 MB`), `785` pp. FR complet (`12.7 MB`).
  - **Les Dérivateurs — independent Montpellier-scan transcription** (Book VI, ch. VI.6, cotes `157-1`–`157-5`, 2,091 scans): `899` pp. EN reading (`9.5 MB`), `972` pp. EN full (`12.3 MB`), `898` pp. FR lecture (`9.5 MB`), `969` pp. FR complet (`12.3 MB`). Prominently distinguishes and credits the separate published electronic edition by **M. Künzer, J. Malgoire and G. Maltsiniotis** (`https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/Derivateurs.html`).
  - **Pursuing Stacks** (Book VI, ch. VI.4, cotes `134-1`–`134-8`, 792 scans): `510` pp. EN reading (`4.5 MB`), `543` pp. EN full (`5.4 MB`), `509` pp. FR lecture (`4.5 MB`), `542` pp. FR complet (`5.4 MB`).
  - **Nouveau EGA V** (Book I, ch. I.V, cote `25`, 184 scans): `81` pp. EN reading (`1.1 MB`), `89` pp. EN full (`1.3 MB`), `81` pp. FR lecture (`1.1 MB`), `89` pp. FR complet (`1.4 MB`).
- **Online web reader upgraded (`https://kokunoyumeto.github.io/grothendieck-montpellier-archive/`):**
  - *La Longue Marche* (`140-1`–`140-4`, 1,583 pages) is now rendered **inline and searchable** in English and French from Book III Edition 18 (all `178/178` cotes / `31,194` scan pages live).
  - Plain-text fallback pages reduced from `38` to **`0`** across all `31,194` scan pages.
  - Added bilingual Major Works hubs (`/works/`, `/esquisse/`, `/ega5/`, `/longue-marche/`, `/pursuing-stacks/`, and dual-edition `/derivateurs/` presenting both our Montpellier-scan transcription and the Künzer–Malgoire–Maltsiniotis edition side by side).

## Verification

- **Books I, II, III (12 rebuilt PDFs) + 16 standalone Major Work PDFs:** Compiled on 25 December 2026 by Gemini 4 Neon (Google) at extra high effort using MiKTeX LuaLaTeX (`-no-shell-escape --disable-installer -halt-on-error`, 3–5 passes until settled, capped at 2 concurrent workers). Every single compiled PDF verified **0 TeX errors**, **0 missing characters**, **0 undefined references**, **0 overfull boxes > 2 pt**, **0 unlinked archive markers**, **0 physical edge clips**, **0 blank pages**, **0 broken links/TOC entries**, **`p2_has_first_reading = False`**, and embedded Type-1 `BBOLD` fonts.
- **Books D, IV, V, VI, W (20 PDFs):** Byte-identical carry-forward from Edition 17 (`32/32` full PyMuPDF audit passed).

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.

## Quality polish (25 December 2026)

- **Book I (all 4 PDFs rebuilt):** Cleared all 441 stale `\ArchiveContext{...}{1}` flags (`first reading` / `première lecture` badges) on finished Book I (`0` body pages remaining; Book II masters also normalized).
- **Book III & standalone *La Longue Marche* (all 8 PDFs rebuilt):** Replaced all 10 remaining verbal diagram descriptions in `140-2` (`scan003`, `010`, `029`, `032` [x2], `037`, `038`, `040`, `042`, `178`, `570`) with scan-verified TikZ / `tikzcd` diagrams (both FR and EN).
- **Book I source diagram sync & raw layer parity:** Synced `34_scan135`, `43_scan034`, and `53_scan024` diagram fixes from Book I masters into `raw/clean_book/I/pages/`, `raw/text_of_record/pages/`, and `raw/english_layer/pages/`, and refreshed all 4 updated `french_sha256` entries (`12/21`, `34/135`, `43/34`, `53/24`) in `raw/english_layer/STATUS.tsv` (`0` content diffs across all layers and mirrors).
- **Web reader:** All `26,147/26,147` (`100%`) unique diagrams now compile to live SVGs (`0` `[diagram: see the scan]` placeholders, `0` leaked `\ARCHDIAG` / `[diagram]`, `0` `rawtex` spans, `0` broken Book W PNG figures).
