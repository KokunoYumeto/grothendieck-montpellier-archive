# Open Decisions — Task 156_VI_F (cote 157-4 scans 394–400, 402–405; cote 157-5 scan 002)

1. **French diplomatic transcription (`pages/fr/`) vs. English translation (`pages/en/`) and cote boundary:**
   - *Case:* All 12 handwritten pages of *Les Dérivateurs* (`410` lines total) cross the archival boundary from cote `157-4` (`11` pages: scans `394–400` and `402–405`; MS pp. `118–124`, `\textcircled{1}`, unnumbered scratch sheet, `\textcircled{2}`, inverted unnumbered scratch sheet; archive sheets `393–399`, `401–404`) to cote `157-5` (`1` page: scan `002`, folder cover `XVII Catégories de Modèles (3) : / Cat. à cofibrations etc`, archive sheet `1`), with distinct English translations in `base_pages/en/<cote>/`.
   - *Decision:* Applied all `87` scan-verified diplomatic corrections in `out/pages/fr/157-4/` (`11` pages) and `out/pages/fr/157-5/` (`1` page) and propagated all `83` English-affecting edits into `out/pages/en/157-4/` (`11` pages) and `out/pages/en/157-5/` (`1` page), preserving existing English prose on unchanged lines, exact 1:1 line counts (`71` modified lines in `fr`, `68` modified lines in `en`), `$` parity, and brace balance. Four French-only edits leave the corresponding English prose unchanged: `EXTRA-VI-C156002` (`scan394` L29 masculine `est associé`, where EN already reads `is associated`), `EXTRA-VI-C156028` (`scan398` L22 indicative `que $W$ est`, where EN already reads `that $W$ is`), `EXTRA-VI-C156032` (`scan399` L18 abbreviated `fondt.`, where EN already reads `fundamental`), and `EXTRA-VI-C156041` (`scan402` L22 phonetic `que sa implique`, where EN preserves fluent `that this implies`). All `16` settled `\illegible{checked: ...}` descriptions in `pages/fr/` and `16` in `pages/en/` use strictly French wording in `pages/fr/` and strictly English wording in `pages/en/`.

2. **Major substantive corrections discovered on the scans:**
   - *Prose, preposition, abbreviation, grammar, and punctuation fixes (`EXTRA-VI-C156001–C156002`, `C156004–C156006`, `C156008–C156009`, `C156011–C156017`, `C156022–C156037`, `C156040–C156042`, `C156060`, `C156065–C156066`, `C156073–C156074`, `C156078–C156080`, `C156086–C156087`):*
     - On `157-4_scan394` L4, base `de $\mathrm{Cat}$` misread plain ink `dans $\mathrm{Cat}$` (matching `dans 7.6` on L7, unlike short `de` in `de $\mathrm{Cat}$)` on L3); on L29, base `associée` misread masculine `associé` agreeing with `$W$`.
     - On `157-4_scan395` L1, base `\mspage{\unsure{119|149}}` resolves to `\mspage{1\overtyped{4}{1}9}` (bold vertical `1` overwritten over `4`, between MS pp. `118` and `120`); on L9, `$W$-` is inserted interlinearly above `$f$` and `lisse` (`\inserted{$W$-}lisse,`); on L11, `(6)` is circled `\textcircled{6}`; on L16, `\deleted{résultat}` is plain under `substance`; on L30–31, `qu'on` and `définit` (no period) are unambiguous; on L33, `(formes faibles),` is unmistakable.
     - On `157-4_scan396` L3–4 and L9, all five `\unsure` tags resolve cleanly (`dans`, `\deleted{,}`, `(d'in-opposition),`, `des`, `$W$-fibrations`).
     - On `157-4_scan397` L9, `envie` is clear under the slanted marginal overlap; on L13, rotating the slanted left margin note upright confirms `l'on` along the baseline of `qui assure que`, while the struck word before `$W=W_D$` and the scribbled subscript after `$D$` (where `$D$` overwrites `H`, almost certainly cancelling `HOT_W` as `$D=\mathrm{HOT}_W$` follows immediately) are settled to `\illegible{checked: ...}`.
     - On `157-4_scan398` L4, L7, L12–13, `tout`, `le`, ``` ``engins'' ```, `élémentaires)` (removing the false base cancellation `\deleted{\unsure{abs}}`, where initial `él` is merely retraced), and `un` all resolve cleanly. On L21, the insertion `\inserted{(ou $\mathrm{Loc}(3\ \mathrm{bis},6'\mathrm{a},8)$}` closes with a single parenthesis (omitting the outer closing `)`), and on L22, base `soit` misread indicative `est` (matching indicative `satisfait` on `scan399` L2).
     - On `157-4_scan399` L2, L7, L14, L18, L20, `satisfait`, `6.4` (corroborated by $\widetilde{\mathbb{W}}_\infty$ on MS p. `87`, `scan363`), `\deleted{affirmant}`, `fondt.` (clear crossed `t` before period), and `cela` are confirmed.
     - On `157-4_scan400` L11, L13, L21, L23, `\deleted{sem}`, `\deleted{plutôt}` (clear `l-u-t-o-t` ascenders ruling out `théori`), feminine `importante` (continuing `tante` on L22), and `intuitions` resolve cleanly.
     - On `157-4_scan402` L21–22, `(Histoire` is plain, `ça` reads phonetic `sa`, and there is no period after `$\mathrm{Loc}(3\ \mathrm{bis})$`.
     - On `157-4_scan404` L2, L19, L23, `définit`, `\deleted{dérivateur}`, and `non` resolve cleanly, and the spurious trailing period after `\in W` on L19 was removed.
     - On `157-4_scan405` (rotated 180 degrees upright), L11 resolves `p.~264`, `à faire rajout`, and `\deleted{$X_{0}$}`.
     - On `157-5_scan002` L5, both cover-sheet doubts resolve to `cofibrations` and `etc` (no period before the tractor-feed perforation).
   - *Overwrites, cancellations, and diagram/symbol fixes (`EXTRA-VI-C156038–C156039`, `C156044`, `C156046`, `C156048–C156051`, `C156053–C156058`, `C156061–C156063`, `C156068`, `C156071–C156072`, `C156075`, `C156081–C156085`):*
     - On `157-4_scan402`, L10 restores the diagonal cancellation `\deleted{\mathrm{I}^{\circ})}`; L15 restores `\overtyped{)}{\mathrm{b}}\mathrm{is})`; L29 and L54 restore `\overtyped{\mathrm{a}}{\mathrm{b}}` in `\mathrm{Loc}(6'\mathrm{b})`; L30 and L55 resolve `\deleted{\prime}` on `6`; L43 resolves `\mathrm{II}_{\mathrm{e}}` (two vertical stems); L45–47 restore the three-line overwrite `\overtyped{\mathrm{Der}}{\mathrm{Loc}}` (replacing base `\deleted{\unsure{\mathrm{D}}}\mathrm{Loc}`); L56–58 resolve `\deleted{D_{W_{\omega}}}` (where `W_\omega` visibly peeks beneath the scribble) and `\deleted{,}`.
     - On `157-4_scan403`, L5 resolves `\mathscr{X}` (matching L12, L27, L35), L27 resolves `\varphi_{Q}:` and `\mathscr{X}_{\overtyped{Q}{D}}`, and L28 fixes the duplicate-option base tag `\inserted{(via \unsure{a)|a})}` to `\inserted{(via a)}`.
     - On `157-4_scan404`, L5 resolves `6^{\deleted{\prime}}\mathrm{a}` (prime cancelled by two short horizontal bars, matching `scan402` L30, L55); rotating the slanted left margin note on L9–10 upright removes spurious `\unsure{\swarrow|Y}` leaving `\downarrow` and confirms `7\deleted{\mathrm F}`; L28 resolves `\deleted{X\sim Y_{W}}` (single wavy tilde under the horizontal cancellation stroke).
     - On `157-4_scan405` (upright), L27 adds `no head` to both span arrows from `$X_0$` to `$X_1$` and `$X_2$`; L42 resolves `\circ`; L52–53 resolve `X_{1}` and `\mathscr X`; L55 resolves `\overset{\downarrow}{X'_1}` (the downward arrowhead continuing the interrupted vertical `$W$` arrow from `$X_1$` to `$X'_1$`).

3. **Minor pen self-corrections and verified structures intentionally left untouched:**
   - `157-4_scan394`: L11 and L18 slanted left/right margin notes rotated upright and verified verbatim; L13 `Les` retraced over initial curved stroke (`S`/`L'`); L25 `le` retraced over an initial curved stroke before `prédérivateur`.
   - `157-4_scan395`: L4 `f` in `p^* f_!` lightly retraced; L12 `p.~199.` verified verbatim in ink (cross-reference to earlier chapter pagination, cf. `p.~264` on `scan405` L11); L24 `(+\mathrm{Loc}(1\ \mathrm{ter})\deleted{3\ \mathrm{bis})})` verified (`)` inserted over comma before X-cancelled `3 bis)`).
   - `157-4_scan396`: L10 slight retracing on `toutes`; L14 `$\mathrm{Loc}(6\mathrm{a},8,9)$` (without prime) verified intentional; L17 `\ArchiveWord{$=$}{même}` verified.
   - `157-4_scan397`: L8 slight pen loop on `important`; L11 `sur` verified beneath slanted `l'axiome`; L22 `affecte` retraced.
   - `157-4_scan398`: L9 slanted left margin note rotated upright and verified verbatim.
   - `157-4_scan400`: L12 `\inserted{jusqu'à présent}` verified with no trailing comma (hook belongs to insertion bracket); L19 `d'application` lightly retraced; L24 four trailing dots `....` verified.
   - `157-4_scan403`: all four diagrams and two oblique cancellation strokes verified verbatim.
   - `157-4_scan404`: cube diagram vertices/labels (L46–53) and upside-down printed letterhead (`MINISTERE DE L'EDUCATION NATIONALE` / `Inspection Académique de Vaucluse`, L55–62) rotated 180 degrees upright and verified verbatim.
   - `157-4_scan405`: L5 `Y\arrow[d,Rightarrow]` (parallel bars with left barb) and L34 uppercase `\mathrm{Cof}_{W}` vs. lowercase `\mathrm{cof}_{W}` verified verbatim.

4. **Authorial slips preserved verbatim (`18` entries in `READING_FLAGS.tsv`, all `his slip`: `17` `sure`, `1` `likely`):**
   - *Mathematical and structural slips:* `scan399` L3 (`$2^{\circ})$` following `a)` on `scan398` L22) and L6 (plain `$W_{\infty}$` omitting blackboard-bold double bar); `scan404` L28 (incomplete `X'\ne{}` omitting `\varnothing`) and L38 (`si $X_0\ne\varnothing$.` instead of `si $S_0\ne\varnothing$.` right after `X_0=\varnothing\to S_0` on L37).
   - *Leftover punctuation, unclosed parentheses, missing verb, duplicated abbreviation, spelling/accent slips, and missing arrowheads:* `scan395` L21 (leftover comma in `\mathrm{Loc}(3\ \mathrm{bis},)`); `scan397` L13 (struck verb after `l'on` with no replacement before `$W=W_D$`); `scan398` L21 (missing outer closing `)` in `\inserted{(ou $\mathrm{Loc}(3\ \mathrm{bis},6'\mathrm{a},8)$}`); `scan399` L2 (repeated `i.e.` from bottom of `scan398` L22); `scan400` L8 (period `.` instead of `)` after `d'homotopie.` before lowercase `et` on L9); `scan402` L19 (`ou` omitting grave accent for `où`) and L22 (`sa` for `ça` and omitted final period, marked `likely`); `scan403` L20 (missing outer `)` in `(Moyennant $\mathrm{Loc}(6\mathrm{a})$`) and L28 (single `)` in `\inserted{(via a)}`); missing arrowheads on `scan404` L19 (`X\to Y`), L23 (`X_{/s}\to Y_{/s}`), L26 (`X_{/s}\to Y_{/s}`), L37 (`X_0=\varnothing\to S_0`), and `scan405` L27 (`X_0\arrow[ur,no head]\arrow[dr,no head]`).

5. **Doubt marks (`2` remaining `\unsure`, `16` FR / `16` EN settled `\illegible{checked: ...}`, `28` `medium`-confidence items):**
   - **Remaining `\unsure` (`2` in FR and `2` in EN, out of `77` base doubt marks; `75 / 77` fully resolved or settled):**
     - `157-4_scan398.tex` L15: `\unsure{plus ou moins fin|fixé une fois}` / `\unsure{more or less fine|fixed once}`. Even after direct paleographic comparison against Grothendieck's own `fixé` (`scan078`), `une fois` (`scan074`), `plus` (`scan397`, `scan398`, `scan399`), `moins` (`scan399`), and `finis` (`scan394`), the rapid three-word cursive sequence remains genuinely ambiguous (`fixé une fois` matches the three-word count and initial `f` stem, whereas the first word lacks a visible `x`/acute accent and the third word's single final arch closely resembles `fin,`). Retained unchanged.
     - `157-4_scan404.tex` L2: `$\mathbb W_{\unsure{\xi|?}}$` (same in EN). Mathematically $\mathrm{Cat}\to\Delta^1$ defines the $(-1)$-equivalence localizer $\mathbb{W}_{-1}$ ($X\to Y\in W\iff (X=\varnothing\Leftrightarrow Y=\varnothing)$), but the cramped retraced subscript below the right stroke of `$\mathbb W$` remains genuinely ambiguous between a provisional `\xi` and `?` even at 2.2x zoom. Retained unchanged.
   - **Settled `\illegible{checked: ...}` items (`16` FR / `16` EN):**
     - `EXTRA-VI-C156007` (`157-4_scan395.tex` L21): `\deleted{\illegible{checked: 1--2 symboles biffés}}` / `\deleted{\illegible{checked: 1--2 struck symbols}}`
     - `EXTRA-VI-C156010` (`157-4_scan395.tex` L33): `\deleted{des \illegible{checked: 1 mot court biffé}}` / `\deleted{of the \illegible{checked: 1 short struck word}}`
     - `EXTRA-VI-C156019` (`157-4_scan397.tex` L13): `\deleted{\illegible{checked: 1 mot court biffé}}` / `\deleted{\illegible{checked: 1 short struck word}}`
     - `EXTRA-VI-C156020` (`157-4_scan397.tex` L13): `$W=W_{D}\deleted{\illegible{checked: 1 indice biffé}}$` / `$W=W_{D}\deleted{\illegible{checked: 1 struck subscript}}$` (note: `$D$` overwrites `H`; context strongly suggests `HOT_W` as `$D=\mathrm{HOT}_W$` follows immediately, but the scribbled remainder is illegible)
     - `EXTRA-VI-C156021` (`157-4_scan397.tex` L20): `\deleted{\illegible{checked: 1 lettre biffée}}` / `\deleted{\illegible{checked: 1 struck letter}}`
     - `EXTRA-VI-C156043` (`157-4_scan402.tex` L26): `\deleted{\illegible{checked: 1 chiffre biffé}}\mathrm{I}` / `\deleted{\illegible{checked: 1 struck numeral}}\mathrm{I}`
     - `EXTRA-VI-C156045` (`157-4_scan402.tex` L29): `\mathrm{Loc}(4\deleted{\illegible{checked: 1--2 caractères biffés}}\mathrm{b})` / `\mathrm{Loc}(4\deleted{\illegible{checked: 1--2 struck characters}}\mathrm{b})` (context suggests `a_0`, but ink is obliterated)
     - `EXTRA-VI-C156047` (`157-4_scan402.tex` L36): `\deleted{\mathrm{Loc}(\illegible{checked: 1--2 caractères biffés}}` / `\deleted{\mathrm{Loc}(\illegible{checked: 1--2 struck characters}}`
     - `EXTRA-VI-C156052` (`157-4_scan402.tex` L53): `\deleted{\illegible{checked: 1 signe biffé}},` / `\deleted{\illegible{checked: 1 struck mark}},`
     - `EXTRA-VI-C156059` (`157-4_scan403.tex` L13): `\deleted{\illegible{checked: 2--3 lettres biffées}}amalgamée` / `\deleted{\illegible{checked: 2--3 struck letters}}amalgamated`
     - `EXTRA-VI-C156064` (`157-4_scan403.tex` L29): `\deleted{$\illegible{checked: 1 lettre biffée}_{W}$}` / `\deleted{$\illegible{checked: 1 struck letter}_{W}$}`
     - `EXTRA-VI-C156067` (`157-4_scan404.tex` L5): `\deleted{\illegible{checked: 1--2 caractères biffés}},` / `\deleted{\illegible{checked: 1--2 struck characters}},`
     - `EXTRA-VI-C156069` (`157-4_scan404.tex` L6): `\deleted{\illegible{checked: 1 expression biffée}}` / `\deleted{\illegible{checked: 1 struck expression}}`
     - `EXTRA-VI-C156070` (`157-4_scan404.tex` L9): `\deleted{\illegible{checked: 1 signe biffé}}` / `\deleted{\illegible{checked: 1 struck mark}}`
     - `EXTRA-VI-C156076` (`157-4_scan404.tex` L30): `\deleted{\illegible{checked: 1 expression biffée}}` / `\deleted{\illegible{checked: 1 struck expression}}`
     - `EXTRA-VI-C156077` (`157-4_scan404.tex` L45): `{\deleted{\illegible{checked: 1 lettre biffée}}}` / `{\deleted{\illegible{checked: 1 struck letter}}}` (context suggests `W`, but ink is obliterated)
   - **All `28` `medium`-confidence items:**
     - `EXTRA-VI-C156002` (`157-4_scan394.tex` L29): `si $W$ est associé à`
     - `EXTRA-VI-C156007` (`157-4_scan395.tex` L21): `\deleted{\illegible{checked: 1--2 symboles biffés}}`
     - `EXTRA-VI-C156010` (`157-4_scan395.tex` L33): `\deleted{des \illegible{checked: 1 mot court biffé}}`
     - `EXTRA-VI-C156018` (`157-4_scan397.tex` L13): `qui assure que l'on`
     - `EXTRA-VI-C156020` (`157-4_scan397.tex` L13): `$W=W_{D}\deleted{\illegible{checked: 1 indice biffé}}$`
     - `EXTRA-VI-C156021` (`157-4_scan397.tex` L20): `\deleted{\illegible{checked: 1 lettre biffée}} les`
     - `EXTRA-VI-C156034` (`157-4_scan400.tex` L11): `\deleted{sem} semble`
     - `EXTRA-VI-C156035` (`157-4_scan400.tex` L13): `\deleted{plutôt}`
     - `EXTRA-VI-C156041` (`157-4_scan402.tex` L22): `que sa implique`
     - `EXTRA-VI-C156043` (`157-4_scan402.tex` L26): `\deleted{\illegible{checked: 1 chiffre biffé}}\mathrm{I}\quad`
     - `EXTRA-VI-C156045` (`157-4_scan402.tex` L29): `\mathrm{Loc}(4\deleted{\illegible{checked: 1--2 caractères biffés}}\mathrm{b})`
     - `EXTRA-VI-C156047` (`157-4_scan402.tex` L36): `\deleted{\mathrm{Loc}(\illegible{checked: 1--2 caractères biffés}}`
     - `EXTRA-VI-C156048` (`157-4_scan402.tex` L43): `\mathrm{II}_{\mathrm{e}}`
     - `EXTRA-VI-C156052` (`157-4_scan402.tex` L53): `8\deleted{\mathrm{bis}})\deleted{\illegible{checked: 1 signe biffé}},`
     - `EXTRA-VI-C156055` (`157-4_scan402.tex` L56): `7\deleted{D_{W_{\omega}}}`
     - `EXTRA-VI-C156056` (`157-4_scan402.tex` L57): `\deleted{,}`
     - `EXTRA-VI-C156057` (`157-4_scan402.tex` L58): `7\deleted{D_{W_{\omega}}}`
     - `EXTRA-VI-C156059` (`157-4_scan403.tex` L13): `\deleted{\illegible{checked: 2--3 lettres biffées}}amalgamée`
     - `EXTRA-VI-C156062` (`157-4_scan403.tex` L27): `\mathscr{X}_{\overtyped{Q}{D}}`
     - `EXTRA-VI-C156064` (`157-4_scan403.tex` L29): `\deleted{$\illegible{checked: 1 lettre biffée}_{W}$}`
     - `EXTRA-VI-C156067` (`157-4_scan404.tex` L5): `\deleted{\illegible{checked: 1--2 caractères biffés}},`
     - `EXTRA-VI-C156068` (`157-4_scan404.tex` L5): `6^{\deleted{\prime}}\mathrm{a}`
     - `EXTRA-VI-C156069` (`157-4_scan404.tex` L6): `\deleted{\illegible{checked: 1 expression biffée}}`
     - `EXTRA-VI-C156070` (`157-4_scan404.tex` L9): `\deleted{\illegible{checked: 1 signe biffé}}`
     - `EXTRA-VI-C156072` (`157-4_scan404.tex` L10): `7\deleted{\mathrm F}`
     - `EXTRA-VI-C156075` (`157-4_scan404.tex` L28): `\deleted{X\sim Y_{W}}`
     - `EXTRA-VI-C156076` (`157-4_scan404.tex` L30): `\deleted{\illegible{checked: 1 expression biffée}}`
     - `EXTRA-VI-C156077` (`157-4_scan404.tex` L45): `{\deleted{\illegible{checked: 1 lettre biffée}}}`
