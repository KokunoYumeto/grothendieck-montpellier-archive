# Open Decisions — Task 095_VI_F (`134-5/9..20`)

1. **English-written pages (`fr/` vs `en/` mirroring and editorial wording inside `\illegible{checked: ...}`)**
   - *Case*: All 12 pages (`134-5_scan009.tex` through `134-5_scan020.tex`, manuscript pages 195–206 of *Pursuing Stacks*) were written by Grothendieck in English; the base `fr/` and `en/` files are byte-for-byte identical.
   - *Decision*: Mirror every ink correction identically into both `out/pages/fr/` and `out/pages/en/`, except editorial descriptions inside `\illegible{checked: ...}`, which use French wording in `fr/` (and `EXTRA.tsv` / `CHANGES_FR.tsv`) and matching English wording in `en/` (and `CHANGES_EN.tsv`).

2. **Typewriter platen bounce / lowered ghost impression after capital letters**
   - *Case*: Grothendieck's typewriter frequently leaves a faint lowered or raised ghost of the second letter (`n` or `h`) after capital `O`/`T` (verified on `009` L32 `They`, `010` L29 `One`, `012` L30 `One`, `012` L54 `The`, `014` L42 `The`, `018` L19 `One`, `019` L47 `There`).
   - *Decision*: Treat this as mechanical impression rather than intentional overtyping; removed the false `\overtyped{n}{n}` on `134-5_scan018.tex` L19 (`One`) and left other instances as plain typed text.

3. **Spaced typewriter hyphen (`-` vs `--`) and straight vs LaTeX quotation marks**
   - *Case*: Base pages alternate between `-` and `--` for Grothendieck's spaced typed dash, and between straight `"` and LaTeX `` ``...'' `` for typed double quotes.
   - *Decision*: Per `READING_KNOWLEDGE.md` ("Equivalent notations are one reading"), do not spend `EXTRA` rows normalizing punctuation encoding where the ink already agrees with the base rendering. On `134-5_scan014.tex` L7, preserved the line's existing straight double quotes `"mild restriction"` while fixing the spurious space-`x` letters, the hyphen in `set-up`, and the final comma.

4. **Continuous typewriter `x` cancellation across inter-word spaces**
   - *Case*: On `134-5_scan014.tex` L6–7, `134-5_scan018.tex` L17, L20, and `134-5_scan020.tex` L14, Grothendieck typed continuous `x` across deleted phrases including the spaces between words, and the base transcription left literal `x` characters inside `\xout{...}` (e.g. `\xout{axratherxgeneralx}`, `\xout{\unsure{butxI}}`, `\xout{\unsure{functor}x}`).
   - *Decision*: Treat `x` typed over an inter-word space as cancellation markup rather than a literal `x` letter in the cancelled text, and transcribe the actual cancelled words inside `\xout{...}`.

5. **Unchecked `\illegible{1}` placeholders and heavily obscured cancelled ink**
   - *Case*: Where high-resolution closeups clearly revealed the cancelled or overtyped characters (e.g. `situations`, `complement`, `as the`, `to associate to`, `usual`, `fib`, `over`, `models thereof`, `o`, `co`, `glad`, `Here`), we transcribed the actual text. Where ink remains genuinely obscured under heavy pen blots, dense `x`-outs, or thick black overtypes (`009` L28, `010` L21–22, `011` L33, `012` L35, L56, `014` L9, `017` L38, `018` L27, `019` L13, L31, L36, L47, `020` L7, L18), we recorded `\illegible{checked: ...}` describing the visible character count and strokes rather than guessing.

6. **Grothendieck's plain-ink English slips and draft notation leftover**
   - *Case*: Plain, unsmudged typed slips (`Chosing`, `thickly bunch`, `un-sufficient`, `appearant`, `unconfortable`, `theye`, `"fukl"`, `defihed`, `tomumble`, `was'nt`/`is'nt`/`does'nt`/`did'nt`/`could'nt`/`would'nt`, `dont`, `dependance`, `occurence`, `integra-ion`, `carresponding`, `it's`, `substitue`/`substitues`, `(interms`, `occured`, `workeable`, `correspondance`, `depen-dant`, `fomulate`, `amalgmated`, `wether`, `foruse`, `sea-saw`, `aspericity`, `analoguous`) and the leftover symbol `$T$` for `$\mathbb{D}_{o}$` on `134-5_scan012.tex` L9 are clearly what the ink shows.
   - *Decision*: Keep Grothendieck's ink verbatim in the diplomatic transcription and log every item in `READING_FLAGS.tsv` as `his slip`.

7. **Unchanged base LaTeX formatting**
   - *Case*: Existing base-file conventions such as `\underline{A}` outside math mode on `134-5_scan011.tex` L6, L8, L13 match the underlined ink on the scan.
   - *Decision*: Leave unchanged formatting untouched outside verified ink discrepancies.
