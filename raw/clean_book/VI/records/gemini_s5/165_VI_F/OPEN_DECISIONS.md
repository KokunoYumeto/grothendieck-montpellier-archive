# Open Decisions (`165_VI_F`)

All 13 remaining `\unsure{...}` marks in FR (12 in EN) across the 12 pages were re-examined on enlarged high-resolution closeups (up to 900 DPI) and remain genuinely ink-ambiguous; they are documented below together with one FR-only orthography correction and minor editorial choices.

1. **`157-5_scan493.tex` L20 (`\deleted{\unsure{D'où|Donc}}`):**
   - *Case:* Immediately before `Soit donc`, capital `D` is followed by a thick double horizontal strikeout bar with a distinct dot above the right half, compatible with `D'où`, `Donc`, or `D'ici`.
   - *Options:* Force a single reading under the heavy strikeout or preserve the existing doubt mark.
   - *Decision:* Kept `\deleted{\unsure{D'où|Donc}}` (EN: `\deleted{\unsure{Whence|Thus}}`) unchanged because the double strikeout obscures the medial letters.

2. **`157-5_scan496.tex` L5 (`\unsure{un,|une,|non,}`):**
   - *Case:* Between `n'est pas` and `plus simple que dans le cas général.`, 900 DPI magnification shows a short two-minim word followed by a comma-like descender (`un,`, `en,`, or an abbreviated adverb such as `vr,`), with no decisive letterforms.
   - *Options:* Substitute a speculative reading or retain the base doubt mark.
   - *Decision:* Kept `\unsure{un,|une,|non,}` (EN: `\unsure{a,|a,|not,}`) unchanged to avoid conjectural rewriting.

3. **`157-5_scan498.tex` L8 (`\deleted{\unsure{voir|voit}}`):**
   - *Case:* Directly underneath the interlinear insertion `à montrer`, a four-letter word is crossed out with a thick horizontal bar; the final upward tick is compatible with either `voir` (infinitive matching `à montrer`) or `voit`.
   - *Options:* Force `voir` from syntax or preserve the doubt mark.
   - *Decision:* Kept `\deleted{\unsure{voir|voit}}` (EN: `\deleted{\unsure{see|sees}}`) unchanged because the heavy bar obscures the last letter.

4. **`157-5_scan499.tex` L9 (`\unsure{deux|des}` & rotated margin `\unsure{une}`):**
   - *Case:* In the main text of Lemma 4.14.23.2 (`Soient $\mathcal E,\mathcal E'$\ \unsure{deux|des} catégories accessibles,*`), the left edge of `catégories` collides directly with `sous-catégorie`, `objets`, and `de $\mathcal E'$` of the slanted marginal note. In the upright-rotated marginal note (`\uline{NB} Il suffit que $\mathcal E$ admette \unsure{une} petite sous-catégorie génératrice, ...`), `admette` runs directly into `Lemme` of the main text and leaves no separate clearly legible `une` before `petite`, only a small stroke beneath the underline of `Lemme`.
   - *Options:* Delete or force a word in the collision zone, or preserve both doubt marks.
   - *Decision:* Resolved the clearly legible `génératrice` and `objets` (`EXTRA-VI-C165078`, `EXTRA-VI-C165079`) while keeping `\unsure{deux|des}` and `\unsure{une}` (EN: `\unsure{two|some}` and `\unsure{a}`) unchanged.

5. **`157-5_scan502.tex` L5 (`\margin{\unsure{,5|,s}}`), L9 (`\deleted{\unsure{qu'il est|qui l'est}}`), and L15 (`\unsure{le|la}`):**
   - *Case:* On L5, 900 DPI inspection of the left margin opposite `tion de 4.14.23.1.` shows two tiny ink marks resembling `,5` or `,s` (possibly stray pen marks). On L9 (`EXTRA-VI-C165110`), the struck-out phrase after `puisque $\mathcal E_1$ est` has an initial `q` descender and final `t` (ruling out base `fibrant`), but the thick horizontal bar leaves `qu'il est` vs `qui l'est` ambiguous. On L15 (`EXTRA-VI-C165119`), `dernier` is clearly masculine under the strikeout bar (matching cancelled `lemme.`), while the preceding article is a single flat loop visually indistinguishable between `le` (original) and `la` (matching inserted `prop.`).
   - *Options:* Guess single readings or keep narrowed/existing doubt marks.
   - *Decision:* Kept `\margin{\unsure{,5|,s}}` unchanged; narrowed L9 to `\deleted{\unsure{qu'il est|qui l'est}}` (EN: `\deleted{\unsure{that it is|which is so}}`); updated L15 FR to `\unsure{le|la} \deleted{dernier}` (putting original `le` first) and EN cleanly to `the \deleted{last}`.

6. **`157-5_scan504.tex` L7 (`\deleted{que la \unsure{condition|notion} \unsure{est|fct} \unsure{indé|indu} \unsure{lorsque|dès que} \unsure{sa|la} $\varinjlim$ est repr. dans $\mathcal E$}`):**
   - *Case:* The descenders of the interlinear insertion `plus précisément, que \deleted{pour}` cut directly through the struck-out words between `que la` and `$\varinjlim$ est repr. dans $\mathcal E$`, making all five marked tokens genuinely ink-ambiguous even at 600 DPI.
   - *Options:* Speculatively reconstruct the cancelled wording or preserve the five doubt marks.
   - *Decision:* Resolved the clearly legible `\deleted{dans}`, `\deleted{pour}`, `\deleted{Pour prouver} \inserted{Supposons}`, `ttes`, and `gd`, settled the illegible cancelled word beneath `isomorphes.` (`EXTRA-VI-C165142`), and preserved the five collided `\unsure{...}` marks inside the long cancelled clause unchanged.

7. **FR-only orthography fix (`157-5_scan495.tex` L12 `èquivalente` -> `équivalente`):**
   - *Case:* Base FR contained a grave-accent typo `èquivalente` (`EXTRA-VI-C165032`), whereas the English translation already read `equivalent`.
   - *Options:* Touch EN unnecessarily or leave EN untouched while mirroring all 145 semantic, mathematical, and diplomatic changes 1:1.
   - *Decision:* Fixed FR only (`CHANGES_FR.tsv`: 146 rows; `CHANGES_EN.tsv`: 145 rows); all 12 FR and 12 EN pages are modified and synchronized 1:1 on every substantive change.
