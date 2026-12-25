# Task `167_VI_F` Return Summary

## Method
All 12 handwritten pages of *Les Dérivateurs* (`157-5`, scans `569`, `575`--`584`, `610`; 258 FR lines and 258 EN lines, all 12 pages having distinct EN prose) listed in `ITEMS.tsv` were visually inspected line by line from 4 overlapping full-resolution horizontal strips (240 DPI) per page, with 450--1000 DPI zoom crops for every uncertainty, overwrite, cancellation, and potential discrepancy. All four slanted marginal notes (`scan575` L20, `scan576` L8, `scan577` L6, `scan579` L16) were rotated upright before reading. Every edit in `EXTRA.tsv` has a corresponding tight enlarged closeup JPEG (`<= 680` px on the longer side) in `out/closeups/` (`EXTRA-VI-C167001.jpg`--`EXTRA-VI-C167082.jpg`), visually checked via contact sheets for framing and legibility. Exact 1:1 line counts, `$` parity, and unescaped brace balance are preserved on all 12 modified FR and 12 modified EN pages.

## Counts
- Pages read: 12 / 12 (`FULL_READ.tsv`: 12 rows, all `read = yes`)
- Modified pages: 12 FR, 12 EN
- `EXTRA.tsv` rows: 82 (78 `high`, 4 `medium`, 0 `low`)
- Closeups in `out/closeups/`: 82 JPEGs (1:1 bijection with `EXTRA.tsv`, all `<= 680` px)
- `CHANGES_FR.tsv` rows: 82
- `CHANGES_EN.tsv` rows: 79 (3 FR-only refinements where EN is already exact: `scan575` L7 `d'éléments -> d'élément`, `scan575` L21 `même en -> même dans`, `scan580` L5 `gde -> grde`)
- `READING_FLAGS.tsv` rows: 14 (all `his slip`, all `sure`)
- `CHECK_EVENTS.tsv` rows: 12 (`who = CODEX_LOCAL:167_VI_F`)
- Remaining `\unsure{...}` in FR / EN: 8 / 8 (down from 65 / 65 in base)
- Settled `\illegible{checked: ...}` in FR / EN: 15 / 15 (0 bare `\illegible` anywhere; French descriptions in FR, English descriptions in EN)

## Key Substantive Findings
- `157-5_scan569.tex` L7, L13, L15, L23, L26: Corrected `\deleted{\unsure{un des indices qui}}\inserted{tel que}` -> `\deleted{un objet \unsure{tel}} \inserted{tel} que`, resolved `Soit`, `\deleted{On a}`, `\inserted{(ess. surjectif)}`, `qed.`, and settled densely hatched subscript on L15.
- `157-5_scan575.tex` L5, L7, L10, L13, L17, L21: Resolved `dans`, `str.`, `\deleted{Même en}`; fixed `même en` -> `même dans` (L21), `d'éléments` -> `d'élément` (L7, flagged as `his slip`), and unstruck `des tous` (L13, removing broken EN `of\deleted{\unsure{s}}` and flagging `his slip`); narrowed `\unsure{suite|même|mê}` -> `\unsure{même|suite}`; settled two densely hatched deletions (L7, L10); verified upright rotated margin note on L20.
- `157-5_scan576.tex` L9, L11: Resolved `tt`, singular `vide`, and `(dans l'appendice)`; verified upright rotated margin note on L8.
- `157-5_scan577.tex` L6, L8, L10, L12, L24: Rotated margin note resolves to `coroll.`, `contenus`, `séparé.`; resolved `il f et s.`, `$L_\pi$-stable`, `\inserted{aussitôt du}`, and corrected `\unsure{désigné|requis}` -> `indiqué` (L12); corrected baseline `\underline S(\pi)` (L12, L24); flagged two authorial slips on L10 (masculine `il est` for feminine `$\underline S$`, and uncancelled `du` before `\inserted{aussitôt du}`).
- `157-5_scan578.tex` L5, L7, L11, L17, L23: Restored two major misread deletions -- L5 `\deleted{\unsure{fermées}} \deleted{\unsure{et|de}}` -> `\overtyped{fermées}{ouvertes} et` and L7 `\deleted{fermée}` -> `fermée` (the horizontal stroke is the `f` crossbar); resolved `Soient`, `catégorie`, `\deleted{tout}`, `\deleted{l'image d'une}`, and `fermée` (L23); corrected baseline `\underline S(\pi)` (L11); settled densely overwritten L17 word; flagged authorial slip `${}_a M$` (for `${}_\xi M$`) on L23.
- `157-5_scan579.tex` L11, L13, L16, L18, L26, L30, L32: Rotated margin note adds parentheses `$M=(k\text{-algèbres})$` (L16); marked struck end-of-line `$\deleted{x}$` (L18); corrected baseline `\underline S(\pi)` (L30, L32); settled three densely hatched/obscured deletions (L11, L13, L26); flagged un-underlined `$T$` on L5 and L7.
- `157-5_scan580.tex` L5, L9, L11, L15: Corrected wrong functor symbol `$\psi$` -> `$\varphi$` (L5, matching Lemma 4.16.7.11 on scan 579); corrected `gde` -> `grde` (L5); corrected L15 `\deleted{\unsure{de}} \unsure{ceci|ces|ça} \unsure{implique|impliquent}` -> `\deleted{\illegible{checked: 1 mot court biffé}} $(\alpha)$ implique`; removed spurious `\inserted{...}` around framed inline `$(\alpha)\ x\simeq\varinjlim_{i\in I}x_i$`; resolved `\deleted{Si}`, `grd`, `sss`; corrected baseline `\underline S(\pi)_{/x}` and `\underline S(\pi)` throughout; settled four obscured deletions; flagged two authorial slips on L15 (`de $\underline S$` for `de $\varphi$`, and `$\mathrm{Ind}_\pi(M)$` for `$\mathrm{Ind}_\pi(M_\pi)$`).
- `157-5_scan581.tex` L7, L13, L15, L26: Resolved `grde`, `les \deleted{deux} lemme\deleted{s}`, and `\deleted{aux deux}` (L26, flagging unstruck plural `les`); corrected baseline `\underline S(\pi)_{/x}` and `\underline S(\pi)`; settled two obscured deletions (L7, L15).
- `157-5_scan582.tex` L5, L8--L10, L14, L16, L18: Corrected all 14 occurrences of baseline `\underline S(\pi)_{/x}`, `\underline S(\pi)`, `\underline T(\pi)_{/x}` across prose, diagram, and cancelled block; resolved `que` (L14) and ` --` (L18); settled two obscured deletions (L9, L14); flagged three authorial slips (`fermée de $\underline S(\pi)$` for `$M_{\pi/x}$` on L5, orphaned `D'autre part,` on L14, and `$4.6.7.6$` for `$4.16.7.6$` on L18).
- `157-5_scan583.tex` L5: Resolved `paratopos` (EN `paratopoi`).
- `157-5_scan584.tex` L5: Resolved plural `Catégories` (EN `categories`).
- `157-5_scan610.tex` L10, L15, L19, L22: Corrected `$\deleted{\unsure{\underline S}}M$` -> `$\overtyped{\underline S}{M}$` (L10); resolved `existe` (L15, flagging omitted `il`), `le` (L19), and `\inserted{simplement}` (L22).

## Breakdown by page
- `157-5_scan569.tex`: 6 EXTRA (`EXTRA-VI-C167001`--`EXTRA-VI-C167006`), 0 flags
- `157-5_scan575.tex`: 9 EXTRA (`EXTRA-VI-C167007`--`EXTRA-VI-C167015`), 2 flags (L7; L13)
- `157-5_scan576.tex`: 3 EXTRA (`EXTRA-VI-C167016`--`EXTRA-VI-C167018`), 0 flags
- `157-5_scan577.tex`: 9 EXTRA (`EXTRA-VI-C167019`--`EXTRA-VI-C167027`), 2 flags (L10; L10)
- `157-5_scan578.tex`: 10 EXTRA (`EXTRA-VI-C167028`--`EXTRA-VI-C167037`), 1 flag (L23)
- `157-5_scan579.tex`: 7 EXTRA (`EXTRA-VI-C167038`--`EXTRA-VI-C167044`), 2 flags (L5; L7)
- `157-5_scan580.tex`: 14 EXTRA (`EXTRA-VI-C167045`--`EXTRA-VI-C167058`), 2 flags (L15; L15)
- `157-5_scan581.tex`: 8 EXTRA (`EXTRA-VI-C167059`--`EXTRA-VI-C167066`), 1 flag (L26)
- `157-5_scan582.tex`: 10 EXTRA (`EXTRA-VI-C167067`--`EXTRA-VI-C167076`), 3 flags (L5; L14; L18)
- `157-5_scan583.tex`: 1 EXTRA (`EXTRA-VI-C167077`), 0 flags
- `157-5_scan584.tex`: 1 EXTRA (`EXTRA-VI-C167078`), 0 flags
- `157-5_scan610.tex`: 4 EXTRA (`EXTRA-VI-C167079`--`EXTRA-VI-C167082`), 1 flag (L15)
