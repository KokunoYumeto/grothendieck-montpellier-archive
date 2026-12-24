# Open Decisions — Task 121_VI_F (cote 134-7, scans 65–76)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-7_scan065.tex` to `134-7_scan076.tex`, *Pursuing Stacks* typescript pp. 506–517, folios 64–75) were written by Grothendieck in English. Base `fr/` and `en/` files were byte-identical on 11 pages and differed only on `134-7_scan065.tex` L29 (`FR: \margin{à la ligne}` vs `EN: \margin{new line}`) and L31 (`FR: \margin{id}` vs `EN: \margin{same}`).
   - *Decision:* Preserved identical diplomatic English prose across both `pages/fr/` and `pages/en/` (keeping the base L29/L31 margin translation on scan 65), while placing French editorial descriptions inside `\illegible{checked: ...}` in `pages/fr/` and English equivalents in `pages/en/` across all 14 settled `\illegible{checked: ...}` entries (`EXTRA-VI-C121001`, `EXTRA-VI-C121008`, `EXTRA-VI-C121010`, `EXTRA-VI-C121027`, `EXTRA-VI-C121035`, `EXTRA-VI-C121036`, `EXTRA-VI-C121077`, `EXTRA-VI-C121082`, `EXTRA-VI-C121091`, `EXTRA-VI-C121093`, `EXTRA-VI-C121094`, `EXTRA-VI-C121097`, `EXTRA-VI-C121125`, `EXTRA-VI-C121138`).

2. **Typewriter shift-release ghosts on `o` after `H`/`P` and `h` after `T`:**
   - *Case:* Grothendieck's typewriter frequently releases Shift slightly late after capital `H` or `T`, producing either a legible raised capital (`H` above `h` in `The`/`There`, `O` above `o` in `Hotab`) or a faint half-shifted upper/lower mechanical ghost arc around lowercase `o` in `Hot`/`Hotab`. Base inconsistently transcribed the latter as `\v{o}`, `\u{o}`, `\overtyped{o}{o}`, or `\unsure{o}`.
   - *Decision:* Where a distinct raised uppercase letter is crisply legible (`134-7_scan066.tex` L15 `T\overtyped{H}{h}e`, `134-7_scan068.tex` L6 & L24 `H\overtyped{O}{o}tab`, `134-7_scan072.tex` L16 `T\overtyped{H}{h}e`, `134-7_scan073.tex` L28 `H\overtyped{O}{o}tab`, `134-7_scan074.tex` L21 `T\overtyped{H}{h}ere`), recorded the shift-slip overtype uniformly. Where only a faint mechanical ghost arc appears around `o` (`134-7_scan067.tex` L44 `Hot`, `134-7_scan069.tex` L22 `Hot` and L44 `Hot$^\bullet$`, `134-7_scan074.tex` L23 `Hot$^\bullet$(0)` and L25 `Hotab(0)`), resolved to plain `Hot`/`Hotab` rather than encoding spurious diacritics or self-overtypes.

3. **Removal of English editorial tags inside `\margin{...}`:**
   - *Case:* Base placed English descriptive annotations inside `\margin{...}` in both `fr/` and `en/` on `134-7_scan068.tex` L49 (`\margin{$\widetilde{DP}$ (circled)}`) and `134-7_scan073.tex` L11 & L41 (`\margin{(H) [circled]}`) and L33 (`\margin{\{ [wavy bracket]}`), whereas circled marginal clarifications elsewhere (e.g. `134-7_scan065.tex` L20 `\margin{$n\geqslant -1$}`) carry no bracketed English tag.
   - *Decision:* Cleaned all four to diplomatic symbols/text (`\margin{$\widetilde{DP}$}`, `\margin{H}`, `\margin{$\{$}`), removing English editorial tags from `pages/fr/` and aligning all circled marginalia uniformly.

4. **Handwritten tildes on scan 75 (`\handwritten{\tilde{}}` -> `\overset{\handwritten{\sim}}{...}`):**
   - *Case:* Base `134-7_scan075.tex` encoded nine handwritten tildes over `H` and `K` (L7, L10, L11, L14 twice, L18 twice, L23, L26) as `\handwritten{\tilde{}}H` / `\handwritten{\tilde{}}K`, which typesets a floating empty tilde before the letter instead of over it.
   - *Decision:* Replaced all nine with `\overset{\handwritten{\sim}}{H}` / `\overset{\handwritten{\sim}}{K}`, matching both the ink (tilde centered directly over `H`/`K`) and the existing convention in `134-7_scan069.tex` and `134-7_scan074.tex`. Unmarked handwritten `\pi` and arrow symbols on lines not otherwise modified were left untouched to avoid gratuitous churn unless already verified on the same line.

5. **Inspected minor ink artefacts left plain (not over-annotated):**
   - Page-number metadata macros left plain despite overtyped digits in ink: `134-7_scan066.tex` L5 `\mspage{507}` (`7` over `6`), `134-7_scan070.tex` L5 `\mspage{511}` (`1` over `0`).
   - Pen retracings, key-bounce shadows, and faint specks inspected on closeups and left plain: `134-7_scan065.tex` L8 (`reflections`), L9 (`features`), L18 (`Lazare`), L19 (`unit)`), L30 (`k$_0$`), L38 (pen retracing on `re` of `There`); `134-7_scan066.tex` L12 (`Fo(G'G")`), L29 (`cells`); `134-7_scan070.tex` L11 (`around`), L17 (`The`), L26 (`)`), L34 (`whatever`, `X`), L35 (`then`); `134-7_scan074.tex` L12 (typed comma after `3` remains untouched directly beneath the insertion caret tip while a second handwritten comma follows `only`, recorded as `$3$ \inserted{only,},`); `134-7_scan076.tex` L14 (`dim`), L30 (diagonal pen slash touches `e` and `'` alongside `Ext^i` inside `\xout{the \deleted{$\mathrm{Ext}^{i}$}'s of $\underline{G}$}`, base markup kept).

6. **Settled `\illegible{checked: ...}` items (14 total) and `medium`-confidence decodes (4 total; 0 remaining `\unsure`):**
   - All 47 base `\unsure` tags were resolved (`0` remaining `\unsure`), and 7 of 10 base `\illegible` spans were resolved (6 decoded on enlarged closeups; 1 false deletion on `134-7_scan065.tex` L28 removed and relocated to the cancelled insertion caret on L29).
   - **14 items remain `\illegible{checked: ...}`** where ink obliteration or dense `x`-overstrikes genuinely prevent reading:
     - `EXTRA-VI-C121001` (`134-7_scan065.tex` L13): 1 letter obscured by `x` and ink blot after `with`.
     - `EXTRA-VI-C121008` (`134-7_scan065.tex` L27): 3 x-struck letters after `act` (begins with `s`, no `g` descender; not `ing`).
     - `EXTRA-VI-C121010` (`134-7_scan065.tex` L29): 1 pen-scribbled cancelled insertion word in caret above `system`.
     - `EXTRA-VI-C121027` (`134-7_scan066.tex` L27): 1 pen-blackened 6th character in `Jones'`.
     - `EXTRA-VI-C121035` (`134-7_scan067.tex` L28): 2 pen-blackened letters before `K_\pi` under lower arrow of diagram (2).
     - `EXTRA-VI-C121036` (`134-7_scan067.tex` L30): 1 pen-blackened letter before undeleted period under `\inserted{LH.}`.
     - `EXTRA-VI-C121077` (`134-7_scan070.tex` L21): 6-letter x-struck word beneath `\inserted[typed]{tower}` (3rd letter `g`, 4th tall ascender; word undecidable).
     - `EXTRA-VI-C121082` (`134-7_scan070.tex` L27): 2 pen-blackened letters after `looking up` (not x-struck `on`).
     - `EXTRA-VI-C121091` (`134-7_scan071.tex` L26): 1 x-struck subscript character beneath `(` in `\underline{Z}^{(e)}`.
     - `EXTRA-VI-C121093` (`134-7_scan071.tex` L32): 1 heavily x-struck character after `we`.
     - `EXTRA-VI-C121094` (`134-7_scan071.tex` L33): 1 heavily x-struck character inside `triangle`.
     - `EXTRA-VI-C121097` (`134-7_scan071.tex` L44): 2-character pen-blackened formula number before `5'` (not x-struck `4`).
     - `EXTRA-VI-C121125` (`134-7_scan073.tex` L26): 1 heavily x-struck letter after `\overset{\handwritten{def}}{=}`.
     - `EXTRA-VI-C121138` (`134-7_scan074.tex` L12): 2 heavily x-struck characters after `and`.
   - **4 items carry `confidence = medium`:**
     - `EXTRA-VI-C121015` (`134-7_scan065.tex` L40): `type\handwritten{,}` — curved pen stroke at the clipped right edge closes the parenthetical clause `, for a module free and of finite type,`, though its upper arc rises high like a closing parenthesis.
     - `EXTRA-VI-C121116` (`134-7_scan073.tex` L9): `sphere\overtyped{x}{s}` — final `s` is overstruck with `x`-like diagonals (alternative `sphere\xout{s}` rejected because plural `spheres` matches context).
     - `EXTRA-VI-C121164` (`134-7_scan075.tex` L37): `\overtyped{u}{\handwritten{y}}ield\xout{s}` — handwritten `y` and x-struck `s` are high-confidence; the underlying x-height letter shows the two top serifs and flat bottom-right foot serif of adjacent typed `u` (not `t`), rated `medium` due to heavy pen overlay.
     - `EXTRA-VI-C121184` (`134-7_scan076.tex` L31): `\deleted{\xout{, in order to asce}}` — 6x closeup of the 3rd letter of the truncated verb shows a solid left C-arc without the lower-right belly of adjacent `s` (`asce` for `ascertain`, preferred over `asse` for `assert`), rated `medium` because both `x`-strike and horizontal pen strike cross the letter.
