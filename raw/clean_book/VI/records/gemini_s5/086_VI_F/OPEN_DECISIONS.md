# Open Decisions — Task 086_VI_F

This file records edge-case transcription decisions applied consistently across all 12 pages of packet `086_VI_F` (`134-3/90`, `134-3/94`, `134-4/2`–`11`, *Pursuing Stacks*).

1. **Bilingual mirroring on English-written typescript pages.**
   - *Context:* All 12 pages were written by Grothendieck in English. In the base edition, the FR and EN files are identical on 11 of the 12 pages and differ on `134-4_scan011.tex` only at L31 (`\handwritten{\unsure{Mer.}}` vs `\handwritten{\unsure{Wednesday}}`).
   - *Decision:* Keep Grothendieck's English prose verbatim in both `pages/fr/` and `pages/en/` and mirror every correction across both versions. Only editorial `\illegible{checked: ...}` descriptions are localized (`lettre rayée` / `struck letter`, `2 lettres rayées` / `2 struck letters`, `exposant rayé` / `struck superscript`, `caractère rayé` / `struck character`).

2. **Overtyped cells vs mechanical Shift-release ghosts and squeezed letters.**
   - *Context:* Grothendieck's typewriter frequently leaves a faint upper-case ghost when Shift releases slowly (e.g., `There` on `134-4_scan002` L20, `First` on `134-4_scan006` L6, `More` on `134-4_scan005` L15, `The`/`There` on `134-4_scan009` L29/L42) and occasional half-space squeezed letters (`considered` on `134-4_scan004` L38, `strength` on `134-4_scan007` L31). Conversely, genuine overtypes show two distinct keystrokes or a handwritten correction over a wrong typed letter.
   - *Decision:* Record genuine two-keystroke or pen-over-type substitutions with `\overtyped{old}{new}` (including capital-over-lowercase re-strikes where full capitals such as `H` or `N` were struck and then corrected by `h` or `n`, dropped-platen `${}_o$` corrected on baseline in `134-3_scan094` L21 and `134-4_scan004` L20, and the AZERTY quotation mark `\textquotedbl` overtyped by `e` in `134-4_scan003` L24). Do not mark single-stroke Shift-release ghosts or half-space squeezes as overtypes; remove base `\unsure` / `\handwritten` marks placed on plain Shift-release ghosts (`134-4_scan002` L20, `134-4_scan006` L6).

3. **Unresolvable overtype strike order (`134-3_scan094.tex` L26, `EXTRA-VI-C086016`).**
   - *Context:* In `part ...III`, typed `V` and typed `X` unmistakably occupy the same cell, but ribbon density does not settle which was struck second.
   - *Decision:* Encode as `part \unsure{\overtyped{V}{X}III|\overtyped{X}{V}III}` (confidence `medium`), preserving the base preferred reading (`XIII`) first while faithfully recording the physical overtype rather than hiding it as `\unsure{XIII|VIII}`.

4. **Multi-line misparsed insertion (`134-4_scan010.tex` L10–L11, `EXTRA-VI-C086121`).**
   - *Context:* Base L9–L11 split `condi-tions` across an interlinear insertion and placed the first half of the insertion inside the discarded optional argument of `\inserted[...]`:
     - L9: `... devising handy condi-%`
     - L10: `\inserted[on i: $A\rightarrow$ (Cat)]{and A,}`
     - L11: `tions which will ensure ...`
     In the scan, the insertion bracket enters after `tions`, and the inserted text is typed `on i: A` + handwritten `\to` + typed `(Cat)` + handwritten `and A,`.
   - *Decision:* Move `tions` onto L10 ahead of `\inserted[typed]{on $i : A \handwritten{\to}$ (Cat) \handwritten{and $A$,}}` and start L11 with `which will ensure ...`. This preserves exact 1:1 line count (51 lines), avoids inserting a dummy comment line, fixes the mid-word break, and prevents `\inserted[...]` from silently dropping `on i: A \to (Cat)`. Both L10 and L11 are recorded in `CHANGES_FR.tsv` and `CHANGES_EN.tsv` under `EXTRA-VI-C086121`.

5. **Ambiguous ink left open without forced resolution.**
   - *`134-4_scan007.tex` L13:* Final punctuation `\handwritten{\unsure{.}}` after `$H_M\to H_{A\hat{}}$` shows a scribbled vertical mark over a dot; kept open as `\handwritten{\unsure{.}}`.
   - *`134-4_scan011.tex` L31:* Handwritten abbreviation above `31.3.` is kept unchanged as `\handwritten{\unsure{Mer.}}` (FR) / `\handwritten{\unsure{Wednesday}}` (EN). March 31, 1983 fell on a Thursday (`Jeu.`), and enlarged 6x inspection shows cramped/overwritten ink that does not cleanly settle `Mer.`, `Jeu.`, or `48.`; logged in `READING_FLAGS.tsv` (`possible`, `our misreading`).
   - *`134-4_scan006.tex` L7 (`EXTRA-VI-C086080`) and `134-4_scan008.tex` L8 (`EXTRA-VI-C086105`):* Both cancelled superscripts (after $A$ and $M$ respectively) are obliterated by superscript `x` and heavy dark pen ink. Rather than guessing `*` or `^\wedge` from context, both are recorded honestly as `^{\xout{\illegible{checked: exposant rayé}}}` (FR) / `^{\xout{\illegible{checked: struck superscript}}}` (EN).

6. **Crossed-`l` notation in `\mathrm{Fl}(M)` (`134-4_scan006.tex` L8).**
   - *Context:* On `134-4_scan006.tex` L8, the typed `l` in `Fl(M)` carries a short diagonal pen stroke, likely written by Grothendieck to distinguish lowercase `l` from the numeral `1` (which shares a similar typewriter glyph).
   - *Decision:* Retain `\mathrm{Fl}(M)` unchanged, matching `134-4_scan011.tex` L37 (`\mathrm{Fl}(M)`).

7. **Plain-ink slips preserved verbatim and logged in `READING_FLAGS.tsv`.**
   - *Context:* Nine plain-ink slips or date/symbol anomalies (`1884` for `1984`, `for any object in a`, `i?e.`, `beduce`, `their is`, `$i^*$ is indeed a test-functor`, `i is cartesian`, `Mer.` above `31.3.`, `forced too.`) are clearly written as transcribed (or genuinely ambiguous at `134-4_scan011` L31).
   - *Decision:* Keep the diplomatic transcription faithful to the ink (including restoring `1884` on `134-3_scan090` L22 and `beduce` on `134-4_scan006` L22 where base had normalized or doubted plain ink) and record all 9 in `READING_FLAGS.tsv`. Grothendieck's routine English orthography (`it's`, `is'nt`, `standart`, `unformal`, `presisely`, `avators`, `tractible`, etc.) is preserved verbatim without cluttering `READING_FLAGS.tsv`.
