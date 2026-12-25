# Task `168_VI_F` Return Summary

## Method
All 12 handwritten pages of *Les Dérivateurs* (`157-5`, scans `611`, `612`, `613`, `614`, `650`, `651`, `652`, `653`, `654`, `655`, `656`, `657`; 375 FR lines and 375 EN lines) listed in `ITEMS.tsv` were visually inspected line by line from 4 overlapping full-resolution (240 DPI) horizontal strips per page, without OCR. The slanted lower-left marginal note on `157-5_scan655.tex` L28 was rotated upright at 760 DPI and verified word by word directly from the ink. Every discrepancy, overtype, and uncertainty was checked on 520--1600 DPI diagnostic crops; all 67 final closeups (`<= 680` px on the longer side) saved in `out/closeups/` (`EXTRA-VI-C168001.jpg`--`EXTRA-VI-C168067.jpg`) were visually checked on contact sheets for framing and legibility. Exact 1:1 line counts, `$` parity, and unescaped brace balance are preserved on all 12 modified FR and 12 modified EN pages.

## Counts
- Pages read: 12 / 12 (`FULL_READ.tsv`: 12 rows, all `read = yes`)
- Modified pages: 12 FR, 12 EN (all 12 pages have distinct fluent EN prose)
- `EXTRA.tsv` rows: 67 (57 `high`, 10 `medium`, 0 `low`)
- Closeups in `out/closeups/`: 67 JPEGs (1:1 bijection with `EXTRA.tsv`, all `<= 680` px)
- `CHANGES_FR.tsv` rows: 67
- `CHANGES_EN.tsv` rows: 62 (5 FR-only diplomatic/orthographic refinements where EN already renders the exact text or punctuation)
- `READING_FLAGS.tsv` rows: 4 (`his slip`: 4 `sure`, 0 `likely`, 0 `possible`)
- `CHECK_EVENTS.tsv` rows: 12 (`who = CODEX_LOCAL:168_VI_F`)
- Remaining `\unsure{...}` in FR / EN: 7 / 5 (down from 56 / 56 in base)
- Settled `\illegible{checked: ...}` in FR / EN: 6 / 6 (the 1 base bare `\illegible{1}` on `scan654` L6, the 1 pre-existing checked margin cut on `scan651` L33, and 4 densely cancelled spans; 0 bare `\illegible{...}` remain)

## Key Substantive Findings
- `157-5_scan611.tex` L6 & `157-5_scan612.tex` L10: Removed spurious period doubt in `Modèles (4)`; corrected `\deleted{\unsure{3}}33-50` to `33-50` (only two `3` digits precede `-50`).
- `157-5_scan613.tex` L13--14, L30, L38, L42--43: Resolved `\overtyped{L}{R}LP`, `J'\deleted{écris} dis` (flagged authorial slip `J'` before `dis`), intact closing `)` in `(1.3.)` row 1 (`(\Phi=\Psi^*\deleted{\illegible{checked: court passage biffé}})`), `\overtyped{o}{O}n`, `(\overtyped{et}{resp.} $\Psi$)`, semicolon `(resp. à droite) ;`, and `\overtyped{C}{l}es`.
- `157-5_scan614.tex` L13, L21, L30, L36--37: Resolved `\deleted{ligne}`; removed spurious lower-right arrowhead barb `(3.31,-.25)--(3.5,0)` on `(1.5)` row 2; settled illegible deletion on L30; recovered uncancelled `On définit dualement quand $\Psi$ \deleted{$\Phi$} est dit` (base hallucinated `\deleted{la qualité \unsure{de}}` from the `f`-descender of `facteurs` crossing `quand`).
- `157-5_scan650.tex` L1, L3, L15--18, L23, L27, L33: Corrected chapter reference `$\underline{\overline{\mathrm{XVII}}}$` -> `$\underline{\overline{\mathrm{XVIII}}}$` (three crisp `I` strokes under the overbar); recorded `\mspage{3\overtyped{7}{8}}`, `\deleted{$I$}`, uncancelled `donc`, `dans Cat`, `\deleted{de}`; flagged two authorial slips (`flèche $I$` for `flèche $u$` on L15; missing closing `)` in `v_!(\Phi(I_0)^{\sim}` on L27).
- `157-5_scan651.tex` L1, L4, L21, L23, L33--34: Corrected critical marginal formula subscript `TC(I_1)` -> `TC(I_0)`; recorded `\mspage{3\overtyped{8}{9}}`, removed trailing comma on `(3.5.2)`, corrected `de Cat` -> `dans Cat` (L21, L23), and marked interlinear `On \inserted{a} prouvé`.
- `157-5_scan652.tex` L5, L13--14, L22, L25, L28, L35: Deciphered `\unsure{et quand on|et ayant en}` -> `et que l'on`; resolved `(\overtyped{C}{W},\overtyped{W}{C})`, `un triple de`, `sss`, uncancelled comma before `\deleted{et si de`, narrowed `\deleted{\unsure{hypoth.}}` -> `\deleted{\unsure{fact.}}`, and resolved `factorisation`.
- `157-5_scan653.tex` L2, L8, L10, L23, L29: Corrected mathematical misreading `W(J)` -> `W(I)` in both text (L8) and commutative diagram (L10); resolved `\overtyped{Soit}{Sous}`, `(\overtyped{C}{W},\overtyped{W}{C},F)`, `tout`, and `dans`.
- `157-5_scan654.tex` L2, L6, L11, L17, L21, L25, L29: Settled bare `\deleted{\illegible{1}}` (L6) and obliterated opening word (L2); resolved `\overtyped{il}{on} \deleted{faut}`, `pour un $I$ général, dans Cat,`, `du type suivant`, `toujrs`, `tel\deleted{le}`, and removed spurious outer `\deleted{...}` around `\unsure{catastrophe|contrexemple}`.
- `157-5_scan655.tex` L4, L10--13, L16, L26, L28: Restored uncancelled `tout` (L11; paired `t`-crossbar misread as deletion), resolved `L-accessible`, `trop`, `problème`, `\deleted{donnent}`, `\uline{Exemple 3.\overtyped{9}{1}0.}`, `\overtyped{F}{C}`, and `triple`; verified slanted margin note (L28) upright word for word.
- `157-5_scan656.tex` L6, L15--17, L20: Resolved `repr.`, `\deleted{$D$}`, `cochaines`, and `\mathrm{D}\deleted{\mathrm{er}}^{b}(k)`; narrowed `\unsure{les|la}` -> `\unsure{les|l'}` and settled `\deleted{\illegible{checked: 1 mot biffé} des}`.
- `157-5_scan657.tex` L2, L12, L16, L21, L28: Restored uncancelled `\text{resp.}` (L21); resolved `\deleted{en}`, `sss`, `\deleted{$L\Gamma^{G}(M)$}`, `\deleted{est}`, and `\inserted{paraît}` (flagged authorial slip omitting `être` after `paraît`).

## Breakdown by page
- `157-5_scan611.tex`: 1 EXTRA (`EXTRA-VI-C168001`), 0 flags
- `157-5_scan612.tex`: 1 EXTRA (`EXTRA-VI-C168002`), 0 flags
- `157-5_scan613.tex`: 7 EXTRA (`EXTRA-VI-C168003`--`EXTRA-VI-C168009`), 1 flag (L14)
- `157-5_scan614.tex`: 5 EXTRA (`EXTRA-VI-C168010`--`EXTRA-VI-C168014`), 0 flags
- `157-5_scan650.tex`: 6 EXTRA (`EXTRA-VI-C168015`--`EXTRA-VI-C168020`), 2 flags (L15; L27)
- `157-5_scan651.tex`: 6 EXTRA (`EXTRA-VI-C168021`--`EXTRA-VI-C168026`), 0 flags
- `157-5_scan652.tex`: 7 EXTRA (`EXTRA-VI-C168027`--`EXTRA-VI-C168033`), 0 flags
- `157-5_scan653.tex`: 6 EXTRA (`EXTRA-VI-C168034`--`EXTRA-VI-C168039`), 0 flags
- `157-5_scan654.tex`: 8 EXTRA (`EXTRA-VI-C168040`--`EXTRA-VI-C168047`), 0 flags
- `157-5_scan655.tex`: 8 EXTRA (`EXTRA-VI-C168048`--`EXTRA-VI-C168055`), 0 flags
- `157-5_scan656.tex`: 6 EXTRA (`EXTRA-VI-C168056`--`EXTRA-VI-C168061`), 0 flags
- `157-5_scan657.tex`: 6 EXTRA (`EXTRA-VI-C168062`--`EXTRA-VI-C168067`), 1 flag (L28)
