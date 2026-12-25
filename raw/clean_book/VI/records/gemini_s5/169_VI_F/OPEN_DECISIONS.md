# Open Decisions (`169_VI_F`)

All 4 remaining `\unsure{...}` marks across the 11 pages were re-examined on enlarged 550--1050 DPI closeups and remain genuinely ink-ambiguous; they are documented below together with the 4 settled `\illegible{checked: ...}` cancellations and the 3 FR-only orthographic/grammatical edits.

1. **`157-5_scan658.tex` L20 (`\unsure{tt|tte}`):**
   - *Case:* Between `pour` and `$I$`, two crossed `t` stems are followed by a short downward tail that could be either a small final `e` (`tte`, anticipating feminine *catégorie*) or merely the exit stroke of the second `t` (`tt`).
   - *Options:* Force a single abbreviation (`tt` or `tte`) or retain `\unsure{tt|tte}` (and base EN `\unsure{every|every}`).
   - *Decision:* Kept `\unsure{tt|tte}` unchanged because 550 DPI inspection does not distinguish a small `e` from the exit hook of `tt`.

2. **`157-5_scan661.tex` L8 (`\inserted{\deleted{\unsure{q|p}}\unsure{disons -pré|disons -pour} au besoin}`):**
   - *Case:* At 900 DPI, the trailing words `au besoin` are completely clear, so they were moved outside `\unsure{...}` (`EXTRA-VI-C169014`). However, the preceding cramped interlinear words collide directly with the descender of `p` in `partie` above and the top loop of `Q` in `Q-saturée` below, and begin with an overwritten/struck descender (`q` or `p`) followed by compressed strokes compatible with `disons -pré`, `disons -pour`, or another short qualification.
   - *Options:* Speculate on the overwritten middle words or preserve the narrowed `\unsure{...}` marks after freeing `au besoin`.
   - *Decision:* Kept `\deleted{\unsure{q|p}}\unsure{disons -pré|disons -pour}` (EN: `\deleted{\unsure{q|p}}\unsure{say pre-|say -for}`) while marking `au besoin` / `if necessary` as settled.

3. **`161-2_scan058.tex` L3 (`\deleted{a\bigl(\varinjlim_{\widehat C}\operatorname{Hom}(\unsure{X\to Y_i|X\simeq Y_i})\bigr)}`):**
   - *Case:* At 1050 DPI (`EXTRA-VI-C169046`), initial `a(`, `\varinjlim_{\widehat C}` (with no superscript double prime), `\operatorname{Hom}(`, and the double closing `))` are legible beneath the continuous zigzag strikeout, ruling out base's second option `\operatorname{Hom}(X,\varinjlim Y_i)`. Inside `\operatorname{Hom}(...)`, however, the first argument is heavily overwritten and the central relation combines a right-pointing arrow-like upper stroke with a lower bar/wave crossing the cancellation loop, leaving `X\to Y_i` vs `X\simeq Y_i` genuinely ambiguous.
   - *Options:* Collapse the entire inner argument to `\illegible{checked: ...}` or narrow the doubt to `\unsure{X\to Y_i|X\simeq Y_i}`.
   - *Decision:* Narrowed to `\deleted{a\bigl(\varinjlim_{\widehat C}\operatorname{Hom}(\unsure{X\to Y_i|X\simeq Y_i})\bigr)}` identically in FR and EN (pure math leaf).

4. **Settled densely cancelled spans on `161-1_scan017.tex` (L10, L17, L22, L38):**
   - *Case:* Four base `\deleted{\unsure{...}}` spans on `161-1_scan017.tex` are obliterated by dense scribbling, double horizontal bars, or a crossing pencil line: L10 (solid black blot under the $K$--$\bar K$ arc, `EXTRA-VI-C169029`), L17 (densely scribbled symbols flanking the legible struck $M$, `EXTRA-VI-C169032`), L22 (double-cancelled word above `autom` cut by the central vertical pencil line, `EXTRA-VI-C169036`), and L38 (heavily crossed prefix with superscript $\sigma$ before legible `M(i)=`, `EXTRA-VI-C169038`).
   - *Options:* Retain speculative `\unsure{...}` guesses unsupported by visible strokes or settle each as `\illegible{checked: ...}` in French (FR) and English (EN) while keeping any clearly legible part (`M`, `M(i)=`).
   - *Decision:* Settled all four as `\illegible{checked: ...}` with French descriptions in FR and English descriptions in EN, avoiding inner `$` inside display math (`\[...\]` on L17) and inline math (`\margin{$...$}` on L38).

5. **FR-only orthographic/grammatical refinements (`157-5_scan660.tex` L20; `161-1_scan017.tex` L25, L59):**
   - *Case:* Three ink-verified edits affect French letterforms or gender agreement with no corresponding letterform difference in the English prose: `éventuellement` -> `\overtyped{d}{é}ventuellement` (`EXTRA-VI-C169012`, EN `possibly`), `(invariante sous $\pi$` -> `(invariant sous $\pi$` (`EXTRA-VI-C169037`, EN already `invariant`; recorded in `READING_FLAGS.tsv` as authorial slip), and `défini mod conj.` -> `défini \overtyped{p}{m}od conj.` (`EXTRA-VI-C169044`, EN `defined modulo conjugation`).
   - *Options:* Force artificial overwrites into unrelated English words or leave those three English spans untouched while synchronizing all 44 semantic, mathematical, and diplomatic edits 1:1.
   - *Decision:* Left those three English spans untouched; all 8 modified FR pages and 8 modified EN pages mirror every mathematical, structural, and semantic edit 1:1.

6. **Printed letterhead pages (`158_scan035.tex`, `19_scan050.tex`, `19_scan052.tex`):**
   - *Case:* Visual inspection of all strips plus 320--360 DPI upright crops (rotated 180 deg for upside-down `158_scan035` and `19_scan050`) confirmed exact letter-for-letter agreement with base FR and EN and no additional manuscript marks.
   - *Decision:* Left all three pages unmodified and omitted them from `out/pages/`.
