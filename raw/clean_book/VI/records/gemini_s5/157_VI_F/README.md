# Task `157_VI_F` Return Summary

## Method
All 12 handwritten pages of *Les Dérivateurs* (`157-5`, scans `3`, `5`, `7`, `9`, `11`, `24`, `25`, `26`, `27`, `28`, `71`, `90`; 413 FR lines and 413 EN lines) listed in `ITEMS.tsv` were visually inspected line by line from 4 overlapping full-resolution horizontal strips per page, without OCR. Slanted marginal annotations (`157-5_scan005.tex` L34, `157-5_scan009.tex` L21) and upside-down line-printer text (`157-5_scan003.tex` L32--33) were rotated upright before reading. Every discrepancy and resolved uncertainty was verified on tight enlarged closeups (`<= 680` px on the longer side) saved in `out/closeups/` (`EXTRA-VI-C157001.jpg`--`EXTRA-VI-C157091.jpg`) and visually checked for framing. Exact 1:1 line counts, `$` parity, and brace balance are preserved on all 12 modified FR and 12 modified EN pages.

## Counts
- Pages read: 12 / 12 (`FULL_READ.tsv`: 12 rows, all `read = yes`)
- Modified pages: 12 FR, 12 EN
- `EXTRA.tsv` rows: 91 (84 `high`, 7 `medium`, 0 `low`)
- Closeups in `out/closeups/`: 91 JPEGs (1:1 bijection with `EXTRA.tsv`, all `<= 680` px)
- `CHANGES_FR.tsv` rows: 91
- `CHANGES_EN.tsv` rows: 89 (2 FR-only abbreviation refinements: `Corr. 2` -> `Cor. 2` on `scan009` L23; `config.|cond.` -> `conf.|cond.` on `scan026` L20)
- `READING_FLAGS.tsv` rows: 6 (`his slip`: 5 `sure`, 1 `likely`)
- `CHECK_EVENTS.tsv` rows: 12 (`who = CODEX_LOCAL:157_VI_F`)
- Remaining `\unsure{...}` in FR / EN: 10 / 10 (down from 97 / 97 in base)
- Settled `\illegible{checked: ...}` in FR / EN: 12 / 12 (all 3 base `\illegible{1}` plus 9 densely cancelled `\unsure{...}` spans; French descriptions in FR, English descriptions in EN)

## Key Substantive Findings
- `157-5_scan003.tex` L32--33: Rotated line-printer notice prints `POUR GUTS ET TSO` (not `UTS`) and `CONSULTEZ LE JOURNAL, OU FAITES`; L36 title word ends clearly in `-ouillis` (`Gribouillis` rather than `Andouilleries`); L41/L45 page ranges are overwritten `39--\overtyped{9}{7}0` and `71--\overtyped{1}{8}3`; L50--51 resolve to `Construction de dérivateurs` / `via catégories de Quillen spéciales`.
- `157-5_scan005.tex` L32 & L34: Resolved `(elle implique` and rotated margin note `évt. pour $X$ fibrant seulement ?` (no asterisk in margin); L13 resolved `bifoncteur` and `compatible avec $W$`.
- `157-5_scan007.tex` L36, L38, L42: Resolved `(\overtyped{M}{W},C,F)`, `satisfaisant`, interlinear `distr.`, and corrected `on a` -> `alors` on L42.
- `157-5_scan009.tex` L7, L21, L23, L26: Corrected `sous l'hyp. \deleted{\unsure{outre $M$, tel}} que` -> `sans hyp. autre \deleted{$M,W$} que`; recovered dropped `peut` in rotated margin note (`\uline{NB} on peut généraliser`); recovered `\inserted{etc}` and corrected `(pr. \unsure{de mon topo})` -> `(p.~ex. un topos)`; resolved `\deleted{c}filtrantes`.
- `157-5_scan011.tex` L12: Preserved authorial ink `Yj)` verbatim (flagging missing `(` before `j` in `READING_FLAGS.tsv`) and resolved `\deleted{(u,j)\in}`.
- `157-5_scan024.tex` L6, L8, L21: Resolved `\uline{ça}`, `\ArchiveWord{$=$}{même}` (was `\overline{\mathrm m}`), `résultera`, and flagged two authorial slips (`On va \inserted{peut =}` and `I_\alpha = \bigcup_{\beta<\alpha} I_\alpha`).
- `157-5_scan025.tex` L21, L27: Restored unstruck `\overtyped{elle}{il}` before `\inserted{suffit}`, removed duplicated `trivial` (`\deleted{qui est} trivial car alors`), restored uncancelled `non limite, i.e.`, and flagged authorial slip `du cas p.~1` (for `p.~10`).
- `157-5_scan026.tex` L4, L24: Corrected `\deleted{utilise sa \unsure{proc.}}` -> `\deleted{utilise ça pour}` and diagram `\overtyped{I}{X}_{I}`, `{v_{I',I}}`.
- `157-5_scan027.tex` L9, L21, L25: Resolved `\widetilde Y_{K}`, `Y_{\overtyped{J}{K}}`, `déduite`, and `coch.`.
- `157-5_scan028.tex` L4, L13, L20: Corrected `(\deleted{\unsure{de la}} cat)` -> `(dans Cat)`, resolved `\overtyped{X}{Y}_{J,L}`, `du`, `!`, `dans $\mathcal M$,`, and flagged `l'un de deux triples`.
- `157-5_scan071.tex` L10, L24, L34: Resolved `\deleted{cat.}`, `$\deleted{C}u_!|C_0$`, and `can$'$`; settled two densely hatched deletions.
- `157-5_scan090.tex` L4, L6, L8: Restored unstruck `Comme` (curved line is pointer from preceding insertion), corrected `\deleted{\unsure{que}}` -> `\overtyped{que}{la}`, removed spurious comma in `\inserted{ et de $\widetilde C'$}`, and resolved `coch` and `les`.

## Breakdown by page
- `157-5_scan003.tex`: 13 EXTRA (`EXTRA-VI-C157001`--`EXTRA-VI-C157013`), 0 flags
- `157-5_scan005.tex`: 13 EXTRA (`EXTRA-VI-C157014`--`EXTRA-VI-C157026`), 0 flags
- `157-5_scan007.tex`: 8 EXTRA (`EXTRA-VI-C157027`--`EXTRA-VI-C157034`), 0 flags
- `157-5_scan009.tex`: 12 EXTRA (`EXTRA-VI-C157035`--`EXTRA-VI-C157046`), 1 flag (L25)
- `157-5_scan011.tex`: 4 EXTRA (`EXTRA-VI-C157047`--`EXTRA-VI-C157050`), 1 flag (L12)
- `157-5_scan024.tex`: 7 EXTRA (`EXTRA-VI-C157051`--`EXTRA-VI-C157057`), 2 flags (L8; L21)
- `157-5_scan025.tex`: 8 EXTRA (`EXTRA-VI-C157058`--`EXTRA-VI-C157065`), 1 flag (L27)
- `157-5_scan026.tex`: 6 EXTRA (`EXTRA-VI-C157066`--`EXTRA-VI-C157071`), 0 flags
- `157-5_scan027.tex`: 4 EXTRA (`EXTRA-VI-C157072`--`EXTRA-VI-C157075`), 0 flags
- `157-5_scan028.tex`: 6 EXTRA (`EXTRA-VI-C157076`--`EXTRA-VI-C157081`), 1 flag (L4)
- `157-5_scan071.tex`: 5 EXTRA (`EXTRA-VI-C157082`--`EXTRA-VI-C157086`), 0 flags
- `157-5_scan090.tex`: 5 EXTRA (`EXTRA-VI-C157087`--`EXTRA-VI-C157091`), 0 flags
