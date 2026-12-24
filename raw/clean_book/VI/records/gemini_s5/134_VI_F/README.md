# Task 134_VI_F — Book VI Full-Read Verification (cote 157-2, scans 148–159)

## Summary
- **Scope:** 12 consecutive handwritten French manuscript pages from *Les Dérivateurs* (cote `157-2`: scans `148–159`; MS pp. `93–104`; archive sheets `147–158`; 304 lines total).
- **Method:** Each full-resolution Montpellier scan (`~1681 x 2360` px) was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/157-2/` (diplomatic French) and `base_pages/en/157-2/` (English translation). Every base `\unsure` tag, deletion, overwrite, insertion, false cancellation, diagram arrow/label discrepancy, and word misreading was inspected on an enlarged tight closeup (`<= 680` px on its longer side) saved to `out/closeups/`. Every scan-verified change was propagated faithfully into English in `out/pages/en/157-2/` without overwriting English prose with French and preserving exact 1:1 line counts, `$` parity, and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/157-2/` and `out/pages/en/157-2/`).
  - `EXTRA.tsv` rows: **69** (`high`: 58, `medium`: 11, `low`: 0).
  - `CHANGES_FR.tsv` rows: **69**; `CHANGES_EN.tsv` rows: **69**.
  - `READING_FLAGS.tsv` rows: **14** (all `his slip`, preserved verbatim in the diplomatic French transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:134_VI_F`).
  - Doubt marks: **66 / 66** base `\unsure` tags resolved (`0` remaining `\unsure` in `out/pages/{fr,en}/157-2/`); **0** base `\illegible` tags; **8** settled `\illegible{checked: ...}` items (French descriptions in `pages/fr/`, English equivalents in `pages/en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | Sheet | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---:|---|---|
| `157-2_scan148.tex` | 148 | 93 | 147 | 20 | 5 (`EXTRA-VI-C134001`..`EXTRA-VI-C134005`) | 2 (L15, L19) |
| `157-2_scan149.tex` | 149 | 94 | 148 | 37 | 9 (`EXTRA-VI-C134006`..`EXTRA-VI-C134014`) | 1 (L28) |
| `157-2_scan150.tex` | 150 | 95 | 149 | 21 | 6 (`EXTRA-VI-C134015`..`EXTRA-VI-C134020`) | 1 (L17) |
| `157-2_scan151.tex` | 151 | 96 | 150 | 35 | 6 (`EXTRA-VI-C134021`..`EXTRA-VI-C134026`) | 2 (L17, L19) |
| `157-2_scan152.tex` | 152 | 97 | 151 | 24 | 7 (`EXTRA-VI-C134027`..`EXTRA-VI-C134033`) | 0 (—) |
| `157-2_scan153.tex` | 153 | 98 | 152 | 28 | 5 (`EXTRA-VI-C134034`..`EXTRA-VI-C134038`) | 0 (—) |
| `157-2_scan154.tex` | 154 | 99 | 153 | 19 | 2 (`EXTRA-VI-C134039`..`EXTRA-VI-C134040`) | 0 (—) |
| `157-2_scan155.tex` | 155 | 100 | 154 | 20 | 3 (`EXTRA-VI-C134041`..`EXTRA-VI-C134043`) | 1 (L10) |
| `157-2_scan156.tex` | 156 | 101 | 155 | 31 | 7 (`EXTRA-VI-C134044`..`EXTRA-VI-C134050`) | 0 (—) |
| `157-2_scan157.tex` | 157 | 102 | 156 | 28 | 6 (`EXTRA-VI-C134051`..`EXTRA-VI-C134056`) | 3 (L11, L23, L27) |
| `157-2_scan158.tex` | 158 | 103 | 157 | 27 | 5 (`EXTRA-VI-C134057`..`EXTRA-VI-C134061`) | 2 (L5, L7) |
| `157-2_scan159.tex` | 159 | 104 | 158 | 14 | 8 (`EXTRA-VI-C134062`..`EXTRA-VI-C134069`) | 2 (L13, L13) |

## Codicological Note
- **Scans `148–149` (MS pp. `93–94`, sheets `147–148`):** Completes the construction of the fibrant-replacement localization functor $\gamma : \mathcal M_{/S} \to (\underline{\mathrm{Fib}}\,S)W_S^{-1}$ and the equivalence $\mathcal F W_S^{-1} \rightleftarrows (\mathcal M_{/S})W_S^{-1}$ for $\underline{\mathrm{Fib}}\,S \subset \mathcal F \subset \mathcal M_{/S}$, then introduces the finer localization class $W_S^{\mathcal L}$ via a composition-closed class $\mathcal L \subset \mathrm{Fl}(\mathcal M)$ (e.g. local isomorphisms / smooth morphisms for $W_S^{\mathrm g}$, and local coisomorphisms / proper morphisms for $W_S^{\mathrm d}$).
- **Scans `150–155` (MS pp. `95–100`, sheets `149–154`):** Defines $\rho : \mathrm{Ho}_W^{\mathcal L}(S) \to \mathrm{Ho}_W^{\mathrm{lc}}(S)$, states `Hyp 1` ($W_S = W_S^{\mathcal L}$ on $\underline{\mathrm{Fib}}\,S$) and a base-change lemma in the Quillen properness setting (pp. `95–97`), builds the section $i : \mathrm{Ho}_W^{\mathrm{lc}}(S) \to \mathrm{Ho}_W^{\mathcal L}(S)$ with $\rho i \simeq \mathrm{id}$, reduces right adjointness of $i$ to $C(i_X) = i_{C(X)}$ in $\mathrm{Ho}_W^{\mathcal L}$ (pp. `98–99`), and proves it in the Quillen case ($i_X \in \mathrm{Cof}_0$, p. `100`).
- **Scans `156–159` (MS pp. `101–104`, sheets `155–158`):** Begins the functorial Cartan-Serre path-object approach ($X \xrightarrow{\alpha_X} \mathrm{Ch}(X) \xrightarrow{p_X} X\times X$, `Hyp 2`, `Hyp 3`, `Hyp 4`), constructs $C_S(X)$ by pullback from $\mathrm{Ch}(S)$ (pp. `101–103`), reduces $C(i_X) = i_{C(X)}$ in $(\mathcal M_{/S})(W_S^{\mathcal L})^{-1}$ to $(\underline{\mathrm{Fib}}\,S)W_S^{-1}$, and opens the functor-of-points path language $\mathrm{Ch}(X)(T)$ on p. `104`.
