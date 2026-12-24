# Open Decisions — Task 101_VI_F (`134-5/81..92`)

All 12 pages in this task belong to *Pursuing Stacks* (typescript pages 267--278, written in English by Grothendieck). Consistent conventions applied across every page of the packet:

1. **Mechanical typewriter Shift-release bounce and double-struck `u` (`The`, `There`, `Hot`, `structure`, `(up`)**:
   - *Observation*: On `134-5_scan084` L19 (`The`), `scan089` L22 (`There`), `scan086` L25 (`Hot_{M,\underline{W}}`), and `scan090` L12 (`Hot_{\underline{W}}`), releasing Shift or resetting the platen after a capital or subscript produces a vertically displaced duplicate impression of the same letter (`h` or `o`). On `scan086` L41 (`structure`) and `scan090` L8 (`(up`), the `u` key strikes twice slightly offset.
   - *Decision*: Treated as mechanical typewriter artifacts and not marked as overtypes, except on `scan081` L39 (`T\overtyped{H}{h}e`) and `scan085` L7 (`N\overtyped{O}{o}w,`), where a full shifted capital (`H`/`O`) was typed on the baseline and explicitly backspaced and overtyped with the lowercase letter.

2. **Recurring AZERTY `q`/`a` and `q`/`w` overtypes**:
   - *Observation*: On six isolated words (`scan081` L13 `\overtyped{q}{a}sphericity`, `scan084` L18 `c\overtyped{q}{a}se`, L19 `particul\overtyped{q}{a}r`, L32 `c\overtyped{q}{a}se`, L34 `n\overtyped{q}{a}tural`, and `scan090` L30 `circumst\overtyped{q}{a}nces`), adjacent `a` glyphs on the same line are clean while the marked `a` clearly shows a typed `q` right-hand descender and flat foot serif underneath; similarly `scan090` L24 shows `ans\overtyped{q}{w}er,`.
   - *Decision*: Recorded each confirmed instance as `\overtyped{q}{a}` or `\overtyped{q}{w}` with a dedicated closeup.

3. **Hand-slashed `l` in `Fl(...)`**:
   - *Observation*: Grothendieck routinely types `Fl(...)` and draws a diagonal pen stroke through `l` (`scan081` L25, `scan082` L14, `scan083` L14, `scan089` L19).
   - *Decision*: Resolved base `\unsure{Fl}(M)` on `scan081` L25 and `scan083` L14 to plain `Fl(M)`, matching `scan082` L14 and `scan089` L19.

4. **Accidental dead-key circumflex on `offer` (`scan088` L39) and darkened colon (`scan081` L11)**:
   - *Observation*: On `scan088` L39 (`to offer,`), a typed circumflex `^` appears directly above the second `f` (an accidental French dead-key strike; its mirror-image show-through is visible on verso `scan089`). Because `archive.sty` enables `\tracinglostchars=3`, encoding `\^{f}` risks a missing-glyph failure in LuaLaTeX body fonts. On `scan081` L11 (`notes:`), heavy ink fills both dots of the colon, obscuring whether the underlying mark was a comma or semicolon.
   - *Decision*: Left `offer,` (`scan088` L39) and `notes:` (`scan081` L11) untouched rather than introducing risky TeX accents or speculating beneath solid ink.

5. **Editorial prose removed from `\margin{...}` and balloon pointer on `scan090` L43--44**:
   - *Observation*: Base placed English editorial notes inside authorial `\margin{...}` macros on `scan085` L12 (`\margin{$M_c/X$ (circled)}`) and `scan090` L44 (`\margin{encircled, with a line to the caret after (3):}`), and transcribed the upward pointer of the pen loop encircling `generates the asphericity structure of M'.` as a mathematical wedge `\handwritten{\wedge}` inside equation `(3)` on `scan090` L43.
   - *Decision*: Removed `(circled)` from `scan085` L12 `\margin{$M_c/X$}`, removed the fake editorial `\margin{...}` from `scan090` L44, and removed the false `\handwritten{\wedge}` from `scan090` L43 while moving `(3)` to the left.

6. **FR/EN mirroring on English-written pages**:
   - *Observation*: All 12 base FR and EN pages are identical.
   - *Decision*: Mirrored all text and mathematical ink edits 1:1 into `out/pages/fr/` and `out/pages/en/`, while writing editorial descriptions inside `\illegible{checked: ...}` in French on FR pages (`lettre`, `lettres`, `signe`, `signes`, `majuscule`) and in English on EN pages (`letter`, `letters`, `sign`, `signs`, `capital letter`).

7. **Plain-ink authorial slips and recurring idiosyncratic spellings**:
   - *Observation*: Genuine mathematical and mechanical slips in plain ink (`\underline{W}_o \subset \underline{W}` for `\underline{W} \subset \underline{W}_o` on `scan082` L12; `\pi_o, \pi_1` for `\delta_0, \delta_1` on `scan083` L25; missing overline on LHS `\Gamma(X)` on `scan084` L31; `p.114` for `p.144` on `scan085` L8; dittography `and / and` on `scan085` L38--39; `Tf` for `If` on `scan086` L39; `Falting` on `scan088` L19 and L22; `loose` for `lose` on `scan088` L21; generating subcategory switched from `B` to `C` on `scan089` L24 and `scan090` L39--41; extra closing quote on `scan090` L47; `If course,` on `scan091` L27; unbalanced extra `)` on `scan092` L17; `any two section` on `scan082` L28; `defintely` on `scan092` L26) were verified verbatim on the scans.
   - *Decision*: Kept every plain-ink slip verbatim in the diplomatic transcription and recorded all 16 in `READING_FLAGS.tsv` as `his slip`. Grothendieck's recurring idiosyncratic English forms (`developped`, `unadequate`, `handfull`, `analoguos`/`analoguous`, `does'nt`, `is'nt`, `it's`, `we got`, `makes a sense`, `by terms of`-style phrasing) were left untouched without flagging.

8. **Remaining genuinely obscured or medium-confidence readings (12 items)**:
   - All 12 medium-confidence EXTRA rows mark ink genuinely obscured by dense `x`-cancellations, heavy pen scribbles, or overlapping strokes: `scan081` L32 (4 x-cancelled letters), `scan082` L38 (`u` under `h_i`), `scan083` L35 (pen-cancelled underline under `I`) and L49 (cancelled sign at left), `scan085` L11 (cancelled capital + spaces before `_o`) and L12 (pen-cancelled subscript under `c`), `scan086` L14 (x-cancelled subscript on `M`), `scan088` L17 (capital `N`/`H` under `S` in `Some`), `scan089` L15 (pen-cancelled sign after `M'_a`), `scan090` L25 (pen-cancelled sign after `!`), `scan092` L10 (6 x-cancelled positions after `i_!`) and L35 (two pen-cancelled marks around `(B^)`). None was guessed beyond the pixel evidence.
