# Task 130_VI_F — Book VI Full-Read Verification (cote 157-1, scans 34–36, 67–71, 107, 109–111)

## Summary
- **Scope:** 12 handwritten French manuscript pages from *Les Dérivateurs* (cote `157-1`: scans `34–36`, `67–71`, `107`, `109–111`; MS pp. `32`, `41–42`, `73–77`, `113`, `115–117`; archive sheets `33–35`, `66–70`, `107`, `109–111`; 402 lines total).
- **Method:** Each full-resolution Montpellier scan (`~1683 x 2362` px) was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/157-1/` (diplomatic French) and `base_pages/en/157-1/` (English translation). Every base `\unsure` tag, `\illegible` span, cancellation, overwrite, false deletion, underline artifact, arrow error, and word discrepancy was inspected on an enlarged tight closeup (`<= 680` px on its longer side) saved to `out/closeups/`. Every scan-verified change was propagated faithfully into English in `out/pages/en/157-1/` without overwriting existing English prose with French and preserving exact 1:1 line counts and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/157-1/` and `out/pages/en/157-1/`).
  - `EXTRA.tsv` rows: **92** (`high`: 76, `medium`: 16, `low`: 0).
  - `CHANGES_FR.tsv` rows: **92**; `CHANGES_EN.tsv` rows: **86** (6 FR-only orthography/abbreviation/punctuation fixes have no corresponding English prose change).
  - `READING_FLAGS.tsv` rows: **14** (all `his slip`, preserved verbatim in the diplomatic French transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:130_VI_F`).
  - Doubt marks: **72 / 73** base `\unsure` tags resolved (`1` genuinely ambiguous `\unsure` retained on `157-1_scan069.tex` L11 after eliminating impossible `donc`); **1 / 1** base `\illegible` checked; **6** total settled `\illegible{checked: ...}` items (French descriptions in `pages/fr/`, English equivalents in `pages/en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | Sheet | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---:|---|---|
| `157-1_scan034.tex` | 34 | 32 | 33 | 24 | 11 (`EXTRA-VI-C130001`..`EXTRA-VI-C130011`) | 1 (L17) |
| `157-1_scan035.tex` | 35 | 41 | 34 | 25 | 7 (`EXTRA-VI-C130012`..`EXTRA-VI-C130018`) | 0 (—) |
| `157-1_scan036.tex` | 36 | 42 | 35 | 42 | 6 (`EXTRA-VI-C130019`..`EXTRA-VI-C130024`) | 1 (L19) |
| `157-1_scan067.tex` | 67 | 73 | 66 | 47 | 7 (`EXTRA-VI-C130025`..`EXTRA-VI-C130031`) | 1 (L8) |
| `157-1_scan068.tex` | 68 | 74 | 67 | 32 | 6 (`EXTRA-VI-C130032`..`EXTRA-VI-C130037`) | 2 (L19, L23) |
| `157-1_scan069.tex` | 69 | 75 | 68 | 37 | 6 (`EXTRA-VI-C130038`..`EXTRA-VI-C130043`) | 0 (—) |
| `157-1_scan070.tex` | 70 | 76 | 69 | 39 | 13 (`EXTRA-VI-C130044`..`EXTRA-VI-C130056`) | 1 (L26) |
| `157-1_scan071.tex` | 71 | 77 | 70 | 25 | 9 (`EXTRA-VI-C130057`..`EXTRA-VI-C130065`) | 2 (L13, L17) |
| `157-1_scan107.tex` | 107 | 113 | 107 | 36 | 4 (`EXTRA-VI-C130066`..`EXTRA-VI-C130069`) | 2 (L10, L16) |
| `157-1_scan109.tex` | 109 | 115 | 109 | 26 | 5 (`EXTRA-VI-C130070`..`EXTRA-VI-C130074`) | 0 (—) |
| `157-1_scan110.tex` | 110 | 116 | 110 | 24 | 9 (`EXTRA-VI-C130075`..`EXTRA-VI-C130083`) | 1 (L9) |
| `157-1_scan111.tex` | 111 | 117 | 111 | 45 | 9 (`EXTRA-VI-C130084`..`EXTRA-VI-C130092`) | 3 (L26, L32, L43) |

## Codicological Note
- **Scans `34–36` (MS pp. `32`, `41–42`, sheets `33–35`):** Scan `34` states `Dér 4` (base change for $f_*$ and $f_!$) and the later-repudiated `Dér 5` (marked in the slanted left margin as *Totalement canulé* for non-constant coefficients). Scan `35` jumps directly from MS p. `32` to MS p. `41` (Grothendieck's own `NB` records that pp. `33–40` were removed as *canulées*), cancels the remaining argument from p. `40`, and restarts the axiomatics of prederivators ($\mathrm{Diag}^\circ \xrightarrow{\mathbb D} (\mathrm{Cat})$), continuing on scan `36` (MS p. `42`) with $\mathbb D_{\mathcal M,\Sigma}$, $\mathrm{PREDER}$, and induced prederivators $\mathbb D_I$.
- **Scans `67–71` (MS pp. `73–77`, sheets `66–70`):** Scans `67–69` develop the twisted arrow category $\Phi(X)$ (symmetry $\Phi(X^\circ)=\Phi(X)$, exchange of $p_X$ and $q_X$, proof that $p_X, q_X$ are strict $\mathrm{Hot}$-equivalences with contractible fibers, and Corollaries `1`–`2` showing $\mathbb D$-equivalence of $f$ iff $f^\circ$). Scans `70–71` open the section on $\mathbb D$-fibrations (`Prop 1` and `Définition 1` of cohomological/left and homological/right $\mathbb D$-fibrations, plus the start of a $\Delta_1$ base-change counterexample).
- **Scans `107`, `109–111` (MS pp. `113`, `115–117`, sheets `107`, `109–111`):** Scan `107` recalls complete cohomological, homological, $1$-complete, and $2$-complete $\mathbb D$-equivalences and their implication diamond; scan `109` gives the refined chain with internal $\mathcal{H}\mathrm{om}$ and recalls `Prop. 1` (from p. `76`); scan `110` renames the p. `77` notion to *weak* cohomological/homological $\mathbb D$-fibration (`Définition 2`), inserts `Prop. 3` interlinearly (forcing the renumbering of `Prop. 3` $\to$ `4` on p. `116` and `Prop. 4` $\to$ `5` on p. `117`), and scan `111` analyzes universal base-change stability (`Prop. 5`) and defines $\mathbb D$-fibrations (`Définition 3`, still referring to `prop. 4` before the renumbering).
