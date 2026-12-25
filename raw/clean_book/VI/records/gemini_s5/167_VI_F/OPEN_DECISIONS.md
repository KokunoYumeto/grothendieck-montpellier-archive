# Open Decisions (`167_VI_F`)

All 8 remaining `\unsure{...}` marks across the 12 pages (down from 65 in base FR and 65 in base EN) were re-examined on enlarged 450--1000 DPI closeups and remain genuinely ink-ambiguous; they are documented below together with the 3 FR-only wording/abbreviation refinements where English already renders the exact fluent translation.

1. **`157-5_scan569.tex` L7 (`\deleted{un objet \unsure{tel}} \inserted{tel} que`):**
   - *Case:* Under the horizontal strikeout bar after $i_x\in I$, `un objet` is legible (matching Grothendieck's `b` ascender and `j` descender in `d'objets` on L11), `tel` is clearly inserted above, and `que` sits unstruck above the right tail of the strikeout bar (`EXTRA-VI-C167001`). Between `objet` and `que`, however, the struck letters under the bar are compressed to two short vertical ticks compatible with `tel` (or `il`/`de`).
   - *Options:* Force `\deleted{un objet tel}` or keep the doubt specifically on `\unsure{tel}`.
   - *Decision:* Resolved `un objet`, `\inserted{tel}`, and unstruck `que`, while retaining `\unsure{tel}` (EN `\unsure{such}`) for the compressed struck strokes between `objet` and `que`.

2. **`157-5_scan569.tex` L11 (`\deleted{\unsure{ens. d'}}`):**
   - *Case:* Between `pour` and `ens. d'objets`, the left struck segment resembles `ens.` (flat wave plus dot), while the right end of the strikeout bar finishes at a tiny compressed loop that could be `d'` or merely a pen-turn hook at the end of the cancellation stroke.
   - *Options:* Resolve speculatively to `\deleted{ens. d'}` or preserve `\deleted{\unsure{ens. d'}}`.
   - *Decision:* Kept `\deleted{\unsure{ens. d'}}` (EN `\deleted{\unsure{set of}}`) unchanged.

3. **`157-5_scan575.tex` L17 (`de \unsure{même|suite}`):**
   - *Case:* After `On voit de`, the glyph shows two parallel horizontal bars resembling Grothendieck's `=` shorthand for `même`, preceded on the left by a curved vertical stem (`s`/`t`). Both `de même` ("likewise") and `de suite` ("at once") fit the mathematical context, while the third base alternative `|mê` duplicated `même` (and created a duplicate `|likewise` in base EN).
   - *Options:* Force a single reading or narrow to the two genuine candidates.
   - *Decision:* Narrowed FR to `\unsure{même|suite}` and EN to `\unsure{likewise|at once}` (`EXTRA-VI-C167012`).

4. **`157-5_scan576.tex` L11 (`d'une \unsure{telles|telle} \unsure{sous-catégories|sous-catégorie}`):**
   - *Case:* At 800 DPI, the ending of `telle(s)` shows a curved terminal stroke compatible with either plural `s` or a hurried curl on `e`, and the mark after `sous-catégorie` resembles either a plural `s` or a comma `,` before `non accessible` (while `d'une` and `non accessible` are unambiguously singular).
   - *Options:* Force singular or plural (with an authorial slip flag) or preserve both doubt marks.
   - *Decision:* Kept both `\unsure{telles|telle}` and `\unsure{sous-catégories|sous-catégorie}` unchanged in FR and EN because the ink tails do not conclusively decide between singular and plural.

5. **`157-5_scan579.tex` L16 (`$k$ un corps \unsure{comm.} infini`):**
   - *Case:* On the 600 DPI upright rotation of the slanted left margin note, `$M=(k\text{-algèbres})$` clearly carries parentheses (`EXTRA-VI-C167040`), and `un corps comm. infini` matches Grothendieck's wording elsewhere in the manuscript (`scan556`). Visually, however, the fourth letter of the abbreviation after `corps` has a distinct rounded `q`-like descender (resembling `qqe.` / `quelconque` rather than Grothendieck's usual flat `comm.`).
   - *Options:* Resolve to `comm.` from parallel passages or retain the explicit ink doubt.
   - *Decision:* Kept `\unsure{comm.}` (EN `\unsure{commutative}`) unchanged because the descender stroke conflicts with flat `comm.`.

6. **`157-5_scan610.tex` L28 (`\deleted{\unsure{corps}}\inserted{\unsure{anneau}}`):**
   - *Case:* At 1000 DPI, there are two distinct vertical ink tiers between `ou un` and `$k_\Phi$`: a lower struck-out word with a clear `p` descender under a heavy horizontal bar (compatible with `corps`), and an upper tier floating above the bar showing an acute-like tick, a tall left vertical stem with top horizontal bar, and a wavy ending (`-au`/`-en`). That tall left ascender does not match Grothendieck's flat `anneau` (cf. `scan600`), leaving both layers genuinely uncertain.
   - *Options:* Replace speculatively or keep both doubt marks.
   - *Decision:* Kept `\deleted{\unsure{corps}}\inserted{\unsure{anneau}}` (EN `\deleted{\unsure{field}}\inserted{\unsure{ring}}`) unchanged.

7. **FR-only wording and abbreviation refinements (`157-5_scan575.tex` L7 & L21; `157-5_scan580.tex` L5):**
   - *Case:* Three FR ink fixes refine French spelling/abbreviation where English already renders the exact fluent translation: `d'éléments de` -> `d'élément de` (`EXTRA-VI-C167009`, authorial singular slip; EN already `of elements of`), `même en un cas` -> `même dans un cas` (`EXTRA-VI-C167014`; EN already `even in a particular case`), and `gde` -> `grde` (twice on `scan580` L5, `EXTRA-VI-C167048`; EN already `large`).
   - *Options:* Alter fluent English artificially or leave those 3 English spans untouched while mirroring all 79 remaining edits 1:1.
   - *Decision:* Left those 3 English spans untouched (`CHANGES_FR.tsv`: 82 rows; `CHANGES_EN.tsv`: 79 rows). All 12 FR and all 12 EN pages are modified and synchronized 1:1 on every semantic, mathematical, and diplomatic change.
