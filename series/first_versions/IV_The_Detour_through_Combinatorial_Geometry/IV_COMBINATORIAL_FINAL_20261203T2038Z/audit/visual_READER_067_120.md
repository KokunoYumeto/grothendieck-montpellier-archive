# Visual audit: selected-text reader, PDF pages 67–120

- **PDF inspected:** `POST_WITH_HIS_TEXT.pdf`
- **SHA-256 of the inspected PDF:** `65133b87413637dcb3c98aaeb5bf3cd20ddf222500fb44fddcf51e6f5ee59af0`
- **File size at inspection:** 982,661 bytes.
- **PDF length:** 120 physical pages.
- **Assigned and visually inspected range:** every physical PDF page from 67 through 120 inclusive, **54 pages**. These correspond to printed pages 62–115.
- **Reviewer:** GPT-6 Astra (OpenAI), ChatGPT Pro; surgery-domain reader. The review was visual, through rendered images; it is not inferred solely from extraction or successful compilation.
- **Date:** 3 December 2026.
- **Scope:** page layout, equations, theorem breaks, the surgery figure, bibliography typography and visible editorial irregularities. No TeX or PDF was edited during this audit.

## Exact inspection coverage

Each of the six labelled pages on each following contact sheet was actually viewed.

| Rendered sheet | Physical PDF pages inspected | Content checked |
|---|---|---|
| `sheet_12.jpg` | 67, 68, 69, 70, 71, 72 | Relative-position formulas, contact-polynomial table, long theorems and surface construction |
| `sheet_13.jpg` | 73, 74, 75, 76, 77, 78 | End of relative positions; surgery chapter opening; exact-radius theorem and energy identity |
| `sheet_14.jpg` | 79, 80, 81, 82, 83, 84 | Strebel limits, explicit sphere calculations, finite cap jets, gamma radius, figure and caption |
| `sheet_15.jpg` | 85, 86, 87, 88, 89, 90 | Nonholomorphicity, graph image, toric fibers, cubic plumbing, isotopy and collar PDE |
| `sheet_16.jpg` | 91, 92, 93, 94, 95, 96 | Fixed collar example, welding, current surgery context, chapter end and convolution opening |
| `sheet_17.jpg` | 97, 98, 99, 100, 101, 102 | Convolution inequalities, finite example table, subgroup criteria, long theorem continuations |
| `sheet_18.jpg` | 103, 104, 105, 106, 107, 108 | Convolution ending; current-field opening; Hirsch, cocircuit, inscribability and arithmetic formulas |
| `sheet_19.jpg` | 109, 110, 111, 112, 113, 114 | Class-group equations; afterword; bibliography opening |
| `sheet_20.jpg` | 115, 116, 117, 118, 119, 120 | All remaining bibliography pages, long URLs, accents and entry continuations |

Additional full-page PNG inspection was performed on **78, 84, 87, 88, 91, 104, 112, 113, 114, 115, 116, 117, 118, 119 and 120**. This covered the energy identity, surgery figure and caption, the split cubic-plumbing theorem, exact collar error fractions, the sparse chapter-ending page, the afterword header and every bibliography page.

## Positive findings

No clipped text, equation extending into a margin, overlapping element, black replacement square, lost mathematical glyph, or visibly unresolved cross-reference was found in the assigned range. Body text, section hierarchy, margins and page-number positions are consistent.

The energy identity on PDF page 78 is correctly broken over two display lines and remains comfortably inside the text block. The finite-jet statements and divisor formulas on pages 81–82 remain legible. The cubic coefficient on pages 87–88 is clear, and its theorem continuation retains enough surrounding text to be intelligible. The large exact rational error bounds on page 91 fit without collision or crowding.

The two-panel radius figure on PDF page 84 is sharp. Axis labels, dashed boundary, excluded centre, concentric modulus examples and legend are visible. The caption is complete and stays with the figure. The following subsection has several lines of body text on the same page.

Long theorem continuations across pages 85–86, 86–87, 87–88 and 100–101 are readable and do not create isolated headings. The relative-position table on page 69 and the finite-convolution table on page 99 fit cleanly. The current-field equations on pages 106–109 are well spaced and readable.

The bibliography has consistent hanging indents and legible mathematical and accented characters. Long URLs wrap within the text block. The final bibliography page is intentionally shorter; it contains the final entries without a blank or truncated ending.

## Findings and recommended refinements

### 1. Unnumbered afterword inherits chapter number in its running header

**Location:** physical PDF page 112, printed page 107.

The header reads **“9. Authorship, sources, and verification”**, whereas the afterword is unnumbered backmatter and chapter 9 is the surrounding-field chapter. The title page of the afterword correctly has no chapter number.

**Recommendation:** give the afterword an explicit unnumbered running mark, or make the chapter-mark definition respect backmatter. This is a visible numbering inconsistency; it does not affect the mathematical text.

### 2. Three-line paragraph occupies an otherwise empty chapter-ending page

**Location:** physical PDF page 104, printed page 99.

Only the final three-line convolution paragraph appears on this page. Its predecessor, page 103, is otherwise a normal full page. The blank area is not missing content, but the result is avoidably sparse.

**Recommendation:** if pagination permits, bring the closing paragraph onto page 103 by a small local spacing or page-height adjustment. Avoid a global compression that would affect all mathematics. This is a polish recommendation, not a clipping or correctness defect.

### 3. Duplicate bibliographic identities produce artificial year suffixes

**Locations:** physical PDF page 114, printed page 109; physical PDF page 116, printed page 111. Consequent paired citation is visible in the afterword on page 111.

Dolgachev's *Classical Algebraic Geometry: A Modern View* appears twice as 2012a and 2012b with the same publication identity and different reading notes. Hua's same `2611.00125v3` work similarly appears as 2026a and 2026b with different notes.

**Recommendation:** consolidate each pair to one canonical bibliography identity while retaining both proof-reading notes in the editorial records. This is a visible editorial duplication rather than a rendering failure.

### 4. A one-word bibliography continuation and a URL continuation

**Locations:** physical PDF page 116 begins with the isolated word “produced.” completing the preceding AI-produced note; page 118 begins with the tail of the OpenAI URL from page 117.

Both continuations are readable, but the one-word continuation is visually weak. Deduplication of bibliography entries may change these breaks automatically.

**Recommendation:** after any bibliography consolidation, recheck its new page breaks; consider stronger bibliography widow protection if a single-word continuation remains. No URL is visibly clipped or lost in the inspected version.

## Disposition

**All 54 assigned pages were visually inspected.** No blocking rendering defect was found. The afterword running-number correction is recommended; the sparse chapter-ending page, duplicate entries and bibliography widow are editorial polish items passed to the coordinating editor. This audit applies only to the exact SHA-256 identified above. If the PDF is rebuilt after these recommendations, its changed pages and new hash require a supplementary visual check.
