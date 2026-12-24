# Open Decisions — Task 136_VI_F (cote 157-2, scans 192, 198–202, 363–367, 383)

1. **French diplomatic transcription (`pages/fr/`) vs. English translation (`pages/en/`):**
   - *Case:* All 12 pages of *Les Dérivateurs* (cote `157-2`) were handwritten by Grothendieck in French.
   - *Decision:* Transcribed Grothendieck's exact diplomatic French in `out/pages/fr/157-2/` and propagated every substantive scan-verified change faithfully into English in `out/pages/en/157-2/` without overwriting existing English prose on unchanged lines and preserving exact 1:1 line counts (`51` modified lines in both `fr` and `en`, `286` lines total). Two French-only changes on `157-2_scan367.tex` L18 (`EXTRA-VI-C136067` `\ArchiveWord{$\overline{\mathrm{m}}$}{même}` $\to$ `\ArchiveWord{$=$}{même}`, where EN already reads `the same`; `EXTRA-VI-C136068` `\unsure{paramètre|paramétrante}` $\to$ `\unsure{paramètre|paramétrice}`, where EN already reads `\unsure{parameter|parametrizing}`) leave the corresponding English words unchanged (`80` `CHANGES_FR.tsv` rows vs. `78` `CHANGES_EN.tsv` rows). All `15` settled `\illegible{checked: ...}` descriptions (`14` newly settled plus `1` pre-existing verified item on `scan383` L5) are in French in `pages/fr/` and in English in `pages/en/`.

2. **Major substantive corrections discovered on the scans:**
   - *Margin-note word misreading (`EXTRA-VI-C136003`, `C136004`, `157-2_scan198.tex` L4):* Rotating the slanted left margin note shows line 1 opens with `\overtyped{Déf}{Des}cription` (initial `Déf` with `f` descender overwritten into `Description`) and line 5 unmistakably reads `définition en forme.` (round `d`, `é`, `f` descender, matching `définition` on strip 3), not `rédaction en forme.` (`a proper definition.` in EN).
   - *False cancellations (`EXTRA-VI-C136007` on `scan199` L2; `C136020` on `scan199` L31; `C136062` on `scan366` L23; `C136078` on `scan383` L36):* On `scan199` L2, `d'un\unsure{e}\deleted{\unsure{e}}` is plain uncancelled `d'une` with a detached final `e` (also removing a corrupted French `e` from base EN `a\unsure{e}\deleted{\unsure{e}}`); on `scan199` L31, `f^*(\deleted{\unsure{\beta}}\beta_\xi)` is a single uncancelled `\beta` with subscript `\xi` overwritten over `X` (`f^*(\beta_{\overtyped{X}{\xi}})`); on `scan366` L23, `\deleted{constant}` is completely uncancelled `constant` (the horizontal stroke is only the normal `t`-crossbar), preceded by a genuinely ambiguous 3-letter interlinear insertion `\inserted{\illegible{checked: 1 mot court (3 lettres)}}`; on `scan383` L36, `\deleted{\unsure{du}}` is clean uncrossed `du` touched by a gray wet-ink smudge (restoring `on a comm. du` before the diagram, matching `scan199` L29).
   - *Misread insertion brace and struck functor (`EXTRA-VI-C136032`, `157-2_scan201.tex` L17):* Base misread Grothendieck's horizontal insertion caret as `\underbrace{(Z\xrightarrow{i_Z}\Phi_S(Z))}_{\deleted{\text{\unsure{l'hom}}}\,\text{en }Z}`. The closeup shows `(Z\xrightarrow{i_Z}\Phi_S(Z))` inserted above the caret before slashed `\deleted{$\Phi_S$}`, with uncancelled `en $Z$,` directly on the main line (`\inserted{$(Z\xrightarrow{i_Z}\Phi_S(Z))$} \deleted{$\Phi_S$} en $Z$,`).
   - *Aborted words and wrong deleted words (`EXTRA-VI-C136029` on `scan200` L20; `C136037` on `scan202` L15; `C136042` on `scan363` L20):* On `scan200` L20, `\deleted{\unsure{utilise}}` stops at `\deleted{uti}` (dotted `i`, no `l`); on `scan202` L15, `\deleted{\unsure{relatifs}}` stops at `\deleted{relati}` (dotted `i`, no `f` stem); on `scan363` L20, `\deleted{\unsure{comme}}` clearly has tall `b` and `j` descender reading `\deleted{objet}`, and the insertion ends cleanly at `$\mathrm{Cat}/T$)` with neither `.` nor `!`.
   - *Mathematical arrows, symbols, punctuation, and fake `h.t` notation (`EXTRA-VI-C136025`, `C136039`, `C136053`, `C136058`, `C136067`, `C136070`, `C136072`, `C136076`, `C136077`, `C136079`, `C136080`):* On `scan200` L16, the top arrow of the cancelled square reads `\mathrm{pr}_1^{\Phi_S(X)}` with no prime (logged as `his slip`); on `scan363` L8, the first three transition arrows in `$t_{n'}\to t_{n'-1}\to\cdots\to t_{n+1}\mathrel{-}t_n$` have crisp arrowheads; on `scan365` L8, `pléthoriques.` ends with a period, and on L14 `` ``fait partie'' `` carries quotation marks; on `scan367` L18, the shorthand for `même` is `\ArchiveWord{$=$}{même}` (two parallel bars, not `\overline{\mathrm{m}}`), and on L22 there is no comma after `aussi` while the underline begins under `\overtyped{D}{S}`; on `scan383` L5 and L39, all three `\mathrm{Ind\,Cat\,h.t}` occurrences are Grothendieck's fast cursive `\mathrm{Ind\,Cat\,hot}`; on `scan383` L29, the closeup settles `$H_{\overtyped{T}{C}}$ \inserted{ou $H$}.` (period before capital `Les`); on `scan383` L32, the struck mark sits directly underneath `C` (`\underset{\deleted{\illegible{checked: trait biffé}}}{C}_\infty(\underline t)`), not before `C`; on `scan383` L40, the scribbled deletion sits in subscript position (`H_{\deleted{\illegible{checked: 1 indice biffé}}}`).

3. **Minor pen self-corrections and ambiguous strokes intentionally left untouched:**
   - `157-2_scan192.tex` L5 (`\uline{$f$ dans Fibhot}` wavy underline rendered with standard Book VI `\uline`), L10 (`$f_!$ de $\mathrm{HOT}_W(S')$` fast-script `de`).
   - `157-2_scan198.tex` L11 (`(*)` darkened asterisk; `W_S^d` angular fast `d`), L23 (bottom arc labeled `\mathrm{id}` without drawn tip, kept as `bend right=16`).
   - `157-2_scan200.tex` L20 (`de l'objet`, small overwritten `a`/apostrophe retracing in `l'`).
   - `157-2_scan202.tex` L17 (`f_!^{\mathrm{lc}}`, strokes directly above `lc` belong to `-ts` of `correspondants` on the line above), L19 (slightly bold `(*).`).
   - `157-2_scan363.tex` L4 (retraced `\varphi`), L8 (`image` minor overwritten initial `im` strokes; first chain `$t_{n'}\to t_{n'-1}\mathrel{-}\ldots\mathrel{-}t_n$` has faint upward pen-lift hooks, left unchanged).
   - `157-2_scan364.tex` L4 (`syst.` slightly retraced `s`; heavily blackened `T` over unreadable underlying stem), L6 (retraced `le` before `ind-objet`), L13 (small aborted stroke before opening quotes of ```type''`).
   - `157-2_scan365.tex` L14 (`sur` before `$T,$` retraced over an aborted preposition; `\mathrm{Ind\,Cat\,hot}` capital/looped `H` retracing).
   - `157-2_scan366.tex` L8 (`également` compressed `-ment`), L23 (slightly retraced `c` in `(considéré` and top bar of `$T$,`).
   - `157-2_scan367.tex` L16 (`Cat.` darkened `t`), L18 (`\underline{\mathrm{Ch}}_\Sigma` retraced/overwritten `Ch` over unreadable initial letter).

4. **Authorial slips preserved verbatim (`14` entries in `READING_FLAGS.tsv`, all `his slip`):**
   - `157-2_scan192.tex` L10: `$i_{S'},i_{S'}$ et $j_{S'}j_{S'}$` (primed `S'` on all four inclusion functors and missing comma between `j_{S'}` and `j_{S'}` instead of `$i_S,i_{S'}$ et $j_S,j_{S'}$`).
   - `157-2_scan198.tex` L9 & L11: dotless `$v_X$` (L9) and `$v_{X'}$` (twice on L11) written for the canonical map `$i_X, i_{X'}$` (contrast dotted `$i_X$` in the diagram and after `où` on L9, and dotted `$i_{X'}$` on L13 and L17).
   - `157-2_scan199.tex` L2: feminine `d'une` paired with masculine `défini` for `$\xi$`.
   - `157-2_scan200.tex` L16: `\mathrm{pr}_1^{\Phi_S(X)}` omits the prime on `X'` in the top arrow of the cancelled square (contrast `\mathrm{pr}_1^{\Phi_S(X')}` on L22).
   - `157-2_scan201.tex` L4 & L12: left vertical arrow of `(*)` labeled `$j_X\times_S S'$` (leftward-hooked `j`) instead of `$i_X\times_S S'$`; L12 refers to the second square (L8–11) as `$(**)$` though Grothendieck omitted that label.
   - `157-2_scan364.tex` L10 (2 entries): subscript `0` dropped in `$\bigl(T_{/t}\bigr)_0=T_{0/t}$` (despite `$T_{/t_0}$` on L8), and RHS writes `$t_0\leq t_0$` (same variable on both sides, with anomalous superscript on the bound `$t$` before `$\in T_0$`) instead of `$t'\leq t_0$`.
   - `157-2_scan365.tex` L4: feminine pronoun `elle ne changerait pas` continuing masculine `le ``type'' de C` from p. 103 (`scan364` L13).
   - `157-2_scan366.tex` L23 (2 entries): `dans $C$` repeated both before `où $S_T=S\times T$.` and after the parenthetical (with a mid-sentence period before `(`); masculine `constant` paired with feminine `fibre`.
   - `157-2_scan383.tex` L16 & L36: underline omitted under `t'` in `$C_\infty(t')$` (L16); singular past participle `associé` paired with plural `Les hom ... sont compatibles` (L36).

5. **Remaining `\unsure` (`3`), settled `\illegible{checked: ...}` (`15`), and `medium`-confidence items (`18`):**
   - **Remaining `\unsure` (`3`):**
     - `157-2_scan364.tex` L10 (unchanged from base after closeup inspection): `$t^{\unsure{2|\tau}}$` — superscript on `$t$` genuinely resembles a tiny flat-topped `2` or `\tau` (definitely not a standard prime `'`).
     - `EXTRA-VI-C136046` (`157-2_scan364.tex` L13): `FR`: `\unsure{et|ou}` / `EN`: `\unsure{and|or}` — overwritten cluster between `b)` and `dans c)` clearly shows a tall `t` stem, ruling out plain clean `ou`, while remaining genuinely ambiguous between `et` and `ou`.
     - `EXTRA-VI-C136068` (`157-2_scan367.tex` L18): `FR`: `\unsure{paramètre|paramétrice}` (EN already `\unsure{parameter|parametrizing}`) — no second `t` stem for base `paramétrante`, while a distinct dotted stroke follows `paramétr-`.
   - **Settled `\illegible{checked: ...}` items (`15` total: `14` newly settled + `1` pre-existing verified):**
     - `EXTRA-VI-C136008` (`157-2_scan199.tex` L5): `\deleted{f^*\illegible{checked: 1 symbole biffé}}` / `\deleted{f^*\illegible{checked: 1 struck symbol}}`
     - `EXTRA-VI-C136009` (`157-2_scan199.tex` L5): `\overtyped{\illegible{checked: 2--3 lettres}}{\mathrm{hot}}_{S',W}` / `\overtyped{\illegible{checked: 2--3 letters}}{\mathrm{hot}}_{S',W}`
     - `EXTRA-VI-C136012` (`157-2_scan199.tex` L18): `\deleted{Or, \illegible{checked: 2 mots biffés}}` / `\deleted{Now, \illegible{checked: 2 struck words}}`
     - `EXTRA-VI-C136014` (`157-2_scan199.tex` L20): `{\alpha_{X'\deleted{\illegible{checked: 1--2 symboles biffés}}}}` / `{\alpha_{X'\deleted{\illegible{checked: 1--2 struck symbols}}}}`
     - `EXTRA-VI-C136022` (`157-2_scan200.tex` L9): `\deleted{\illegible{checked: formule biffée}}` / `\deleted{\illegible{checked: struck formula}}`
     - `EXTRA-VI-C136026` (`157-2_scan200.tex` L20): `(\mathrm{Cat}_{/S'})\deleted{\illegible{checked: symbole biffé d'indice $S$}}` / `(\mathrm{Cat}_{/S'})\deleted{\illegible{checked: struck symbol with subscript $S$}}`
     - `EXTRA-VI-C136034` (`157-2_scan202.tex` L1): `\mspage{14\overtyped{\illegible{checked: 1 chiffre}}{7}}` / `\mspage{14\overtyped{\illegible{checked: 1 digit}}{7}}`
     - `EXTRA-VI-C136044` (`157-2_scan364.tex` L8): `\deleted{\illegible{checked: 2--3 mots biffés} cat.}` / `\deleted{\illegible{checked: 2--3 struck words} cat.}`
     - `EXTRA-VI-C136049` (`157-2_scan365.tex` L4): `\deleted{\illegible{checked: 2--3 mots biffés}}` / `\deleted{\illegible{checked: 2--3 struck words}}`
     - `EXTRA-VI-C136061` (`157-2_scan366.tex` L10): `$\deleted{\illegible{checked: 1 lettre biffée}}\overtyped{I}{S}$` / `$\deleted{\illegible{checked: 1 struck letter}}\overtyped{I}{S}$`
     - `EXTRA-VI-C136062` (`157-2_scan366.tex` L23): `\inserted{\illegible{checked: 1 mot court (3 lettres)}} constant` / `\inserted{\illegible{checked: 1 short word (3 letters)}} constant`
     - `157-2_scan383.tex` L5 (pre-existing verified on closeup): `\deleted{\illegible{checked: enchevêtrement en exposant biffé, peut-être o ou C}}` / `\deleted{\illegible{checked: struck superscript tangle, possibly o or C}}`
     - `EXTRA-VI-C136074` (`157-2_scan383.tex` L16): `Ce\deleted{\illegible{checked: 1--2 mots biffés}} \inserted{système}` / `\deleted{\illegible{checked: 1--2 struck words}} \inserted{system}`
     - `EXTRA-VI-C136077` (`157-2_scan383.tex` L32): `\underset{\deleted{\illegible{checked: trait biffé}}}{C}_\infty(\underline t)` / `\underset{\deleted{\illegible{checked: struck mark}}}{C}_\infty(\underline t)`
     - `EXTRA-VI-C136080` (`157-2_scan383.tex` L40): `H_{\deleted{\illegible{checked: 1 indice biffé}}}` / `H_{\deleted{\illegible{checked: 1 struck subscript}}}`
   - **All `18` `medium`-confidence items:**
     - `EXTRA-VI-C136006` (`157-2_scan198.tex` L11): `déduite`
     - `EXTRA-VI-C136008` (`157-2_scan199.tex` L5): `\deleted{f^*\illegible{checked: 1 symbole biffé}}`
     - `EXTRA-VI-C136009` (`157-2_scan199.tex` L5): `\overtyped{\illegible{checked: 2--3 lettres}}{\mathrm{hot}}_{S',W}`
     - `EXTRA-VI-C136013` (`157-2_scan199.tex` L18): `\deleted{tout}`
     - `EXTRA-VI-C136028` (`157-2_scan200.tex` L20): `Cette relation \deleted{de} de commutativité`
     - `EXTRA-VI-C136033` (`157-2_scan201.tex` L17): `$\overtyped{\Phi}{\mathrm{p}}\mathrm{r}_1^X:X'\longrightarrow X$`
     - `EXTRA-VI-C136035` (`157-2_scan202.tex` L2): `tout`
     - `EXTRA-VI-C136037` (`157-2_scan202.tex` L15): `\deleted{relati}`
     - `EXTRA-VI-C136046` (`157-2_scan364.tex` L13): `\unsure{et|ou}`
     - `EXTRA-VI-C136051` (`157-2_scan365.tex` L8): `vasarde,`
     - `EXTRA-VI-C136054` (`157-2_scan365.tex` L12): `\overtyped{g}{\varphi}`
     - `EXTRA-VI-C136061` (`157-2_scan366.tex` L10): `$\deleted{\illegible{checked: 1 lettre biffée}}\overtyped{I}{S}$`
     - `EXTRA-VI-C136062` (`157-2_scan366.tex` L23): `\inserted{\illegible{checked: 1 mot court (3 lettres)}} constant`
     - `EXTRA-VI-C136063` (`157-2_scan366.tex` L23): `catégories fibrées`
     - `EXTRA-VI-C136065` (`157-2_scan367.tex` L16): `\deleted{I}`
     - `EXTRA-VI-C136068` (`157-2_scan367.tex` L18): `\unsure{paramètre|paramétrice}`
     - `EXTRA-VI-C136071` (`157-2_scan367.tex` L24): `\deleted{\pi_0}`
     - `EXTRA-VI-C136074` (`157-2_scan383.tex` L16): `Ce\deleted{\illegible{checked: 1--2 mots biffés}} \inserted{système}`
