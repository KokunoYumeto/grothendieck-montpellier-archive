# Open Decisions and Conventions (Task 085_VI_F)

1. **English-written pages (*Pursuing Stacks*, cote `134-3`, scans 78--89):**
   - **Case:** All 12 pages were typed by Grothendieck in English; the live French and English base `.tex` files are identical line for line.
   - **Options:** Keep English verbatim in both `fr/` and `en/` (with French editorial notes inside `\illegible{checked: ...}` in `fr/` and English equivalents in `en/`), or leave `en/` untouched.
   - **Decision:** Mirror every verified ink fix into both `out/pages/fr/` and `out/pages/en/`, preserving exact 1:1 line counts and Grothendieck's own English spellings (`is'nt`, `has'nt`, `does'nt`, `did'nt`, `emprisoned`, `appelation`, etc.). For the two lines where a new `\illegible{checked: ...}` note was added (`134-3_scan080.tex` L23 and `134-3_scan084.tex` L29), `fr/` carries a French description and `en/` carries an English description.

2. **Pencil cross-hatching over margin notes `(48)` and `(49)` on `134-3_scan082.tex` (L17, L21):**
   - **Case:** Faint diagonal grey pencil strokes cross over the left-margin notes `(48)` and `(49)` (originally `*` and `**`), whereas footnote markers `(48)` and `(49)` in the text body (L16, L20) were numbered in dark ink as part of the consecutive sequence `(48)`, `(49)`, `(50)`.
   - **Options:** Treat the pencil strokes as a deletion (`\deleted{...}`) or as Grothendieck's later transfer/checklist marking (keeping the notes live, as in the base transcription).
   - **Decision:** Keep margin notes `(48)` and `(49)` live and fix only the misread footnote numbers `(98)`/`(99)` to `(48)`/`(49)`, because the dark-ink numbering `(48)`, `(49)` was added to integrate them into the footnote sequence, whereas genuine deletions on these pages use dark ink horizontal strokes or loops (cf. `(***)` on L32 and Remark 4 on `134-3_scan089.tex` L50--52).

3. **Mechanical typewriter double-bounce vs. true overtyping:**
   - **Case:** Several typed letters show a faint vertical or horizontal ghost impression of the same character from carriage bounce (e.g., `Indeed` on `scan078` L19, `The` on `scan080` L41, `The`/`But` on `scan081` L45/L47, `Hot` on `scan082` L8, `elements` on `scan085` L31, `(Cat)` on `scan087` L15).
   - **Options:** Mark every double-struck character with `\overtyped` or reserve `\overtyped{old}{new}` strictly for distinct letters/signs.
   - **Decision:** Do not mark same-letter mechanical bounce as `\overtyped` or `\xout` (and remove the spurious `\xout{\unsure{:}}` on `scan085` L31 where only a faint bounce on `s` is visible). Reserve `\overtyped{old}{new}` for distinct underlying characters (including Grothendieck's recurring `T\overtyped{H}{h}e` / `O\overtyped{N}{n}e`).

4. **French typewriter asterisk glyph (`*`):**
   - **Case:** Grothendieck's French typewriter prints `*` as an `x`-like glyph crossed by a horizontal bar (`scan078` L9/L20, `scan080` L33, `scan086` L29--32, `scan088` L24, `scan089` L10/L28/L44/L47).
   - **Decision:** Recognize this glyph as typed `*` rather than handwritten `*` or `\xout`. Accordingly, on `scan078` L9 both exponents are `\overtyped{*}{\handwritten{f}}` (typed `*` overwritten by handwritten `f`), and on `scan080` L33 `$i_A^{*}$` is typed rather than `\handwritten{*}`.

5. **Retained genuinely ambiguous places (`\unsure` / `\illegible`):**
   - `134-3_scan079.tex` L22 (`\deleted{\xout{\unsure{inex|inox}}}`): third letter is obscured by the horizontal pen stroke.
   - `134-3_scan080.tex` L23 (`\deleted{\illegible{checked: ...}}`): short word before live `some` is completely blacked out.
   - `134-3_scan081.tex` L35 (`(v)\deleted{\xout{\unsure{)|,}}}`): single cancelled punctuation mark under `x` and vertical pen zigzag.
   - `134-3_scan082.tex` L45 (`\inserted{\deleted{\uline{\unsure{Local|Weak}}}}`): curved `L`/`o` visible under heavy pen strike, though `Weak` remains possible.
   - `134-3_scan084.tex` L29--30 (`\deleted{\xout{\illegible{checked: ...}}}` and `\deleted{\xout{dwell \unsure{on|u}}}`): cancelled 4-letter word beginning `in` lacks a `d` ascender; short tail after `dwell` is obscured under `x` and pen.
   - `134-3_scan084.tex` L38, `scan085` L37, `scan086` L18 (`(i\unsure{x})`), `scan089` L35 (`(A\^{}\xout{\unsure{x}}`), `scan089` L48--49 (blacked-out words), `scan089` L50 (`\deleted{\handwritten{\unsure{now|too}}}`): ink remains genuinely obscured on zoomed inspection; left marked as uncertain/illegible without guessing.
