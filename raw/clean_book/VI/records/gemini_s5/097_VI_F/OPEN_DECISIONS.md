# Open Decisions — Task 097_VI_F (cote 134-5, scans 33–44)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-5_scan033.tex` to `134-5_scan044.tex`, *Pursuing Stacks* typescript pp. 219–230) were written by Grothendieck in English; the base `fr/` and `en/` files are byte-identical.
   - *Options:* (a) Keep identical English prose in both `fr/` and `en/`, placing French editorial `\illegible{checked: ...}` notes in `fr/` and English equivalents in `en/`; or (b) leave editorial `\illegible{checked: ...}` notes in English in both.
   - *Decision:* Applied option (a) across all 8 `\illegible{checked: ...}` entries (`EXTRA-VI-C097003`, `EXTRA-VI-C097004`, `EXTRA-VI-C097005`, `EXTRA-VI-C097006`, `EXTRA-VI-C097009`, `EXTRA-VI-C097024`, `EXTRA-VI-C097048`, `EXTRA-VI-C097088`), keeping Grothendieck's English verbatim in both `fr/` and `en/` while writing French editorial descriptions in `pages/fr/` and English editorial descriptions in `pages/en/`.

2. **Typewriter single-letter overtypes and mechanical key bounce:**
   - *Case:* Several typed letters show a clearly distinct underlying letter in the same cell (e.g. `a\overtyped{d}{s}pheric` on scan 35 L32, `correspo\overtyped{j}{n}ding` on scan 41 L38, `a\overtyped{p}{s}pheric` on scan 43 L28, `invo\overtyped{vl}{\handwritten{lv}}ed` on scan 44 L48), whereas a few `h`/`n` characters show a faint vertically shifted shadow from mechanical key bounce (`They` on scan 35 L38, `can` on scan 37 L28, `These` on scan 40 L35, `The` on scan 42 L18).
   - *Decision:* Recorded every visually unmistakable overtype with `\overtyped{old}{new}` matching the existing pages' convention; did not fabricate underlying letters for faint mechanical key-bounce shadows or ambiguous dark strikes (such as `while` on scan 38 L13 or `composition` on scan 41 L32).

3. **Remaining ambiguities retained as `\unsure{a|b}` or `\illegible{checked: ...}`:**
   - `134-5_scan033.tex` L39, L42, L45; `134-5_scan034.tex` L13, L38; `134-5_scan036.tex` L40; `134-5_scan039.tex` L22; `134-5_scan044.tex` L43: underlying letters completely obliterated by heavy ink or dense `x`-overstrikes; marked `\illegible{checked: ...}` after tight closeup inspection rather than guessing.
   - `134-5_scan034.tex` L14 (`\overtyped{\unsure{an|at}}{\handwritten{in}}`), `134-5_scan041.tex` L42 (`\deleted{\unsure{is|if}}`), and `134-5_scan044.tex` L34 (`\overtyped{\unsure{ex|or}}{\handwritten{e.g}}.`) remain two-candidate `\unsure{a|b}` marks with the ink- and context-favoured reading first.
