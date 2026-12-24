# Task 107_VI_F — Book VI Full-Read Verification (cote 134-6, scans 21–32)

## Summary
- **Scope:** 12 pages (`134-6_scan021.tex` through `134-6_scan032.tex`, *Pursuing Stacks* typescript pp. 339–349 including the struck verso of p. 345 on scan 28, 522 lines).
- **Method:** Each full-resolution Montpellier scan was cut into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/134-6/` and `base_pages/en/134-6/`. Every candidate discrepancy, `\unsure` mark, `\illegible` span, cancellation, overtype, underline boundary, and insertion was verified on an enlarged tight closeup (`<= 680` px on its longer side) saved to `out/closeups/`.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/134-6/` and `out/pages/en/134-6/`, preserving exact 1:1 line counts).
  - `EXTRA.tsv` rows: **165** (`high`: 161, `medium`: 4, `low`: 0).
  - `CHANGES_FR.tsv` rows: **165**; `CHANGES_EN.tsv` rows: **165**.
  - `READING_FLAGS.tsv` rows: **27** (all `his slip`, preserved verbatim in the diplomatic transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:107_VI_F`).
  - Doubt marks resolved: **18 / 18** base `\unsure` resolved (`0` remaining); **13 / 16** base `\illegible` decoded (`9` total settled `\illegible{checked: ...}`, French in `pages/fr/` and English in `pages/en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | Folio | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---:|---|---|
| `134-6_scan021.tex` | 21 | 339 | 20 | 45 | 11 (`EXTRA-VI-C107001`..`EXTRA-VI-C107011`) | 3 (L15, L17, L32) |
| `134-6_scan022.tex` | 22 | 340 | 21 | 46 | 19 (`EXTRA-VI-C107012`..`EXTRA-VI-C107030`) | 6 (L7, L24, L29, L30, L36, L43) |
| `134-6_scan023.tex` | 23 | 341 | 22 | 46 | 16 (`EXTRA-VI-C107031`..`EXTRA-VI-C107046`) | 3 (L12, L13, L31) |
| `134-6_scan024.tex` | 24 | 342 | 23 | 44 | 17 (`EXTRA-VI-C107047`..`EXTRA-VI-C107063`) | 3 (L19, L27, L35) |
| `134-6_scan025.tex` | 25 | 343 | 24 | 47 | 9 (`EXTRA-VI-C107064`..`EXTRA-VI-C107072`) | 1 (L43) |
| `134-6_scan026.tex` | 26 | 344 | 25 | 45 | 8 (`EXTRA-VI-C107073`..`EXTRA-VI-C107080`) | 1 (L42) |
| `134-6_scan027.tex` | 27 | 345 | 26 | 55 | 24 (`EXTRA-VI-C107081`..`EXTRA-VI-C107104`) | 3 (L14, L19, L27) |
| `134-6_scan028.tex` | 28 | 345 (struck) | 27 | 15 | 4 (`EXTRA-VI-C107105`..`EXTRA-VI-C107108`) | 1 (L8) |
| `134-6_scan029.tex` | 29 | 346 | 28 | 51 | 16 (`EXTRA-VI-C107109`..`EXTRA-VI-C107124`) | 0 (none) |
| `134-6_scan030.tex` | 30 | 347 | 29 | 38 | 6 (`EXTRA-VI-C107125`..`EXTRA-VI-C107130`) | 0 (none) |
| `134-6_scan031.tex` | 31 | 348 | 30 | 46 | 19 (`EXTRA-VI-C107131`..`EXTRA-VI-C107149`) | 1 (L43) |
| `134-6_scan032.tex` | 32 | 349 | 31 | 44 | 16 (`EXTRA-VI-C107150`..`EXTRA-VI-C107165`) | 5 (L9, L19, L22, L23, L42) |

## Codicological Note
- Scans `21`–`24` (MS pp. `339`–`342`, folios `20`–`23`) conclude the afterthoughts on abelianization of homotopy types preceding section `95`, with continuous sentence joins across every page boundary.
- Scan `25` (MS p. `343`, dated `7.7.`, folio `24`) opens section `95` on precontractors, contractors, and contractibility structures, continuing through scan `32` (MS p. `349`, folio `31`).
- Scan `28` (folio `27`) is the cancelled verso draft of MS p. `345` (abandoned after Proposition 1 a)); the clean recto of p. `345` is scan `27` (folio `26`), and the prose resumes continuously on scan `29` (MS p. `346`, folio `28`).
- Scan `30` (MS p. `347`, folio `29`, corrected from misread `\margin{23}` in `EXTRA-VI-C107130`) is a physically trimmed typed sheet ending after handwritten `(v)` with blank backing paper below; the text continues on scan `31` (MS p. `348`, folio `30`).
