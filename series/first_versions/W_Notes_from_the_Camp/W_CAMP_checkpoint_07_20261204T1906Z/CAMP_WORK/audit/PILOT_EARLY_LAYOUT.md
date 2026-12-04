# Author layout inspection: expanded rearrangements pilot

Rebuilt on 4 December 2026 after the independent mathematical audit and its Pólya-functional repair. The temporary driver is outside the deliverable at `PILOT_EARLY_BUILD/pilot.tex`; it suppresses source-layer calls, which the final book must render with the full package. The expanded standalone pilot has 11 pages. The two-section driver `combined.tex` has 17 pages and includes `sections/02_symmetric_functionals.tex`.

The author rendered all 17 combined-preview pages and visually inspected the three six-page sheets, including all 11 pages occupied by the expanded pilot. The layout has no overlapping formulas, clipped text, or visible missing glyphs. Both fresh LuaLaTeX logs have zero overfull boxes and zero missing-character warnings. Future section references remain unresolved in these isolated drivers and must resolve in the complete book. This is a layout check, not an additional independent mathematical audit; the latter is recorded in `PILOT_REARRANGEMENTS_INDEPENDENT.md`.


## Three-section build, 4 December 2026

The completed first three sections, including the root-written invariant-subspace subsection, were compiled with the saved LuaLaTeX format and early/root bibliographies. The final local build has31pages, no overfull boxes and no missing-character messages. All citations resolve. The only unresolved references point to not-yet-written later determinant, Schatten and exterior sections. The section3 title was shortened to avoid a7.11pt overflow. Pages17–31 of three_sections.pdf were rendered into three contact sheets and each page visually inspected; pages1–16 coincide with the already inspected preceding build. No clipping, overlap or margin collision was observed. This is a layout check by the writer, not a nonauthor mathematical audit. The independent pilot audit remains the separate documents-agent report.

## Four-section local preview

Sections01–04 compiled together to35pages. All newly introduced tensor pages30–34 and bibliography35 were visually inspected in the contact sheet. One2.49405pt overfull line in the Fubini tensor-product paragraph was replaced by a display; the rebuilt log has no overfull boxes, missing glyphs, or undefined citations. Future references to Schatten, exterior powers and determinants are expected to resolve after assembly. The corrected page31 was inspected separately. This is a layout check by the author, not an independent mathematical audit.

## Five-section build, 4 December 2026

Sections 01–05 compiled together with early.bib and root.bib to 52 pages. All newly written section-5 pages (PDF 34–50) were visually inspected in three contact sheets; definition and duality displays were split, the multiplier subsection title shortened, and a long proof heading shortened. Final log has no overfull boxes, missing glyphs, or undefined citations. The six remaining unresolved references concern the not-yet-included determinant and exterior-power sections. This is author layout inspection, not an independent mathematical audit. Li–Zhou primary PDF p. 7 was additionally visually collated against the extracted Hessian formulas. Temporary PDF and images remain outside the deliverable folder.

## Six-section build, 4 December 2026

Sections 01–06 compiled together to 60 pages with the same LuaLaTeX environment. All exterior-power pages, PDF 51–58, were visually inspected in two contact sheets. The final log has no overfull boxes, missing glyphs, or undefined citations. The five unresolved cross-references all point to the forthcoming determinant section. The temporary initial build failed because the separate fraktur font eufm10 was unavailable in the minimal runtime; the permutation group is now written Sym(n), and the completed build embeds only available fonts. This is author layout inspection; independent mathematical audit is pending.


## Seven-section build: determinant section

The standalone seven-section LuaLaTeX build completed with 73 pages after BibTeX and two resolving passes. No overfull boxes, missing glyphs, undefined citations or undefined references remain in that build. The new determinant unit occupies pages 59–72; these pages and the surrounding page 58 and bibliography page 73 were visually inspected in three six-page contact sheets outside the deliverable tree. Displays, theorem/proof boundaries, section headings and citation text are legible and remain inside the text block. Two initial prose-line overflows were repaired before the final build. Original hispassage insertions are omitted only in this temporary standalone driver; the master archive-layer build remains responsible for their final placement. This is the author's layout check, not an independent mathematical audit.


## Eight-section build: multipliers

The eight-section standalone build completed with 79 pages after BibTeX and two resolving passes. No overfull boxes, missing glyphs, undefined citations or undefined references were reported. The new multiplier unit and its surrounding transition occupy pages 72–77; all were visually inspected, as were the changed bibliography pages 78–79. The module identities, strict-topology arguments, idealizer theorem and current real-rank comparison fit the text block. This remains an author layout check; independent mathematical review is pending.


## Haar-measure continuation

The nine-section standalone was compiled with BibTeX and two further LuaLaTeX passes, yielding 83 pages. Its final log contains no overfull box, missing glyph, undefined citation or undefined reference. Pages 77–83 (new section, its boundary with section 08, and updated bibliography) were rendered and visually inspected at the author stage; contacts are outside the deliverable folder. Two initial prose overflows were repaired before the clean build. This is a layout and author proof check, not an independent section audit.


## Finite-length duality continuation

The ten-section standalone compiles to88pages with no overfull box, missing glyph or undefined citation/reference. The Euler map from the shared main preamble was added to the standalone; an overlong inline adjunction was changed to a display. New pages82–88 were rendered and visually inspected. A visible preview-only note supplies the external sec:dvr-duality cross-reference target; the full book has the genuine target in m12_dvr_duality.tex, so this note is not part of any authored section. Author-stage review only.


## Eleven-section preview: vector measures (4 December 2026)

`PILOT_EARLY_BUILD/eleven_sections.pdf` compiles to 93 pages after BibTeX and repeated LuaLaTeX. The final log has no overfull boxes, missing glyphs, undefined citations or undefined references. I visually inspected PDF pages 86–93, covering the whole new vector section and bibliography, through the two rendered contact sheets. The draft includes complete absorbing-projection, partition-limit and purity proofs, and the controlled-support comparison. This is an author layout check, not an independent mathematical audit. The preview-only DVR continuation label is outside the authored section; it must not enter the assembled book.

## Orders/local algebra,4 December2026

The combined twelve-section preview compiles to107pages after BibTeX and repeated LuaLaTeX. No overfull boxes, undefined references/citations, missing characters or LaTeX errors remain. The new orders chapter occupies pp91–104 and was visually inspected in all four contact sheets (91,95,99,103). Its parity-count formula, normal forms, Fitting displays, recurrence and examples remain within margins with intact symbols. Preview-only labels for the later DVR/divisor chapters are excluded from authored sections. The exact finite-sum count agrees with the parity formula for q=2,3,5 and n=0,…,19; this arithmetic consistency check supplements the printed derivation and is not an independent proof or nonauthor audit.

## Primary decomposition preview, 4 December 2026

The thirteen-section LuaLaTeX preview completes at 111 pages without overfull boxes, undefined references, undefined citations or LaTeX warnings. Pages 104–111 were visually inspected in the two contact sheets, including every new primary-decomposition page (105–109) and the bibliography. The inherited order-section ending and the new section opening are legible, with no clipping or collisions. This is a layout check, not an independent mathematical audit.

## Module-divisor preview, 4 December 2026

The fourteen-section LuaLaTeX preview completes at 121 pages with no overfull boxes, undefined references, undefined citations or remaining LaTeX warnings. All new section pages109–118 and bibliography pages119–121 were visually inspected in three contact sheets and the final-page render. Mathematical displays, weighted recursion, long source names and section transitions are legible, with no clipping or collisions. This is a layout check, not an independent mathematical audit.
