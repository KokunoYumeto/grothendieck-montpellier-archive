# Open Decisions — Task 126_VI_F (cote 134-8, scans 16–27)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/` (including base divergence on scan 26 L23):**
   - *Case:* All 12 pages (`134-8_scan016.tex` to `134-8_scan027.tex`, *Pursuing Stacks* typescript pp. 569–580, folios 15–26) were written by Grothendieck in English. Base `fr/` and `en/` were byte-identical on 11 pages and differed only on `134-8_scan026.tex` L23 (`FR: \deleted{\xout{\unsure{et}}}` vs `EN: \deleted{\xout{\unsure{and}}}`). High-resolution inspection of the scan shows typed `f` followed by a superscript minus `-` under `xx` and diagonal pen slashes (an aborted start of `f^{-1}` before `I_1 =`), neither `et` nor `and`.
   - *Decision:* Resolved `134-8_scan026.tex` L23 to `\deleted{\xout{f^{-}}}` in both `pages/fr/` and `pages/en/`, and used French editorial descriptions inside `\illegible{checked: ...}` in `pages/fr/` with matching English descriptions in `pages/en/` across all 23 settled illegible spans.

2. **Handwritten word-separation bars (`134-8_scan019.tex` L21 and L36):**
   - *Case:* On `134-8_scan019.tex` L21 (`$d_{f}$\handwritten{|}is`) and L36 (`g\handwritten{/}"proper"`), Grothendieck drew a vertical or slanted pen stroke to separate words where the typewriter lacked a space.
   - *Decision:* Removed the literal `|` and `/` macros and restored plain word spaces (`$d_{f}$ is`, `g "proper"`), keeping the missing space in `"proper"and` on L36 verbatim as an authorial typing slip (`READING_FLAGS.tsv`).

3. **Typewriter overtypes vs mechanical key bounce, clogged ribbon impressions, and ambiguous pen reinforcement:**
   - *Case:* Unmistakable overtypes with legible underlying glyphs were transcribed with `\overtyped{old}{new}` (or `\overtyped{old}{\handwritten{new}}` when corrected in pen), while mechanical shift-release double-strikes of the same letter encoded in the base (`134-8_scan023.tex` L15 `One`, L16 `The`, L29 `The`, L33 `Instead`) were simplified to plain text. The following minor marks were inspected on enlarged closeups and left untouched rather than fabricated:
     - Clogged bowls or heavy same-letter strikes: `134-8_scan016.tex` L7 (`models`), `134-8_scan017.tex` L20 (`scenting`), L22 (`once`), L41 (`cohomologi-`), L44 (`of`), L45 (`which`); `134-8_scan018.tex` L32 (`and`), L40 (`Poincaré`); `134-8_scan019.tex` L18 (`(5)`), L26 (`Rg_*`), L29 (comma), L44 (`The`); `134-8_scan020.tex` L16 (`with`), L27 (`\xout{al}` trailing `x`); `134-8_scan021.tex` L48 (`$I^o$`); `134-8_scan022.tex` L28 (`above\overtyped{,}{.}`), L39 (`criterion`); `134-8_scan024.tex` L16 (`suitable`), L19 (`with`), L34 (`generally`); `134-8_scan025.tex` L44 (`fibers`, pen-reinforced stem on `b`); `134-8_scan026.tex` L20 (heavy overstrike/ink reinforcement on `y` and `0` in the `tikzcd` diagram).
     - Ink blots or scanner-edge artifacts: `134-8_scan016.tex` L41 (stray ribbon-edge speck above `n` in `One`), `134-8_scan024.tex` L31 (solid ink blot covering `fl` in `full-fledged` with no replacement), `134-8_scan024.tex` L42 (`shoul` clipped at right scan edge, already noted in base comment on L43).

4. **Settled `\illegible{checked: ...}` items (23 total; 0 remaining `\unsure`):**
   - All **40 / 40** base `\unsure` tags were resolved on enlarged closeups (`0` remaining). Of the **8** base `\illegible{1}` spans, **2** were decoded (`134-8_scan019.tex` L25 `smooth,` and L39 `of not`) and **6** remain settled `\illegible{checked: ...}`; an additional **17** spans previously carrying guessed or `\unsure` letters under heavy blackening/overwriting were conservatively converted to settled `\illegible{checked: ...}` rather than fabricated:
     - `EXTRA-VI-C126011` (`134-8_scan016.tex` L33): `sense,\deleted{\illegible{checked: 1 lettre noircie}} via` — Single x-height letter completely pen-blackened after comma, not parenthesis.
     - `EXTRA-VI-C126015` (`134-8_scan016.tex` L41): `\overtyped{\illegible{checked: 1 mot recouvert}}{\handwritten{choice}}!` — Handwritten choice overwrites obscured typed word starting co.
     - `EXTRA-VI-C126019` (`134-8_scan017.tex` L10): `dually,\deleted{\illegible{checked: 1 lettre noircie}}` — Single x-height letter obliterated by solid pen ink, not legible s.
     - `EXTRA-VI-C126024` (`134-8_scan017.tex` L20): `\xout{\illegible{checked: 1 lettre noircie}}scenting` — Single x-struck and pen-blackened letter before scenting.
     - `EXTRA-VI-C126030` (`134-8_scan017.tex` L42): `smooth'',\deleted{\illegible{checked: 1 caractère noirci}}` — Single pen-blackened character after comma, no typed x.
     - `EXTRA-VI-C126040` (`134-8_scan018.tex` L20): `reasonable\xout{\illegible{checked: 1 signe noirci}}` — X-struck and pen-blackened mark after reasonable, not handwritten comma.
     - `EXTRA-VI-C126043` (`134-8_scan018.tex` L35): `di\xout{\illegible{checked: 1 lettre rayée}}screte` — Single illegible letter struck by x inside discrete.
     - `EXTRA-VI-C126046` (`134-8_scan018.tex` L39): `groups,\xout{\illegible{checked: 1 lettre rayée}}` — Typed x plus heavy pen strokes blacken tall letter after comma.
     - `EXTRA-VI-C126050` (`134-8_scan019.tex` L16): `\deleted{\illegible{checked: 1 caractère noirci}}\inserted{$f^{!}\overset{\mathrm{def}}{=}$}$i^{*}\circ g^{!}$` — Char before i* fully pen-blackened; mark after g! is smudge, not arrow.
     - `EXTRA-VI-C126077` (`134-8_scan020.tex` L44): `\uline{finite ordered sets}\xout{\illegible{checked: 1 signe rayé}}\handwritten{,} \deleted{\uline{say},}` — X-struck mark before handwritten comma; underline continues through deleted say.
     - `EXTRA-VI-C126088` (`134-8_scan021.tex` L45): `\xout{\illegible{checked: 1 lettre rayée}}for` — Clogged x-height letter under x-strike with no ascender, not f.
     - `EXTRA-VI-C126092` (`134-8_scan022.tex` L29): `\xout{\illegible{checked: 1 lettre rayée}i}` — First letter obscured under heavy x, second letter plainly i.
     - `EXTRA-VI-C126109` (`134-8_scan023.tex` L27): `that\xout{\illegible{checked: 2 lettres noircies}}` — Two x-struck and pen-blackened characters after that.
     - `EXTRA-VI-C126126` (`134-8_scan024.tex` L21): `\inserted{\deleted{\illegible{checked: 1 mot rayé}}} not` — Struck interlinear word; curved stroke before not is bracket, not paren.
     - `EXTRA-VI-C126128` (`134-8_scan024.tex` L31): `hopefully\xout{\illegible{checked: 1 lettre rayée}},` — Obscured x-height letter under x-strike before comma, no comma tail.
     - `EXTRA-VI-C126139` (`134-8_scan025.tex` L12): `\xout{\illegible{checked: 1 signe rayé}}` — Lowered x-struck mark after coefficients, underlying sign obscured.
     - `EXTRA-VI-C126153` (`134-8_scan026.tex` L24): `subject\xout{\illegible{checked: 1 lettre noircie}}` — Single x-struck letter fully blackened after subject, illegible.
     - `EXTRA-VI-C126158` (`134-8_scan026.tex` L34): `\overtyped{\illegible{checked: 1 caractère recouvert}}{\handwritten{4}}` — Handwritten 4 overwrites obscured typed x-height character.
     - `EXTRA-VI-C126166` (`134-8_scan027.tex` L14): `the \overtyped{\illegible{checked: 1 lettre recouverte}}{\handwritten{m}}aps` — Bold handwritten m overwrites obscured typed letter before aps.
     - `EXTRA-VI-C126170` (`134-8_scan027.tex` L16): `fibers.\deleted{\illegible{checked: 1 caractère noirci}}` — Heavily pen-cancelled character after fibers., underlying glyph obscured.
     - `EXTRA-VI-C126172` (`134-8_scan027.tex` L23): `digression\deleted{\illegible{checked: 1 signe noirci}}` — Solid black pen blot obliterates punctuation mark after digression.
     - `EXTRA-VI-C126180` (`134-8_scan027.tex` L40): `objects\deleted{\illegible{checked: 1 signe noirci}}` — Dense pen zigzag completely obscures mark after objects.
     - `EXTRA-VI-C126181` (`134-8_scan027.tex` L42): `asum\deleted{\illegible{checked: 1 lettre noircie}}ptions,` — Single typed letter pen-blackened between m and p in asumptions.

5. **Medium-confidence readings (6 total):**
   - `EXTRA-VI-C126003` (`134-8_scan016.tex` L16): `\overtyped{L}{\handwritten{R}}f_!` — Bold handwritten R over typed letter with bottom-left L serif.
   - `EXTRA-VI-C126023` (`134-8_scan017.tex` L20): `\xout{wari}` — Four x-struck letters show w, a, r hook, and i dot.
   - `EXTRA-VI-C126045` (`134-8_scan018.tex` L36): `\overtyped{t}{\handwritten{a}} target` — Typed t stem and crossbar visible beneath bold handwritten a.
   - `EXTRA-VI-C126072` (`134-8_scan020.tex` L36): `\overtyped{t}{c}a\inserted{n}onically` — Typed c over typed t, handwritten n squeezed above caonically.
   - `EXTRA-VI-C126166` (`134-8_scan027.tex` L14): `the \overtyped{\illegible{checked: 1 lettre recouverte}}{\handwritten{m}}aps` — Bold handwritten m overwrites obscured typed letter before aps.
   - `EXTRA-VI-C126176` (`134-8_scan027.tex` L36): `\overtyped{if}{\handwritten{wh}}en` — Handwritten wh overwrites typed i-dot and curved f hook.
