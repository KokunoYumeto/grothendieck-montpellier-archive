# Open Decisions and Editorial Conventions (`093_VI_F`, `134-4/85..96`)

## 1. Remaining Ink Ambiguities and Medium-Confidence Calls

After line-by-line visual verification on full-resolution scans, overlapping strips, and enlarged closeups, the following ink spots remain genuinely ambiguous or permanently obscured in the source scan:

1. **Retained `\unsure` (2 spots across 587 lines)**:
   - `134-4_scan085.tex` L11 (`EXTRA-VI-C093003`): `\overtyped{\unsure{c|o}}{h}\overtyped{a}{o}motopy`. The left curve of a round typed letter (`c` or `o`) is visible beneath typed `h`, while the right side is fully obscured by the right leg of `h`. (The second overtype `a` under `o` is clear.)
   - `134-4_scan088.tex` L40: `page 4\overtyped{\unsure{5}}{6}`. The heavy handwritten `6` is certain (and matches the cross-reference to manuscript p. 46), while the underlying typed digit is mostly covered by the thick loop of `6`; the base doubt `\unsure{5}` on the underlying digit is therefore retained.

2. **Checked final `\illegible{checked: ...}` (4 spots)**:
   - `134-4_scan086.tex` L41 (`EXTRA-VI-C093024`): four `x`-struck typed characters beneath the heavy handwritten circled `iv` (only an initial `i` is discernible).
   - `134-4_scan092.tex` L13 (`EXTRA-VI-C093089`): struck-out handwritten word immediately before `$i_A^{\prime *}:\mathrm{Cat}_{/A}\to A^\wedge$` inside the top-right insertion; the visible strokes lack the ascender/descender of the base guess `implies`, and the heavy cancellation prevents a reliable reading.
   - `134-4_scan093.tex` L15 (`EXTRA-VI-C093094`): struck-out typed label beneath `\inserted{(v)}` at the right end of the implication chain.
   - `134-4_scan094.tex` L47 (`EXTRA-VI-C093101`): two heavily blotted typed letters overwritten in dark pen by `ew` in `review`.

3. **Medium-confidence `EXTRA` readings (2 rows)**:
   - `134-4_scan091.tex` L34 (`EXTRA-VI-C093082`): `com\overtyped{p}{m}plement` (replacing base `compplement`). The fourth cell carries a heavy typed `m` over a fainter `p`, followed by a plain `p`; the doubled `m` remains Grothendieck's own slip (also logged in `READING_FLAGS.tsv`).
   - `134-4_scan096.tex` L44 (`EXTRA-VI-C093118`): `\deleted{\xout{A_{/G}}}` inside the displayed morphism `\[ A_{/F}\longrightarrow \deleted{\xout{A_{/G}}}\ A_{/G} \]`. The diagonal slash and `G` are visible beneath the pen strike and `x`-marks, with `A` under the first `x`; the heavy pen cancellation makes the reading `medium` confidence.

## 2. Editorial Conventions Applied in This Packet

1. **Circled loop-and-pointer transpositions (`134-4_scan085.tex` L14--15; `134-4_scan095.tex` L28--29)**:
   - In both places, Grothendieck circled a typed phrase without striking it out and drew a leader/caret moving it to an adjacent line (`for \xout{effecting} checking contractibility` moved from L15 to after `met,` on L14; `the main emphasis in choice of terminology` moved from L28 to after `` ``spaces'', `` on L29).
   - The transposed phrase is removed from its original line (without inventing a `\deleted{...}` where no strikeout exists) and placed inside `\inserted{...}` at the pointed destination on the target line, preserving exact 1:1 line count and grammatical flow in reading mode.

2. **Typewriter shift-release artifacts vs. genuine overtypes**:
   - Slow shift release after a typed capital occasionally leaves faint vertical ghost arcs above/below the next lowercase letter (`Both` on `134-4_scan088.tex` L11; `(Hot_A)` on `134-4_scan086.tex` L30 and `134-4_scan090.tex` L9; `(Hot_W)` on `134-4_scan088.tex` L28). These are transcribed as plain letters, whereas genuinely overtyped uppercase/lowercase pairs (`T\overtyped{H}{h}e` on `134-4_scan087.tex` L19; `\overtyped{P}{p}age`, `\overtyped{S}{s}atisfies` on `134-4_scan087.tex` L38, L40; `\overtyped{I}{i}t` on `134-4_scan095.tex` L32) are encoded with `\overtyped{old}{new}`.

3. **Unifying FR and EN pages on English-written typescripts (`134-4_scan090.tex` L35)**:
   - *Pursuing Stacks* is written in English, and the live FR and EN files carry Grothendieck's English verbatim. The sole textual divergence in the base packet was the slanted margin note on `134-4_scan090.tex` L35, which had been misread as French `Sa généralisation p. 252` (FR) and translated as `Its generalization p. 252` (EN). Visual inspection of the rotated closeup confirms the English ink `See generalizat\abbr{on} p.g. 252`, so both FR and EN are unified to the verbatim English reading.
   - Editorial descriptions inside `\illegible{checked: ...}` remain in French on FR pages and in English on EN pages (4 spots: scans 86, 92, 93, 94).

4. **Non-textual editing marks (close-up arcs, unclosed delimiters)**:
   - Horizontal close-up space arcs (`134-4_scan086.tex` L16 around `$i_A^{*-1}$`; `134-4_scan096.tex` L43--44 above the deleted display block) are typographical join marks, not parentheses or underlines; false `\handwritten{(}...\handwritten{)}` and `\uline{map in}` from the base transcription were removed.
   - Unclosed handwritten parentheses in marginal/interlinear insertions (such as `(And we may even restrict... \uline{over $e_{A^\wedge}$}` on `134-4_scan087.tex` L22) are kept faithfully without supplying a missing `)`.

5. **Faithful retention of Grothendieck's plain-ink slips**:
   - Fourteen plain-ink mathematical or confusing slips (wrong subscript/superscript, omitted `*` or `aspheric`, repeated functor on `134-4_scan091.tex` L40, `of` for `or` on `134-4_scan096.tex` L14, etc.) are kept verbatim in the transcription and logged in `READING_FLAGS.tsv` (`his slip`).
   - Routine Grothendieck English spellings (`do'nt`, `is'nt`, `was'nt`, `could'nt`, `does'nt`, `it's`, `standart`, `prooving`, `inapropriateness`, `loosing`, `developped`, `handfull`, `non-sense`, `ns`) are preserved verbatim without flagging (`is'nt` restored on `134-4_scan087.tex` L50 where the base had normalized it to `isn't`).
