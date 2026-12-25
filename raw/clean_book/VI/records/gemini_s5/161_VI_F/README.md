# Task `161_VI_F` Return Summary

## Method
All 12 handwritten pages of *Les Dérivateurs* (`157-5`, scans `302`, `303`, `304`, `320`, `321`, `322`, `323`, `324`, `375`, `376`, `377`, `378`; 354 FR lines and 354 EN lines) listed in `ITEMS.tsv` were visually inspected line by line from 4 overlapping full-resolution horizontal strips per page, without OCR. All slanted marginal annotations (`scan303` L26, `scan304` L20, `scan323` L10, `scan375` L6/L24/L40, `scan376` L6/L29) were rotated upright before reading. Every discrepancy and resolved uncertainty was verified on tight enlarged closeups (`<= 680` px on the longer side) saved in `out/closeups/` (`EXTRA-VI-C161001.jpg`--`EXTRA-VI-C161107.jpg`) and visually checked on contact sheets for framing. Exact 1:1 line counts, `$` parity, and brace balance are preserved on all 12 modified FR and 12 modified EN pages.

## Counts
- Pages read: 12 / 12 (`FULL_READ.tsv`: 12 rows, all `read = yes`)
- Modified pages: 12 FR, 12 EN
- `EXTRA.tsv` rows: 107 (98 `high`, 9 `medium`, 0 `low`)
- Closeups in `out/closeups/`: 107 JPEGs (1:1 bijection with `EXTRA.tsv`, all `<= 680` px)
- `CHANGES_FR.tsv` rows: 107
- `CHANGES_EN.tsv` rows: 105 (2 FR-only abbreviation refinements: `pl. fid.` -> `pl fid.` on `scan304` L4; `grde` -> `grd` on `scan321` L26)
- `READING_FLAGS.tsv` rows: 12 (`his slip`: 10 `sure`, 2 `likely`)
- `CHECK_EVENTS.tsv` rows: 12 (`who = CODEX_LOCAL:161_VI_F`)
- Remaining `\unsure{...}` in FR / EN: 12 / 12 (down from 114 / 114 in base)
- Settled `\illegible{checked: ...}` in FR / EN: 10 / 10 (the single base `\illegible{1}` on `scan303` L26 was deciphered as unstruck `on a`; 10 densely hatched/obliterated `\unsure{...}` spans were settled with French descriptions in FR and English descriptions in EN)

## Key Substantive Findings
- `157-5_scan302.tex` L10, L28: Resolved shorthand `\ArchiveWord{$=$}{même}`, `étant`, and `(4.9.\overtyped{4}{3})`; flagged authorial accent slip `où` for `ou`.
- `157-5_scan303.tex` L20, L26, L28, L30: Corrected `\deleted{du}\inserted{de} \unsure{la}` -> `\overtyped{du}{de} \inserted{la}`; rotated margin deciphered `\deleted{Pour tt ordinal $\beta<\alpha$,} on a $\operatorname{card}\overtyped{\beta}{\alpha}\leq\pi_0$` and `st` (resolving base `\illegible{1}`); resolved `grdes` and `4.9.3`; flagged authorial slip `\inserted{donc $\pi_{\!0}^{\prime}\leq\pi$}` (for `$\pi''_0\leq\pi_0$`).
- `157-5_scan304.tex` L14, L17, L20, L22: Restored unstruck `tel` under the curved insertion underline of `\inserted{infini}`; recovered closing `)` and `\geq` in `\deleted{(et $\pi\geq\operatorname{card}\operatorname{red} M_{\pi_0}$)}`, `\pi=\overtyped{\pi}{c}_{\deleted{\illegible{checked: 1 indice biffé}}}^{\pi_0}`, `\deleted{\pi'_1}`, `\pi'_1`, and `\deleted{est n'importe quel}` (was `est tel que`); flagged plural `soient $\pi_0$`.
- `157-5_scan320.tex` L5, L11, L20, L22: Resolved `\overtyped{b'}{a})`, `isom.`, `3\textsuperscript{o})`, and `équivaut à : $I$`; recovered unstruck `d'autre part` (was `\deleted{\unsure{d'ailleurs}} puis`) and unstruck `pourtant` (was `\unsure{pour}\deleted{\unsure{tant}}`); flagged `\deleted{exemple}`.
- `157-5_scan321.tex` L16--26: Resolved `\deleted{$f^A$}`, `(4.9.6.5)`, `grd`, `\xrightarrow{q}`, `une`, `\deleted{et}`, `tte`, `\deleted{Ceci résulte}` (was `\deleted{\unsure{qui résulte}}`), and `\uline{\overtyped{Lemme}{Corollaire}}`; flagged duplicated `sur $I$`.
- `157-5_scan322.tex` L5--19: Resolved overwrites `\overtyped{y}{x}_0`, `\overtyped{x}{y}_\alpha`, `\overtyped{y}{z}`, `{}_{\overtyped{x_0}{y_0}}\backslash I$`, `\deleted{elle}` (was `\deleted{\unsure{alors}}`), removed duplicate `\deleted{que}`, restored unstruck `leur`, and resolved `tte`, `grde`, `tt`, `\deleted{des}`, `\deleted{en}`.
- `157-5_scan323.tex` L5--14: Recovered struck `$y_0$` after obliterated symbol on L5; removed phantom `\unsure{ex.|Ex.}` in rotated margin (`cf page 236`); resolved `grde`, `\deleted{$I$ soit $0$-connexe}`, `\deleted{le cas}`, `\deleted{le}`, `\deleted{est g}`, and `grdes`.
- `157-5_scan324.tex` L5--29: Corrected `(\deleted{pour} \unsure{implication}` -> `(\deleted{pages} implication`, restored unstruck `dans`, resolved diagram and text `\overtyped{h}{j}` / `f(j)` / `\deleted{h}`, corrected `\deleted{\unsure{un}}` -> `\deleted{des}` and `donc \deleted{\unsure{posons|juxtaposé}}` -> `en \deleted{posant}`; flagged 4 authorial slips (omitted `^0` on L16, uncorrected `$h$` on L20, `$f(w_\alpha)u'_\alpha$` on L24, uncancelled `en` on L27).
- `157-5_scan375.tex` L6--40: Removed two spurious underlines on `S_\alpha` (L8, L22); corrected `\deleted{précéd. et \unsure{de}}` -> `\deleted{précédentes,}`; rotated margins resolved `Le rejeter`, `naturelle`, `ter` (no period), `abracadabrant`, and removed colliding main-text `et` from `cardinal limite !`; resolved L26 `\operatorname{Sup} 2^{({\pi'_0}^{\pi_0})}` and L29 `\deleted{infini tel que $\pi\geq$}`; settled 4 dense hatchings with `\illegible{checked: ...}`; flagged `c\geq\pi'_0` on L42.
- `157-5_scan376.tex` L6--37: Resolved rotated `\deleted{Il y a lieu}`, restored unstruck `pour tt` (was `\deleted{\unsure{tt $A$}}`), resolved `\deleted{$\geq$}`, `dans`, `Chaque`, and rotated margin `4.16.7.11`, `qui, devrait`, `en particulier`, narrowing `primitifs` to `\unsure{généralité|l'unicité}`; flagged missing prime in `2^{({\pi_\alpha}^{\pi_0})}` on L11.
- `157-5_scan377.tex` L6--28: Resolved `Karoubienne`, `\deleted{On aura, puisque chaque}`, `\deleted{on}`, `\deleted{on a}`, settled L19 scribble; flagged authorial slip `dev.\textsuperscript{t} $x$` on L29.
- `157-5_scan378.tex` L9--27: Resolved `\tag*{\deleted{(}}`, `\deleted{[}`, `avec`, and `\deleted{pl.}`.

## Breakdown by page
- `157-5_scan302.tex`: 3 EXTRA (`EXTRA-VI-C161001`--`EXTRA-VI-C161003`), 1 flag (L10)
- `157-5_scan303.tex`: 7 EXTRA (`EXTRA-VI-C161004`--`EXTRA-VI-C161010`), 1 flag (L28)
- `157-5_scan304.tex`: 9 EXTRA (`EXTRA-VI-C161011`--`EXTRA-VI-C161019`), 1 flag (L14)
- `157-5_scan320.tex`: 7 EXTRA (`EXTRA-VI-C161020`--`EXTRA-VI-C161026`), 1 flag (L7)
- `157-5_scan321.tex`: 10 EXTRA (`EXTRA-VI-C161027`--`EXTRA-VI-C161036`), 1 flag (L20)
- `157-5_scan322.tex`: 13 EXTRA (`EXTRA-VI-C161037`--`EXTRA-VI-C161049`), 0 flags
- `157-5_scan323.tex`: 8 EXTRA (`EXTRA-VI-C161050`--`EXTRA-VI-C161057`), 0 flags
- `157-5_scan324.tex`: 14 EXTRA (`EXTRA-VI-C161058`--`EXTRA-VI-C161071`), 4 flags (L16; L20; L24; L27)
- `157-5_scan375.tex`: 16 EXTRA (`EXTRA-VI-C161072`--`EXTRA-VI-C161087`), 1 flag (L42)
- `157-5_scan376.tex`: 11 EXTRA (`EXTRA-VI-C161088`--`EXTRA-VI-C161098`), 1 flag (L11)
- `157-5_scan377.tex`: 5 EXTRA (`EXTRA-VI-C161099`--`EXTRA-VI-C161103`), 1 flag (L29)
- `157-5_scan378.tex`: 4 EXTRA (`EXTRA-VI-C161104`--`EXTRA-VI-C161107`), 0 flags
