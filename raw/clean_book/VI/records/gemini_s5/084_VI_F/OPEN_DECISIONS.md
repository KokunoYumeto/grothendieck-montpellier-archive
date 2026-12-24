# Open Decisions — Task 084_VI_F

1. **Mechanical typewriter artifacts vs. deliberate overtyping (`\overtyped`)**
   - *Case*: Across cote `134-3` (scans 64, 67–77), Grothendieck's typewriter exhibits recurring mechanical effects: slow Shift-key release after a capital letter producing a shifted or double-struck second letter (`The` with a low `h`, `Now` on scan 70 L23, `However` on scan 72 L24), a small crescent smudge above `o` (`More` on scan 69 L24, `Not` on scan 76 L10), and half-space squeezed retypings of the same word (`point` on scan 64, `moreover` on scan 71, `smaller` on scan 76 L11).
   - *Options*: (a) Encode mechanical double-strikes as `\overtyped`; (b) Leave mechanical artifacts as plain letters and reserve `\overtyped{old}{new}` for actual letter substitutions.
   - *Decision*: Option (b), applied uniformly across all 12 pages. Accordingly, false `\overtyped` marks on `Now` (scan 70 L23) and `However` (scan 72 L24) were removed, and `\overtyped{O}{o}ne` (scan 75 L24, where the mark above `o` is the descender of `g` from `category` on the line above) was cleaned to `one`.

2. **Proofreader's transposition curve (`134-3_scan072.tex` L42)**
   - *Case*: On scan 72 L42 (`wrote explicitly down yesterday`), a single continuous ink curve runs beneath `explicitly`, rises between `explicitly` and `down`, and hooks over `down` to transpose the two words (`wrote down explicitly`). The base text had misread the left and middle curves as parentheses `\handwritten{(}explicitly\handwritten{)}down`.
   - *Options*: (a) Keep spurious parentheses; (b) Remove the false parentheses and keep the typed word order `explicitly down` (as no archive macro encodes a transposition curve).
   - *Decision*: Option (b). Removing the false parentheses eliminates a misreading of the ink while preserving the typed word sequence.

3. **Language of editorial descriptions inside `\illegible{checked: ...}` on English-written pages**
   - *Case*: All 12 pages of packet `084_VI_F` (*Pursuing Stacks*, typescript pp. 63 and 66–76) were written by Grothendieck in English, so the FR and EN edition page files carry his identical English text verbatim.
   - *Options*: (a) Keep French descriptions inside `\illegible{checked: ...}` in both FR and EN files; (b) Use French editorial wording inside `\illegible{checked: ...}` in `pages/fr/` (`checked: 1 signe`, `checked: 3 signes`, `checked: égalité à indices $0,1$`) and matching English editorial wording in `pages/en/` (`checked: 1 sign`, `checked: 3 signs`, `checked: equality with indices $0,1$`), while keeping every word of Grothendieck's own text 100% identical between FR and EN.
   - *Decision*: Option (b), consistent with the edition's bilingual apparatus standard.

4. **Composite closeups for wide single-line cancellations (`134-3_scan068.tex` L27, `134-3_scan077.tex` L37)**
   - *Case*: Two cancelled phrases span more than 700 native pixels horizontally on the 1680 px scan, so fitting them in one horizontal strip capped at 700 px would shrink the scan below 1.0x.
   - *Options*: (a) Shrink below 1.0x; (b) Crop only half the phrase; (c) Stack two overlapping halves vertically in a single <= 700 px JPEG enlarged above 1.0x.
   - *Decision*: Option (c) (`EXTRA-VI-C084035.jpg` at 1.44x, `EXTRA-VI-C084144.jpg` at 1.59x), satisfying both the enlargement rule and the 700 px cap without omitting any cancelled letters.

5. **Genuinely ambiguous margin word left unchanged (`134-3_scan064.tex` L34)**
   - *Case*: The rotated left-margin pencil note on scan 64 L34 reads `cf 65 E,F (after "..." 47)`, where the quoted cursive word (`\unsure{prousin}` in base text) remains genuinely ambiguous in ink.
   - *Decision*: Retained unchanged without guessing.

6. **Preservation of plain-ink author slips and Grothendieck's English orthography**
   - *Case*: Seven places show plain, unambiguous ink that is mathematically or typographically a slip by the author (`$axI^{n}$` for `$a_{o}xI^{n}$` on scan 70 L8; `functork` on scan 71 L9; `$Y_{/U} \to U$` on scan 71 L26; `Quillen(s` on scan 73 L16; `for $A$` for `$\Delta$` on scan 76 L21; `$\Delta$` for `$\widetilde{\Delta}$` on scan 76 L38; `$i(\widetilde{\Delta}_1)$` for `$\widetilde{i}$` on scan 76 L46). Habitual French-influenced English spellings (`standart`, `developping`, `occuring`, `does'nt`, `would'nt`, `appelation`, `squarrable`, `make a sense`) also recur.
   - *Decision*: Keep all plain-ink text verbatim in the `.tex` files and log the 7 genuine mathematical/typographical slips in `READING_FLAGS.tsv` as `his slip`.
