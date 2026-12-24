# Open Decisions — Task 134_VI_F (cote 157-2, scans 148–159)

1. **French diplomatic transcription (`pages/fr/`) vs. English translation (`pages/en/`):**
   - *Case:* All 12 pages of *Les Dérivateurs* (cote `157-2`, scans `148–159`) were handwritten by Grothendieck in French.
   - *Decision:* Transcribed Grothendieck's exact diplomatic French in `out/pages/fr/157-2/` and propagated every scan-verified change faithfully into English in `out/pages/en/157-2/` (`69` `CHANGES_FR.tsv` rows and `69` `CHANGES_EN.tsv` rows), preserving existing English prose on unchanged lines and exact 1:1 line counts. All 8 settled `\illegible{checked: ...}` descriptions use French in `pages/fr/` and English in `pages/en/`. Grothendieck's shorthand `=` for *même* (`scan149` L24, `scan152` L3, `scan153` L21, `scan157` L7) retains the existing base `$\eqsim$` convention consistently.

2. **Major substantive corrections discovered on the scans:**
   - **Misread proper names and slang (`EXTRA-VI-C134044`, `C134034`):**
     - `157-2_scan156.tex` L3: Base read `à la \unsure{Cuba-Libre|Cuba-Serre|Cuba-Swan}`; closeup clearly reads **`à la Cartan-Serre`** (path-object factorization of Cartan–Serre).
     - `157-2_scan153.tex` L3: Base read `\inserted{(si je ne m'y suis \unsure{trompé})}`; closeup clearly reads **`\inserted{(si je ne m'y suis canulé)}`** (Grothendieck's signature slang; the vertical loop near `)` is the descender of `j` in `adjoints` on the line above).
   - **Slanted margin collision (`EXTRA-VI-C134013`, `157-2_scan149.tex` L26):** Base read `des morphismes de projection` in margin note `(**)`. The closeup shows the horizontal main-text word `de` (from `de définir $W_S^{\mathrm d}$`) crosses the slanted margin line, which actually reads **`des morphismes propres`** (`proper morphisms`), paralleling `des morphismes \uline{lisses}` (`smooth morphisms`) in margin note `(*)` directly above.
   - **Hallucinated interlinear insertion and false end-of-page deletion (`EXTRA-VI-C134055`, `C134056`, `157-2_scan157.tex` L27):** Base read `\deleted{\unsure{L'élément|les éléments}} \inserted{La \unsure{classe}} de flèches ... chgt. de \deleted{base}`. The closeup shows blank white paper above `L'\deleted{élément}` with **zero** interlinear `La classe` anywhere on the page (Grothendieck struck `élément` horizontally without writing a replacement noun, logged in `READING_FLAGS.tsv`), and plain uncancelled **`base`** at the end of the line (only a thin dry-pen drag tail trails rightward), completing `Hyp 4` before the new sentence `Cela implique donc que` on p. `103`.
   - **False cancellations (`EXTRA-VI-C134020`, `C134057`, `C134064`):**
     - `157-2_scan150.tex` L20: Base read `vérifiée \deleted{\unsure{si on|sans}} \unsure{suppose|supposé|suppos}`. The closeup shows uncancelled **`si on suppose`** with slight wet-ink bleed (no strike stroke), continuing smoothly onto p. `96` (`que $F=\mathrm{Fib}$...`).
     - `157-2_scan158.tex` L7: Base read `donc \deleted{toute} section`. The closeup shows plain uncancelled **`toute`** whose single horizontal crossbar connects both `t` stems.
     - `157-2_scan159.tex` L13: Base read `l'\uline{\deleted{\unsure{ens}}ensemble des`. The closeup shows a single underlined word **`l'\uline{ensemble des`** with a slight pen lift between `ens` and `emble`.
   - **Diagram arrow direction and layout corrections (`EXTRA-VI-C134021`, `C134022`, `C134023`, `C134050`):**
     - `157-2_scan151.tex` L5: Removed spurious phantom `\unsure{\vert|\uparrow}` and rendered both vertical arrows `f` and `f'` as plain dashes (`dash`) matching the scan.
     - `157-2_scan151.tex` L21–L22: In the cancelled square, base read downward arrows from `X` (labeled `\unsure{p|q}`) and `Y`. The closeup shows an unlabelled **upward** arrow `X' \arrow[u]` (the upward arrowhead was mistaken for `p|q`) and `p\in\mathrm{Fib}` between `Y'` and `Y` without a drawn shaft — explaining why Grothendieck cancelled the upside-down square and redrew it to the right with `X'\to Y'` on top.
     - `157-2_scan156.tex` L21: Base rendered the deleted bottom-left arrow between `\deleted{X}` and `S` as `\deleted{\xleftarrow{f_X}}`; the closeup shows an unmistakable rightward arrowhead pointing toward `S` (`\deleted{\xrightarrow{f_X}}`).
   - **Overwrites, line-order fix, and spurious margin specks (`EXTRA-VI-C134010`, `C134018`, `C134029`–`C134033`, `C134038`, `C134039`, `C134041`, `C134042`, `C134049`, `C134051`, `C134058`, `C134061`):**
     - `157-2_scan149.tex` L22: `$W_S^{\mathrm g}$` is visibly `$W_S^{\overtyped{\mathrm d}{\mathrm g}}$` (pairing with `\deleted{co}isom.`).
     - `157-2_scan150.tex` L17: Struck `soit` sits at the left margin directly above `que`, finishing the struck line `\deleted{résultera des axiomes de Qu. quel que soit}` rather than interrupting `quel que soit $\mathcal L$`.
     - `157-2_scan152.tex` L18 (`\margin{\unsure{*}}`) and `157-2_scan158.tex` L8 (`\margin{\unsure{''}}`): Both closeups show tiny stray ink flecks in the empty left margin; replaced with `%` to preserve exact line counts without introducing paragraph breaks.
     - `157-2_scan156.tex` L19: `\mathrm{Ch}(S)` is written directly over `S\times` (`\overtyped{S\times}{\mathrm{Ch}}(S)`).

3. **Minor pen self-corrections and ambiguous strokes intentionally left untouched:**
   - `157-2_scan148.tex` L6 (`\gamma(X)`, slight double pass on diagonal of `X`).
   - `157-2_scan149.tex` L22 (`(s'il`, slightly retraced opening parenthesis) and L36 (`f \times_S S'`, wide crossbar on second `f`).
   - `157-2_scan152.tex` L23 (`\mathrm{Ho}^{\mathcal L}_W(S)`, slight retracing on subscript `W`).
   - `157-2_scan153.tex` L9 (arrow label `i` under `\uline{pas} iso` shows a small dark left arch/retracing beneath bold `i`).
   - `157-2_scan155.tex` L17 (`et on gagne.`, slightly retraced `g`).
   - `157-2_scan156.tex` L26 (`\pi_1 p'`, slightly heavy slanted stroke `1` touching `\pi`).
   - `157-2_scan157.tex` L19 (`(\mathrm{Ch}(S),\inserted{\sigma_S)}`, insertion caret joins at comma) and L23 (slightly doubled comma after `de \mathrm{Fib},`).
   - `157-2_scan159.tex` L5 (`(\mathrm{Ens})`, retraced capital `E` over curved initial stroke).

4. **Authorial slips preserved verbatim (14 entries in `READING_FLAGS.tsv`, all `his slip`):**
   - `157-2_scan148.tex` L15 (`$\gamma$ transforme $W_S$ ds $W_S$` for `en isomorphismes`) and L19 (feminine `l'une` for masculine `des foncteurs`).
   - `157-2_scan149.tex` L28 (`Il n'y en est peut-être pas besoin`, blending `il n'y en a` and `il n'en est`).
   - `157-2_scan150.tex` L17 (`qu'un \deleted{tout changement de} $\in W$`, missing noun `morphisme`).
   - `157-2_scan151.tex` L17 (`g\in\mathrm{Fib}` missing overline for `\overline g\in\mathrm{Fib}`) and L19 (unclosed opening parenthesis `(appliquée au...`).
   - `157-2_scan155.tex` L10 (`C(X')\,(=C(C(X))`, missing third closing parenthesis).
   - `157-2_scan157.tex` L11 (`\overline f_{\overtyped{X}{C}(X)}` retaining overline from `\overline f_X`), L23 (`\mathrm{pr}_1^S\circ p` missing subscript `S` on `p_S`), and L27 (`L'\deleted{élément} de flèches`, missing replacement noun after striking `élément`).
   - `157-2_scan158.tex` L5 (`\mathrm{pr}_1\pi'` for `\mathrm{pr}_1 p'`) and L7 (`est dans $i_X$.` for `est dans $W$.`).
   - `157-2_scan159.tex` L13 (accented `à` for verb `a`, and `s'envoit` for `s'envoie`).

5. **Remaining `\unsure` (0), settled `\illegible{checked: ...}` (8), and `medium`-confidence items (11):**
   - **Remaining `\unsure`:** `0` (`66 / 66` base `\unsure` tags resolved or settled).
   - **Settled `\illegible{checked: ...}` items (8):**
     - `EXTRA-VI-C134008` (`157-2_scan149.tex` L22): `FR`: `\deleted{\illegible{checked: 1 mot biffé}}` / `EN`: `\deleted{\illegible{checked: 1 struck word}}` — thick horizontal strike obscures word before `sera`; rounded initial loop rules out `sera`.
     - `EXTRA-VI-C134036` (`157-2_scan153.tex` L17): `FR`: `\deleted{\illegible{checked: 2--3 caractères biffés}}` / `EN`: `\deleted{\illegible{checked: 2--3 struck characters}}` — heavily scribbled label over `X \to C(X)` cannot be safely read as `\rho i`.
     - `EXTRA-VI-C134037` (`157-2_scan153.tex` L18): `FR`: `\deleted{\illegible{checked: 1 caractère biffé}}` / `EN`: `\deleted{\illegible{checked: 1 struck character}}` — solidly blackened single character over `X \leftarrow C(X)`.
     - `EXTRA-VI-C134043` (`157-2_scan155.tex` L14): `FR`: `\deleted{\illegible{checked: 1 flèche biffée}}` / `EN`: `\deleted{\illegible{checked: 1 struck arrow}}` — zigzag scribble obscures lower horizontal arrow below `X \xrightarrow{i_X} C(X)` with no visible arrowhead direction.
     - `EXTRA-VI-C134053` (`157-2_scan157.tex` L15): `FR`: `\deleted{\illegible{checked: 2 caractères biffés}}` / `EN`: `\deleted{\illegible{checked: 2 struck characters}}` — two struck characters after `Quant à` not legibly `la`.
     - `EXTRA-VI-C134054` (`157-2_scan157.tex` L19): `FR`: `\illegible{checked: 1 caractère isolé}` / `EN`: `\illegible{checked: 1 isolated character}` — isolated uncancelled `G`-like abandoned start before displayed `\mathrm{Ch}(S)\rightrightarrows S`.
     - `EXTRA-VI-C134059` (`157-2_scan158.tex` L11): `FR`: `\deleted{\illegible{checked: 1 caractère biffé}}` / `EN`: `\deleted{\illegible{checked: 1 struck character}}` — solidly blackened character after `f_X`.
     - `EXTRA-VI-C134067` (`157-2_scan159.tex` L13): `FR`: `\deleted{\illegible{checked: 1--2 caractères biffés}}` / `EN`: `\deleted{\illegible{checked: 1--2 struck characters}}` — heavily blackened scribble immediately before `1_x`.
   - **All 11 `medium`-confidence items:**
     - `EXTRA-VI-C134003` (`157-2_scan148.tex` L3): `$C'\times_S \overtyped{S}{C}'$`
     - `EXTRA-VI-C134016` (`157-2_scan150.tex` L4): `Comme \deleted{$F$} $\mathcal L$`
     - `EXTRA-VI-C134035` (`157-2_scan153.tex` L3): `nous montre qu'ils`
     - `EXTRA-VI-C134038` (`157-2_scan153.tex` L23): `(\underline{\mathrm{Fib}}\,S)(\overtyped{F}{W}_S)^{-1}`
     - `EXTRA-VI-C134039` (`157-2_scan154.tex` L8): `C\overtyped{C}{(}C(X))`
     - `EXTRA-VI-C134047` (`157-2_scan156.tex` L17): `construira \inserted{$C($} $C_S(X)$`
     - `EXTRA-VI-C134048` (`157-2_scan156.tex` L19): `\deleted{C(X)} \&`
     - `EXTRA-VI-C134054` (`157-2_scan157.tex` L19): `Notons maintenant que \illegible{checked: 1 caractère isolé}`
     - `EXTRA-VI-C134055` (`157-2_scan157.tex` L27): `L'\deleted{élément} de flèches`
     - `EXTRA-VI-C134061` (`157-2_scan158.tex` L26): `et que $C(X),C(C(X))`
     - `EXTRA-VI-C134068` (`157-2_scan159.tex` L13): `\deleted{de} bien défini`
