# Open Decisions (`104_VI_F`)

1. **Settled illegible characters (`\illegible{checked: ...}`, 4 items):**
   - `134-5_scan118.tex` L14 (`EXTRA-VI-C104017`): single typed character after `adjoint of` is obscured beneath both typewriter `x` and a dark vertical pen cancellation stroke; recorded as `\deleted{\xout{\illegible{checked: 1 lettre sous x et rature}}}` (FR) / `\deleted{\xout{\illegible{checked: 1 letter under x and strike}}}` (EN).
   - `134-5_scan119.tex` L20 (`EXTRA-VI-C104038`): initial `t` of `the` is written in black pen over a piled typed character (with stray `°` mark above); resolved `\unsure{the}` to `\overtyped{\illegible{checked: 1 caractère}}{\handwritten{t}}he` (FR) / `\overtyped{\illegible{checked: 1 character}}{\handwritten{t}}he` (EN).
   - `134-5_scan123.tex` L12 (`EXTRA-VI-C104061`): upper diagonal stroke before `for` is a black pen cancellation slash over an x-ed character, refuting prior `\xout{f}`; recorded as `\deleted{\xout{\illegible{checked: 1 lettre sous x et rature}}}for` (FR) / `\deleted{\xout{\illegible{checked: 1 letter under x and strike}}}for` (EN).
   - `134-5_scan128.tex` L22 (`EXTRA-VI-C104100`): upper diagonal stroke in `i: ... A` is likewise a black pen cancellation slash over an x-ed character, refuting prior `\xout{f}`; recorded as `\deleted{\xout{\illegible{checked: 1 lettre sous x et rature}}}` (FR) / `\deleted{\xout{\illegible{checked: 1 letter under x and strike}}}` (EN).

2. **Remaining single margin-clipped `\unsure` (`134-5_scan124.tex` L40):**
   - `EXTRA-VI-C104069`: right edge shows the left top and bottom serifs of `i` in `commutati-` (refuting `commutat\unsure{i-}%`), while any hyphen lies beyond the right scan border; narrowed to `commutati\unsure{-}%`.

3. **Obscured overtypings and mechanical shift-bounce strokes left plain rather than guessed:**
   - `134-5_scan117.tex` L27 (`requirement`), `134-5_scan118.tex` L33 (`exists`), `134-5_scan121.tex` L36 (`M^A`), `134-5_scan124.tex` L8 (`is`), `134-5_scan126.tex` L37 (`Corollary`), `134-5_scan127.tex` L28 (`stable`): underlying mistyped letter is too heavily covered to identify without guessing; plain target text retained.
   - `134-5_scan118.tex` L35 (`There`), `134-5_scan122.tex` L24 (`The`), `134-5_scan127.tex` L14 (`The`, fixing prior `T\handwritten{h}e`): recurring mechanical half-shift bounce on `Th` (`H` baseline feet above `h` and ghost `h` below); transcribed uniformly as plain `There`/`The`.
   - `134-5_scan128.tex` L28 (`is \handwritten{a}spheric`, `EXTRA-VI-C104103`): no x-out or extra character slot exists; heavy black ink `a` covers an obscured underlying keystroke.

4. **Remaining partial uncertainties (`medium` confidence, 9 items):**
   - `EXTRA-VI-C104005` (`scan117` L22 `contract\overtyped{u}{i}bility`): square top-right corner beneath `i` points to adjacent key `u`.
   - `EXTRA-VI-C104018` (`scan118` L16 `\deleted{x}\inserted{K}`): x-height serifs beneath dense pen scribble point to lowercase `x` (matching L9 `"model" x in M`), refuting uppercase `X`.
   - `EXTRA-VI-C104031` (`scan118` L37 `a\xout{n}`): vertical stems and arch under `x` point to `n` (`an` -> `a`).
   - `EXTRA-VI-C104035` (`scan119` L8 `w\overtyped{u}{i}ll`): vertical outer stems beneath `i` point to `u`.
   - `EXTRA-VI-C104037` (`scan119` L11 `we\overtyped{el}{\handwritten{ll}}`): typed `e` bowl and typed `l` visible under cursive `ll`.
   - `EXTRA-VI-C104059` (`scan122` L45 `Namel\overtyped{u}{\handwritten{y}},`): open-top typed `u` with vertical right stem visible under handwritten `y`, refuting `x`.
   - `EXTRA-VI-C104061` (`scan123` L12): obscured character under `x` and pen slash (not `f`).
   - `EXTRA-VI-C104098` (`scan128` L17 `an\overtyped{u}{y}`): open-top `u` profile visible beneath `y`.
   - `EXTRA-VI-C104102` (`scan128` L27 `\xout{thu}where`): sublinear x-ed letters under `whe` show `t`, `h`, and open-top `u` (matching `Thus` on L28), with ascenders partially overlapping `where`.

5. **Author's non-standard spellings and plain-ink slips retained verbatim:**
   - Retained Grothendieck's plain-ink spellings (`analoguous`, `interprete`, `it's`, `inasfar`, `interbal`, `messyness`, `than`, `n.th`, `one's`, `is'nt`, `should'nt`, `occuring`, `do'nt`, `insure`, `wi th`) verbatim.
   - Retained four plain-ink authorial slips verbatim and logged each in `READING_FLAGS.tsv` (`his slip`): `scan117` L44 (`image of A by A` for `by i`), `scan121` L41 (`test functor` for `test category`), `scan122` L10 (`dual of the category of ss objects` after `the dual of M^A` on L9), and `scan126` L33 (`imme-` missing `diate` on L34).
   - Note on `134-5_scan117.tex` L23: the original AI comment (`% NOTE: ... after "wil"`) was left untouched to preserve exact line structure, while L22 itself was corrected to `we will` (`EXTRA-VI-C104006`).
