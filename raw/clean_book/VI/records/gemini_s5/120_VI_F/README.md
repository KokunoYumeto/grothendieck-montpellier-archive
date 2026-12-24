# Task 120_VI_F — Book VI Full-Read Verification (cote 134-7, scans 53–64)

## Summary
- **Scope:** 12 pages (`134-7_scan053.tex` through `134-7_scan064.tex`, *Pursuing Stacks* Part VI *Schematization*, typescript pp. 494–505, archive folios 52–63, 548 lines).
- **Method:** Each full-resolution Montpellier scan was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/134-7/` and `base_pages/en/134-7/`. Every candidate discrepancy, `\unsure` mark, `\illegible` span, cancellation, overtype, underline boundary, and interlinear insertion was inspected on an enlarged tight closeup (`<= 680` px on its longer side) saved to `out/closeups/`.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/134-7/` and `out/pages/en/134-7/`, preserving exact 1:1 line counts).
  - `EXTRA.tsv` rows: **175** (`high`: 169, `medium`: 6, `low`: 0).
  - `CHANGES_FR.tsv` rows: **175**; `CHANGES_EN.tsv` rows: **175**.
  - `READING_FLAGS.tsv` rows: **34** (all `his slip`, preserved verbatim in the diplomatic transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:120_VI_F`).
  - Doubt marks resolved: **40 / 40** base `\unsure` resolved (`0` remaining); **5 / 9** base `\illegible` decoded (**20** total settled `\illegible{checked: ...}`, French in `pages/fr/` and English in `pages/en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | Folio | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---:|---|---|
| `134-7_scan053.tex` | 53 | 494 | 52 | 43 | 7 (`EXTRA-VI-C120001`..`EXTRA-VI-C120007`) | 1 (L41) |
| `134-7_scan054.tex` | 54 | 495 | 53 | 50 | 11 (`EXTRA-VI-C120008`..`EXTRA-VI-C120018`) | 4 (L11, L15, L16, L26) |
| `134-7_scan055.tex` | 55 | 496 | 54 | 46 | 13 (`EXTRA-VI-C120019`..`EXTRA-VI-C120031`) | 1 (L20) |
| `134-7_scan056.tex` | 56 | 497 | 55 | 47 | 13 (`EXTRA-VI-C120032`..`EXTRA-VI-C120044`) | 2 (L7, L8) |
| `134-7_scan057.tex` | 57 | 498 | 56 | 47 | 22 (`EXTRA-VI-C120045`..`EXTRA-VI-C120066`) | 3 (L9, L35, L41) |
| `134-7_scan058.tex` | 58 | 499 | 57 | 45 | 11 (`EXTRA-VI-C120067`..`EXTRA-VI-C120077`) | 1 (L36) |
| `134-7_scan059.tex` | 59 | 500 | 58 | 48 | 18 (`EXTRA-VI-C120078`..`EXTRA-VI-C120095`) | 3 (L8, L33, L42) |
| `134-7_scan060.tex` | 60 | 501 | 59 | 41 | 8 (`EXTRA-VI-C120096`..`EXTRA-VI-C120103`) | 3 (L10, L34, L38) |
| `134-7_scan061.tex` | 61 | 502 | 60 | 47 | 13 (`EXTRA-VI-C120104`..`EXTRA-VI-C120116`) | 8 (L9, L24, L31, L32, L32, L38, L39, L43) |
| `134-7_scan062.tex` | 62 | 503 | 61 | 47 | 14 (`EXTRA-VI-C120117`..`EXTRA-VI-C120130`) | 2 (L36, L39) |
| `134-7_scan063.tex` | 63 | 504 | 62 | 50 | 17 (`EXTRA-VI-C120131`..`EXTRA-VI-C120147`) | 4 (L14, L34, L42, L43) |
| `134-7_scan064.tex` | 64 | 505 | 63 | 37 | 28 (`EXTRA-VI-C120148`..`EXTRA-VI-C120175`) | 2 (L14, L15) |

## Codicological Note
- Scans `53`–`64` (MS pp. `494`–`505`, folios `52`–`63`) form a continuous 12-page block inside Part VI (*Schematization*) of *Pursuing Stacks*, covering schematic vs. formal homology and cohomology, the Lie functor on unipotent bundles, the hemispherical vs. semisimplicial models, Illusie's and Breen's counterexample via `$\mathrm{Ext}^{i}(\underline{G}_a, \underline{G}_a)$`, binomial rings (`\mathrm{Symbin}`), and reflections on Bousfield–Kan completions and Don Anderson's 1978 paper.
- Across the page turn from MS p. `494` (`134-7_scan053.tex` L41, ending `just consi-`) to MS p. `495` (`134-7_scan054.tex` L7, opening `may be equally viewed as`), Grothendieck accidentally dropped the syllable `dered` (logged in `READING_FLAGS.tsv`).
- Scan `64` (MS p. `505`, folio `63`) ends the section cleanly two-thirds down the page (`mind !`), with blank lower third and archive folio `63` at bottom left.
