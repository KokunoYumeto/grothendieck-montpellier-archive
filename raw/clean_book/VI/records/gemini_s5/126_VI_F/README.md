# Task 126_VI_F — Book VI Full-Read Verification (cote 134-8, scans 16–27)

## Summary
- **Scope:** 12 pages (`134-8_scan016.tex` through `134-8_scan027.tex`, *Pursuing Stacks* typescript pp. 569–580, folios 15–26, 565 lines).
- **Method:** Each full-resolution Montpellier scan was sliced into 4 overlapping horizontal strips and read line by line against `base_pages/fr/134-8/` and `base_pages/en/134-8/`. Every discrepancy, `\unsure` tag, `\illegible` span, cancellation, overtype, underline boundary, spacing defect, and insertion was verified on an enlarged tight closeup (`<= 680` px on its longest side) saved to `out/closeups/`.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/134-8/` and `out/pages/en/134-8/`, preserving exact 1:1 line counts and brace balance).
  - `EXTRA.tsv` rows: **182** (`high`: 176, `medium`: 6, `low`: 0).
  - `CHANGES_FR.tsv` rows: **182**; `CHANGES_EN.tsv` rows: **182**.
  - `READING_FLAGS.tsv` rows: **50** (all `his slip`, preserved verbatim in the diplomatic transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:126_VI_F`).
  - Doubt marks resolved: **40 / 40** base `\unsure` resolved (`0` remaining); **2 / 8** base `\illegible{1}` decoded, **23** total settled `\illegible{checked: ...}` (French in `pages/fr/`, English in `pages/en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | Folio | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---:|---|---|
| `134-8_scan016.tex` | 16 | 569 | 15 | 47 | 16 (`EXTRA-VI-C126001`..`EXTRA-VI-C126016`) | 4 (L19, L20, L21, L26) |
| `134-8_scan017.tex` | 17 | 570 | 16 | 48 | 16 (`EXTRA-VI-C126017`..`EXTRA-VI-C126032`) | 9 (L7, L13, L21, L25, L28, L30, L31, L38, L40) |
| `134-8_scan018.tex` | 18 | 571 | 17 | 46 | 14 (`EXTRA-VI-C126033`..`EXTRA-VI-C126046`) | 3 (L10, L15, L20) |
| `134-8_scan019.tex` | 19 | 572 | 18 | 47 | 15 (`EXTRA-VI-C126047`..`EXTRA-VI-C126061`) | 3 (L36, L40, L45) |
| `134-8_scan020.tex` | 20 | 573 | 19 | 48 | 17 (`EXTRA-VI-C126062`..`EXTRA-VI-C126078`) | 2 (L25, L43) |
| `134-8_scan021.tex` | 21 | 574 | 20 | 50 | 10 (`EXTRA-VI-C126079`..`EXTRA-VI-C126088`) | 4 (L15, L24, L25, L48) |
| `134-8_scan022.tex` | 22 | 575 | 21 | 45 | 14 (`EXTRA-VI-C126089`..`EXTRA-VI-C126102`) | 3 (L18, L19, L32) |
| `134-8_scan023.tex` | 23 | 576 | 22 | 46 | 20 (`EXTRA-VI-C126103`..`EXTRA-VI-C126122`) | 6 (L16, L18, L24, L28, L37, L44) |
| `134-8_scan024.tex` | 24 | 577 | 23 | 50 | 13 (`EXTRA-VI-C126123`..`EXTRA-VI-C126135`) | 1 (L30) |
| `134-8_scan025.tex` | 25 | 578 | 24 | 47 | 14 (`EXTRA-VI-C126136`..`EXTRA-VI-C126149`) | 5 (L22, L30, L31, L37, L45) |
| `134-8_scan026.tex` | 26 | 579 | 25 | 45 | 12 (`EXTRA-VI-C126150`..`EXTRA-VI-C126161`) | 8 (L8, L10, L16, L17, L21, L29, L41) |
| `134-8_scan027.tex` | 27 | 580 | 26 | 46 | 21 (`EXTRA-VI-C126162`..`EXTRA-VI-C126182`) | 2 (L27, L42) |

## Codicological Note
- Scans `16`–`17` (MS pp. `569`–`570`, folios `15`–`16`) conclude section `136` on the duality formalism in `(Cat)` and open section `137` at `134-8_scan017.tex` L38.
- Scans `18`–`27` (MS pp. `571`–`580`, folios `17`–`26`) continue section `137` through the finite ordered set / stratified geometric realization examples (with equation `(12)` on scan `23` and `2m \geq 4` polygon counterexample on scan `26`), and open section `138` dated `28.10.` on `134-8_scan027.tex` L20–22.
- All 12 leaves run continuously across page boundaries (notably the hyphenated break `pro\xout{p}-` / `perness` from scan `22` L43 to scan `23` L7, and `in their` / `common middle` from scan `26` L43 to scan `27` L6).
