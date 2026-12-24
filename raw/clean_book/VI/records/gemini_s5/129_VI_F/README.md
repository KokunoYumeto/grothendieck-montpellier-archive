# Task 129_VI_F — Book VI Full-Read Verification (cotes 134-8/70–73, 135/36, 157-1/22–26 & 32–33)

## Summary
- **Scope:** 12 French-manuscript pages spanning three cotes (565 lines total):
  - `134-8`: scans 70–73 (`134-8_scan070.tex`–`134-8_scan073.tex`, MS pp. 69–72, 255 lines; handwritten scratch notes on reverse/front of computer fanfold sheets; `134-8_scan071` switches mid-page to English).
  - `135`: scan 36 (`135_scan036.tex`, archive sheet 35, 132 lines; dense sheet of homotopy-cartesian / fiber-sequence diagrams and axioms).
  - `157-1` (*Les Dérivateurs*): scans 22–26 and 32–33 (`157-1_scan022.tex`–`157-1_scan026.tex`, `157-1_scan032.tex`–`157-1_scan033.tex`, MS pp. 19–21, 23–24, 30–31, 178 lines).
- **Method:** Each full-resolution Montpellier scan was sliced into 4 overlapping horizontal strips (6 strips for tall scan `135_scan036`, plus 90° clockwise rotated reading strips for the rotated blocks on `134-8_scan073`) and verified line by line against both `base_pages/fr/` and `base_pages/en/`. Every discrepancy, resolved `\unsure`, decoded cancellation, overtype, diagram fix, and settled `\illegible{checked: ...}` was verified on a tight enlarged closeup (`<= 680` px on its longer side) saved to `out/closeups/EXTRA-VI-C129NNN.jpg` and visually inspected.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/` and `out/pages/en/`, preserving exact 1:1 line counts and brace balance).
  - `EXTRA.tsv` rows: **97** (`high`: 85, `medium`: 12, `low`: 0).
  - `CHANGES_FR.tsv` rows: **97**; `CHANGES_EN.tsv` rows: **97**.
  - `READING_FLAGS.tsv` rows: **10** (all `his slip`, preserved verbatim in the diplomatic transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:129_VI_F`).
  - Doubt marks resolved: **79 / 79** base `\unsure` tags resolved (`0` remaining); **8** newly settled `\illegible{checked: ...}` entries (plus **1** retained pre-checked entry on `157-1_scan026` L19 = **9** total, French in `pages/fr/` and English in `pages/en/`).

## Per-Page Breakdown
| Cote | Scan | Page | EXTRA | High / Med | Authorial Slips | Key Verified Changes |
|---|---|---|---:|---:|---:|---|
| 134-8 | 70 | `134-8_scan070.tex` | 2 | 2 / 0 | 0 | Decoded `\deleted{$\mathcal M$}` (L21); removed spurious `_\bullet` on `L` in `\deleted{$R\operatorname{Hom}^{\bullet}(L,F^\bullet)$}` (L31). |
| 134-8 | 71 | `134-8_scan071.tex` | 8 | 6 / 2 | 2 | `\overtyped{R}{\Gamma}_{\mathcal M'}` (L11); removed spurious comma (L14) and extra `)` in `u(F^\bullet))` (L19); dashes -> `\longrightarrow` (L31, L36); settled margin `\illegible` (L34); `\deleted{then}` (L41); `f^*(F)^a` (L44). Slips: `u(F)` for `u(C)` (L14), reversed arrow (L36). |
| 134-8 | 72 | `134-8_scan072.tex` | 2 | 2 / 0 | 0 | `\kappa` -> `k` (L3); `\mathbb Z^{(f^*(b))}\qquad\mathbb Z^{(b)}` restoring exponent parentheses and removing spurious comma (L43). |
| 134-8 | 73 | `134-8_scan073.tex` | 22 | 22 / 0 | 0 | Decoded `\deleted{$\mathcal M$}` (L2), `\deleted{$y\longrightarrow k_N^*k_{M!}$}` (L3), `f_*()` (L7), `\deleted{\xi\longrightarrow}` (L12), `f_!(y)` (L19), `f^!f_*z` (L28); reconstructed rotated `Hom(x, X\otimes\xi` line removing phantom `\unsure{dans}`, `\deleted{\mathrm{Ab}}`, `\deleted{X}` (L32, L39–42); resolved 6× `ROOM 6` (L64–69); `\kappa` -> `k` (L76–98). |
| 135 | 36 | `135_scan036.tex` | 24 | 21 / 3 | 2 | Fixed L11 arrowheads; `\Omega\Gamma f` & `\overtyped{\Omega}{\Gamma}f` (L33–34); resolved all prose `\unsure` (`et`, `sans cela`, `d)`, `néc.`, `endom`, `pv=v, qv=v`, `fibré`, `objet nul`, `sont à valeurs dans`, `\deleted{Hom}`); `\nwarrow` (L62); `\deleted{X}` (L72); `\exists D` replacing false `\deleted{D}D` (L75); three `\overtyped{\Omega Y}{Z}` replacing false cancellations (L89–90); `\Gamma_\omega f`, `\deleted{A_X}g_X` (L99, L101); `=` -> `\simeq` (L131). Slips: `pv=v, qv=v` (L55), missing `est` (L129). |
| 157-1 | 22 | `157-1_scan022.tex` | 9 | 6 / 3 | 0 | Decoded `\deleted{\underline{\mathrm{Hom}}}` (L8), `\deleted{déduite de}` (L10), `\deleted{g}` (L12); resolved `pour`, `itou`, `ces`, `annotations`, `nouvel`, settled false-start `\illegible` before `plus` (L24). |
| 157-1 | 23 | `157-1_scan023.tex` | 5 | 4 / 1 | 1 | `\deleted{tout}` & `\overtyped{I}{J}` (L16); `\deleted{\mathrm{id}_I\times f}` (L18); `des` (L20); `\bar f^*_{\deleted{*}}` (L23). Slip: `I\times J'` for `I'\times J` (L18). |
| 157-1 | 24 | `157-1_scan024.tex` | 4 | 3 / 1 | 1 | Settled solid-bar deletion `\illegible` and resolved `une contr.` (L10); `\deleted{tout}` (L14); `les` (L19). Slip: `$J_*$` for `$g_*$` (L23). |
| 157-1 | 25 | `157-1_scan025.tex` | 6 | 6 / 0 | 0 | `des` -> `de` and `du` (L10); `59` and `Ainsi` (L15); settled `E.../O` deletion `\illegible` (L17); `\deleted{par}` (L22). |
| 157-1 | 26 | `157-1_scan026.tex` | 7 | 6 / 1 | 1 | `dualmt` (L4); fixed `F_*G_1^*G_{!}` -> `F_*G^*G_!` (L25); settled post-`G^*G_!` deletion `\illegible`, `l\overtyped{'}{a} \deleted{exacti}`, `\overtyped{g}{d}roite`, `de`, `\deleted{$\mathbb D_I\longrightarrow$}` (L27). Slip: mismatched `]` in `$F'^*(G'_!F_*]$` (L27). |
| 157-1 | 32 | `157-1_scan032.tex` | 2 | 2 / 0 | 1 | Decoded `\deleted{=I\times_J J_{/j_0}}` (L12) and `I'_{\deleted{/j_0}}` (L22). Slip: `foncteur` for `morphisme de foncteurs` (L14). |
| 157-1 | 33 | `157-1_scan033.tex` | 6 | 5 / 1 | 2 | Settled deletions on L4, L11, L19; resolved `termes` (L4), `\deleted{peut}` (L15); fixed `f^*\deleted{\unsure{_*}}` -> `f^*_{\deleted{*}}` (L31). Slips: `adj. à g.` for `adj. à d.` (L9), `\gamma*q^*` for `\gamma_* *q^*` (L26). |
