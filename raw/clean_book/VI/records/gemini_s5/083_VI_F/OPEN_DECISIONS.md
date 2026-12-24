# Open Decisions: Packet 083\_VI\_F (`134-3`, scans 052--063)

1. **English-written typescript pages mirrored across FR and EN.**
   Grothendieck typed pages 51--62 of cote `134-3` (*Pursuing Stacks*) in English, so both `fr` and `en` page files keep his English text verbatim. Every correction verified on the scan is applied identically to `out/pages/fr/134-3/` and `out/pages/en/134-3/`. On `134-3_scan059.tex` line 9, the base FR and EN files previously differed on the slanted pencil margin note (`\unsure{cor. inst ci-dessous}` vs `\unsure{corollary inst below}`); rotated inspection shows plain English `cor. not included`, so both files are unified to `\margin{cor.\ not included}` (`EXTRA-VI-C083084`).

2. **Typed \(E\) overwritten by handwritten \(\mathcal{A}\) on `134-3_scan052.tex` lines 9--19.**
   Options: keep `\handwritten{\mathcal{A}}` alone, or record the underlying typed \(E\) via `\overtyped{E}{\handwritten{\mathcal{A}}}`.
   Decision: record all eight occurrences on lines 9 (twice), 10, 11, 13 (twice), 15, and 19 as `\overtyped{E}{\handwritten{\mathcal{A}}}` (`EXTRA-VI-C083002`--`EXTRA-VI-C083007`, `EXTRA-VI-C083009`). Grothendieck began page 51 typing \(E\) for a topos and switched mid-page (at line 21) to blank spaces filled with handwritten \(\mathcal{A}\); `\overtyped` preserves the diplomatic layer while rendering cleanly as \(\mathcal{A}\) in reading mode.

3. **Consistent recording of \(F \to a\) and \(0 \leftrightarrow 1\) overwrites on `134-3_scan061.tex` and `134-3_scan062.tex`.**
   Options: leave unmarked occurrences as `\handwritten{a}`, `\handwritten{1}`, `\handwritten{0}`, or record `\overtyped` wherever the typed underlying character is plain on enlarged closeups.
   Decision: apply `\overtyped{F}{\handwritten{a}}`, `\overtyped{o}{\handwritten{1}}`, and `\overtyped{1}{\handwritten{0}}` uniformly across `134-3_scan061.tex` lines 19--21, 32--33, 41 and `134-3_scan062.tex` lines 7, 9--12, matching the convention already present on `134-3_scan061.tex` lines 20, 25, and 30.

4. **Places kept conservative where the ink does not plainly settle an alternative.**
   - `134-3_scan055.tex` line 28 (`\xout{xxxx}`): closeup shows superscript \(-1\) cancelled above four baseline \(x\)-outs, but the underlying base symbol is obscured; left unchanged rather than inventing a base letter.
   - `134-3_scan055.tex` line 37 (`O\overtyped{\unsure{t}}{n}e`): heavy strokes over \(n\) remain ambiguous on closeup; existing `\unsure{t}` retained.
   - `134-3_scan058.tex` line 26 (\(I \times \alpha(C)\)): small cancelled/smudged glyph directly beneath \(\times\) is not a live subscript; live formula kept unchanged.
   - `134-3_scan060.tex` line 8 (`\margin{\unsure{L} $(^{42})$}`): left-margin mark preceding \((^{42})\) is a non-alphabetic caret/pointer matching the inline slash between `stated` and `was`; left conservative pending cross-cote standardization of reference pointers.
   - `134-3_scan062.tex` line 38 (`\inserted{$i_{A}i^{*}$}\((**)\)`): closeup confirms no cancellation stroke crosses \((**)\); kept uncanceled in the transcription and logged in `READING_FLAGS.tsv` as `his slip`.
   - `134-3_scan063.tex` line 14 (`\margin{Look at sequel in \unsure{cor.|vol.}\ 2 pages 64--65}`): rotated closeup clearly resolves `sequel in`, `pages`, and `64--65`; the abbreviated word before `2` has no tall ascender for `l` and therefore favours `cor.` over `vol.`, kept as `\unsure{cor.|vol.}`.

5. **Codicology and page joins.**
   All 12 pages (`134-3_scan052.tex`--`134-3_scan063.tex`, typescript pages 51--62) are in strict sequential order with exact word-level joins across every leaf boundary and no gaps or transpositions.
