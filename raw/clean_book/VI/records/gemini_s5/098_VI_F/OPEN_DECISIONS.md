# Open Decisions and Conventions — Task `098_VI_F` (`134-5/45..56`)

## 1. Mirroring Between `fr/` and `en/` on English-Written Manuscript Pages
- **Case**: All 12 pages (`134-5_scan045.tex` through `134-5_scan056.tex`, manuscript pp. 231–242) are from *Pursuing Stacks*, typed by Grothendieck in English. In the base edition, the `fr/` and `en/` files are byte-for-byte identical on all 12 pages.
- **Decision**: Every change applied to `out/pages/fr/134-5/` is mirrored verbatim into `out/pages/en/134-5/`, preserving exact 1:1 line counts and matching rows in `CHANGES_FR.tsv` and `CHANGES_EN.tsv`.

## 2. Broken Optional Arguments in `\inserted[...]{...}` (`134-5_scan050.tex`)
- **Case**: In `archive.sty`, `\inserted` accepts only the style flags `[typed]` or `[handwritten]`; any other optional argument `[#1]` is discarded by `\ARCH@ins@opt`. On `134-5_scan050.tex` (Proposition 4, ms p. 236), eight insertions put actual manuscript text inside `[...]` (`L21`, `L26`, `L28`, `L35` twice, `L36` three times), silently omitting essential mathematical clauses from the compiled text.
- **Decision**: Restored all eight insertions into `{...}` with `[typed]` (and nested `\handwritten{...}` on `L21` where `of $M_{as}$` is typed and `containing $i(A)$ and,` is handwritten). Also corrected `L28` so the live typed comma follows the insertion (`\xout{aspheric} \inserted[typed]{a weak equivalence},`) and `L35` so the typed x-cancellation of `is` uses `\xout{is}` rather than `\deleted{is}`.

## 3. Insertion Cradles vs. Parentheses and Underlines
- **Case**: Grothendieck's curved insertion cradle (a horizontal pen line under an interlinear addition curling upward at both ends) was misread in the base transcription as parentheses or an underline at six places: `scan047 L13`, `scan048 L14`, `scan050 L36` (`except the last`), `scan052 L14–15`, and `scan056 L14–15` (an entire inserted typed sentence `We assume moreover M has a final object $e_M$ .` whose cradle curled down in front of `Then` on `L15`).
- **Decision**: Removed the spurious parentheses/underline markup and encoded each place with `\inserted[typed]{...}` or `\inserted{...}` matching the ink. On `scan056 L28`, where typed parentheses genuinely appear inside the cradle, kept `(i.e. the structure is "aspheric").` inside `\inserted[typed]{...}` and added the missing space after `aspheric`.

## 4. Slashed-`l` Operator `$\mathrm{Fl}(M)$` and Superscript Caret `$X^{\wedge}$`
- **Case**: On `scan049 L34` and `L38`, Grothendieck added a pen diagonal across the typed `l` of `Fl(M)` to distinguish lowercase `l` from digit `1`; the base transcription misread this as `$F\!\!/(M)$`. Across five pages (`scan047 L37`, `scan048 L12, L17`, `scan051 L29, L32`, `scan056 L18, L19, L29, L46`), presheaf category superscripts were encoded as `\hat{}` (which produces an empty accent instead of a raised caret).
- **Decision**: Corrected `$F\!\!/(M)$` to `$\mathrm{Fl}(M)$` (matching `scan048`) and replaced all ten `\hat{}` occurrences with `^{\wedge}` (matching the rest of the same pages).

## 5. Remaining Genuine Ink Ambiguities (`\unsure` and `\illegible`)
All doubt marks in the base pages were re-examined on enlarged close-ups; only those where the ink remains genuinely undecidable are kept:
- **8 remaining `\unsure` occurrences**:
  1. `134-5_scan045.tex` L13: `\unsure{were|are}` — initial `w` with jammed `e`/`a` before `re`; `were` favored on ink (`EXTRA-VI-C098002`, `medium`).
  2. `134-5_scan045.tex` L31: `\xout{\unsure{get|set}}` — initial letter under `x` is either `g` or `s` (`EXTRA-VI-C098006`, `medium`).
  3. `134-5_scan046.tex` L32: `\overtyped{\unsure{s}}{p}` — faint under-letter beneath `p` in `proposition` (base kept).
  4. `134-5_scan046.tex` L32: `\xout{\unsure{,}}` — heavily struck punctuation mark under `x` (base kept).
  5. `134-5_scan046.tex` L34: `aspher\xout{\unsure{c|e}}icity` — single curved letter `c` or `e` under `x` (`EXTRA-VI-C098021`, `medium`).
  6. `134-5_scan048.tex` L29: `\deleted{\unsure{:|s}}` — struck mark at end of `follows` (base kept).
  7. `134-5_scan048.tex` L42: `iff \overtyped{\unsure{x}}{u} is` — single overtyped cell with uncertain base glyph beneath `$u$` (`EXTRA-VI-C098040`, `medium`).
  8. `134-5_scan052.tex` L29: `$(M,W)$\xout{\unsure{x}}` — single x-struck character after closing parenthesis (base kept).
- **6 remaining `\illegible` occurrences**:
  1. `134-5_scan050.tex` L36: `\xout{\illegible{3}}` below typed `six` (three heavily overstruck letters).
  2. `134-5_scan050.tex` L36: `\xout{\illegible{1}}` before `$e_M \in \mathrm{Ob}\, B$` (heavily inked single struck cell).
  3. `134-5_scan051.tex` L24: `\xout{\illegible{3}}` between `has` and `been` (three struck letters, first resembles `d`).
  4. `134-5_scan052.tex` L24: `\xout{the \illegible{1}}` before `$A$` (readable `the` plus one illegible struck letter).
  5. `134-5_scan054.tex` L43: `\deleted{sim\illegible{1}}` at right margin (readable `sim` plus one jammed margin letter).
  6. `134-5_scan055.tex` L21: `\deleted{\illegible{1}}` before `(contractors)` (opaque pen blot).

## 6. Mechanical Typewriter Quirks and Borderline Ink Spots Kept Unchanged
- **`134-5_scan055.tex` L10 (`asphericity`) vs. L42 (`rëcalled`)**: On `L10`, a stray typewriter dead-key circumflex falls over `p` in `asphericity`; because `p` takes no circumflex and no standard character corresponds, it is left as plain `asphericity`. On `L42`, the typed diaeresis on `e` in `rëcalled` is a clear French keyboard character and is transcribed faithfully as `rëcalled` (`EXTRA-VI-C098120`) and logged in `READING_FLAGS.tsv` (`his slip`).
- **`134-5_scan050.tex` L35 right end (`then \xout{all} \inserted{all}`)**: Under handwritten `all`, three x-cancelled typed letters are heavily overstruck (possibly `the` or `all`). Because the ink is not decisive, the existing `\xout{all} \inserted{all}` was left unchanged rather than introducing a guess.
- **`134-5_scan052.tex` L15 (`for the present`)**: `for` was overtyped onto `to ` (squeezing three letters into a two-letter-plus-space slot, closing the gap before `the`). Left as `for the` so Reading Edition spacing stays intact.
- **Minor mechanical marks**: Typewriter bounce/dropped strokes left as in base; French paragraph sign `//` (`scan051 L19`) kept in `\margin{//}`; hyphen-strikethrough (`scan045 L34` `\xout{objects}`) kept in existing macro syntax; opaque ink blots over mispositioned scripts (`scan045 L32`, `scan055 L21`) not over-interpreted.

## 7. Codicological and Pagination Verification
- Scans `134-5/45` through `134-5/56` run continuously through Grothendieck's typed page numbers `231`–`242` (archival pencil numbers `44`–`55`).
- Every inter-page sentence transition (`45->46`, `46->47`, `47->48`, `48->49`, `49->50`, `50->51`, `51->52`, `52->53`, `53->54`, `54->55`, `55->56`) was checked against the scans; no reversed, duplicated, missing, or misordered leaves occur in this packet.
