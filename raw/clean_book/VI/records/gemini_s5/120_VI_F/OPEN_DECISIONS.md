# Open Decisions — Task 120_VI_F (cote 134-7, scans 53–64)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-7_scan053.tex` to `134-7_scan064.tex`, *Pursuing Stacks* typescript pp. 494–505, archive folios 52–63) were written by Grothendieck in English; the base `fr/` and `en/` files were 100% byte-identical across all 12 pages.
   - *Options:* (a) Keep identical diplomatic English prose in both `pages/fr/` and `pages/en/`, placing French editorial `\illegible{checked: ...}` descriptions in `pages/fr/` and English equivalents in `pages/en/`; or (b) leave `\illegible{checked: ...}` descriptions in English in both.
   - *Decision:* Applied option (a) across all 20 `\illegible{checked: ...}` entries (`EXTRA-VI-C120005`, `EXTRA-VI-C120006`, `EXTRA-VI-C120039`, `EXTRA-VI-C120043`, `EXTRA-VI-C120067`, `EXTRA-VI-C120070`, `EXTRA-VI-C120083`, `EXTRA-VI-C120084`, `EXTRA-VI-C120091`, `EXTRA-VI-C120094`, `EXTRA-VI-C120102`, `EXTRA-VI-C120104`, `EXTRA-VI-C120118`, `EXTRA-VI-C120122`, `EXTRA-VI-C120133`, `EXTRA-VI-C120134`, `EXTRA-VI-C120141`, `EXTRA-VI-C120143`, `EXTRA-VI-C120154`, `EXTRA-VI-C120171`).

2. **Slashed lowercase `l` in `Sl(2,C)`, `Sl(2)`, and `Gl(1,C)`:**
   - *Case:* Four occurrences (`134-7_scan057.tex` L40 `Sl(2,\underline{\overtyped{Z}{\handwritten{C}}})` and L44 `Sl(2)`, `134-7_scan058.tex` L14 `Sl(2,\underline{\overtyped{Z}{C}})` and L16 `Gl(\overtyped{2}{1},\underline{C})`) show a diagonal slash `/` struck over the typed lowercase `l`.
   - *Options:* (a) Treat `/` as Grothendieck's deliberate typographical disambiguation separating lowercase `l` from digit `1` (`Sl`/`Gl` vs `S1`/`G1`) and keep plain `Sl`/`Gl`; or (b) encode each occurrence as `\overtyped{/}{l}`.
   - *Decision:* Applied option (a), consistent with `Fl(Cat)` in earlier *Pursuing Stacks* packets: the systematic recurrence across four instances on two consecutive leaves confirms intentional notation rather than a typing slip.

3. **Platen-shift same-letter restrikes, re-inked letters, solid ink-dot blots, and physical right-edge punch notches:**
   - *Case:* The following non-substantive mechanical or physical phenomena were verified on enlarged closeups and left as plain text rather than encoded as false overtypes or false deletions:
     - Same-letter platen-shift restrikes (one lowered strike retyped at baseline): `134-7_scan054.tex` L44 (`One`), `134-7_scan055.tex` L30 (`More`, fixing base's spurious `M\overtyped{\unsure{g}}{o}re` in `EXTRA-VI-C120025`) and L35 (`Lie`), `134-7_scan056.tex` L30 (`Lie`), `134-7_scan060.tex` L7 (`The`, fixing base's `T\overtyped{h}{h}e` in `EXTRA-VI-C120096`), and `134-7_scan063.tex` L11 (`The`).
     - Typed letters re-inked in pen over the same letterform: `134-7_scan058.tex` L13 (`of`), `134-7_scan059.tex` L16 (`models.`, fixing base's spurious `mod\overtyped{\unsure{les}}{els}.` in `EXTRA-VI-C120087`), `134-7_scan060.tex` L16 (`e\handwritten{a}sy`, preserved as base) and L19 (`t^3`, preserved as base), `134-7_scan062.tex` L14 (`L` in `L_{*}^{\handwritten{\vee}}`), and `134-7_scan064.tex` L34 (`last`).
     - Solid round black ink dots filling a single letter counter (five `o` letters and one `c`): `134-7_scan059.tex` L35 (`homo-`), `134-7_scan063.tex` L29 (`over`) and L30 (`of`), `134-7_scan064.tex` L19 (`Geome-`), L26 (`techni`, resolving base's `te\handwritten{\unsure{c}}hni` in `EXTRA-VI-C120169`, `medium`), and L31 (`homotopy`).
     - Physical right-margin binder-punch notches / scan-edge clipping: `134-7_scan055.tex` L33 (`geometri`, right-edge punch notch clipping final `c` rather than a clear authorial typo) and `134-7_scan059.tex` L23 (`once`, right-edge punch notch clipping final `e`).
     - Ambiguous faint marks left untouched: `134-7_scan055.tex` L37 (`Lie:`, faint horizontal mid-bar on `i`), `134-7_scan057.tex` L38 (small cancelled mark above `h` in `the`), and `134-7_scan062.tex` L21 (`\xout{and}`, faint dot above `a` and trailing `x` over space).

4. **Inline paragraph-break mark and clause-transposition loop:**
   - *Case:* At `134-7_scan063.tex` L36, Grothendieck drew a step-shaped double-bar paragraph-break mark running underneath `types.`, vertically between `.` and `At`, and horizontally above `At`; base misread the lower horizontal leg as `\uline{types.}` (removed in `EXTRA-VI-C120146`, retaining `\handwritten{$\rfloor\!\ulcorner$}`).
   - *Case:* At `134-7_scan064.tex` L22–23, a curved handwritten pen loop encircles `in the ... set-up of closed model categories of Quillen,` and points up to `operations,` on L22 to indicate clause transposition. Diplomatic typescript line order and all handwritten commas (`operations\handwritten{,}`, `ter\handwritten{,}`, `Quillen\handwritten{,}`) were preserved verbatim.
   - *Case:* At `134-7_scan064.tex` L24 (`EXTRA-VI-C120165`), the cancelled span `\xout{comes appears as a}` contains a 5-column gap of `x`-cancelled blank spaces (with a double-struck `x` in column 8) between `comes` and `appears as a`, showing Grothendieck initially x-cancelled `comes`, typed `appears as a`, and later x-cancelled `appears as a` and retyped `comes` interlinearly above.

5. **Settled `\illegible{checked: ...}` items and medium-confidence decodes (0 remaining `\unsure`):**
   - All **40 / 40** base `\unsure` tags were resolved on enlarged closeups (`0` remaining `\unsure`), and **5 / 9** base `\illegible` tags were decoded (`134-7_scan054.tex` L32, `134-7_scan058.tex` L21, `134-7_scan060.tex` L15 x2, `134-7_scan062.tex` L35).
   - **20 items carry settled `\illegible{checked: ...}`** where pen blackening, dense handwritten overwriting, or heavy `x`-plus-pen obliteration genuinely hides the underlying character(s):
     - `EXTRA-VI-C120005` (`134-7_scan053.tex` L24): `\mathrm{S\overtyped{\illegible{checked: 1 lettre recouverte}}{\handwritten{y}}m}_k^{i}(M)` — Handwritten y over 1 covered typed letter in Sym.
     - `EXTRA-VI-C120006` (`134-7_scan053.tex` L26): `\mathrm{Sym}_k^{*\wedge\deleted{\illegible{checked: 1 signe noirci}}}(M)` — Pen-blackened superscript mark directly above wedge in Sym.
     - `EXTRA-VI-C120039` (`134-7_scan056.tex` L25): `study\deleted{\illegible{checked: 1 signe noirci}}` — Pen-blackened mark over typed serifs after study, not comma.
     - `EXTRA-VI-C120043` (`134-7_scan056.tex` L34): `quasi-\overtyped{\illegible{checked: 2 lettres recouvertes}}{\handwritten{is}}omorphism` — Handwritten is written over 2 obscured typed letters.
     - `EXTRA-VI-C120067` (`134-7_scan058.tex` L8): `$P^{1}_{\deleted{\illegible{checked: 1 indice biffé}}}$` — Subscript on P^1 struck with 3 diagonal pen slashes.
     - `EXTRA-VI-C120070` (`134-7_scan058.tex` L25): `\deleted{\illegible{checked: 2 lettres biffées}}` — Two typed letters obscured by typed x and pen scribble.
     - `EXTRA-VI-C120083` (`134-7_scan059.tex` L10): `set\deleted{\illegible{checked: 1 signe noirci}}` — Solid blackened ink blob after set, not live comma.
     - `EXTRA-VI-C120084` (`134-7_scan059.tex` L10): `\overtyped{\illegible{checked: 3 lettres recouvertes}}{\handwritten{with}}out` — Handwritten with written over 3 covered typed letters.
     - `EXTRA-VI-C120091` (`134-7_scan059.tex` L36): `\overtyped{a}{i}\overtyped{\illegible{checked: 1 lettre recouverte}}{\handwritten{n}}` — Typed i over a, handwritten n over 1 covered letter.
     - `EXTRA-VI-C120094` (`134-7_scan059.tex` L41): `result\overtyped{\illegible{checked: 1 lettre recouverte}}{\handwritten{s}}` — Handwritten s drawn over 1 obscured typed letter.
     - `EXTRA-VI-C120102` (`134-7_scan060.tex` L31): `\deleted{\illegible{checked: 1 caractère noirci}}` — Upper 70 percent obliterated in pen; base serifs not parenthesis.
     - `EXTRA-VI-C120104` (`134-7_scan061.tex` L8): `funct\overtyped{r}{i}\overtyped{\illegible{checked: 2 lettres recouvertes}}{\handwritten{on}}s` — Typed i over r, handwritten on over 2 covered letters.
     - `EXTRA-VI-C120118` (`134-7_scan062.tex` L9): `\mathrm{Symbin}^{\deleted{\illegible{checked: 1 exposant noirci}}}_{\underline{Z}}(M)` — Solid opaque black pen blot completely obscures superscript.
     - `EXTRA-VI-C120122` (`134-7_scan062.tex` L29): `ter\overtyped{\illegible{checked: 1 lettre recouverte}}{\handwritten{m}}s` — Thick handwritten m obscures 1 underlying typed letter.
     - `EXTRA-VI-C120133` (`134-7_scan063.tex` L13): `\deleted{\xout{\illegible{checked: 2 lettres noircies}}}` — Two typed letters obscured by typed x and pen scribble.
     - `EXTRA-VI-C120134` (`134-7_scan063.tex` L14): `\deleted{\xout{\illegible{checked: 2 lettres noircies}}}` — Two typed letters x-cancelled and blackened over in pen.
     - `EXTRA-VI-C120141` (`134-7_scan063.tex` L27): `as\deleted{\xout{\illegible{checked: 1 lettre noircie}}}` — Single letter after as x-cancelled and obliterated in black pen.
     - `EXTRA-VI-C120143` (`134-7_scan063.tex` L29): `\deleted{\xout{\illegible{checked: 3 lettres biffées}}}` — Three typed letters obscured by typed x and pen scribble.
     - `EXTRA-VI-C120154` (`134-7_scan064.tex` L14): `\deleted{\xout{\illegible{checked: 2 lettres noircies}}}` — Two typed letters obscured by typed x and pen blackening.
     - `EXTRA-VI-C120171` (`134-7_scan064.tex` L27): `in\deleted{\illegible{checked: 1 lettre noircie}}` — Single typed letter after in obliterated by black pen blot.
   - **6 items carry `confidence = medium`:**
     - `EXTRA-VI-C120017` (`134-7_scan054.tex` L32): `\deleted{\xout{$\underline{G}_a$}}` — Underlined G with subscript a x-cancelled and pen-struck.
     - `EXTRA-VI-C120090` (`134-7_scan059.tex` L34): `\overtyped{Then}{\handwritten{When}}` — Handwritten When written over typed Then.
     - `EXTRA-VI-C120092` (`134-7_scan059.tex` L37): `''-fu\overtyped{cb}{nc}tor` — Typed nc overtyped on typed cb in functor.
     - `EXTRA-VI-C120147` (`134-7_scan063.tex` L46): `would \overtyped{r}{s}eem` — Typed s overtyped on typed r stem and serif.
     - `EXTRA-VI-C120166` (`134-7_scan064.tex` L25): `by\deleted{\xout{e}}-product` — Right curve of typed e visible under x and pen blot.
     - `EXTRA-VI-C120169` (`134-7_scan064.tex` L26): `techni` — Solid round ink blot covering typed c in techni.
