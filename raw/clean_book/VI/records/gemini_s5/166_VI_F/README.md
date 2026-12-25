# Task `166_VI_F` Return Summary

## Method
All 12 handwritten pages of *Les Dérivateurs* (`157-5`, scans `505`--`512` and `565`--`568`; 292 FR lines and 292 EN lines; all 12 pages with distinct English prose) listed in `ITEMS.tsv` were visually inspected line by line from 4 overlapping full-resolution horizontal strips per page (240 DPI), with every doubtful locus re-checked on 500--1000 DPI crops, without OCR. Every discrepancy and resolved uncertainty was verified on tight enlarged JPEG closeups (`<= 680` px on the longer side) saved in `out/closeups/` (`EXTRA-VI-C166001.jpg`--`EXTRA-VI-C166118.jpg`), and all 118 closeups were visually inspected via contact sheets for framing. Exact 1:1 line counts, `$` parity, and unescaped brace balance are preserved on all 12 modified FR and 12 modified EN pages.

## Counts
- Pages read: 12 / 12 (`FULL_READ.tsv`: 12 rows, all `read = yes`)
- Modified pages: 12 FR, 12 EN
- `EXTRA.tsv` rows: 118 (107 `high`, 11 `medium`, 0 `low`)
- Closeups in `out/closeups/`: 118 JPEGs (1:1 bijection with `EXTRA.tsv`, max longest side `680` px)
- `CHANGES_FR.tsv` rows: 118
- `CHANGES_EN.tsv` rows: 119 (118 direct 1:1 mirrors plus 1 synchronized follow-up on `scan565` L9 removing the duplicate `do they` produced by the base FR L8 misreading `est-ce que ces`)
- `READING_FLAGS.tsv` rows: 20 (`his slip`: 20 `sure`)
- `CHECK_EVENTS.tsv` rows: 12 (`who = CODEX_LOCAL:166_VI_F`)
- Remaining `\unsure{...}` in FR / EN: 17 / 17 (down from 131 / 131 in base)
- Settled `\illegible{checked: ...}` in FR / EN: 8 / 8 (the 1 base `\illegible{1}` on `scan510` L3 plus 7 densely hatched/blackened cancelled spans; 0 bare `\illegible{...}` remaining; French descriptions in FR, English descriptions in EN)

## Key Substantive Findings
- `157-5_scan505.tex` L3, L5, L7, L9, L17: Resolved `\deleted{$x$ dans $\mathcal E_{1\pi_0}$,}`, corrected `H(\deleted{x_0}\xi,x_1)` to `H(\overtyped{x_0}{\xi},x_1)`, settled blackened subscript after `\mathcal E_1`, resolved `tt`, `cofinal`, `grde`, `\deleted{l'exist}`, `il f et s.`, and `Et`; flagged authorial slips `\varphi(j)` (with `i\in\operatorname{Ob}I[i_0]`) and masculine `cofinal`.
- `157-5_scan506.tex` L3, L8, L10, L14: Corrected `\ArchiveWord{$=$s}{mêmes}` (`same ones`) to `\ArchiveWord{$\overline{\mathrm m}$s}{membres}` (`sides` of equation `(*)`), restored authorial ink `que les $x_i$ sont dans $\mathcal E_1$,` (flagging `$x_i$` for `$y_i$`), removed spurious comma inside `\inserted{les $y_i$ sont dans $\mathcal E_0$}`, resolved `ou`, `grd`, `\deleted{$I\longrightarrow\mathcal E$ se factorise}`, `\deleted{par}`, `quitte,`, and `s'écrit,`; flagged authorial slip `les $y_i$ sont dans $\mathcal E_0$,` on L10.
- `157-5_scan507.tex` L12, L14, L16, L18, L20, L22: Recovered dropped subscripts in `H(x_0,x_1)` (L18) and `\varprojlim_I H(x_{0i})` (L20); rescued completely misread L22 `\unsure{voir|venir|réussir} à \unsure{prouver|priori}` -> `voir séparément`; corrected `\deleted{D}Comme` -> `\overtyped{D}{C}omme`; resolved `(car`, `à`, `achève de`; settled two densely hatched deletions; flagged authorial slips `$x$` (L3), missing `^\circ` in `:\mathcal E_0\longrightarrow\mathrm{Ens}` (L14), and `$H(x)$` (L18).
- `157-5_scan508.tex` L4, L6, L8, L10, L12, L14, L16, L20: Recovered dropped subscript `0` in `\mathrm{Hom}_{\mathcal{E}}(x_0,x_1)` (L10) and `H(x_0,x_1)` (L20); corrected `$\deleted{\unsure{\mathcal{E}|\xi}}\pi$` -> `$\overtyped{\mathcal{E}}{\pi}$`; resolved `hypothèse`, `satisfont`, `achève`, `4.14.24`, `$\mathcal{E}_0$,`, `la`, `recollement`, `accessibles`, both `cardinal` (ruling out `ordinal`), `à`, `tt`, `satisfassent`, `itou`, and `et`; narrowed clipped bottom word to `\unsure{itou|aussi}`.
- `157-5_scan509.tex` L3, L6, L11, L16, L21: Corrected `donc, en vertu du 2°)` to `donc (en vertu du 2°)` (flagging the unclosed opening parenthesis), resolved `donc`, `\mathcal{E}_\pi`, `\mathrm{def}`, `\deleted{$\mathcal{E}_0$}`, `on a`, `généralisation`, and `4.14.17`; settled blackened subscript on `\pi`; flagged authorial slip `$\operatorname{Ob}\mathcal{E}_{\pi_0}$` (for `$\mathcal{E}_{0\pi_0}$`).
- `157-5_scan510.tex` L3, L5, L9, L14, L16, L20: Recovered dropped subscript `0` in `\mathrm{Hom}_{\lambda}(x_0,x_1)` (L9); settled bare `\deleted{\illegible{1}}` on L3; corrected overwrites `\mathcal{E}_{\overtyped{s}{t}}` (L14, L16), `x_{\overtyped{0}{1}}`, and `\overtyped{est}{soit}` (EN `\overtyped{is}{be}`); resolved `l'hypothèse (H)`, `catégorie fibre`, `4.14.18`, and `\inserted{en forme}`; narrowed `\unsure{deux|des|tout}` -> `\unsure{tout|des}`.
- `157-5_scan511.tex` L3, L5, L33: Resolved `4.\deleted{4}14.17,`, `simple.`, `catégories`, and diagram `\deleted{i_{\lambda}}`; flagged authorial slip `\Pi'=\prod_{s\in\operatorname{Ob}C}\mathcal{E}_s` on L5.
- `157-5_scan512.tex` L3, L6, L7, L10, L16: Corrected `(\deleted{\unsure{x}}X,u)` -> `(\overtyped{x}{X},u)` and `$\deleted{\unsure{J}}\Pi$` -> `$\overtyped{\unsure{J}}{\Pi}$`; resolved `désigne`, `constructible`, `hypothèse`, `sorital`, and `composés`; reordered `\unsure{D'où|On a}` and narrowed `\unsure{\hookrightarrow|\longrightarrow}`; flagged authorial slips `F(x)\longrightarrow G(x)` (L7) and doubled `est ... est` (L10).
- `157-5_scan565.tex` L5--6, L8--9, L10, L12, L16, L21, L24--26: Rescued misread L8 `est-ce que ces` -> `alors ces` (fixing doubled `do ... do they` across EN L8--9); corrected overwrites `\overtyped{\mathcal E}{C}` (L10, L16) and `\overtyped{M}{\mathcal E}` (L25); resolved `précédentes`, `Sa`, `idiot`, `satisfaisant,`, `tout`, and `les foncteurs`; flagged 4 authorial slips (`du précédentes`, `Sa`, `satisfaisant,`, `les foncteurs ... est`).
- `157-5_scan566.tex` L2, L11, L13, L24, L26: Corrected `\mspage{47\overtyped{7}{6} bis}`; resolved `\deleted{opérations}\inserted{paratopos}`, `$\underline T$`, and `\deleted{catég}`; flagged authorial slip `$\mathcal E\times_C M\longrightarrow\mathcal E$` (for `\longrightarrow M`) on L11.
- `157-5_scan567.tex` L6--8, L22--23, L26, L28--30: Corrected `\unsure{une} \deleted{catégorie,}` -> `\deleted{une catégorie,}`, `\overtyped{du}{de}`, `\overtyped{M}{N}`, and rescued L30 `\unsure{ensemble}` -> `engendrée par` alongside `$f_!M'$` and `$\bet<local> F(M)\longrightarrow\mathcal F(N)$`; removed spurious dot in `$M_z\unsure{.}$`; resolved `\deleted{ouverte est}`, `\inserted{$\underline T$}`, `\deleted{$C$}`, `\deleted{$N$ une sous}`, `\mathcal F(N)\longrightarrow\mathcal F(M)`, `l'ens.`, and `\deleted{parties}`; settled obliterated L30 continuation; flagged authorial slips `f^{-1}(M')` (L26) and `f(\operatorname{Ob}M)` (L30).
- `157-5_scan568.tex` L3, L6--7, L10, L12, L17, L20--21, L23: Corrected `4.1\overtyped{5}{6}.7.` and `$\overtyped{\underline S}{\operatorname{Ob}}\underline S$`; resolved `Soient`, `\inserted{infini}`, `card`, `grd devant tt`, `inversement`, and `dans \inserted{$M$}`; settled 2 densely hatched deletions on L17; flagged authorial dangling reference `$\geq\pi_0$` on L23 after `\pi_0` was deleted on L7.

## Breakdown by page
- `157-5_scan505.tex`: 9 EXTRA (`EXTRA-VI-C166001`--`EXTRA-VI-C166009`), 2 flags (L9; L9)
- `157-5_scan506.tex`: 10 EXTRA (`EXTRA-VI-C166010`--`EXTRA-VI-C166019`), 2 flags (L8; L10)
- `157-5_scan507.tex`: 9 EXTRA (`EXTRA-VI-C166020`--`EXTRA-VI-C166028`), 3 flags (L3; L14; L18)
- `157-5_scan508.tex`: 21 EXTRA (`EXTRA-VI-C166029`--`EXTRA-VI-C166049`), 0 flags
- `157-5_scan509.tex`: 9 EXTRA (`EXTRA-VI-C166050`--`EXTRA-VI-C166058`), 2 flags (L11; L16)
- `157-5_scan510.tex`: 10 EXTRA (`EXTRA-VI-C166059`--`EXTRA-VI-C166068`), 0 flags
- `157-5_scan511.tex`: 4 EXTRA (`EXTRA-VI-C166069`--`EXTRA-VI-C166072`), 1 flag (L5)
- `157-5_scan512.tex`: 9 EXTRA (`EXTRA-VI-C166073`--`EXTRA-VI-C166081`), 2 flags (L7; L10)
- `157-5_scan565.tex`: 10 EXTRA (`EXTRA-VI-C166082`--`EXTRA-VI-C166091`), 4 flags (L5; L12; L21; L26)
- `157-5_scan566.tex`: 4 EXTRA (`EXTRA-VI-C166092`--`EXTRA-VI-C166095`), 1 flag (L11)
- `157-5_scan567.tex`: 13 EXTRA (`EXTRA-VI-C166096`--`EXTRA-VI-C166108`), 2 flags (L26; L30)
- `157-5_scan568.tex`: 10 EXTRA (`EXTRA-VI-C166109`--`EXTRA-VI-C166118`), 1 flag (L23)
