# Task 121_VI_F — Book VI Full-Read Verification (cote 134-7, scans 65–76)

## Summary
- **Scope:** 12 pages (`134-7_scan065.tex` through `134-7_scan076.tex`, *Pursuing Stacks* Part VI *Schematization*, typescript pp. 506–517, folios 64–75, 575 lines).
- **Method:** Each full-resolution Montpellier scan was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/134-7/` and `base_pages/en/134-7/`. Every candidate discrepancy, `\unsure` tag, `\illegible` span, cancellation, overtype, handwritten symbol, and marginal note was inspected on an enlarged tight closeup (`<= 680` px on its longer side) saved to `out/closeups/`.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/134-7/` and `out/pages/en/134-7/`, preserving exact 1:1 line counts and brace balance).
  - `EXTRA.tsv` rows: **184** (`high`: 180, `medium`: 4, `low`: 0).
  - `CHANGES_FR.tsv` rows: **184**; `CHANGES_EN.tsv` rows: **184**.
  - `READING_FLAGS.tsv` rows: **66** (all `his slip`: 63 `sure`, 3 `likely`; preserved verbatim in the diplomatic transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:121_VI_F`).
  - Doubt marks resolved: **47 / 47** base `\unsure` resolved (`0` remaining); **7 / 10** base `\illegible` resolved (6 decoded, 1 false deletion removed/relocated); **14** total settled `\illegible{checked: ...}` (French in `pages/fr/`, English in `pages/en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | Folio | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---:|---|---|
| `134-7_scan065.tex` | 65 | 506 | 64 | 46 | 16 (`EXTRA-VI-C121001`..`EXTRA-VI-C121016`) | 7 (L15, L18, L29, L32, L35, L37, L41) |
| `134-7_scan066.tex` | 66 | 507 | 65 | 40 | 15 (`EXTRA-VI-C121017`..`EXTRA-VI-C121031`) | 3 (L19, L25, L30) |
| `134-7_scan067.tex` | 67 | 508 | 66 | 52 | 16 (`EXTRA-VI-C121032`..`EXTRA-VI-C121047`) | 5 (L11, L30, L48 x2, L49) |
| `134-7_scan068.tex` | 68 | 509 | 67 | 59 | 14 (`EXTRA-VI-C121048`..`EXTRA-VI-C121061`) | 7 (L8, L10, L30 x2, L36, L48, L56) |
| `134-7_scan069.tex` | 69 | 510 | 68 | 52 | 11 (`EXTRA-VI-C121062`..`EXTRA-VI-C121072`) | 9 (L9, L10, L11, L29, L39, L43, L46, L48, L49) |
| `134-7_scan070.tex` | 70 | 511 | 69 | 47 | 13 (`EXTRA-VI-C121073`..`EXTRA-VI-C121085`) | 7 (L10, L14, L23, L24, L26, L27, L30) |
| `134-7_scan071.tex` | 71 | 512 | 70 | 47 | 12 (`EXTRA-VI-C121086`..`EXTRA-VI-C121097`) | 3 (L12, L24, L33) |
| `134-7_scan072.tex` | 72 | 513 | 71 | 47 | 18 (`EXTRA-VI-C121098`..`EXTRA-VI-C121115`) | 5 (L20, L24, L27, L28, L40) |
| `134-7_scan073.tex` | 73 | 514 | 72 | 46 | 20 (`EXTRA-VI-C121116`..`EXTRA-VI-C121135`) | 2 (L21, L37) |
| `134-7_scan074.tex` | 74 | 515 | 73 | 52 | 16 (`EXTRA-VI-C121136`..`EXTRA-VI-C121151`) | 5 (L13, L18, L28, L36, L50) |
| `134-7_scan075.tex` | 75 | 516 | 74 | 52 | 20 (`EXTRA-VI-C121152`..`EXTRA-VI-C121171`) | 6 (L23, L39 x2, L45, L46, L50) |
| `134-7_scan076.tex` | 76 | 517 | 75 | 35 | 13 (`EXTRA-VI-C121172`..`EXTRA-VI-C121184`) | 7 (L10 x2, L18, L19, L26, L29, L32) |

## Codicological Note
- Scans `65`–`66` (MS pp. `506`–`507`, folios `64`–`65`, dated `28.9.`) contain section `120` on Lazard analyzers (`\Omega`-structures) and a digression on David W. Jones's preprint on poly-T-complexes.
- Scans `67`–`69` (MS pp. `508`–`510`, folios `66`–`68`) contain section `121` reviewing linearization functors `LH.` and `K_\pi` (originally typed `E`, revised in pen to `K_\pi` on MS p. `508` L41/L45/L48, leaving one unrevised `E` on MS p. `509` L8) and pointed reduced homology.
- Scans `70`–`76` (MS pp. `511`–`517`, folios `69`–`75`, dated `2.10.` on p. `511` and `3.10.` on p. `515`) contain section `122` on non-pointed reduced abelianization, torsors `W_{/Y}(X)(1)`, the tentative sphere-like functor `\widetilde{S}` and left-derived homotopy functor `L\pi.`, and the non-existence counterexample via `H^{n+1}(\pi,n;M)` (`n=1`, `char. 2`) concluding on p. `517`.
