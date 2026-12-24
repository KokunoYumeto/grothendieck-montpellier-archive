# Open decisions — 070_IV_F (Book IV, cote 84)

1. **`84_scan100.tex` L2 (`d'ailleurs` vs `d'abord`)**
   - *Case*: Initial letter shows `d` written over a `p`-like descender, followed by `'a` + one tall upright + rounded loop + low wave ending in a downturned `s` (no final `d` ascender).
   - *Options*: Keep `d'ailleurs` or change to `d'abord`.
   - *Decision*: Kept `d'ailleurs`. No final `d` ascender is present in ink, whereas the ending matches `-eurs` in `torseurs` on the same line.

2. **`84_scan115.tex` L41 and `84_scan117.tex` L26 (`=` sign for « même »)**
   - *Case*: Grothendieck writes his two-stroke « même » sign (`=` / wavy lower bar under straight upper bar) in `et de même pour` (`84_scan115.tex` L41), `Et même,` (`84_scan117.tex` L26), and `même dans des cas` (`84_scan118.tex` L21).
   - *Options*: Keep base transcription `même` or replace with `\wordsign{=}` / `$\overline{\mathrm m}$`.
   - *Decision*: Kept `même` throughout, consistent with the rest of Book IV cote 84 base pages (`84_scan117`, `84_scan118`), where base transcription already resolved the shorthand without doubt.

3. **`84_scan116.tex` L6 (`\unsure{Via} les $\sigma_{A_i}$`)**
   - *Case*: The first word before `les $\sigma_{A_i}$` begins with a tall closed loop (resembling `l` or `b`) followed by a curved stroke, a vertical tick, and a small `o`/dot; it does not look like a capital `V`, yet no alternative French preposition fits all strokes with high confidence.
   - *Options*: Keep `\unsure{Via}` or replace with a speculative reading.
   - *Decision*: Kept `\unsure{Via}` unchanged so no unverified guess is introduced.

4. **`84_scan130.tex` L9 (`\unsure{donné}`) and L26 (`\unsure{comp.}`)**
   - *Case*: Both words are written in highly compressed shorthand (L9 below `$\chi$-scindage` shows `:`/`i` plus an oval loop and flat ending; L26 between `trivialisation` and `avec` shows a compressed word ending in a large loop).
   - *Options*: Force a speculative resolution or preserve the existing doubt marks.
   - *Decision*: Kept both existing `\unsure{...}` marks unchanged because tight 3x closeups did not uniquely settle every stroke.

5. **`84_scan156.tex` L4 (`\unsure{\xi|\delta}`), `84_scan158.tex` L24 (`\margin{\unsure{et.|eff.}}`), `84_scan160.tex` L8-9 (`\unsure{qcq} \unsure{ici.}`, `\unsure{non.}`), and L33 (`\unsure{\deleted{\mathcal O}k|k}`)**
   - *Case*: Isolated aborted signs or compressed marginal words where tight closeups confirmed genuine ambiguity.
   - *Decision*: Kept existing `\unsure{...}` marks unchanged rather than over-resolving.

6. **Handwritten dashes standing for maps in exact sequences and structure homomorphisms (`84_scan114`–`118`, `130`, `160`, `162`)**
   - *Case*: Earlier first-read base pages encoded short handwritten map strokes as `\mathbin{-}`, `\arrow[r,no head]`, or `\arrow[r,dash]`, including inside short exact sequences (`0 \to L_i \to E_i \to M_i \to 0`) and structure maps (`k \to A`, `\bigotimes A_i \to A`).
   - *Decision*: Applied Cheat Sheet Entry 01 consistently across all 12 pages: replaced headless dash encodings with `\to` / `\longrightarrow` / `\arrow[r]` / `\arrow[d]` where tight closeups showed thickened right tips/barbs or exact-sequence map syntax.

7. **`\pi` vs `\Pi` case consistency (`84_scan130`, `156`, `158`, `160`, `162`, `164`)**
   - *Case*: Grothendieck draws `\pi` with large capital-like legs throughout these pages, while the base transcription uses lowercase `\pi` uniformly.
   - *Decision*: Preserved lowercase `\pi` throughout per `READING_KNOWLEDGE.md` (single case per page; no case churn).

8. **`84_scan162.tex` L66 (`\gamma_{2}` and `\pi_{2}(x_1)`)**
   - *Case*: Mathematically the linear combination has plain scalar `\gamma` and `\delta\,\pi_1(x_1)\otimes\pi_2(x_2)`. At 3x magnification, however, a dark `v`-shaped mark identical to Grothendieck's `v`-shaped subscript `2` on `\pi_2(x_2)` sits at subscript height after `\gamma`, and the subscript on `\pi` after `\delta` also has a `v`-hook rather than a straight vertical `1` like `\pi_1(x_1)` immediately to the left.
   - *Options*: Silently emend to `\gamma` and `\pi_1(x_1)` by mathematics, or keep the base Edition 7 readings `\gamma_{2}` and `\pi_{2}(x_1)` faithful to the visible ink marks and flag both as likely slips.
   - *Decision*: Preserved `\gamma_{2}` and `\pi_{2}(x_1)` unchanged in `.tex` and logged both in `READING_FLAGS.tsv` (`his slip`, `likely`) so mathematics does not overwrite visible ink.
