# Editorial decisions for `057_VI_P`

This return covers the 40 undecided Tier-2 mathematical places (`VI-001998` through `VI-002037`) on 14 scans of cote `157-3` (scans 184--185, 187--198).

1. **Marks absent from the manuscript (`VI-001999`, scan 184 line 21; `VI-002034`, scan 198 line 12).**
   - *Case:* On scan 184 line 21, the dot between `\(=\)` and `\(\int X'_0\)` is an isolated stray ink blot (matching another stray blot further right on the same line), not a multiplication dot `\(\cdot\)`. On scan 198 line 12, rotating the slanted margin note `-52 deg` shows blank paper after `la` on slanted line 3 (with horizontal `\(y\)` of line 14 further right), while the sole `\(\Longrightarrow\)` belongs to slanted line 4 inside `\((\varphi\text{ lisse}\Longrightarrow f_0,f_1,f_2\text{ lisses})\)`.
   - *Decision:* Both items are marked `not on the page` (`changed=yes`) and removed from FR and EN, recording the surviving local text in `reading`.

2. **Item already resolved in the live page (`VI-002022`, scan 193 line 54).**
   - *Case:* `ITEMS.tsv` lists `\unsure{\Sigma|Z}`, but the live FR and EN files already contain plain `\(\Sigma\)` without a doubt mark.
   - *Decision:* Verified `\(\Sigma\)` on a `-45 deg` rotated 2.5x closeup (`closeups/VI-002022.jpg`), recorded status `already in the text` (`changed=no`), and left line 54 untouched.

3. **Items kept `open` (`VI-002020`, scan 193 line 31; `VI-002023`, scan 194 line 10).**
   - *Case:* On scan 193 line 31, a distinct curved arch sits over the open top of `\(Q\)` in `\(\widetilde{\mathscr X}_Q\)`; it may either close `\(Q\)` or be an accidental bar/hat, while mathematics has no `\(\overline Q\)`. On scan 194 line 10, the single-width glyph under `\(=\)` combines a left-projecting crossbar with a right bowl (`\(\mathrm{Df}\)` ligature vs hasty `\(D\)`).
   - *Decision:* Kept `VI-002020` as `open` but reordered the alternatives to `\unsure{Q|\overline Q}` (`changed=yes`) per `COMMON_ERRORS_SHEET.md` so the reading projection prints `\(Q\)`. Kept `VI-002023` as `open` (`\unsure{\mathrm{Df}|{D}}`, `changed=no`), so scan 194 is omitted from `out/pages/`.

4. **Overwritten signs (`VI-002015`, scan 192 line 13; `VI-002021`, scan 193 line 52; `VI-002024`, scan 195 line 11; `VI-002027`, scan 196 line 14).**
   - *Decision:* Where both old and new signs are plainly readable (`VI-002015`: `:` written heavily over `=`; `VI-002027`: bold `1` written through small `0`), encoded both layers diplomatically as `\deleted{=}\mathrel{:}` and `\deleted{0}1` (matching `19_scan004.tex` and Cheatsheet `15.2`). Where the underlying stroke is aborted or unreadable (`VI-002021` vertical stem under `S`; `VI-002024` crossed strokes under `Q`), transcribed the clear final letter (`S`, `Q`) and described the underlying ink in `seen` and `decided_by`.

5. **Unclosed opening quotation mark (`VI-002007`, scan 189 line 21).**
   - *Case:* The insertion clearly reads `\textquotedblleft innocent` with two opening quote ticks at left and no closing quotation mark after `t` (only the upturned hook of the insertion underline).
   - *Decision:* Preserved `\textquotedblleft innocent` without supplying an absent closing quote, per `COMMON_ERRORS_SHEET.md` item 9 ("Nothing is completed").

6. **Pale-ink `def` above `=` adjacent to `VI-002032` (scan 198 line 6).**
   - *Case:* Beside pale-ink `\(f_0\)`, Grothendieck also wrote pale-ink `def` above the following `\(=\)`.
   - *Decision:* Resolved only the assigned doubt mark `\unsure{f_0}` to `\(f_0\)` without altering unmarked tokens outside the doubt mark.

7. **Script X convention (`VI-002012`, `VI-002019`, `VI-002031`, `VI-002036`).**
   - *Case:* All four occurrences show the identical curved opposing-arc X with central horizontal crossbar used throughout cote `157-3`, where all resolved instances on the same pages use `\(\mathscr X\)`.
   - *Decision:* Resolved all four uniformly to `\(\mathscr X\)` per `COMMON_ERRORS_SHEET.md` item 1.

8. **Authorial slips retained and logged (`VI-002010`, `VI-002014`, `VI-002026`, `VI-002037`).**
   - *Decision:* Retained plain ink `\(1\)` in `\(\alpha_2 i_1\varphi\)` (scan 190 line 15), `\(\mathrm{lic}\)` in `\(\int_{\mathrm{lic}}\)` (scan 192 line 10), `\(I\)` under `\(\varinjlim\)` (scan 195 line 26), and `\((\alpha)\)` for the square of Theorem 4 (scan 198 line 23), logging all four in `READING_FLAGS.tsv` as `his slip`.
