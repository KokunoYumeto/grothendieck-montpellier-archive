# Task 127_VI_F — Book VI Full-Read Verification (cote 134-8, scans 28–39)

## Summary
- **Scope:** 12 pages (`134-8_scan028.tex` through `134-8_scan039.tex`, *Pursuing Stacks* typescript pp. 581–592, folios 27–38, 547 lines).
- **Method:** Each full-resolution Montpellier scan was sliced into 4 overlapping horizontal strips and read line by line against `base_pages/fr/134-8/` and `base_pages/en/134-8/`. Every discrepancy, `\unsure` tag, `\illegible` span, cancellation, overtype, insertion, punctuation mark, and mathematical macro was inspected on an enlarged tight closeup (`<= 680` px on its longest side) saved to `out/closeups/`.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/134-8/` and `out/pages/en/134-8/`, preserving exact 1:1 line counts, `$` parity, and brace balance).
  - `EXTRA.tsv` rows: **186** (`high`: 175, `medium`: 11, `low`: 0).
  - `CHANGES_FR.tsv` rows: **186**; `CHANGES_EN.tsv` rows: **186**.
  - `READING_FLAGS.tsv` rows: **63** (all `his slip`, preserved verbatim in the diplomatic transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:127_VI_F`).
  - Doubt marks resolved: **41 / 41** base `\unsure` resolved (`0` remaining); **6 / 8** base `\illegible` decoded or collapsed, **31** total settled `\illegible{checked: ...}` spans across **30** rows (French in `pages/fr/`, English in `pages/en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | Folio | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---:|---|---|
| `134-8_scan028.tex` | 28 | 581 | 27 | 45 | 12 (`EXTRA-VI-C127001`..`EXTRA-VI-C127012`) | 7 (L19, L21, L22, L28, L39, L39, L41) |
| `134-8_scan029.tex` | 29 | 582 | 28 | 44 | 10 (`EXTRA-VI-C127013`..`EXTRA-VI-C127022`) | 8 (L8, L19, L25, L29, L34, L37, L38, L41) |
| `134-8_scan030.tex` | 30 | 583 | 29 | 44 | 13 (`EXTRA-VI-C127023`..`EXTRA-VI-C127035`) | 3 (L25, L31, L33) |
| `134-8_scan031.tex` | 31 | 584 | 30 | 43 | 16 (`EXTRA-VI-C127036`..`EXTRA-VI-C127051`) | 0 |
| `134-8_scan032.tex` | 32 | 585 | 31 | 43 | 14 (`EXTRA-VI-C127052`..`EXTRA-VI-C127065`) | 6 (L8, L15, L17, L26, L32, L36) |
| `134-8_scan033.tex` | 33 | 586 | 32 | 48 | 21 (`EXTRA-VI-C127066`..`EXTRA-VI-C127086`) | 3 (L18, L29, L39) |
| `134-8_scan034.tex` | 34 | 587 | 33 | 47 | 14 (`EXTRA-VI-C127087`..`EXTRA-VI-C127100`) | 7 (L7, L25, L25, L26, L29, L37, L42) |
| `134-8_scan035.tex` | 35 | 588 | 34 | 44 | 16 (`EXTRA-VI-C127101`..`EXTRA-VI-C127116`) | 6 (L22, L25, L27, L37, L40, L41) |
| `134-8_scan036.tex` | 36 | 589 | 35 | 44 | 18 (`EXTRA-VI-C127117`..`EXTRA-VI-C127134`) | 8 (L7, L13, L23, L29, L31, L32, L33, L35) |
| `134-8_scan037.tex` | 37 | 590 | 36 | 47 | 16 (`EXTRA-VI-C127135`..`EXTRA-VI-C127150`) | 3 (L10, L12, L13) |
| `134-8_scan038.tex` | 38 | 591 | 37 | 49 | 17 (`EXTRA-VI-C127151`..`EXTRA-VI-C127167`) | 5 (L15, L29, L31, L37, L41) |
| `134-8_scan039.tex` | 39 | 592 | 38 | 49 | 19 (`EXTRA-VI-C127168`..`EXTRA-VI-C127186`) | 7 (L14, L18, L22, L22, L23, L28, L29) |

## Codicological Note
- Scans `28`–`33` (MS pp. `581`–`586`, folios `27`–`32`) continue section `138` (opened at the end of `126_VI_F`) on commutation of $f_!$ and $Lf_!$ with restriction of scalars, localization, and colocalization (equations `(1)`–`(11)`), concluding with Remarks 1–2 on ringed objects in `(Cat)`.
- Scans `34`–`38` (MS pp. `587`–`591`, folios `33`–`37`) comprise section `139`, re-examining integrators, cointegrators, the cone counterexample to formulae `(12)`, `(12')`, `(13)` (p. 377), and linearized `k`-coalgebra structures in `(Cat)`.
- Scan `39` (MS p. `592`, folio `38`) opens section `140` dated `4.11.` with a personal reflection on conflict and learning, followed by a dated continuation entry `12.11.` at the bottom of the leaf.
- Continuous cross-page transitions verified across all boundaries, including bottom-page struck words re-typed at the top of the next leaf (`134-8_scan028.tex` L43 `\deleted{itself}` -> `scan029` L6; `134-8_scan037.tex` L45 `\deleted{a}` -> `scan038` L6).
