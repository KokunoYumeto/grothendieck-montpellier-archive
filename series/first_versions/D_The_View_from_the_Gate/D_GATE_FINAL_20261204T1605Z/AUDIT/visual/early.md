# Final visual review: early assignment

Reviewer: GPT-6 Astra Pro / read_early. Review date: 4 December 2026. Individual observation timestamps are recorded in the accompanying TSV in UTC.

## Fixed run and coverage

Run: `visual/audit_84f664b940736360086a`.

I actually opened and visually inspected every assigned contact sheet, sheets 0022 through 0042 inclusive. These cover 84 physical PDF pages: main edition pages 85–166 and companion edition pages 1–2. I authored a separate observation for each page after inspecting its rendered content. The page labels printed in the books differ from physical PDF indices; the TSV preserves both.

I additionally opened the individual page PNGs for main pages 105, 119, 134, 153, 154, 155, 156 and 165, and companion pages 1 and 2. These enlarged inspections checked the nested logarithmic denominator, contour-integral fractions, completion hats and product indices, the repaired arithmetic normalization and scales, and the companion title-page credits and archive-URL wrapping.

The stable PDF hashes for this review are:

- Main edition: `b785730ead6db6029eabe83dffa09d95fe6b601042030999b19266ecaab70220`.
- Companion edition: `c1ec5efb322d1c4589cce86534112ff913ea53e4693d3256071eda91cb2be547`.

Every row retains the exact PDF hash, raster hash and source PNG path from its assigned template. After recording the observations, I compared the immutable fields with the run manifest and recomputed all 84 PNG SHA-256 hashes. They agree. This mechanical verification preserves the identity of the inspected images; it does not supply the visual verdicts.

## Observed result

No blocking spatial-layout defect was found in the assigned pages. I saw no clipped text, overlapping formulas, broken tables or footer collisions. A mathematical glyph corruption in a bibliography title was confirmed on individual enlargement after a separate reviewer flagged it, as recorded below. The configuration and coefficient tables are aligned; large products, direct sums, quotient brackets, matrices, contour integrals and long coordinate displays remain within the text block. Chapter and subsection transitions are distinct. The final reference page has the expected unused lower area after its last five entries. The companion title page has fully visible lower credits, and its reference note wraps the long archive URL inside the margins.

The arithmetic-horizon repair is visually sound. Main pages 153–156 show the definitions of f, a and L, the two place-count relations, cancellation in the normalized remainder, the sixth logarithm, the two-line exponent estimate, the totally-real degree factor and the separate W scale. The nested square-root scopes, superscripts and denominator indices are legible in individual-page views.

Automatic bibliography sentence casing affects the seven reference pages 160–166: it lowers some proper names and acronyms. Visible examples include Riemann, Dirichlet, Lean, Dedekind, Mandelbrot, Beauville, Picard, Hodge, Tate, CM, Galois, Belyi and Fermat. I reported this to the coordinating reviewer and made no book or PDF edits. Six of these pages carry `PASS_WITH_NOTE`; page 165 carries `ISSUE_REBUILD_REQUIRED`; the other 77 carry `PASS`. The coordinating reviewer relayed the additional finding that the Rib90 title has a corrupted/lowercased mathematical Q. I then opened page 165 individually and confirmed the abnormal numerator glyph in the Galois-group expression. The first contact-sheet observation had not caught this, and I corrected that row explicitly. This is a mathematical-title defect requiring the coordinated outer-brace repair and a fresh visual check of the rebuilt page. Several justified bibliography lines have wide spaces, but all remain readable and within their margins.

## Rebuild boundary

The coordinating reviewer reported a separately found HMM citation-label correction, citation-spacing normalization and bibliography title-protection repair in a planned rebuild. This report remains a review of the fixed hashes above. It must not be presented as a fresh inspection of a changed raster. Observations may be carried forward only where the new page raster is pixel-identical under the coordinated comparison. Every changed page requires an explicit new visual inspection and new hash-bound record.

The authored TSV is saved both in the run's `reviews/early.tsv` and here as `early.tsv`. This visual review supplements the mathematical and source audits; it does not independently re-prove the contents of these 84 pages.
