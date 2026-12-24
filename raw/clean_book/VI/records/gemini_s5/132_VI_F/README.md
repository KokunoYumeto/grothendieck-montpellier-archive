# Task 132_VI_F — Book VI Full-Read Verification (cote 157-2, scans 3–6, 53–60)

## Summary
- **Scope:** 12 handwritten French manuscript pages from *Les Dérivateurs* (cote `157-2`: scans `3–6`, `53–60`; MS pp. `1–4`, `51–52`, folder cover + table of contents, and cahier VI MS pp. `1–4`; archive sheets `2–5`, `52–59`; 411 lines total).
- **Method:** Each full-resolution Montpellier scan (`~1680 x 2360` px portrait, plus `1536 x 2235` px on scan `55` and `3029 x 2241` px landscape on scan `56`) was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/157-2/` (diplomatic French) and `base_pages/en/157-2/` (English translation). Every base `\unsure` tag, `\illegible` span, cancellation, overwrite, false deletion, underline extent, arrow/rotation error, and word or punctuation discrepancy was inspected on an enlarged tight closeup (`<= 680` px on its longer side) saved to `out/closeups/`. Every scan-verified substantive change was propagated faithfully into English in `out/pages/en/157-2/` without overwriting existing English prose with French and preserving exact 1:1 line counts and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/157-2/` and `out/pages/en/157-2/`).
  - `EXTRA.tsv` rows: **77** (`high`: 68, `medium`: 9, `low`: 0).
  - `CHANGES_FR.tsv` rows: **77**; `CHANGES_EN.tsv` rows: **74** (3 FR-only orthography/gender fixes have no corresponding English prose change).
  - `READING_FLAGS.tsv` rows: **20** (all `his slip`, preserved verbatim in the diplomatic French transcription; `sure`: 19, `likely`: 1).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:132_VI_F`).
  - Doubt marks: **61 / 62** base `\unsure` tags resolved (`1` genuinely ambiguous `\unsure` retained on `157-2_scan058.tex` L19 where the ascending `h` of `homotopes` collides with the suffix of `homotopi...`); **1 / 1** unchecked base `\illegible` resolved and **1 / 1** pre-existing `\illegible{checked: ...}` verified on closeup (`157-2_scan006.tex` L26); **10** total settled `\illegible{checked: ...}` items (French descriptions in `pages/fr/`, English equivalents in `pages/en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | Sheet | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---:|---|---|
| `157-2_scan003.tex` | 3 | 1 | 2 | 46 | 13 (`EXTRA-VI-C132001`..`EXTRA-VI-C132013`) | 4 (L14, L17 x2, L39) |
| `157-2_scan004.tex` | 4 | 2 | 3 | 41 | 9 (`EXTRA-VI-C132014`..`EXTRA-VI-C132022`) | 4 (L26, L32, L34, L36) |
| `157-2_scan005.tex` | 5 | 3 | 4 | 31 | 12 (`EXTRA-VI-C132023`..`EXTRA-VI-C132034`) | 4 (L6, L22 x2, L28) |
| `157-2_scan006.tex` | 6 | 4 | 5 | 30 | 10 (`EXTRA-VI-C132035`..`EXTRA-VI-C132044`) | 1 (L3) |
| `157-2_scan053.tex` | 53 | 51 | 52 | 29 | 4 (`EXTRA-VI-C132045`..`EXTRA-VI-C132048`) | 1 (L17) |
| `157-2_scan054.tex` | 54 | 52 | 53 | 20 | 6 (`EXTRA-VI-C132049`..`EXTRA-VI-C132054`) | 2 (L15, L17) |
| `157-2_scan055.tex` | 55 | — | 54 | 6 | 1 (`EXTRA-VI-C132055`) | 0 (—) |
| `157-2_scan056.tex` | 56 | — | 55 | 19 | 4 (`EXTRA-VI-C132056`..`EXTRA-VI-C132059`) | 0 (—) |
| `157-2_scan057.tex` | 57 | 1 | 56 | 54 | 3 (`EXTRA-VI-C132060`..`EXTRA-VI-C132062`) | 0 (—) |
| `157-2_scan058.tex` | 58 | 2 | 57 | 51 | 7 (`EXTRA-VI-C132063`..`EXTRA-VI-C132069`) | 2 (L5, L31) |
| `157-2_scan059.tex` | 59 | 3 | 58 | 51 | 5 (`EXTRA-VI-C132070`..`EXTRA-VI-C132074`) | 1 (L47) |
| `157-2_scan060.tex` | 60 | 4 | 59 | 33 | 3 (`EXTRA-VI-C132075`..`EXTRA-VI-C132077`) | 1 (L21) |

## Codicological Note
- **Scans `3–6` (MS pp. `1–4`, sheets `2–5`):** Opening pages of *Catégories localisées et théorie homotopique*, section `1. La catégorie des chemins`. Scan `3` defines the infinite alternating zigzag category $\Phi$, its finite full subcategories $\Phi_n$, $\Phi_1$, $\Psi_1=\Phi_1^o$, and begins the inverse system of retractions $\underline{\rho}_{n,m}:\Phi_m\to\Phi_n$. Scan `4` defines $\underline{\rho}_{n,m}$, the pro-category object $\mathbb{\Phi}=(\Phi_n)_{n\in\mathbb N}\in\operatorname{Pro}(\mathrm{Cat})$, the path categories $\underline{\mathrm{Ch}}_n(X)=\underline{\mathrm{Hom}}(\Phi_n,X)$ (overwriting original $\underline{\Phi}_n(X)$), and degeneracy functors $\rho^{m,n}$. Scan `5` defines $\underline{\mathrm{Ch}}_\infty(X)=\underline{\mathrm{Hom}}(\mathbb{\Phi},X)=\varinjlim_n\underline{\Phi}_n(X)$ and standard paths of even length $2n$. Scan `6` revises the notation for arrows ($u_i, v_i$) for symmetry and defines the endpoint evaluation functor $\underline{\mathrm{Hom}}(\mathbb{\Phi},X)\to\underline{\mathrm{Hom}}(\varepsilon,X)\simeq X\times X$.
- **Scans `53–54` (MS pp. `51–52`, sheets `52–53`):** Concluding pages of the same notebook discussing $\mathrm{Cat}\,\mathrm{hot}$, $\underline{\mathrm{Hot}}$, Thomason-Kan envelope $\psi$, restricting $\mathbb D_{M,\Sigma}$ to finite categories, and the Yoneda-like functor $\mathrm{Hot}\to {\mathrm{Hot}_0}^{\wedge}$, noting that it is conservative and asking in the margin (`?`) whether it might even be fully faithful.
- **Scans `55–56` (sheets `54–55`):** Folded fanfold computer-paper folder cover labeled `HOT / VI` on the front (`scan 55`, pencil `HOT` and ink `VI`) with a handwritten page index on the inside top-left (`scan 56`, landscape `3029 x 2241` px, printed `MidiGraf Montpellier 21999` along the left sprocket edge).
- **Scans `57–60` (cahier VI MS pp. `1–4`, sheets `56–59`):** Opening pages of *Le dérivateur HOT*, dated `14.11.90` in the upper-right margin (with a note that the first sheets from two weeks earlier were superseded by `VII`). Scans `57–58` recall the fundamental localizer axioms `L 1`–`L 5`, strengthened variants `L 2 bis`, `L 3 bis/ter/quater`, and supplementary axioms `L a`–`L c`. Scans `59–60` define $\mathrm{HOT}_W(S)=\underline{\mathrm{Hom}}(S^\circ,\mathrm{Cat})W_S^{-1}\xrightarrow{\sim}\underline{\mathrm{Fib.sc.}}(S)W_S^{-1}$ via split fibered categories and note that only the 1-categorical structures are used to describe $\mathrm{HOT}_W(S)$.
