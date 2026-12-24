# Task 131_VI_F — Book VI Full-Read Verification (cotes 157-1 & 157-2: scans 157-1/241–245, 256–260, 271 & 157-2/2)

## Summary
- **Scope:** 12 manuscript/archival pages from *Les Dérivateurs* spanning **two cotes**:
  - `157-1`: scans `241–245`, `256–260`, `271` (MS pp. `96`, circled `98` [two draft sheets + blank letterhead verso], `99`, `9–12`, cover sheet `IV`, `83`; archive sheets `241–245`, `256–260`, `271`; 579 lines).
  - `157-2`: scan `2` (section cover sheet `V`, *Catégories de Chemins et localisation*; archive sheet `1`; 7 lines).
  - Combined total: **12 pages**, **586 lines**.
- **Method:** Each full-resolution Montpellier scan (`1682–1694 x 2358–2366` px for manuscript sheets; `1539–1542 x 2236–2240` px for tractor-feed printout cover sheets) was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/` (diplomatic French) and `base_pages/en/` (English translation). Every base `\unsure` tag, `\illegible` span, deletion, overwrite, Greek-letter misreading, false deletion, phantom glyph, and word discrepancy was inspected on an enlarged tight closeup (`<= 680` px on its longer side) saved to `out/closeups/EXTRA-VI-C131NNN.jpg`. Every scan-verified change was propagated faithfully into English in `out/pages/en/` without overwriting existing English prose with French and preserving exact 1:1 line counts, `$` parity, and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (`10` pages modified in both `out/pages/fr/157-1/` and `out/pages/en/157-1/`; `2` pages verified clean with `0` edits: `157-1_scan244.tex` and `157-2_scan002.tex`).
  - `EXTRA.tsv` rows: **70** (`high`: 59, `medium`: 11, `low`: 0).
  - `CHANGES_FR.tsv` rows: **70**; `CHANGES_EN.tsv` rows: **69** (`1` FR-only authorial orthography fix: `EXTRA-VI-C131058` `topos` -> `topis` on `157-1_scan259.tex` L14 leaves English `expositions` unchanged).
  - `READING_FLAGS.tsv` rows: **14** (all `his slip`, `sure`, preserved verbatim in the diplomatic French transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:131_VI_F`).
  - Doubt marks: **57 / 57** base `\unsure` tags resolved (`0` remaining in FR and EN); **4 / 4** base `\illegible` spans checked (2 spurious `double boucle` tags resolved/removed, 2 bare `\illegible{1}` spans replaced with checked descriptions); **14** total settled `\illegible{checked: ...}` tags in FR (all in French) and **14** matching tags in EN (all in English).

## Per-Page Breakdown

| Cote | Page | Scan | MS p. | Sheet | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---|---:|---|---:|---:|---|---|
| `157-1` | `157-1_scan241.tex` | 241 | 96 | 241 | 23 | 5 (`EXTRA-VI-C131001`..`EXTRA-VI-C131005`) | 0 (—) |
| `157-1` | `157-1_scan242.tex` | 242 | 98 (circled) | 242 | 135 | 10 (`EXTRA-VI-C131006`..`EXTRA-VI-C131015`) | 2 (L48, L88) |
| `157-1` | `157-1_scan243.tex` | 243 | 98 (circled) | 243 | 65 | 7 (`EXTRA-VI-C131016`..`EXTRA-VI-C131022`) | 3 (L14, L20, L60) |
| `157-1` | `157-1_scan244.tex` | 244 | — (verso) | 244 | 22 | 0 (verified clean) | 0 (—) |
| `157-1` | `157-1_scan245.tex` | 245 | 99 | 245 | 70 | 3 (`EXTRA-VI-C131023`..`EXTRA-VI-C131025`) | 4 (L9, L11, L16, L20) |
| `157-1` | `157-1_scan256.tex` | 256 | 9 | 256 | 49 | 7 (`EXTRA-VI-C131026`..`EXTRA-VI-C131032`) | 0 (—) |
| `157-1` | `157-1_scan257.tex` | 257 | 10 | 257 | 37 | 9 (`EXTRA-VI-C131033`..`EXTRA-VI-C131041`) | 0 (—) |
| `157-1` | `157-1_scan258.tex` | 258 | 11 | 258 | 50 | 14 (`EXTRA-VI-C131042`..`EXTRA-VI-C131055`) | 1 (L31) |
| `157-1` | `157-1_scan259.tex` | 259 | 12 | 259 | 36 | 10 (`EXTRA-VI-C131056`..`EXTRA-VI-C131065`) | 4 (L14, L23, L36 x2) |
| `157-1` | `157-1_scan260.tex` | 260 | IV (cover) | 260 | 71 | 3 (`EXTRA-VI-C131066`..`EXTRA-VI-C131068`) | 0 (—) |
| `157-1` | `157-1_scan271.tex` | 271 | 83 | 271 | 21 | 2 (`EXTRA-VI-C131069`..`EXTRA-VI-C131070`) | 0 (—) |
| `157-2` | `157-2_scan002.tex` | 2 | V (cover) | 1 | 7 | 0 (verified clean) | 0 (—) |

## Codicological Note
- **`157-1`, scans `241–245` (MS pp. `96`, circled `98` [two draft sheets + blank verso], `99`):** Scan `241` (MS p. `96`) completes remark `2)` on §7.4 (colocalizations with initial objects, étale and discrete cases). Scans `242`, `243`, and `245` are implication charts comparing the six classes of small categories (*cofiltrante*, *loc. cofiltrante*, *ps-cofiltrante 0-connexe*, *tot. 0-connexe*, *irréductible*, *pseudo-cofiltrante*) with separating counterexamples ($B_G$, $\triangle$, $0\rightrightarrows 1$, $\varepsilon=\bullet\,\bullet$, $B_G\amalg e$) and their duals on p. `99`. Scans `242`, `244`, and `245` reuse inverted scrap letterhead of the *Inspection Académique de Vaucluse* (Avignon); scan `244` is the blank letterhead verso of scan `243`.
- **`157-1`, scans `256–259` (MS pp. `9–12`):** Four consecutive pages developing the external hom $\mathrm{hom\,ext}(M,N)$ and $\mathrm{Hot}_0$-action ($\xi, \eta \in \mathrm{Hot}_0$), heuristic verification of formulas `(13)`, specialization `(14)` to $\Sigma/\Omega$ for $\eta = S^1$, and the abelian derived-category example $\mathrm{Der}(A)$ with $\xi_{\mathrm{ab}} = H_\bullet(\xi) \in D(\mathrm{Ab})$, formulas `(15)`–`(16)`, and $\mathrm{homext}(M,N) \simeq \tau_{\leq 0}\mathbb R\mathrm{Hom}_k(M,N)$.
- **`157-1`, scan `260` (cover sheet `IV`, sheet `260`) & scan `271` (MS p. `83`, sheet `271`):** Scan `260` is the section IV cover sheet (*diagrammes substantiels*, `IV`) written on the reverse of a 32-line tractor-feed `GUTS OUTPUT FOR PREDONT DELIVER AT 0000 - UPDATE AREA` printout showing through in mirror image. Scan `271` (MS p. `83`) treats fleshing out skeletal adjunction arrows $f^*(G)\to F$ and $G\to f_*F$ by reduction to open/closed immersions via $\varphi : K(f) \to \mathbb\Delta_1$.
- **`157-2`, scan `2` (cover sheet `V`, archive sheet `1`):** Opening section cover sheet of cote `157-2` (*Catégories de Chemins et localisation*, `V`), written on the reverse of a CNUSC tractor-feed printout (`23 NOV 82` visible in faint mirror show-through).
