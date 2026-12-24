# Task 123_VI_F — Book VI Full-Read Verification (cote 134-7, scans 89–100)

## Summary
- **Scope:** 12 pages (`134-7_scan089.tex` through `134-7_scan100.tex`, *Pursuing Stacks* Part VI *Schematization*, typescript pp. 530–541, folios 88–99, 551 lines).
- **Method:** Each full-resolution Montpellier scan was cut into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/134-7/` and `base_pages/en/134-7/`. Every candidate discrepancy, `\unsure` mark, `\illegible` span, cancellation, overtype, underline boundary, handwritten math symbol, and insertion was verified on an enlarged tight closeup (`<= 680` px on its longer side) saved to `out/closeups/`.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/134-7/` and `out/pages/en/134-7/`, preserving exact 1:1 line counts and brace balance).
  - `EXTRA.tsv` rows: **228** (`high`: 223, `medium`: 5, `low`: 0).
  - `CHANGES_FR.tsv` rows: **228**; `CHANGES_EN.tsv` rows: **228**.
  - `READING_FLAGS.tsv` rows: **53** (all `his slip`, preserved verbatim in the diplomatic transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:123_VI_F`).
  - Doubt marks resolved: **44 / 44** base `\unsure` resolved (**0** remaining); **1 / 2** base `\illegible` decoded (`134-7_scan094.tex` L32 `for` beneath handwritten `by`); **20** total settled `\illegible{checked: ...}` spans (French editorial descriptions in `pages/fr/`, English in `pages/en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | Folio | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---:|---|---|
| `134-7_scan089.tex` | 89 | 530 | 88 | 46 | 21 (`EXTRA-VI-C123001`..`EXTRA-VI-C123021`) | 2 (L10, L14) |
| `134-7_scan090.tex` | 90 | 531 | 89 | 48 | 19 (`EXTRA-VI-C123022`..`EXTRA-VI-C123040`) | 6 (L7, L13, L16, L29, L41, L41) |
| `134-7_scan091.tex` | 91 | 532 | 90 | 46 | 16 (`EXTRA-VI-C123041`..`EXTRA-VI-C123056`) | 3 (L15, L17, L27) |
| `134-7_scan092.tex` | 92 | 533 | 91 | 42 | 13 (`EXTRA-VI-C123057`..`EXTRA-VI-C123069`) | 3 (L24, L27, L32) |
| `134-7_scan093.tex` | 93 | 534 | 92 | 43 | 23 (`EXTRA-VI-C123070`..`EXTRA-VI-C123092`) | 6 (L16, L21, L24, L30, L32, L34) |
| `134-7_scan094.tex` | 94 | 535 | 93 | 47 | 19 (`EXTRA-VI-C123093`..`EXTRA-VI-C123111`) | 8 (L9, L11, L15, L20, L21, L23, L26, L28) |
| `134-7_scan095.tex` | 95 | 536 | 94 | 51 | 19 (`EXTRA-VI-C123112`..`EXTRA-VI-C123130`) | 2 (L12, L39) |
| `134-7_scan096.tex` | 96 | 537 | 95 | 44 | 23 (`EXTRA-VI-C123131`..`EXTRA-VI-C123153`) | 4 (L8, L15, L34, L37) |
| `134-7_scan097.tex` | 97 | 538 | 96 | 44 | 17 (`EXTRA-VI-C123154`..`EXTRA-VI-C123170`) | 3 (L11, L16, L24) |
| `134-7_scan098.tex` | 98 | 539 | 97 | 45 | 17 (`EXTRA-VI-C123171`..`EXTRA-VI-C123187`) | 3 (L15, L28, L43) |
| `134-7_scan099.tex` | 99 | 540 | 98 | 47 | 23 (`EXTRA-VI-C123188`..`EXTRA-VI-C123210`) | 5 (L27, L32, L33, L44, L45) |
| `134-7_scan100.tex` | 100 | 541 | 99 | 48 | 18 (`EXTRA-VI-C123211`..`EXTRA-VI-C123228`) | 8 (L12, L12, L17, L28, L31, L36, L39, L44) |

## Codicological Note
- Scan `89` (MS p. `530`, folio `88`) concludes section `124` (compatibility of the functors `(13)` with `\tilde{K}`, `L\tilde{H}.`, `\tilde{S}`, and `\Pi_i`), then opens section `125` (dated `13.10.`) on H.J. Baues's preprint *On the homotopy classification problem* and cofibration/fibration categories.
- Scans `90`–`91` (MS pp. `531`–`532`, folios `89`–`90`) continue section `125` through Quillen model categories, Illusie's derived category of semisimplicial sheaves, Verdier's derived categories `D(A)`, `C^-(A)`, `C^+(A)`, and the concept of a *derivator*.
- Scans `92`–`94` (MS pp. `533`–`535`, folios `91`–`93`) cover section `126` (Postnikov dévissage, `n`-co-connected objects, Cartan–Serre towers `(5)`, and the failure of strict duality for increasing skeletal filtrations `(*)`, with equations `(3)`–`(5)` renumbered in pen to `(4)`–`(6)` on scans `92`–`93`, leaving two un-updated `(5)` references on scan `94` L15 and L20). Section `127` opens on scan `94` L35.
- Scans `95`–`97` (MS pp. `536`–`538`, folios `94`–`96`) develop section `127` on semisimplicial sheaves over `k` in the fpqc topology, Illusie's homotopy sheaves `\underline{\Pi}_i(X_*, s)` (written with handwritten capital underlined `\Pi` throughout scans `96`, `97`, and `100` L27), pseudo-abelian homotopy types, and the commutation maps `(5)` / vanishing conditions `(6)`. Section `128` opens on scan `97` L14.
- Scans `97`–`100` (MS pp. `538`–`541`, folios `96`–`99`) develop section `128` on linearization functors `L: U(k) -> Uab(k)` and the dual comparison between `W`-bundles (`U_W(k)`, unipotent bundles) and `V`-bundles (`U_V(k)`, vector bundles `V(M) = Spec(Sym_k(M))`), with continuous sentence joins across every page boundary (including `if` at the bottom of scan `98` joining into the cancelled line and `A is the ...` on scan `99`, and `almost` at the bottom of scan `99` joining `a matter of chance` on scan `100`).
