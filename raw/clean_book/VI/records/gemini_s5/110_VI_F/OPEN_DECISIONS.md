# Open Decisions — Task 110_VI_F (cote 134-6, scans 57–68)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-6_scan057.tex` through `134-6_scan068.tex`, *Pursuing Stacks* typescript pp. 374–385) were written by Grothendieck in English; 11 of 12 base `fr/` and `en/` files are byte-identical, while `134-6_scan058.tex` L35 already translates Grothendieck's French pencil margin note (`\margin{Centrer et déployer}` in `fr/` vs `\margin{Center and spread out}` in `en/`).
   - *Decision:* Preserved the existing L35 margin note translation intact, mirrored all English diplomatic text identically across `fr/` and `en/`, and placed French editorial descriptions inside `\illegible{checked: ...}` in `pages/fr/` vs English editorial descriptions in `pages/en/` across all 12 settled illegible entries (EXTRA-VI-C110002, EXTRA-VI-C110022, EXTRA-VI-C110037, EXTRA-VI-C110054, EXTRA-VI-C110063, EXTRA-VI-C110065, EXTRA-VI-C110090, EXTRA-VI-C110123, EXTRA-VI-C110124, EXTRA-VI-C110125, EXTRA-VI-C110129, EXTRA-VI-C110146).

2. **Typewriter overtypes vs mechanical key bounce and ambiguous dark strikes:**
   - *Case:* Enlarged closeups revealed clear single-letter and transposition overtypes (such as `derive\overtyped{e}{d}` on scan 57 L8, `f_{!}^{\overtyped{b}{a}b}` on scan 57 L25, `s\overtyped{a}{i}m\overtyped{e}{i}lar` on scan 59 L21, `f\overtyped{r}{o}\overtyped{o}{r}mula` on scan 61 L29, `with re\overtyped{pe}{sp}ect to` on scan 64 L31, `inte\overtyped{r}{g}\overtyped{g}{r}a-%` on scan 66 L35, `abeli\overtyped{n}{a}\overtyped{a}{n}izator` on scan 66 L41, `\overtyped{c}{m}a\overtyped{n}{y}` on scan 68 L38), whereas several characters show platen-shifted mechanical key bounce or dark ribbon strikes with no readable distinct letter underneath (`Then` on scan 67 L37; also inspected and left plain: `small` scan 61 L39, `between` scan 62 L13, `The` scan 63 L13, `Wh_A(X)` scan 63 L9, `abelian` scan 63 L40, `If` scan 64 L13, `vine-` scan 65 L15, `Well` scan 65 L38, `there` scan 66 L34, `of` scan 68 L19, `commute` scan 68 L21, `(4)` scan 68 L29, and heavy pen reinforcement on `f` in `f_!^{ab}` scan 57 L25 and `\mathcal{M}` scan 68 L34).
   - *Decision:* Recorded only visually unmistakable overtypes; did not fabricate underlying characters for key-bounce shadows or unreadable ink reinforcements.

3. **Authorial mathematical and terminological slips retained verbatim:**
   - *Case:* Plain-ink authorial slips include `where L. is an isomorphism` (for `\lambda`) on scan 62 L38, missing `(f)` in `Addinf(L'_{\bullet})` on scan 59 L25, missing closing parenthesis on LHS of `(13)` on scan 60 L24, `A`/`B` reversal in `an ``abelianizator'' for B` on scan 66 L30 and L38–39, `for any Z in C` (for `A`) on scan 67 L36, and the omitted equivalence symbol in equation `(7)` on scan 68 L34.
   - *Decision:* Retained all plain-ink authorial slips verbatim in the diplomatic transcription and recorded all 39 items in `READING_FLAGS.tsv` (`slip_or_misreading = his slip`).

4. **Remaining ambiguities retained as `\unsure{...}` or settled as `\illegible{checked: ...}`:**
   - *Settled `\illegible{checked: ...}` (12 items):* `134-6_scan057.tex` L13; `134-6_scan058.tex` L34; `134-6_scan060.tex` L21; `134-6_scan061.tex` L12; `134-6_scan062.tex` L9, L10; `134-6_scan063.tex` L46; `134-6_scan066.tex` L25, L29, L31, L41; `134-6_scan068.tex` L26. In each case the underlying typed character(s) are completely obliterated by dense ink or overlapping `x`-strikes.
   - *Retained `\unsure{...}` (4 items: EXTRA-VI-C110011, EXTRA-VI-C110051, EXTRA-VI-C110059, EXTRA-VI-C110117):*
     - `134-6_scan057.tex` L31: `insert\overtyped{\unsure{s|e}}{\handwritten{ing}}` (single x-height typed letter under handwritten `ing`, `s` or `e`; no `d`).
     - `134-6_scan061.tex` L9: `\handwritten{\unsure{:|,}}` (two ink marks at right paper edge after `Add(B)`).
     - `134-6_scan061.tex` L20: `\xout{\unsure{un}}` (two `x`-cancelled letters before `2-universal`, likely `un`).
     - `134-6_scan066.tex` L12: `we'\overtyped{\unsure{b|h}}{\handwritten{v}}e` (tall ascender `b` or `h` under handwritten `v`).
