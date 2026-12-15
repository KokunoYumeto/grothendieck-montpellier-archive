# Style of Tome VI B

## Common form

This tome uses the common style of 14 December 2026. `series.sty` is the supplied file, unchanged, and is loaded immediately after `\documentclass[11pt,oneside,openany]{book}`. It supplies A4 geometry, Latin Modern, numeric `natbib` citations, running heads, shared mathematical macros, theorem environments and chapter-based numbering. The tome keeps its diagram settings, modest paragraph spacing, contents widths and links to the results library. The source bibliography uses `plainnat`.

The mathematical commentary is in American English. Source titles, literal quotations, diplomatic passages, bibliographic metadata, labels, citation keys, paths and mathematical formulas retain their source spelling. Existing `$...$` mathematics is retained; new prose uses `\(...\)` and `\[...\]`. Local notation inherited from existing proofs is recorded where it is used. It is not replaced across proofs without a mathematical review.

## Chapters and front matter

The opening is followed by the unnumbered chapters *Plan of the tome* and *New findings*. The plan gives chapter subjects, manuscript cotes identified in their citations, printed-page references and remaining inventory material. Large inherited chapters have been divided at existing subject boundaries: total asphericity, actions, coefficients, ordered structures, simplicial presentations, weights, bounded tests, diagram comparisons, and the successive finite-monoid and finite-category subjects. Existing section and result labels are retained.

The public edition prints `\seriesfrontnote` inside `withouthis` on the title page. The reader edition uses the same book source and opens its historical layer with `\chapter*{The manuscript passages}`. The historical front is authored once in `HIS_FRONT.tex`; `his/front.tex` inputs it. Diplomatic insertions, deletions, uncertain readings and single and double underlining are shown there. Adopted historical passages have not been regenerated in this presentation pass.

## Citations and source credits

Grothendieck manuscript references use cote keys and the locator words *scan*, *scans*, *his p.* and *his pp.*. The existing *Les Dérivateurs* keys are retained under the common style's express VI.B exception. Bibliographic metadata and titles retain their source text. The generic titles for cotes 105 and 158 have been replaced by the catalogue titles *[Champs (stacks) 2]* and *[Autour des Dérivateurs]*, checked against the University of Montpellier catalogue on 14 December 2026. Its dossier dating is recorded separately from the undated notes; no definite manuscript year is assigned. Other inherited catalogue titles remain subject to contextual review.

A `\sourcecredit` line identifies human sources already explicitly cited in the associated argument. The initial pass transfers these exact citation keys and locators into author-naming credit lines; it introduces no new attribution or provenance classification. Statements without an eligible immediate human citation still require contextual review when their chapters are worked. The presence of a credit line does not certify the proof or its dependency list. Existing results-library and integration markers remain attached to their statements.

Existing labels are preserved even when their prefix differs from the common convention. New chapter labels use `ch:` and new finding labels use `sf:`. Numbered references use the corresponding LaTeX labels. A full review of inherited numbers typed in prose is still required after the changed chapter numbering.

## Findings appendix

The last numbered appendix is *Findings in published sources*, labelled `ch:findings`, with the prescribed *About these errata* paragraph. Each finding has a numbered section and a descriptive `sf:` label; its earlier labels are retained. One `\findingparagraph` macro prints the seven plain-type paragraph titles: Source and version, What the source states, Kind, Evidence, Repair, Earlier notice and Check. Every original record field is retained in the corresponding paragraph, including check scope and attribution. Mathematical status and correction evidence are unchanged.

The existing manuscript findings remain in full until each can be matched to a corrected statement in its subject chapter. Their required final one-line appendix pointers and body `correction` environments are therefore still outstanding. Literal locator language inside the inherited finding records is retained where changing it would make the printed appendix diverge from `SOURCE_FINDINGS.tsv`.

## Glossary

`GLOSSARY.tsv` uses exactly these nine columns: `french`, `english`, `notation`, `notation_grothendieck`, `meaning`, `defined_grothendieck`, `defined_tome`, `variants`, `notes`. Mathematical notation is literal LaTeX within `\(...\)`. Empty French, Grothendieck-notation and manuscript-definition fields mean that no corresponding source entry has been established. A local definition locator is not a certified earliest occurrence. The present entries cover the inherited finite-category work and require expansion as the other chapters are worked. Variants record differences already present in the tome with their locations; they do not prescribe a change to a mathematical statement.

## Historical-layer compatibility

The tome-local `archive.sty` retains the diplomatic implementation supplied with the build tools. It has only the following package-integration changes: `fontspec` and `hyperref` are requested without options already fixed by `series.sty`, and the old explicit `rsfs.map` injection is removed. The canonical tool copy remains unchanged. This prevents option clashes when the required common preamble is loaded first. The historical layer is active only in the LuaLaTeX reader edition; the public edition is also checked with pdfLaTeX.

## Remaining editorial work

Completion of this initial pass does not certify the whole tome's style. The whole-volume glossary, contextual source-credit review, exact catalogue titles, manuscript-finding body pointers, inherited hand-typed statement references and protected prose spellings need continued chapter-level work. Unprinted inventory rows have a provisional subject allocation in the plan, without any change of mathematical status. Chapters with no directly identified manuscript passage need a source-map review. Typesetting acceptance is determined from the current build logs and PDF inspections, not from this style record.

The pdfLaTeX branch also uses the Latin Modern T5 glyph directly, at the current text size, solely for U+1EA3 in the bibliographic name Bảo Châu Ngô. The installed T5 encoding maps slot 163 to `ahookabove`; the name and Unicode source remain unchanged. The LuaLaTeX branch does not execute this declaration.

In the pdfLaTeX branch, typewriter text can break at its existing hyphens; added word hyphens are disabled in that font scope. This preserves literal archive identifiers while matching the usable breaks of the LuaLaTeX edition. The two Schwede source URLs begin their own lines to address the measured right-edge protrusions; the next paired LuaLaTeX PDF measurements will determine the result.
