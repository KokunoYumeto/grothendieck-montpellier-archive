# Task 133_VI_F — Book VI Full-Read Verification (cote 157-2, scans 61–62, 103–112)

## Summary
- **Scope:** 12 handwritten French manuscript pages from *Les Dérivateurs* (cote `157-2`: scans `61–62`, `103–112`; MS pp. `5–6`, `47`, `49–57` [there is no MS p. `48`]; archive sheets `60–61`, `102–111`; 413 lines total). Note that `157-2_scan110.tex` and `157-2_scan111.tex` already included the Edition-7 `\sigma -> \gamma` corrections in the base text; every line of all 12 scans was verified fresh.
- **Method:** Each full-resolution Montpellier scan (`~1681 x 2360` px) was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/157-2/` (diplomatic French) and `base_pages/en/157-2/` (English translation). Every base `\unsure` tag, `\illegible` span, cancellation, overwrite, false deletion, underline artifact, arrow error, margin-note collision, and word discrepancy was inspected on an enlarged tight closeup (`<= 680` px on its longer side, rotated upright for slanted marginalia) saved to `out/closeups/`. Every scan-verified change was propagated faithfully into English in `out/pages/en/157-2/` without overwriting existing English prose with French and preserving exact 1:1 line counts, `$` parity, and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/157-2/` and `out/pages/en/157-2/`).
  - `EXTRA.tsv` rows: **96** (`high`: 83, `medium`: 13, `low`: 0).
  - `CHANGES_FR.tsv` rows: **96**; `CHANGES_EN.tsv` rows: **93** (3 FR-only edits — omitted `de` in `C133015`, single-letter overwrite `\overtyped{é}{f}` in `C133060`, and capitalization overwrite `\overtyped{P}{p}` in `C133077` — have no corresponding English prose change).
  - `READING_FLAGS.tsv` rows: **19** (all `his slip`, preserved verbatim in the diplomatic French transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:133_VI_F`).
  - Doubt marks: **81 / 81** base `\unsure` tags resolved (**0** remaining `\unsure` tags); **3 / 3** base `\illegible` tags verified (`2` pre-settled `\illegible{checked: ...}` tags on `scan062` L10 and `scan108` L22 confirmed and retained, `1` unchecked `\illegible{1}` on `scan109` L17 settled); **11** new settled `\illegible{checked: ...}` items (**13** total settled `\illegible{checked: ...}` items, all with French descriptions in `pages/fr/` and English equivalents in `pages/en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | Sheet | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---:|---|---|
| `157-2_scan061.tex` | 61 | 5 | 60 | 39 | 11 (`EXTRA-VI-C133001`..`EXTRA-VI-C133011`) | 0 (—) |
| `157-2_scan062.tex` | 62 | 6 | 61 | 33 | 10 (`EXTRA-VI-C133012`..`EXTRA-VI-C133021`) | 2 (L13, L16) |
| `157-2_scan103.tex` | 103 | 47 | 102 | 23 | 10 (`EXTRA-VI-C133022`..`EXTRA-VI-C133031`) | 1 (L22) |
| `157-2_scan104.tex` | 104 | 49 | 103 | 23 | 10 (`EXTRA-VI-C133032`..`EXTRA-VI-C133041`) | 0 (—) |
| `157-2_scan105.tex` | 105 | 50 | 104 | 35 | 3 (`EXTRA-VI-C133042`..`EXTRA-VI-C133044`) | 1 (L13) |
| `157-2_scan106.tex` | 106 | 51 | 105 | 41 | 11 (`EXTRA-VI-C133045`..`EXTRA-VI-C133055`) | 1 (L10) |
| `157-2_scan107.tex` | 107 | 52 | 106 | 25 | 5 (`EXTRA-VI-C133056`..`EXTRA-VI-C133060`) | 4 (L13, L19, L24 x2) |
| `157-2_scan108.tex` | 108 | 53 | 107 | 39 | 12 (`EXTRA-VI-C133061`..`EXTRA-VI-C133072`) | 3 (L7 x2, L16) |
| `157-2_scan109.tex` | 109 | 54 | 108 | 36 | 8 (`EXTRA-VI-C133073`..`EXTRA-VI-C133080`) | 2 (L28, L34) |
| `157-2_scan110.tex` | 110 | 55 | 109 | 41 | 7 (`EXTRA-VI-C133081`..`EXTRA-VI-C133087`) | 3 (L7, L16, L28) |
| `157-2_scan111.tex` | 111 | 56 | 110 | 31 | 6 (`EXTRA-VI-C133088`..`EXTRA-VI-C133093`) | 2 (L10, L25) |
| `157-2_scan112.tex` | 112 | 57 | 111 | 47 | 3 (`EXTRA-VI-C133094`..`EXTRA-VI-C133096`) | 0 (—) |

## Codicological Note
- **Scans `61–62` (MS pp. `5–6`, sheets `60–61`):** Scan `61` introduces the 13-category diagram of categories over $S$ (originally `9` categories before Grothendieck added the 4 locally constant subcategories and overwrote `9 -> 13` on L17, moving `Liss` and `Prop` down from row 3 to row 4; on p. `5` he subsequently revised the subscript `0 -> W` on the 4 upper categories while p. `6` L10 and pp. `47–57` keep subscript `0`). Scan `62` defines those 4 subcategories (`Fibsc_0`, `Fib_0`, `Cofibsc_0`, `Cofib_0`) via base-change/cobase-change $\mathrm{Hot}$-equivalences and factorization through $\Pi S^\circ$.
- **Scans `103–106` (MS pp. `47`, `49–51`, sheets `102–105`):** Scan `103` summarizes how coarse, left fine, and right fine $W$-equivalences behave on the 13 categories of the diagram. Scan `104` skips MS p. `48` (Grothendieck overwrote `48 -> 49` and added `NB il n'y a pas de page 48`) and lists the three localized categories $\mathrm{HOT}^{\mathrm{lc}}_W(S)$ (`1°`), $\mathrm{HOT}_W(S)$ (`2°`), and on scan `105` $\mathrm{HOT}_W(S^o)$ (`2'°`). Across scans `105–106`, Grothendieck initially wrote an outer opposite superscript `^o` on four duality isomorphisms (`scan105` L24, `scan106` L7, L13, L24) and cancelled all four once he saw $X \mapsto X^o$ is covariant on 1-morphisms (leaving only `scan105` L13 uncancelled). Scan `106` defines the canonical functors $i,j$ out of $\mathrm{HOT}^{\mathrm{lc}}_W(S)$ via $\Phi_0, \Psi_0$.
- **Scans `107–112` (MS pp. `52–57`, sheets `106–111`):** Beginning the proof of the localization equivalences for coarse $W$-equivalence (`①`), scan `107` notes the obstacle for $p,q$, scan `108` isolates the split-fibration square (with three slanted marginal annotations later simplifying the argument directly via $\underline{\mathrm{Fibhot}}\,S$), scan `109` cancels a commutation-arrow square in favor of base change of $\Phi(X)$ and constructs $\mathrm{id} \to p\varphi, p_0\varphi_0$, scans `110–111` construct the retraction $\gamma_X : \Phi(X) \to X$ fiber by fiber (then generalize $p,\varphi \to \pi,\Phi$ in an adjunction formula on p. `56`), and scan `112` summarizes the three diagrams and ten functorial homomorphisms reducing by symmetry to the two pairs $(r,C)$ and $(\lambda,\Phi)$.
