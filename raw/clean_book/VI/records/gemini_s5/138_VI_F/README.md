# Task 138_VI_F — Book VI Full-Read Verification (cotes 157-2 scans 421–422 & 157-3 scans 27, 29–31, 37, 39–41, 72–73)

## Summary
- **Scope:** 12 pages from *Les Dérivateurs* (completing cote `157-2` with scans `421–422`, MS pp. `160–161`, sheets `420–421`, and beginning cote `157-3` with scans `27`, `29–31`, `37`, `39–41`, `72–73`, sheets `26`, `28–30`, `36`, `39–41`, `72–73`; `416` lines total across 9 handwritten mathematical pages, 1 handwritten folder cover sheet, and 2 reused 1982 CNUSC IBM JES2 computer printout reverses).
- **Method:** Every full-resolution Montpellier scan was sliced into 4 overlapping horizontal strips (and L/R halves × 4 strips for the two wide fanfold printout spreads `157-3_scan030` and `157-3_scan037`) and inspected line by line against `base_pages/fr/` and `base_pages/en/`. All slanted marginal notes (`157-3_scan027` L7, `157-3_scan031` L32, `157-3_scan040` L16/L35/L46, `157-3_scan072` L5) were rotated upright before reading. Every edit is backed by a tight JPEG closeup (`<= 680` px on its longest side) in `out/closeups/`. Fluent English prose was preserved in `out/pages/en/` (`fr != en` on all 12 pages), with exact 1:1 line counts, `$` parity, and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (`10` pages modified in both `out/pages/fr/` and `out/pages/en/`, `48` modified lines in each language; `2` verified clean unchanged pages omitted from `out/pages/`: `157-3_scan029.tex` and `157-3_scan037.tex`).
  - `EXTRA.tsv` rows: **65** (`high`: `57`, `medium`: `8`, `low`: `0`), 1:1 bijection with `65` closeups in `out/closeups/`.
  - `CHANGES_FR.tsv` rows: **65**; `CHANGES_EN.tsv` rows: **64** (`1` FR-only inflection correction on `157-3_scan073.tex` L8 `satisfait` -> `satisfais` leaves English `satisfies` unchanged).
  - `READING_FLAGS.tsv` rows: **19** (all `his slip`: `17` `sure`, `2` `likely`; preserved verbatim in `out/pages/fr/`).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:138_VI_F`).
  - Doubt marks: **54 / 57** base `\unsure` tags fully resolved, **2** refined (`157-3_scan031.tex` L18 `\unsure{Pêché|Péché}`, `157-3_scan073.tex` L10 `\unsure{Nom|Noms}`), and **1** genuinely ambiguous tag retained unchanged (`157-3_scan039.tex` L11 `\unsure{mor|mon}`), leaving **3** remaining `\unsure` tags total; all **3 / 3** base `\illegible` spans checked (**20** total settled `\illegible{checked: ...}` spans across the 12 pages: **19** newly settled via `EXTRA.tsv` plus **1** pre-existing settled span on `157-2_scan422.tex` L7 confirmed faithful; strictly French in `pages/fr/` and English in `pages/en/`).

## Per-Page Breakdown

| Page | Cote | Scan | MS p. | Sheet | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---|---:|---:|---:|---:|---|---|
| `157-2_scan421.tex` | `157-2` | 421 | 160 | 420 | 20 | 3 (`EXTRA-VI-C138001`..`EXTRA-VI-C138003`) | 1 (L17) |
| `157-2_scan422.tex` | `157-2` | 422 | 161 | 421 | 19 | 5 (`EXTRA-VI-C138004`..`EXTRA-VI-C138008`) | 0 (—) |
| `157-3_scan027.tex` | `157-3` | 27 | 25 | 26 | 32 | 6 (`EXTRA-VI-C138009`..`EXTRA-VI-C138014`) | 2 (L4, L27) |
| `157-3_scan029.tex` | `157-3` | 29 | — | 28 | 6 | 0 (clean, unchanged) | 0 (—) |
| `157-3_scan030.tex` | `157-3` | 30 | — | 29 | 59 | 1 (`EXTRA-VI-C138015`) | 0 (—) |
| `157-3_scan031.tex` | `157-3` | 31 | 1 | 30 | 35 | 10 (`EXTRA-VI-C138016`..`EXTRA-VI-C138025`) | 2 (L14, L20) |
| `157-3_scan037.tex` | `157-3` | 37 | — | 36 | 76 | 0 (clean, unchanged) | 0 (—) |
| `157-3_scan039.tex` | `157-3` | 39 | — | 39 | 21 | 2 (`EXTRA-VI-C138026`..`EXTRA-VI-C138027`) | 0 (—) |
| `157-3_scan040.tex` | `157-3` | 40 | 127 | 40 | 58 | 12 (`EXTRA-VI-C138028`..`EXTRA-VI-C138039`) | 3 (L6, L21, L56) |
| `157-3_scan041.tex` | `157-3` | 41 | 128 | 41 | 47 | 8 (`EXTRA-VI-C138040`..`EXTRA-VI-C138047`) | 3 (L25, L40, L41) |
| `157-3_scan072.tex` | `157-3` | 72 | 21 | 72 | 13 | 3 (`EXTRA-VI-C138048`..`EXTRA-VI-C138050`) | 5 (L7, L7, L9, L9, L11) |
| `157-3_scan073.tex` | `157-3` | 73 | 22 | 73 | 30 | 15 (`EXTRA-VI-C138051`..`EXTRA-VI-C138065`) | 3 (L4, L8, L8) |

## Codicological Note
- **Scans `157-2/421–422` (MS pp. `160–161`, sheets `420–421`):** Conclude cote `157-2` with the proof that $X \to \underline{\mathrm{Ch}}(X)$ is a Hot-equivalence (`p. 160`) and the start of the smoothness/properness proof for $\underline{\mathrm{Ch}}(X) \to X \times X$ via lifting categories $\mathcal C(c,u,v)$ (`p. 161`).
- **Scan `157-3/27` (MS p. `25`, sheet `26`):** Defines the loop object $\Omega(S)$ as the fiber of $\mathrm{Ch}(S) \to S \times S$ over $e_M$ and compares $\underline{\mathrm{Ch}}^W_\infty(T,\Omega S)$ with $\Omega_{\mathrm{Hot}_\bullet}(\underline{\mathrm{Ch}}^W_\infty(T,S))$.
- **Scans `157-3/29–31`, `37` (sheets `28–30`, `36`):** Chapter X folder cover sheet (`Comparaison de Cat avec \mathbb{\Delta}^\wedge`, `X`) written on a reused November 1982 CNUSC IBM JES2 printout (`scan 30`, `PREDONTA1156`, `MVS SP1.3`), followed by p. `1` (`scan 31`) recalling $\mathbb D$-asphericity, $\mathbb D$-smooth/proper functors, and $\mathbb D$-fibrations, plus a second CNUSC printout reverse (`scan 37`, `GUTS 0124`, `23 NOV 82`, `MidiGraf Montpellier 21999`).
- **Scans `157-3/39–41` (sheets `39–41`, MS pp. `127–128`):** Outline slip on perfect fibrations (`scan 39`) and Theorem 1 on Hot-fibrations in `Cat` (`scans 40–41`), including the Artin–Mazur criterion proof for $H^0$ (`1°`, completed on `p. 128`) and the $H^1$ torsor argument (`2°`, whose final paragraph on `p. 128` is cancelled by diagonal slashes).
- **Scans `157-3/72–73` (MS pp. `21–22`, sheets `72–73`):** Completion of the proof that any proper localizer $W \neq \mathrm{Fl}(\mathrm{Cat})$ satisfying $W(1,2,3,4\mathrm b'')$ satisfies the connectedness axiom $W(5)$ (`p. 21`–`p. 22`), followed by Section III defining *localiseur fondamental* via the three axioms $W(1), W(3), W(2\,\mathrm{bis})$ and opening Proposition 1 on $W$-asphericity via local isomorphisms (`isom local`).
