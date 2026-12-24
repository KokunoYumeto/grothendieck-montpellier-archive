# Open Decisions and Conventions — Task `099_VI_F` (`134-5/57..68`)

1. **English-written typescript (*Pursuing Stacks*, pp. 243--254, dated 20.6. at p. 247):**
   - *Case:* All 12 pages of `134-5/57..68` were typed in English by Grothendieck, and the base FR and EN `.tex` files are identical line for line.
   - *Decision:* Keep Grothendieck's English verbatim in both `out/pages/fr/` and `out/pages/en/`, mirroring every correction across both copies. For newly added editorial `\illegible{checked: ...}` notes, write the description in French in FR pages and in English in EN pages, with all mathematical tokens in LaTeX math mode (`$...$`).

2. **Grothendieck's recurring English spelling/contraction habits (`it's`, `does'nt`, `did'nt`, `is'nt`, `developped`, `ns`, `iff`, `e.g.` / `i.e.`):**
   - *Case:* These non-standard spellings (`it's` for possessive *its*, `does'nt`/`did'nt`/`is'nt`, `developped`, abbreviation `ns` for *necessary and sufficient*) recur systematically across *Pursuing Stacks* in plain typed ink.
   - *Decision:* Retain verbatim in the transcription without flagging each occurrence as an error; reserve `READING_FLAGS.tsv` for isolated typographical, grammatical, or mathematical slips (`w'll`, `$i_a$` for `$i_{/a}$`, `grimding`, `wonld`, `standart`, `there exist`, `a arrows`, double comma `, ,`, `$i^*$` for `$i$`, `if follows`, `$A^\wedge$` for `$A$`, `do convince`, `section 51` for `section 65`).

3. **Cancelling `x`'s typed across word spaces in `\xout{...}` spans:**
   - *Case:* When Grothendieck cancelled multi-word phrases with typewriter `x`'s, he struck `x` over the spaces between words as well; earlier transcription left literal `x` letters inside several `\xout{...}` blocks (`whosexobjectsxarexcontractible`, `doesxnot`, `in xth`, `IfxAxisxaspheric...`, `functorxfromxaxsmall...`).
   - *Decision:* Strip cancelling `x` characters over word spaces so `\xout{...}` contains the actual cancelled underlying words, matching the existing convention elsewhere on these same pages (e.g. `134-5_scan058.tex` line 26).

4. **Remaining checked ambiguities and concealed text left intentionally open or marked checked-illegible:**
   - `134-5_scan058.tex` L16: existing `\illegible{checked: angled ink above and below minus, possibly correction marks}` around the superscript `-1` in `$(i_A)^{-1}(\underline{W})$` was re-inspected on a 4x closeup and remains genuinely ambiguous pen correction marks; retained as-is.
   - `134-5_scan060.tex` L37: the bottom line `\unsure{We'll come back upon contractibility structures in the next section}` is physically concealed below its x-height by a torn white masking sheet laid over the lower ~30% of p. 246; visible letter tops match every word, but `\unsure{...}` is kept because the lower halves are hidden.
   - `134-5_scan061.tex` L10 (`as\xout{\unsure{su|s}}%`), `134-5_scan062.tex` L10 (`\overtyped{\unsure{i|t}}{\handwritten{w}}`), `134-5_scan064.tex` L14 (`\unsure{i|1}`) and L27 (`\unsure{lo|la}`), and `134-5_scan067.tex` L34 (`endo\xout{\unsure{o|e}}wed`) remain genuine ink ambiguities on 4x closeups and retain `\unsure{a|b}` with the ink-favoured reading first.
   - Eight obliterated or erased spots (`134-5_scan057.tex` L45, `134-5_scan058.tex` L31, `134-5_scan061.tex` L14, `134-5_scan062.tex` L12, `134-5_scan063.tex` L36, `134-5_scan064.tex` L47, `134-5_scan066.tex` L32 and L34) were inspected on high-zoom (and contrast-stretched) closeups and marked `\illegible{checked: ...}` where the underlying ink is genuinely unreadable.

5. **Codicological & pagination continuity across `134-5/57..68`:**
   - All 12 scans run in strict, uninterrupted sequence: archive site numbers `56`--`67` (pencil foliation bottom-left), PDF scans `57`--`68`, typescript pages `243`--`254`. Every page-to-page transition joins directly in text except the intentional masking of the lower third of p. 246 (scan 60) before restarting section 79 dated `20.6.` at the head of p. 247 (scan 61).
   - Typewriter shift-key artifact: his typewriter occasionally prints a faint raised half-shifted uppercase shadow above lowercase letters immediately following a capital (`The` on scans 58 L33, 60 L19/L23, 63 L12; `Indeed` on scan 67 L10); these are mechanical shift artifacts rather than handwritten insertions or distinct overwritten letters.
