# Open decisions recorded during task 082_VI_F

1. **Routine single-letter typewriter backspace corrections vs. substantive revisions.**
   - *Case:* On these English typescript pages of cote `134-3`, Grothendieck frequently struck a single wrong letter, backspaced one cell, and typed the intended letter directly on top (`embeddings`, `equivalences`, `Modelizers`, `elementary`, `automatic`, `détour`, `imply`, `categories`, `clari-`, `namely`, `ones`, `sums`, `operations`, `category`, `made`, `viewed`, `test`, etc.), where the final plain word is completely unobstructed and identical to the existing transcription.
   - *Options:* (a) Convert every routine single-letter backspace correction into an `\overtyped{old}{new}` row; (b) Record `\overtyped{old}{new}` wherever an overtype alters a word or mathematical symbol (`ji` $\to$ `ij`, `j_A i_A` $\to$ `i_A j_A`, `in` $\to$ `by`, `the` $\to$ `giv`, `with` $\to$ `each`, `A` $\to$ `I`, `i` $\to$ `y`, `a` $\to$ `e`, `so` $\to$ `the`, `2` $\to$ `3`, `t` $\to$ `T`), or resolves an existing `\unsure` / `\illegible` / misreading.
   - *Decision:* Option (b), matching the existing transcription standard across `134-3` and focusing EXTRA rows on genuine textual, mathematical, and doubt-resolving discrepancies. Applied consistently across all 12 pages.

2. **Typewriter asterisk convention `(*)` / `(**)` (`134-3_scan035.tex` L43).**
   - *Case:* On `134-3_scan035.tex` L43, `in (\xout{xx})` shows two occurrences of typed `x` overtyped with a centered horizontal hyphen `-` inside parentheses. On `134-3_scan046.tex` L36, L38, L40 and `134-3_scan047.tex` L40, the exact same composite glyph (`x` overtyped with `-`) is Grothendieck's typewriter asterisk `(*)` used as an equation label.
   - *Decision:* Transcribe `134-3_scan035.tex` L43 as `in (**)` (`EXTRA-VI-C082009`), matching the already-established `(*)` convention on scans 46–47.

3. **Slanted left-margin note on `134-3_scan047.tex` L13 and L17.**
   - *Case:* The base transcription split one continuous five-line slanted left-margin note (`9.4. Presumably, we'll have to add that $j_A = i_A^*$ is model preserving, cf remark 3 on p. 174`) into two separate `\margin{...}` calls on L13 and L17, and missed the five large diagonal grey-pencil cancellation strokes crossing out the entire note.
   - *Decision:* Merge the note into a single `\margin{\deleted{...}}` call on L13 (`EXTRA-VI-C082077`) with the verified comma after `Presumably,`, and replace L17 with a TeX comment line so the 1:1 file line count (44 lines) is preserved without introducing a stray blank line or duplicate marginal note block.

4. **Language of `\illegible{checked: ...}` descriptions on English-written pages.**
   - *Case:* All 12 pages of `082_VI_F` belong to cote `134-3` (*Pursuing Stacks*), written in English by Grothendieck, so the FR and EN base `.tex` files carry identical English prose. Five checked illegible spots (`134-3_scan035.tex` L10, L43; `134-3_scan044.tex` L30, L38; `134-3_scan048.tex` L42) were visually verified on enlarged closeups as genuinely obscured.
   - *Decision:* Keep Grothendieck's English prose verbatim in both FR and EN, and write the editorial `\illegible{checked: ...}` description in French in `out/pages/fr/` and in English in `out/pages/en/`, with zero raw `^` or `_` outside math mode.

5. **Non-ink editorial word `circled` inside `\margin{...}` (`134-3_scan044.tex` L26, L35).**
   - *Case:* Base `134-3_scan044.tex` wrote `\margin{($A^{\wedge}$) circled}` on L26 and `\margin{(sieve) circled}` on L35, injecting the non-ink English editorial gloss `circled` and surrounding parentheses into the diplomatic text (whereas circled marginal clarifications on `134-3_scan035.tex` L48 and `134-3_scan037.tex` L8 are transcribed cleanly as `\margin{with a}` and `\margin{ch}`).
   - *Decision:* Remove the non-ink word `circled` and artificial parentheses, giving `\margin{$A^{\wedge}$}` (`EXTRA-VI-C082044`) and `\margin{sieve}` (`EXTRA-VI-C082047`), matching the rest of cote `134-3`.
