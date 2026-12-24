# Open Decisions (`087_VI_F`)

1. **Author's slashed `l` in `Fl(M)` (`134-4_scan014.tex` L11, `134-4_scan018.tex` L22 & L34, `134-4_scan023.tex` L8):**
   - *Case:* Grothendieck routinely draws a diagonal pen slash `/` through typed `l` in `Fl(M)` so the typewriter `l`/`1` glyph is not read as the digit `1`. Earlier transcription marked `F\unsure{l}(M)` (`scan018` L22, L34) or misread it as `F\!\!/(M)` (`scan023` L8).
   - *Decision:* Resolved to plain `Fl(M)` across all affected lines; documented as a cote-wide orthographic convention rather than cancellation.

2. **Genuinely obscured single-character x-outs and overtypings left unchanged:**
   - `134-4_scan013.tex` L6 (`an\xout{x}`): single x-ed character after `an` is heavily obscured.
   - `134-4_scan020.tex` L44 (`(Sp\overtyped{\illegible{1}}{a}ces)`): gray typed letter beneath heavy black handwritten `a` cannot be identified with certainty.
   - `134-4_scan023.tex` L9 (`interval\xout{x}`): single x-ed character with dark ink blot over it is not safely legible.
   - `134-4_scan023.tex` L40 (`autom\handwritten{at}i-%`): heavy black handwritten `at` obscures the two underlying gray letters.
   - *Decision:* Left all four unchanged rather than guessing obscured ink.

3. **Margin-clipped final `s` (`134-4_scan018.tex` L25 `morphism\unsure{s}`):**
   - *Case:* The final letter after `morphism` is piled at the right typewriter stop and partially clipped by the scan edge.
   - *Decision:* Retained `morphism\unsure{s}` unchanged.

4. **Remaining partial uncertainties (`medium` confidence):**
   - `134-4_scan012.tex` L28 (`\deleted{\unsure{i|l}x}`): pen-struck narrow vertical letter (`i` or `l`) before typed `x`.
   - `134-4_scan020.tex` L47 (`homot\overtyped{\unsure{i|l}}{o}py`): flat baseline foot serif under black `o` indicates `i` or `l`, refuting the prior `a`.
   - `134-4_scan022.tex` L16 (`\xout{Thus in this case, there is}`): inside the x-ed word `this`, both `e` and dotted `i` appear in the third slot; recorded cleanly as `this` inside `\xout{...}` to avoid nesting `\overtyped` inside `\xout`.
   - `134-4_scan023.tex` L8 (`\overtyped{was}{being}`): three x-height gray letters occupy the space beneath handwritten `being` (refuting two-letter `is`); pixel alignment and the prior `was` on L7 support `was` (`medium` confidence).

5. **Author's consistent non-standard spellings and mathematical slips retained verbatim:**
   - Kept Grothendieck's plain-ink spellings (`is'nt`, `has'nt`, `it's`, `standart`, `developping`, `satturation`, `contactible`, `assymetric`, `Khan complexes`, `intinite`, `THe`, `atransiti`) verbatim.
   - Kept five plain-ink mathematical slips verbatim in the text and logged them in `READING_FLAGS.tsv` (`his slip`): `scan012` L11 (`F, G` for `X, Y`), `scan014` L42 (`gf, gf \in W` for `gf, fg \in W`), `scan015` L39 (missing order reversal in opposite of amalgamated interval), `scan016` L25 (`c')` for `c)`), and `scan020` L17 (`c = p_X c_o` for `c = c_o p_X`).
