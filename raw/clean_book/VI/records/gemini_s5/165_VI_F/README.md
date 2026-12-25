# Task `165_VI_F` Return Summary

## Method
All 12 handwritten pages of *Les Dérivateurs* (`157-5`, scans `493`--`504`, ms pages `405`--`416`, archive sheets `492`--`503`; 214 FR lines and 214 EN lines) listed in `ITEMS.tsv` were visually inspected line by line from 4 overlapping full-resolution horizontal strips per page (220 DPI) plus targeted 450--900 DPI zooms, without OCR. All four slanted marginal annotations (`157-5_scan499.tex` L9, `157-5_scan501.tex` L17, `157-5_scan503.tex` L6 and L24) were rotated upright before reading. Every discrepancy and resolved uncertainty was verified on tight enlarged closeups (`<= 680` px on the longer side) saved in `out/closeups/` (`EXTRA-VI-C165001.jpg`--`EXTRA-VI-C165146.jpg`) and visually checked via contact sheets for framing. Exact 1:1 line counts, `$` parity, and unescaped brace balance are preserved on all 12 modified FR and 12 modified EN pages.

## Counts
- Pages read: 12 / 12 (`FULL_READ.tsv`: 12 rows, all `read = yes`)
- Modified pages: 12 FR, 12 EN
- `EXTRA.tsv` rows: 146 (133 `high`, 13 `medium`, 0 `low`)
- Closeups in `out/closeups/`: 146 JPEGs (1:1 bijection with `EXTRA.tsv`, max side `680` px)
- `CHANGES_FR.tsv` rows: 146
- `CHANGES_EN.tsv` rows: 145 (1 FR-only grave-accent typo fix: `èquivalente` -> `équivalente` on `scan495` L12)
- `READING_FLAGS.tsv` rows: 18 (`his slip`: 15 `sure`, 3 `likely`)
- `CHECK_EVENTS.tsv` rows: 12 (`who = CODEX_LOCAL:165_VI_F`)
- Remaining `\unsure{...}` in FR / EN: 13 / 12 (down from 171 / 171 in base)
- Settled `\illegible{checked: ...}` in FR / EN: 12 / 12 (0 bare `\illegible{...}`; French descriptions in FR, English descriptions in EN)

## Key Substantive Findings
- `157-5_scan493.tex` L10, L14, L25: Corrected pullback notation `(\mu\lambda)^{\alpha}(f_0(u))` -> `(\mu\lambda)^{*}(f_0(u))` (verified against Grothendieck's identical single-loop asterisk in `\lambda^*(f(t))` on scan 490); settled opaque scribble before `\gamma_s`; recorded overwrite `\underline{\overtyped{\mathrm{Fl}}{\mathrm{Hom}}}(\Delta^1,\mathcal E_s)`.
- `157-5_scan494.tex` L3, L5, L13, L16, L19: Corrected `\unsure{(cas|Cas} ... !),` -> `Cas particulier de 4.14.1, \inserted{en vertu de 4.10.8} (!),` (no opening parenthesis before `Cas`; balanced `(!),` with curved insertion pointer); recorded `\overtyped{leur}{son}`, `4.14.2\overtyped{3}{2}.1.`, and `\overtyped{\mathcal E}{\mathscr F}`; restored unstruck comma in `images, inverses,` and flagged 4 authorial slips (`images, inverses,`, `catégories accessible,`, `u:F(a)\to G(x)`, and missing prime in `\mathcal M\to\Pi`).
- `157-5_scan495.tex` L3, L5--6, L12, L17: Fixed FR typo `èquivalente` -> `équivalente`; resolved `à`, `formée`, `4.10.8`, `\deleted{de}`, and cancelled diagram elements `\deleted{F(x)}`, `\deleted{G(x)}`, `\deleted{v}`; settled obscured cancellation in `(x,\deleted{\illegible{checked: symbole raturé},}u,v)`; flagged `\bar{\mathcal M}` (for `\mathcal M'`).
- `157-5_scan496.tex` L3, L5: Resolved `qed.`, `4.14.17`, `dém.`, `pratiqt`, `\deleted{I=}`, `dans`, and overwrites `4.1\overtyped{4}{0}.\overtyped{17}{8}.`; flagged `, Donc` on L3.
- `157-5_scan497.tex` L5, L7: Restored uncancelled `Pour tout` after `H)` (cancellation begins at `s\in\mathrm{Ob}\,C`), recorded `\overtyped{p}{P}our`, corrected interlinear `de $C$` -> `dans $C$`, resolved singular `accessible,` and `\mathcal E^{\deleted{0}}_s`; flagged uncancelled `Pour tout` and `sont accessible,`.
- `157-5_scan498.tex` L6, L8: Corrected `\deleted{pour ...}` -> `\deleted{Pour ...}`, removed spurious period before inserted `Pour`, resolved `\mathcal E^{\deleted{s}}_{t}`, `cofibré (resp fibrée)`, `\inserted{à montrer}`, and `ssi`; flagged masculine `catégorie cofibré`.
- `157-5_scan499.tex` L7, L9, L13: Corrected `(resp $\bar{\psi}$ l'est).` -> `(resp $\widetilde{\psi}$ l'est).` (wavy tilde, matching `\widetilde{\psi}` above); recorded `\overtyped{\mathcal E}{p}` and `\overtyped{\varphi}{F}`; read rotated marginal note directly to resolve `génératrice` and `objets`; flagged authorial slips `\mathcal E_1` (for `\mathcal E_0`) and closing parenthesis after `l'est`.
- `157-5_scan500.tex` L3, L5, L7, L13: Resolved all 8 `\unsure{...}` marks including `où`, `h_{\deleted{x}g}`, and `le`; flagged abandoned inline `$x$` at end of L13 before the displayed functor.
- `157-5_scan501.tex` L3, L15, L17, L21--25: Resolved all 21 `\unsure{...}` marks; recorded overwrites `\overtyped{Alors}{Dans}`, `\overtyped{le}{la}`, `4.14.2\overtyped{3}{4}.`, and renumbered item labels `\overtyped{b}{a})`, `\overtyped{a}{b})`, `\overtyped{b}{c})`; read rotated marginal note directly to confirm `cf énoncés`, `sympa`, and `425`; removed spurious comma after `cofibrant`; settled two opaque cancellations on L17.
- `157-5_scan502.tex` L3, L5, L9, L13, L15: Recorded overwrites `\overtyped{est}{soit}`, `\overtyped{b}{c})`, `\overtyped{f}{\mathrm{H}}\mathrm{om}`, `\overtyped{Donc}{Pour}`, `4.14.2\overtyped{4}{3}.1.`, `\overtyped{a}{b})\Longrightarrow c`; resolved dense interlinear block on L9 (`en $x_0$`, `avec`, `tjrs`) and L13 (`donc il est accessible.`, `et`, `en`, `tautologiquement`); narrowed L9 to `\deleted{\unsure{qu'il est|qui l'est}}`; flagged old number `4.14.23.3.`, `, Or`, and duplicated `en en`.
- `157-5_scan503.tex` L4, L7, L11--12, L20--26: Resolved all 16 `\unsure{...}` marks (including 6 settled opaque cancellations); recorded `\overtyped{b}{c})\Longrightarrow a)` and `\overtyped{\mathcal E}{\operatorname{Ob}}\mathcal E_{0\pi_0}`; confirmed `\operatorname{card}\operatorname{red}\mathcal E_{0\pi_0}` in ink; replaced semicolon `;` -> `,` after `sous $L_\pi$` and removed spurious comma after `\mathcal E_\pi`; read both rotated margins to confirm `\deleted{y^\circ}` and flag missing subscript in `\forall\,x\in\operatorname{Ob}\mathcal E_1`.
- `157-5_scan504.tex` L5, L7, L9, L13: Recorded `\overtyped{est}{soit}` and `\deleted{Pour prouver} \inserted{Supposons}`; resolved abbreviations `ttes` and `gd` plus `\deleted{dans}`, `\deleted{pour}`, `aussi`, `\deleted{surj}`; settled cancelled blot beneath `isomorphes.`; flagged `du lemme` (L5) and missing subscript in `il est clair que $\mathcal E$ est stable` (L7, for `\mathcal E_1`).

## Breakdown by page
- `157-5_scan493.tex`: 10 EXTRA (`EXTRA-VI-C165001`--`EXTRA-VI-C165010`), 0 flags
- `157-5_scan494.tex`: 13 EXTRA (`EXTRA-VI-C165011`--`EXTRA-VI-C165023`), 4 flags (L5, L16 x3)
- `157-5_scan495.tex`: 14 EXTRA (`EXTRA-VI-C165024`--`EXTRA-VI-C165037`), 1 flag (L12)
- `157-5_scan496.tex`: 10 EXTRA (`EXTRA-VI-C165038`--`EXTRA-VI-C165047`), 1 flag (L3)
- `157-5_scan497.tex`: 10 EXTRA (`EXTRA-VI-C165048`--`EXTRA-VI-C165057`), 2 flags (L5, L7)
- `157-5_scan498.tex`: 10 EXTRA (`EXTRA-VI-C165058`--`EXTRA-VI-C165067`), 1 flag (L8)
- `157-5_scan499.tex`: 13 EXTRA (`EXTRA-VI-C165068`--`EXTRA-VI-C165080`), 2 flags (L7 x2)
- `157-5_scan500.tex`: 8 EXTRA (`EXTRA-VI-C165081`--`EXTRA-VI-C165088`), 1 flag (L13)
- `157-5_scan501.tex`: 17 EXTRA (`EXTRA-VI-C165089`--`EXTRA-VI-C165105`), 0 flags
- `157-5_scan502.tex`: 15 EXTRA (`EXTRA-VI-C165106`--`EXTRA-VI-C165120`), 3 flags (L5 x2, L13)
- `157-5_scan503.tex`: 16 EXTRA (`EXTRA-VI-C165121`--`EXTRA-VI-C165136`), 1 flag (L24)
- `157-5_scan504.tex`: 10 EXTRA (`EXTRA-VI-C165137`--`EXTRA-VI-C165146`), 2 flags (L5, L7)
