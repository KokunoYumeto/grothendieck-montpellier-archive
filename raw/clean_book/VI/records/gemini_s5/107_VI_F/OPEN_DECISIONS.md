# Open Decisions — Task 107_VI_F (cote 134-6, scans 21–32)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-6_scan021.tex` to `134-6_scan032.tex`, *Pursuing Stacks* typescript pp. 339–349 including the struck verso of p. 345 on scan 28) were written by Grothendieck in English; the base `fr/` and `en/` files were byte-identical on 11 pages and differed only on `134-6_scan031.tex` L40 (`FR: \margin{formule à la ligne}` vs `EN: \margin{formula on a new line}`, matching Grothendieck's handwritten French marginal instruction on the scan).
   - *Options:* (a) Keep identical diplomatic English prose in both `pages/fr/` and `pages/en/`, placing French editorial `\illegible{checked: ...}` descriptions in `pages/fr/` and English equivalents in `pages/en/` (while preserving the base French/English distinction on `134-6_scan031.tex` L40); or (b) leave `\illegible{checked: ...}` descriptions in English in both.
   - *Decision:* Applied option (a) across all 9 `\illegible{checked: ...}` entries (`EXTRA-VI-C107056`, `EXTRA-VI-C107058`, `EXTRA-VI-C107070`, `EXTRA-VI-C107074`, `EXTRA-VI-C107079`, `EXTRA-VI-C107093`, `EXTRA-VI-C107097`, `EXTRA-VI-C107134`, `EXTRA-VI-C107147`).

2. **Slashed lowercase `l` in `Fl(Cat)` and `Fl(A)`:**
   - *Case:* Four occurrences of `Fl(...)` (`134-6_scan027.tex` L31 `Fl(Cat)`, `134-6_scan031.tex` L44 `Fl(Cat)` and `Fl(A)`, `134-6_scan032.tex` L20 `Fl(Cat)`) show a diagonal slash `/` struck over the typed lowercase `l`.
   - *Options:* (a) Treat `/` as a deliberate typographical disambiguation distinguishing lowercase `l` from digit `1` (`Fl` vs `F1`) and keep plain `Fl(...)`; or (b) encode each occurrence as `\overtyped{/}{l}`.
   - *Decision:* Applied option (a): the identical recurrence across four instances on three leaves confirms this is Grothendieck's intentional notation rather than a typing error.

3. **Step-shaped inline paragraph-break marks and display-formula framing brackets:**
   - *Case:* Inline double-bar step signs marking paragraph breaks appear at `134-6_scan021.tex` L39, `134-6_scan024.tex` L19, and `134-6_scan024.tex` L28 without marginal text. Display-formula framing brackets appear around the formula at `134-6_scan031.tex` L39–40 (accompanied by `\margin{formule à la ligne}`) and around `134-6_scan032.tex` L16.
   - *Decision:* Did not transcribe the horizontal left leg of the display-formula framing bracket on `134-6_scan031.tex` L39 as a word underline (`EXTRA-VI-C107146`: `\uline{but as}` -> `but as`), and did not add spurious underlines or margin notes for the inline step-shaped paragraph-break marks.

4. **Typewriter single-letter overtypes vs mechanical key bounce, ambiguous dark strikes, and stray marks:**
   - *Case:* Unmistakable overtypes with clear underlying letterforms were recorded with `\overtyped{old}{new}` (including handwritten overtypes `\overtyped{old}{\handwritten{new}}` where pen ink overwrites typed letters), while the following were inspected on enlarged closeups and left untouched rather than fabricated:
     - Mechanical key-bounce shadows of the same letter: `134-6_scan021.tex` L36 (`reconstruct`), `134-6_scan027.tex` L14 (`products`), `134-6_scan030.tex` L23 (`The`) and L24 (`contractibility`), `134-6_scan032.tex` L21 (`The`) and L24 (`Loc`).
     - Ambiguous heavy strikes where no distinct underlying letter can be established: `134-6_scan022.tex` L38 and L42 (`differential`), L39 (`reminded`); `134-6_scan023.tex` L17 (`derived`), L20 (`helping`); `134-6_scan024.tex` L22 (`was`); `134-6_scan025.tex` L8 (`some`), L23 (`i.e.`), L39 (`a`); `134-6_scan026.tex` L27 (`take`); `134-6_scan027.tex` L34 (`Ob`); `134-6_scan032.tex` L9 (`or,`), L23 (`same`).
     - Stray / metadata-macro artefacts: the isolated x-cancelled character floating between `134-6_scan031.tex` L24 and L25, and the overtyped middle digit (`4` over `5`) inside `\mspage{343}` on `134-6_scan025.tex` L5 (left untouched to keep the structural page-number macro clean).

5. **Settled `\illegible{checked: ...}` items and medium-confidence decodes (0 remaining `\unsure`):**
   - All 18 base `\unsure` tags were resolved on enlarged closeups (`0` remaining `\unsure`), and 13 of 16 base `\illegible` tags were decoded.
   - **9 items remain `\illegible{checked: ...}`** where ink blackening, dense overwriting, or heavy `x`-overstrikes genuinely obliterate the underlying characters:
     - `EXTRA-VI-C107056` (`134-6_scan024.tex` L34): blackened mark after `true`.
     - `EXTRA-VI-C107058` (`134-6_scan024.tex` L36): 3 covered typed letters beneath handwritten `cov` in `recover`.
     - `EXTRA-VI-C107070` (`134-6_scan025.tex` L32): 2 covered typed letters beneath handwritten `wh` in `which`.
     - `EXTRA-VI-C107074` (`134-6_scan026.tex` L11): 2 pen-blackened letters beginning with a tall ascender (not `ma`).
     - `EXTRA-VI-C107079` (`134-6_scan026.tex` L31, `medium`): blackened letter after `the\overtyped{r}{\handwritten{n}}` inside `\uline{...}` (originally `there` or `their`, altered to `then`).
     - `EXTRA-VI-C107093` (`134-6_scan027.tex` L27): 1 character obliterated by pen zigzag after `objects`.
     - `EXTRA-VI-C107097` (`134-6_scan027.tex` L31): 1 obscured letter under `x` and ink blot inside `usual`.
     - `EXTRA-VI-C107134` (`134-6_scan031.tex` L16): 1 lowered x-cancelled word below `aspheric` (does not read `aspheric`).
     - `EXTRA-VI-C107147` (`134-6_scan031.tex` L41): 1 pen-blackened character after subscript `locas`.
   - **4 items carry `confidence = medium`:** `EXTRA-VI-C107039` (`134-6_scan023.tex` L25, `th\overtyped{e}{\handwritten{i}}\handwritten{s}`), `EXTRA-VI-C107062` (`134-6_scan024.tex` L40, `nilpot\overtyped{ne}{en}t`), `EXTRA-VI-C107079` (`134-6_scan026.tex` L31, see above), and `EXTRA-VI-C107090` (`134-6_scan027.tex` L25, `\inserted[typed]{\xout{``canonic}}`).
