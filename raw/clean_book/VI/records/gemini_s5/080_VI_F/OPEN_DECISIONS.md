# Open Decisions — Task 080_VI_F

All editorial and reading decisions encountered during the line-by-line visual verification of packet `080_VI_F` (cote `134-3`, 12 pages of *Pursuing Stacks*) were resolved uniformly across the packet as recorded below.

## 1. Base pages for English-written *Pursuing Stacks* pages

- **Case:** All 12 pages of `080_VI_F` (`134-3_scan008.tex` through `134-3_scan022.tex`, manuscript pages 7–8 and 12–21) were typed by Grothendieck in English; the Edition 8 baseline FR and EN `.tex` files carry identical verbatim English transcriptions.
- **Options:** Edit only `fr/` or mirror every reading fix identically into both `fr/` and `en/` (with editorial text inside `\illegible{checked: ...}` localized per edition language).
- **Decision:** Every change was applied to `out/pages/fr/134-3/<page>` and mirrored line-for-line in `out/pages/en/134-3/<page>`, keeping Grothendieck's English text verbatim in both editions while writing editorial descriptions inside `\illegible{checked: ...}` in French in `fr/` and in English in `en/`. Every change has a corresponding row in `CHANGES_FR.tsv` and `CHANGES_EN.tsv`, preserving exact 1:1 line counts and brace balance on all 12 pages.

## 2. Language and LaTeX formatting inside `\illegible{checked: ...}`

- **Case:** Ten cancelled marks (`EXTRA-VI-C080001`, `C080004`, `C080012`, `C080047`, `C080059`, `C080060`, `C080087`, `C080097`, `C080120`, and `C080125`) remain genuinely unreadable underneath heavy ink cancellation or `x`-overstrikes even on enlarged closeups.
- **Options:** Leave base `\illegible{1}` / unsupported `\unsure{...}` guesses, or replace with checked descriptions.
- **Decision:** Replaced every verified unreadable mark with `\illegible{checked: ...}` using concise French descriptions in `pages/fr/` and matching English descriptions in `pages/en/`, containing no raw `^` or `_` outside math mode.

## 3. Threshold for `\overtyped{old}{new}` vs mechanical key rebound

- **Case:** The typescript contains both genuine letter/word corrections (typed over typed, or handwritten over typed) and occasional heavy double-strikes of the same key caused by typewriter carriage/key rebound (for example `condition` on `134-3_scan022.tex` L42, where a closeup shows a faint double strike of `i`, not a diaeresis `ï`).
- **Options:** Tag every heavy strike as `\overtyped`, or restrict `\overtyped{old}{new}` to places where a distinct underlying character is visibly legible on an enlarged closeup (and fix erroneous identical-pair `\overtyped{x}{x}` or mislocated overtypes from the baseline).
- **Decision:** Recorded `\overtyped{old}{new}` only where the underlying sign(s) are clearly readable on enlarged closeups, corrected erroneous baseline tags (`\overtyped{C}{C}at`, `\overtyped{will}{will}`, `\overtyped{allo}{allo}w`, `\overtyped{category}{category}`, `re\overtyped{a}{a}lization`, `practi\overtyped{\unsure{u}}{c}ally`, `ad\overtyped{q}{\handwritten{eq}}uate`), and did not invent underlying letters for pure mechanical double-strikes.

## 4. Continuous curved insertion hooks misread as punctuation or parentheses

- **Case:** Grothendieck routinely underlines interlinear insertions with a curved stroke whose left and right tips sweep up around the inserted phrase. The baseline repeatedly misread the right tip as a trailing comma (`134-3_scan009.tex` L33 `\inserted{the,}`, `134-3_scan013.tex` L37 `\inserted{similar,}`, `134-3_scan015.tex` L40 `\inserted{[small],}`, `134-3_scan018.tex` L46 `\inserted{[but not Fl(A)],}`) or misread both curved tips as round parentheses (`134-3_scan009.tex` L40 `\inserted{([in some respects])}`).
- **Options:** Retain the baseline punctuation or remove marks that belong solely to the insertion curve.
- **Decision:** Removed all false commas and round parentheses verified on closeups to be tips of Grothendieck's insertion curve, while retaining genuinely written punctuation (e.g. `134-3_scan020.tex` L39 typed parentheses around `(\deleted{p.14-15} \inserted{section 20})`).

## 5. Absent line-end hyphens

- **Case:** At six right-margin word breaks (`134-3_scan013.tex` L23 `realiza`, `134-3_scan017.tex` L27 `restri\unsure{c|}`, `134-3_scan017.tex` L30 `Cate`, `134-3_scan018.tex` L9 `strict`, `134-3_scan018.tex` L20 `corres`, `134-3_scan019.tex` L7 `associa`), the baseline supplied a `-` before `%` where the full-resolution scan has no hyphen at the right edge; on `134-3_scan015.tex` L43 (`topo`), the mark after `topo` is a cancelled typed letter rather than a handwritten hyphen.
- **Options:** Keep editorial hyphens or match the scan.
- **Decision:** Removed the six absent line-end hyphens (preserving `%` so the split word joins cleanly in TeX) and corrected `134-3_scan015.tex` L43 to `topo\deleted{\xout{\illegible{checked: ...}}}%`.

## 6. Cross-reference `\S 24` and handwritten capital `T` vs `\mathcal{T}`

- **Case:** Rotated left-margin notes on `134-3_scan008.tex` L42 and `134-3_scan015.tex` L36 carried `\unsure{§24}` and `\S\unsure{24}`; on `134-3_scan019.tex` L11, L24, L25, the baseline rendered Grothendieck's handwritten block capital `T` (for the topology on $K$) as `\mathcal{T}`.
- **Decision:** Rotated closeups of both margin notes clearly read `\S 24` (matching section `\overtyped{21}{24}.` on `134-3_scan022.tex` L33), so both doubts were resolved to `\S 24`. On `134-3_scan019.tex` L11, L24, L25, closeups confirm a plain handwritten block capital `T` with no calligraphic flourishes; all three were unified to `$T$` / `$(K,T)$` (keeping math mode on L25 as `space $\handwritten{(}K\handwritten{,T)}$\handwritten{,}`).

## 7. Author's plain-ink slips and remaining medium-confidence / clipped items

- **Case:** Grothendieck's typescript contains plain-ink spelling/contraction slips (`it's` as possessive, `does'nt`, `is'nt`, `do'nt`, `occured`, `wether`, `analoguous`, `standart`, `developped`, `eategorical`, `bonsidered`, `alfeady`, `liftëd`, `exercice`, `handyness`, `ckecked`, `correspondance`, `vide-versa`, `finitesness`, `caracterizes`, `n-tupels`, `wnatural`) and one plain-ink mathematical slip (`134-3_scan009.tex` L25: `left derived functors of the $\underset{\handwritten{\leftarrow}}{\lim}_{C}$ functor`, where cohomology invariants are right derived functors of $\varprojlim_{C}$).
- **Decision:** Preserved every plain-ink author slip verbatim in both `fr/` and `en/` and logged all 37 instances in `READING_FLAGS.tsv` (`how_sure=sure`, `slip_or_misreading=his slip`). Three inherently ambiguous cancelled/obscured ink sites remain marked `medium` confidence (`EXTRA-VI-C080004` on `134-3_scan008.tex` L26, `EXTRA-VI-C080077` on `134-3_scan017.tex` L27, and `EXTRA-VI-C080089` on `134-3_scan018.tex` L29), and one clipped right-edge letter (`134-3_scan013.tex` L45 `choic\unsure{e}`) was left unchanged because the scan edge cuts through the final character.
