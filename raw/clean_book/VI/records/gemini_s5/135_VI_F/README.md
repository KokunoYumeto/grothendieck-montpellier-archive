# Task 135_VI_F — Book VI Full-Read Verification (cote 157-2, scans 160–162, 173–177, 188–191)

## Summary
- **Scope:** 12 handwritten French manuscript pages from *Les Dérivateurs* (cote `157-2`: scans `160–162`, `173–177`, `188–191`; MS pp. `105–107`, `118–122`, `133–136`; archive sheets `159–161`, `172–176`, `187–190`; 308 lines total).
- **Method:** Each full-resolution Montpellier scan (`~1681 x 2360` px) was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/157-2/` (diplomatic French) and `base_pages/en/157-2/` (English translation). Every base `\unsure` tag, `\illegible` span, cancellation, overwrite, false deletion, diagram subscript, margin-note collision, and word discrepancy was inspected on an enlarged tight closeup (`<= 680` px on its longer side) saved to `out/closeups/` (with rotated inspection copies prepared separately for the slanted left margin note on `scan177`). Every scan-verified change was propagated faithfully into English in `out/pages/en/157-2/` without overwriting existing English prose with French and preserving exact 1:1 line counts, `$` parity, and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (`11` pages modified in both `out/pages/fr/157-2/` and `out/pages/en/157-2/`; `157-2_scan191.tex` matched the scan with `0` transcription edits and `3` authorial slip flags).
  - `EXTRA.tsv` rows: **70** (`high`: 62, `medium`: 8, `low`: 0).
  - `CHANGES_FR.tsv` rows: **70**; `CHANGES_EN.tsv` rows: **67** (3 FR-only punctuation/preposition fixes have no corresponding English change).
  - `READING_FLAGS.tsv` rows: **16** (all `his slip`, preserved verbatim in the diplomatic French transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:135_VI_F`).
  - Doubt marks: **63 / 64** base `\unsure` tags resolved or honestly settled to `\illegible{checked: ...}` (`1` narrower `\unsure{la voir|le voir}` retained in FR on `157-2_scan177.tex` L10, `0` remaining `\unsure` in EN); **1 / 1** base unsettled `\illegible{2}` settled (`scan162` L9); **2 / 2** pre-existing settled `\illegible{checked: ...}` spans (`scan160` L23, `scan188` L11) verified and retained; **17** total settled `\illegible{checked: ...}` items (French descriptions in `pages/fr/`, English equivalents in `pages/en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | Sheet | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---:|---|---|
| `157-2_scan160.tex` | 160 | 105 | 159 | 34 | 8 (`EXTRA-VI-C135001`..`EXTRA-VI-C135008`) | 3 (L14, L23, L29) |
| `157-2_scan161.tex` | 161 | 106 | 160 | 18 | 10 (`EXTRA-VI-C135009`..`EXTRA-VI-C135018`) | 1 (L17) |
| `157-2_scan162.tex` | 162 | 107 | 161 | 33 | 6 (`EXTRA-VI-C135019`..`EXTRA-VI-C135024`) | 0 (—) |
| `157-2_scan173.tex` | 173 | 118 | 172 | 28 | 7 (`EXTRA-VI-C135025`..`EXTRA-VI-C135031`) | 2 (L11, L13) |
| `157-2_scan174.tex` | 174 | 119 | 173 | 22 | 4 (`EXTRA-VI-C135032`..`EXTRA-VI-C135035`) | 0 (—) |
| `157-2_scan175.tex` | 175 | 120 | 174 | 16 | 4 (`EXTRA-VI-C135036`..`EXTRA-VI-C135039`) | 0 (—) |
| `157-2_scan176.tex` | 176 | 121 | 175 | 26 | 9 (`EXTRA-VI-C135040`..`EXTRA-VI-C135048`) | 3 (L13 x3) |
| `157-2_scan177.tex` | 177 | 122 | 176 | 22 | 9 (`EXTRA-VI-C135049`..`EXTRA-VI-C135057`) | 1 (L8) |
| `157-2_scan188.tex` | 188 | 133 | 187 | 25 | 4 (`EXTRA-VI-C135058`..`EXTRA-VI-C135061`) | 1 (L23) |
| `157-2_scan189.tex` | 189 | 134 | 188 | 36 | 5 (`EXTRA-VI-C135062`..`EXTRA-VI-C135066`) | 2 (L24, L27) |
| `157-2_scan190.tex` | 190 | 135 | 189 | 26 | 4 (`EXTRA-VI-C135067`..`EXTRA-VI-C135070`) | 0 (—) |
| `157-2_scan191.tex` | 191 | 136 | 190 | 22 | 0 (—; unchanged) | 3 (L5, L15, L18) |

## Codicological Note
- **Scans `160–162` (MS pp. `105–107`, sheets `159–161`):** Representable path-object functor $C : \mathcal M_{/S} \to \underline{\mathrm{Fib}}\,S$, comparison of $i_{C(X)}$ and $C(i_X)$, axiomatization of path composition $\pi_X$ on $\mathrm{Ch}(X)$ with two-sided units $1_x$, and proof via $\gamma_X : C(C(X)) \to C(X)$ that $i_{C(X)} = C(i_X)$ in $(\underline{\mathrm{Fib}}\,S)W_S^{-1}$.
- **Scans `173–177` (MS pp. `118–122`, sheets `172–176`):** Base-change functor $f^* : \mathrm{HOT}_W(S) \to \mathrm{HOT}_W(S')$ described via $\underline{\mathrm{Liss}}\,S$ (`Prop 1`) and $\underline{\mathrm{Fibhot}}\,S$ (`Corollaire 1`, yielding $\mathrm{HOT}_W^{\mathrm{lc}}$), arbitrary $X \in \mathrm{Cat}_{/S}$ via $\Phi(X)$ and $C(X)$ (`Corollaire 2`), homological/colocal $W$-equivalence and stability under $\mathbb D$-proper base changes (`Lemme`), and the `Conjecture (sûre !)` (later proved on pp. `168–169` per the slanted left margin note) with `Corollaire 3`.
- **Scans `188–191` (MS pp. `133–136`, sheets `187–190`):** Heuristic formula $p_! p^*(a) = \mathrm{hot}(S) \times a$ and need for the formalism of $p_!$ to prove `Der 3 a'`, turning to `Der 4'` for existence of $f_! : \mathrm{HOT}_W(S') \to \mathrm{HOT}_W(S)$ via $f_! : \mathrm{Cat}_{/S'} \to \mathrm{Cat}_{/S}$, base-change stability of local coisomorphisms verified on colocalized cartesian squares, and `Théorème 1` / `Déf 1` defining the homological direct image (integration) functors $f_!, f_!^{\mathrm{lc}}, f_!^{\mathrm o}$.
