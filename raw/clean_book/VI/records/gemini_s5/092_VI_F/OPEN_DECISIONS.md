# Open Decisions — Packet `092_VI_F` (`134-4/72..83`, *Pursuing Stacks* pp. 159–170)

All editorial and diplomatic conventions applied consistently across the 12 scans of packet `092_VI_F` are recorded here, together with the remaining genuinely ambiguous ink spots.

## 1. Consistent Diplomatic Conventions Applied

1. **Platen vertical double-strike ghosts (not letter substitutions)**:
   Grothendieck's typewriter frequently produces a vertical shifted ghost impression directly above or below a single typed letter, most often `h` (`There`, `The`, `These` across scans 072, 073, 075, 076, 077, 078, 080, 081, 082), as well as `o` (`However`, scan 079 L19), `u` (`But`, scan 079 L38), `i` (`First`, scan 073 L8), and `n` (`Indeed`, scan 074 L30). These are mechanical double strikes of one letter and are transcribed as plain letters rather than `\overtyped` or `\unsure` (removing false markup on `075` L37, `079` L19, and `079` L38).
2. **Grothendieck's slashed `l` in `Fl`**:
   Throughout this run (`073` L10/16/21, `074` L42, `076` L30, `078` L7, `081` L15, `082` L12), Grothendieck adds a short handwritten diagonal stroke through typed `l` in `Fl` (*flèches*) to distinguish lowercase `l` from digit `1`. This is treated as a standard disambiguation mark for `l`, not an overtype or cancellation (`078` L7 `F\unsure{l}((Cat))` $\to$ `Fl((Cat))`).
3. **Curved insertion brackets vs. parentheses and deletions**:
   Grothendieck encloses typed or handwritten interlinear insertions in a single long curved hook running underneath the inserted words and dipping into the insertion point on the baseline. Base transcription had repeatedly mistaken bracket ends for parentheses (`076` L24, `080` L30), a comma (`074` L7), or a deletion strike (`082` L17, where the bracket under `below` crossed the top of live `on`). All four were corrected against ink.
4. **Horizontal section dividers vs. word underlines**:
   Double or single horizontal pen strokes extending from the left margin between sections or before a `Proposition` heading (`076` L27 below `with.`, `079` L32 below `nal`) are structural divider lines, not `\uline` emphasis on the last word of the preceding paragraph.
5. **Single vs. double underlining on $\underline{W}$**:
   When a phrase containing underlined $\underline{W}$ is itself underlined in ink (`074` L41, `083` L20, `083` L50), the scan shows only a single stroke under `W`, not a double underline `\uline{$\underline{W}$}`. The redundant outer `\uline` around `$\underline{W}$` was removed on all three lines.
6. **Typewriter shared `O`/`0` key**:
   Grothendieck's typewriter uses the capital `O` key for zero. Where the mathematical term is `0-admissibility` (`078` L48, matching `0-connected` on `076` L15 and `$\pi_0$` on the same line), the digit `0` is used.
7. **Handwritten question mark**:
   On `072` L37 (`the like)?`), the handwritten mark above the typed period has a `2`-like top curve over the dot. Direct comparison against Grothendieck's unambiguous handwritten `?` elsewhere in cote `134-4` (`134-4_scan096` L33) confirms this is his standard handwritten `?`, recorded as `\overtyped{.}{\handwritten{?}}`.
8. **Plain-ink authorial slips retained verbatim**:
   All 25 plain-ink spelling, punctuation, and mathematical slips (including `basic modelizer` for `basic localizer` on `079` L33, `080` L30, `082` L16; `for any $A$ in $C$` for `in $(\mathrm{Cat})$` on `080` L32; `$W'^{-1}M$` for `$W'^{-1}M'$` on `082` L7; and unmatched `)` in `$W\subset \mathrm{F}\mathrm{l}(M))$` on `081` L15) are kept verbatim in the `.tex` files and logged as `his slip` in `READING_FLAGS.tsv`. Where the base transcription had silently normalized Grothendieck's spelling (`073` L47 `standart`, `080` L38 `ralative`), the plain-ink form was restored and flagged.
9. **FR/EN alignment on English-written *Pursuing Stacks* pages**:
   All 12 pages are written in English except the French marginal note on `080` L23. Body-text fixes are mirrored identically between `pages/fr/` and `pages/en/`. The French margin note on `080` L23 and the three localized `\illegible{checked: ...}` notes (`075` L39, `077` L32, `078` L19) are kept in French in `pages/fr/` and translated into English in `pages/en/`.

## 2. Remaining Genuine Ink Ambiguities (`medium` confidence or kept `\unsure`/`\illegible`)

1. **`134-4_scan072.tex` L29 (`EXTRA-VI-C092005`, medium)**: After `caracteri`, two typed `x`-cancelled cells precede `ation`, with handwritten `z` written over the second `x`. The first cancelled letter is obscured (`\xout{\unsure{s|x}}\overtyped{x}{\handwritten{z}}ation`).
2. **`134-4_scan074.tex` L15 (`EXTRA-VI-C092028`, medium)**: Inside the struck handwritten insertion `\inserted{\deleted{reserving the \unsure{name} "aspheric}}`, the third word is heavily crossed out; its letter profile matches `name` (with no closing quote after `aspheric`), kept marked `\unsure{name}`.
3. **`134-4_scan075.tex` L23 (`EXTRA-VI-C092037`, medium)**: Before `$G' = a \longrightarrow G$`, two `x`-cancelled cells have a clear `=` in the second cell, while the first cell is heavily obscured by a tall pen mark reaching cap height (`\xout{\unsure{G|a}=}`).
4. **`134-4_scan075.tex` L26 (`EXTRA-VI-C092038`, medium)**: The three-cell cancellation `\xout{\unsure{et|at}}` has a tall `t` in cell 2 and a bare `x` in cell 3; cell 1 under `x` is ambiguous between `e` and `a`.
5. **`134-4_scan075.tex` L39 (`EXTRA-VI-C092042`, high on deletion)**: After `which I`, a small typed superscript character (possibly an apostrophe from a false start `I'`) is cancelled by a heavy pen stroke; recorded as `\deleted{\illegible{checked: apostrophe ou signe en exposant}}` (EN: `apostrophe or superscript mark`).
6. **`134-4_scan075.tex` L42 (`EXTRA-VI-C092044`, medium)**: Between `$\underline{W}$` and `equivalence`, the handwritten hyphen is drawn across a typed round lowercase letter obscured by ink (`\overtyped{\unsure{e|o}}{\handwritten{-}}`).
7. **`134-4_scan077.tex` L18 (`EXTRA-VI-C092059`, medium)**: The struck capital letter directly before `(Cat)($\underline{W}$)` has two vertical stems and a high central stroke consistent with `M` or `H`, recorded as `\deleted{\unsure{M|H}}`.
8. **`134-4_scan077.tex` L32 (`EXTRA-VI-C092061`, high on deletion)**: Between `functors,` and `including`, a single typed character (resembling `(`) is cancelled by both typed `x` and pen stroke, recorded as `\deleted{\xout{\illegible{checked: lettre biffée}}}` (EN: `struck letter`).
9. **`134-4_scan078.tex` L19 (`EXTRA-VI-C092064`, medium)**: Directly after `fibration axiom`, a single character is cancelled by typed `x` and heavy ink blot and cannot be read reliably; recorded as `\xout{\illegible{checked: caractère biffé}}` (EN: `struck character`).
10. **`134-4_scan080.tex` L23 (`EXTRA-VI-C092079`, high overall)**: In the slanted French marginal note (`c'est vrai pour tout localisateur fondamental (i.e. une conséquence de L 1, L 3, L 4), ainsi que les \unsure{duales|duals} de L 3, L 4.`), the penultimate word before `de L 3, L 4.` is cramped at the right edge of the margin and could end `-ales` or English-influenced `-als`; both translate to `duals` in EN.

## 3. Right-Edge Scan Crop & Unchanged Existing Uncertainties

- **`134-4_scan075.tex` L20**: The final letter of `that` is physically cut off at the right edge of the scan (`tha`, already annotated in base L21 `% NOTE: the end of this line is cut off at the right edge of the scan`).
- Existing genuinely obliterated cancellations already recorded as `\illegible{1}` or `\xout{...}` in base (e.g., `075` L42 `\deleted{\illegible{1}}`) were visually confirmed as truly unreadable and left unchanged.
