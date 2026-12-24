# Task 117_VI_F — Book VI Full-Read Verification (cote 134-7, scans 17–28)

## Summary
- **Scope:** 12 pages (`134-7_scan017.tex` through `134-7_scan028.tex`, *Pursuing Stacks* Part VI *Schematization*, typescript pp. 458–469, folios 16–27, 552 lines).
- **Method:** Each full-resolution Montpellier scan was cut into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/134-7/` and `base_pages/en/134-7/` (byte-identical on all 12 base pages). Every discrepancy, `\unsure` tag, `\illegible` span, cancellation, overtype, underline boundary, handwritten math symbol, and typed interlinear insertion was verified on an enlarged tight closeup (`<= 680` px on its longer side) saved to `out/closeups/`.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/134-7/` and `out/pages/en/134-7/`, preserving exact 1:1 line counts and brace balance).
  - `EXTRA.tsv` rows: **179** (`high`: 166, `medium`: 13, `low`: 0).
  - `CHANGES_FR.tsv` rows: **179**; `CHANGES_EN.tsv` rows: **179**.
  - `READING_FLAGS.tsv` rows: **46** (all `his slip`, preserved verbatim in the diplomatic transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:117_VI_F`).
  - Doubt marks resolved: **34 / 34** base `\unsure` resolved (`0` remaining); **14 / 15** base `\illegible` decoded (`9` total settled `\illegible{checked: ...}`, French in `pages/fr/` and English in `pages/en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | Folio | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---:|---|---|
| `134-7_scan017.tex` | 17 | 458 | 16 | 44 | 9 (`EXTRA-VI-C117001`..`EXTRA-VI-C117009`) | 7 (L8, L10, L15, L21, L21, L22, L23) |
| `134-7_scan018.tex` | 18 | 459 | 17 | 48 | 8 (`EXTRA-VI-C117010`..`EXTRA-VI-C117017`) | 3 (L21, L26, L41) |
| `134-7_scan019.tex` | 19 | 460 | 18 | 46 | 11 (`EXTRA-VI-C117018`..`EXTRA-VI-C117028`) | 4 (L17, L26, L34, L38) |
| `134-7_scan020.tex` | 20 | 461 | 19 | 45 | 18 (`EXTRA-VI-C117029`..`EXTRA-VI-C117046`) | 2 (L11, L24) |
| `134-7_scan021.tex` | 21 | 462 | 20 | 47 | 15 (`EXTRA-VI-C117047`..`EXTRA-VI-C117061`) | 9 (L13, L16, L21, L27, L39, L40, L42, L42, L45) |
| `134-7_scan022.tex` | 22 | 463 | 21 | 53 | 15 (`EXTRA-VI-C117062`..`EXTRA-VI-C117076`) | 1 (L18) |
| `134-7_scan023.tex` | 23 | 464 | 22 | 44 | 17 (`EXTRA-VI-C117077`..`EXTRA-VI-C117093`) | 1 (L21) |
| `134-7_scan024.tex` | 24 | 465 | 23 | 44 | 9 (`EXTRA-VI-C117094`..`EXTRA-VI-C117102`) | 1 (L24) |
| `134-7_scan025.tex` | 25 | 466 | 24 | 43 | 17 (`EXTRA-VI-C117103`..`EXTRA-VI-C117119`) | 1 (L32) |
| `134-7_scan026.tex` | 26 | 467 | 25 | 45 | 24 (`EXTRA-VI-C117120`..`EXTRA-VI-C117143`) | 6 (L14, L14, L15, L26, L40, L43) |
| `134-7_scan027.tex` | 27 | 468 | 26 | 45 | 23 (`EXTRA-VI-C117144`..`EXTRA-VI-C117166`) | 8 (L9, L18, L21, L26, L26, L35, L37, L40) |
| `134-7_scan028.tex` | 28 | 469 | 27 | 48 | 13 (`EXTRA-VI-C117167`..`EXTRA-VI-C117179`) | 3 (L32, L34, L46) |

## Codicological Note
- Scans `17`–`18` (MS pp. `458`–`459`, folios `16`–`17`) conclude section `111` (formulating Question 2 on weak equivalences via `L_pt` and the 1-connectedness condition `X_0 = X_1 = e`), with continuous sentence flow across the page break.
- Scan `19` (MS p. `460`, dated `26.8.`, folio `18`) opens section `112` on Kan-Postnikov complexes, counterexamples from multiplicative monoids (`scan021`, MS p. `462`), schematic Kan conditions and submersions (`scan022`–`scan023`, MS pp. `463`–`464`), and ring restriction/extension (`scan024`, MS p. `465`).
- Scan `25` (MS p. `466`, dated `27.8.`, folio `24`) opens section `113` on base-change failure of Postnikov dévissage (`scan025`–`scan026`, MS pp. `466`–`467`), introduces the "soft Postnikov dévissage" via the abelianization map `(C')` and lower central series `(D)` (`scan027`, MS p. `468`), and begins the discussion of complexes with `X_0 = e` but `X_1 != e` (`scan028`, MS p. `469`, folio `27`).
