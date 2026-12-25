# Task `164_VI_F` Return Summary

## Method
All 12 handwritten pages of *Les Dérivateurs* (`157-5`, scans `443`, `444`, `483`--`492`; 268 FR lines and 268 EN lines) listed in `ITEMS.tsv` were visually inspected line by line from 4 overlapping full-resolution horizontal strips per page, without OCR. Slanted marginal annotations on `157-5_scan485.tex` L16 (rotated 42 degrees clockwise) and `157-5_scan490.tex` L3 and L21 (rotated 36 degrees clockwise) were rotated upright before reading. Every discrepancy, resolved uncertainty, and settled cancellation was verified on tight enlarged closeups (`<= 680` px on the longer side) saved in `out/closeups/` (`EXTRA-VI-C164001.jpg`--`EXTRA-VI-C164123.jpg`), and all 123 closeups were visually inspected via contact sheets for framing and legibility. Exact 1:1 line counts, `$` parity, and brace balance are preserved on all 12 modified FR and 12 modified EN pages.

## Counts
- Pages read: 12 / 12 (`FULL_READ.tsv`: 12 rows, all `read = yes`)
- Modified pages: 12 FR, 12 EN
- `EXTRA.tsv` rows: 123 (115 `high`, 8 `medium`, 0 `low`)
- Closeups in `out/closeups/`: 123 JPEGs (1:1 bijection with `EXTRA.tsv`, all `<= 680` px)
- `CHANGES_FR.tsv` rows: 123
- `CHANGES_EN.tsv` rows: 123
- `READING_FLAGS.tsv` rows: 15 (`his slip`: 14 `sure`, 1 `likely`)
- `CHECK_EVENTS.tsv` rows: 12 (`who = CODEX_LOCAL:164_VI_F`)
- Remaining `\unsure{...}` in FR / EN: 5 / 5 (down from 135 / 135 in base)
- Settled `\illegible{checked: ...}` in FR / EN: 13 / 13 (1 pre-existing on `scan444` L3, 3 base `\illegible{1}`, 8 densely cancelled `\unsure{...}` spans, and 1 omitted undeciphered short word on `scan490` L21; 0 raw `\illegible{1}` remaining; French descriptions in FR, English descriptions in EN)

## Key Substantive Findings
- `157-5_scan443.tex` L3, L9: Recovered struck phrase `\deleted{et si $\Phi$ est esst petit}` (replaces misread `\unsure{assez} petit \unsure{en}`); resolved `\deleted{partie}` and `\inserted{sous-catég}`; settled two densely cross-hatched words.
- `157-5_scan444.tex` L3, L5: Resolved `\deleted{plus}`, `\deleted{donc}`, and removed spurious comma in `\deleted{stable}`; flagged two authorial slips (`contenant $A$.` without defining $A=\underline S(\pi)$, and un-underlined `B\subset S`).
- `157-5_scan483.tex` L5--11: Resolved 22 uncertainties across Corollary 4.14.20, including `satisfait : $L_{\pi_0}$.` (colon in ink), `\overtyped{D}{L}es`, `\inserted{Pour tt cardinal}`, `\deleted{\underline{\Gamma}_{\mathrm{cocart}}}`, `\deleted{tel que}`, `\deleted{donc $\pi$ est}` + `\deleted{pris}` (replacing `\unsure{satisfait}` / `\unsure{puis|pris}`), `\deleted{A}`, `(d'après le`, `\deleted{soit}`, and left-margin `on a`; flagged authorial slip `$\forall s\in S$` (for `$\forall s\in\operatorname{Ob} C$`).
- `157-5_scan484.tex` L4--31: Resolved `\overtyped{\Gamma}{M}_{c\pi}`, `\deleted{(\pi})` (flagging the uncancelled closing parenthesis before `/C)` in `READING_FLAGS.tsv`), `\uline{Dém}` (no period), `donné`, `\overtyped{S}{C}onsidérons`, `\mathcal{E}_{\overtyped{0}{1}}`, and `accessibles.`; settled tangled deletion on L4.
- `157-5_scan485.tex` L8--25: Resolved `\deleted{et $M$}`, `triples`, plural `accessibles.` (L8, L14), `\overtyped{A}{L}a`, `s'interprète`, and 5 uncertainties in the upright-rotated slanted margin note (`contenu`, `appliqué`, `donnés`, `résultent facilement`); flagged authorial slip `$M\longrightarrow\mathcal{E}_1$, $M\longrightarrow\mathcal{E}_2$` for `$M_0$`.
- `157-5_scan486.tex` L4--33: Resolved all 15 uncertainties on the page, including `x_{\overtyped{0}{1}}`, `\overtyped{E}{C}ette`, `\Gamma_{\overtyped{0}{1}}`, `u_2\in\deleted{\operatorname{Ob}}\underline{\mathrm{Is}}\,\mathcal{E}_0`, `\deleted{(x_1,x_2,u)\longmapsto p_2(x_2)}`, `M\deleted{=}`, corrected arrow tip `-|` to normal arrow on `\alpha`, `x_2\deleted{p},u`, and `alors`; flagged two authorial slips (`x_i\in\operatorname{Ob}\mathcal{E}` without subscript $i$, and `$\Gamma_1$ est évidemment accessible dans $M$` for `dans $\Gamma$`).
- `157-5_scan487.tex` L4--16: Recovered dropped subscript `0` in `\underline{\mathrm{F}}\mathrm{l}(\mathcal{E}_0)` (L16), resolved `le foncteur`, `également`, `$(i\in\{\overtyped{0}{1},2\})$`, `celle`, `composés`, `encore`, `d'inverse`, `\underline{\mathrm{Fl}}(\mathcal{E}_0)$ par le`, `interpréter`, and `près`; flagged three authorial slips (`\underline{F}` for `\underline{\Gamma}` on L6, `l'image d'inverse` on L12, and `$M$` for `$M_0$` on L16).
- `157-5_scan488.tex` L7--11: Corrected two major mathematical misreadings (`\unsure{induction|inductions}` -> `évaluation` on L7 and `\unsure{inductions|induction}` -> `évaluations` on L11, matching `$\varepsilon_s:M\to\mathcal{E}_s$`); resolved `\deleted{de}`, `4.14.\overtyped{2}{1}9.`, `th`, `263`, `parties`, `AQT`, and `\deleted{On \illegible{checked: 1--2 mots courts biffés}}`; flagged authorial slip `$(i\in\{0,1\})$` for `$(i\in\{1,2\})$`.
- `157-5_scan489.tex` L3--18: Resolved all 8 uncertainties (`Soi\overtyped{t}{e}nt`, `la flèche`, `\deleted{Ce}`, `\deleted{F,G:}`, `dans`, `\deleted{\in}`, and settled hatched subscript on `\underline{\Gamma}`), plus removed spurious comma after `\Pi'` on L16.
- `157-5_scan490.tex` L11--35: Resolved all 9 uncertainties (`\mathrm{pr}_{\deleted{\mathcal{E}}s_0}`, `\overtyped{\mathcal{E}_s}{\prod}`, rotated margin note `choisi`, `suppose`, `choisit` plus omitted illegible word between `que` and `si $\lambda$`, `\overtyped{f)}{\varepsilon(}f)` twice on L27, `F\uline{onctorielle}`, `\deleted{\mathrm{Ob}}`), and removed hallucinated `tout` from `alors pour $\lambda\inserted{\in\mathrm{Fl}\,C}$` on L23; flagged two authorial slips (`s_1` for `t_0` on L13 and `\underline{\Gamma}(\mathcal{E}/S)` for `\underline{\Gamma}(\mathcal{E}/C)` on L23).
- `157-5_scan491.tex` L5--24: Resolved all 6 uncertainties (`avec`, `soient`, `\deleted{et}`, `\overtyped{\mathrm{O}}{\mathrm{d}}\mathrm{iag}\,C`, trailing comma after `\mathrm{diag}\,\mathcal{E}`, settled hatched deletion on L18), refined `\overtyped{\mathrm{Ob}}{\mathrm{Fl}}\,C`, and restored dropped comma in `M\longrightarrow M',` on L12; flagged lowercase `$x$` in `$u:F(x)\to G(x)$` on L6.
- `157-5_scan492.tex` L3--21: Resolved all 10 uncertainties (`tte`, `\inserted{deux}`, `\deleted{systè}`, `$M^{\prime}$.`, `\overtyped{A}{a})`, `\deleted{\alpha:}`, `flèche`, and settled two unreadable struck words on L21), refined `\overtyped{f_0}{\forall}` on L11, and restored dropped comma in `de conditions, sur un objet` on L9; flagged authorial line-break omission `l'une et l'égalité` on L21.

## Breakdown by page
- `157-5_scan443.tex`: 5 EXTRA (`EXTRA-VI-C164001`--`EXTRA-VI-C164005`), 0 flags
- `157-5_scan444.tex`: 3 EXTRA (`EXTRA-VI-C164006`--`EXTRA-VI-C164008`), 2 flags (L3; L5)
- `157-5_scan483.tex`: 22 EXTRA (`EXTRA-VI-C164009`--`EXTRA-VI-C164030`), 1 flag (L9)
- `157-5_scan484.tex`: 9 EXTRA (`EXTRA-VI-C164031`--`EXTRA-VI-C164039`), 1 flag (L18)
- `157-5_scan485.tex`: 10 EXTRA (`EXTRA-VI-C164040`--`EXTRA-VI-C164049`), 1 flag (L8)
- `157-5_scan486.tex`: 13 EXTRA (`EXTRA-VI-C164050`--`EXTRA-VI-C164062`), 2 flags (L4; L33)
- `157-5_scan487.tex`: 14 EXTRA (`EXTRA-VI-C164063`--`EXTRA-VI-C164076`), 3 flags (L6; L12; L16)
- `157-5_scan488.tex`: 10 EXTRA (`EXTRA-VI-C164077`--`EXTRA-VI-C164086`), 1 flag (L7)
- `157-5_scan489.tex`: 8 EXTRA (`EXTRA-VI-C164087`--`EXTRA-VI-C164094`), 0 flags
- `157-5_scan490.tex`: 10 EXTRA (`EXTRA-VI-C164095`--`EXTRA-VI-C164104`), 2 flags (L13; L23)
- `157-5_scan491.tex`: 8 EXTRA (`EXTRA-VI-C164105`--`EXTRA-VI-C164112`), 1 flag (L6)
- `157-5_scan492.tex`: 11 EXTRA (`EXTRA-VI-C164113`--`EXTRA-VI-C164123`), 1 flag (L21)
