# Open Decisions — Task 094_VI_F (Book VI: `134-4/97..101`, `134-5/2..8`)

All 12 pages of this packet belong to *Pursuing Stacks* (typescript pp. 183--194), written by Grothendieck in English; the base French and English files are identical line-for-line before edits. Below are the editorial and paleographic conventions applied consistently across the packet, together with the remaining medium-confidence or genuinely ambiguous places.

## 1. Consistent Conventions Applied

1. **English-written pages and `\illegible{checked: ...}` wording.**
   - Every correction on the French page is mirrored on the identical line of the English page.
   - Where unreadable cancelled or overtyped ink is recorded with `\illegible{checked: ...}` (`134-5_scan002.tex` L45, `134-5_scan004.tex` L50, `134-5_scan006.tex` L12, L21, L26, L31, `134-5_scan008.tex` L26, L28), the editorial note inside `\illegible{checked: ...}` is written in French on the `fr/` page and in English on the `en/` page, with no raw `^` or `_` outside `$...$`.

2. **Insertion cradles versus punctuation, margins, and deletion strokes.**
   - Grothendieck's curved pen cradle beneath interlinear insertions frequently sweeps close to adjacent typed words or ends in an upturned hook. On these pages, first-pass transcription repeatedly misread cradle hooks or underlines as `\margin{$\checkmark$}` (`134-5_scan004.tex` L48), `\handwritten{(}` (`134-5_scan004.tex` L50), `\margin{/}` (`134-5_scan006.tex` L30), `\deleted{for}` (`134-5_scan006.tex` L13), `\deleted{namely}` (`134-5_scan006.tex` L35), or a comma (`134-5_scan003.tex` L12). All such cases were checked on enlarged closeups and corrected to reflect the actual ink.

3. **Typewriter shift-basket bounce and adjacent-letter transpositions.**
   - Mechanical shift-basket release after capital `T` leaves slight low/ghost feet on following `h` (`134-5_scan004.tex` L45 `The`, `134-4_scan100.tex` L45 `The`). Plain shift-bounce ghosts were left unmarked unless a distinct overtyped character is present (`134-4_scan099.tex` L18 `T\overtyped{H}{h}e`, `134-5_scan004.tex` L28 `T\overtyped{H}{\handwritten{h}}e`, `134-4_scan100.tex` L45 `T\overtyped{\unsure{h|n}}{h}e`).
   - Adjacent-letter transpositions corrected by backspacing and overtyping both cells were recorded faithfully as `\overtyped{ab}{ba}` (`ia`/`ai`, `ps`/`sp`, `ne`/`en`, `na`/`an`, `ar`/`ra`, `ri`/`ir`, `le`/`el`, `or`/`ro`, and `ha`/`di`, `ta`/`al`).

4. **Grothendieck's own plain-ink slips.**
   - Where the ink is plain and un-overtyped (`beaause`, `notes`, `reinforc\overtyped{e}{m}ent`, `occured`, `defihed`, uninked `C' C''`, `stan-dart`, `caracterization`, `weaks`, `intrinsicly`, `standart`, `it's product`, `unformal`, `diametrally`, `riemanian`, `sur\^{p}rise`, `riches\handwritten{s}`, `\overtyped{e}{s}ries`, `unexhaustible`, `anyone's else's`, `when in it \inserted[typed]{is} in an activity`, `unsensitive`, `it's arithmetical`, `litterature`, `unadequate`), the diplomatic text keeps the ink verbatim and logs the intended reading in `READING_FLAGS.tsv` as `his slip`.

5. **Right-edge clipped letters on `134-5_scan007.tex` (ts p. 193).**
   - Enlarged closeups showed that all five right-edge `\unsure{...}` letters (`towards` L7, `Mumford-Deligne` L9, `getting` L21, `play` L31, `ambition` L38) have clear visible ink before the scan edge (with `e` in `Deligne` and `g` in `getting` jammed against `n` at the typewriter margin stop). All five were resolved to plain text.

6. **Slanted left-margin note on `134-5_scan003.tex` L14.**
   - Rotated -58 degrees for full-resolution reading: resolved `\unsure{misrepresentation}`, corrected `\unsure{that}` to `the`, and recovered the full deleted sentence `\deleted{However, if $A$ is aspheric, it \uline{is} true that it's product by any test category is again a test category, see below}` (note that `see below` is itself struck through horizontally in ink).

## 2. Remaining Medium-Confidence & Ambiguous Places (17 medium, 0 low)

- `134-4_scan097.tex` L13 (`\overtyped{Bu}{Of}`): `B` and `u` are strongly suggested beneath `Of` by stroke comparison with `But` on the same page, though heavy `Of` ink partially masks the lower strokes.
- `134-4_scan097.tex` L21 (`\xout{\unsure{word|name}}`): heavy x-out over four cells permits both `word` and `name`.
- `134-4_scan098.tex` L16 (`$W \subset F\ell(M)$\deleted{,}`): small black pen blot obliterates a typed comma rather than adding one.
- `134-4_scan098.tex` L25 (`\overtyped{g}{c}onte\overtyped{c}{x}t`): heavy `c` over paler `g` and `c` under `x`; ink order on `g`/`c` is slightly tight.
- `134-4_scan099.tex` L39 (`saturation\deleted{(})the`): cancelled opening parenthesis directly left of live closing parenthesis.
- `134-4_scan100.tex` L17 (`\deleted{$\unsure{\Delta|4}$}\handwritten{$\Delta$}$_1$`): cancelled symbol to the left of clean `\Delta_1` could be a first `\Delta` or `4`.
- `134-4_scan100.tex` L45 (`T\overtyped{\unsure{h|n}}{h}e`): low double strike beneath `h` could be a bounced `h` or typed `n`.
- `134-5_scan004.tex` L50 (`$i_{\overtyped{\unsure{a|o}}{A}}$` and `\deleted{\xout{\illegible{checked: 2 lettres tapées}}}`): capital `A` covers an x-height rounded letter (`a` or `o`); the two x-ed and pen-blotted letters at line end cannot be read reliably.
- `134-5_scan006.tex` L26 (`\deleted{\illegible{checked: 1--2 signes raturés}}`): solid pen blot at line start is not legible as `ww`.
- `134-5_scan006.tex` L46 (``` ``dépl\overtyped{o}{\handwritten{oy}}\unsure{e} ```): handwritten `oy` over typed `o` followed by a clipped rounded typed letter at the right border (most likely `e` for `déploye-` / `ment''` on p. 193); no hyphen is present in ink.
- `134-5_scan007.tex` L42 (`un\handwritten{susp}ected\handwritten{,}`): heavy pen reinforcement makes the underlying typed letters uncertain, while the final reading `unsuspected` and handwritten comma are clear.
- `134-5_scan007.tex` L44 (`\deleted{\xout{\unsure{or|an}}}\inserted[typed]{and}`): two x-ed and pen-barred x-height cells admit both `or` and `an`.
- `134-5_scan008.tex` L13 (`a\overtyped{\unsure{m|n}}{l}most`): `l` stem runs down the center of the cell, obscuring whether the underlying letter is `m` or `n`.
- `134-5_scan008.tex` L23 (`fren\overtyped{\unsure{s|e}}{\handwritten{z}}\handwritten{y}.`) : heavy pen `zy` partially masks whether the underlying typed letter in cell 5 is `s` or `e`.
- `134-5_scan008.tex` L26 (`\xout{of \illegible{checked: 2--3 lettres tapées}}`) and L28 (`\xout{\illegible{checked: 2 lettres tapées}}`): x-ed letters beyond `of` (L26) and the two x-ed cells (L28) are unreadable beneath heavy `x` and pen strokes.

## 3. Checked Non-Changes Worth Noting

- `134-4_scan097.tex` L34 `(i.e.`: horizontal mark above `i` is the base serif of `p` in `properties` on L33.
- `134-4_scan098.tex` L27 `W-\uline{equivalences}`: faint underline beneath `equivalences` is genuinely present.
- `134-5_scan004.tex` L40 `\overset{\approx}{\longrightarrow}`: arrowhead is present beneath the tildes; L45 `The` is mechanical shift bounce only; L46 `one` has only a small stray ink speck on `n`.
- `134-5_scan007.tex` L37 `In \deleted{the}`: cancellation on `the` is in pen strokes rather than uniform typed `x`.
- `134-5_scan008.tex` L17 `\xout{from}`, L29 `geo\overtyped{mt}{\handwritten{met}}ry`, L35 `\deleted{on}`, L36 `theory\overtyped{.}{!}`, L42 `sure!)`: all confirmed against enlarged closeups.
