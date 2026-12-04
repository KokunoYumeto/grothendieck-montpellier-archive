# Reader PDF visual audit: pages 1–66

## Audited object and method

- PDF: `POST_WITH_HIS_TEXT.pdf`, the 120-page reader build assigned for this review.
- SHA-256 at the start of inspection: `65133b87413637dcb3c98aaeb5bf3cd20ddf222500fb44fddcf51e6f5ee59af0`.
- Date: 3 December 2026.
- Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro; separate reasoning setting not exposed; run `rings`.
- This is an actual visual inspection of rendered images. It is not inferred from text extraction or clean build logs, and it is not a human visual review.
- All page references below are **PDF page indices in this audited build**, including its front matter. They are not the printed book page numbers. A corrected build may shift those indices.

The eleven supplied contact sheets were opened and visually examined in their entirety. Individual page PNGs were then opened for every bilingual passage page, every mathematical figure/table in the assigned range, dense matrix/cases displays, and the suspect front-matter and chapter-title layouts. The individual PNGs are 745 × 1053 pixels; the PDF remains vector text. No TeX or PDF file was edited by this reviewer.

## Complete contact-sheet coverage

| Rendered sheet | Exact PDF pages inspected | Result |
|---|---|---|
| `sheet_01.jpg` | 1, 2, 3, 4, 5, 6 | Title and opening prose are coherent; the contents spill to a sparse third contents page, noted below. |
| `sheet_02.jpg` | 7, 8, 9, 10, 11, 12 | Bilingual passages and their formulas remain inside the text area; stale running header and the one-line orientation tail were found. |
| `sheet_03.jpg` | 13, 14, 15, 16, 17, 18 | Flag diagram, recognition statements and source block are clear; no clipped displays or overlapping elements. |
| `sheet_04.jpg` | 19, 20, 21, 22, 23, 24 | Matrices, group formulas and the paired twelve-cycle diagram are clear; stretched chapter-title spacing noted. |
| `sheet_05.jpg` | 25, 26, 27, 28, 29, 30 | Profinite and cubic-geometry text, exceptional-curve passage and root diagram are coherent. |
| `sheet_06.jpg` | 31, 32, 33, 34, 35, 36 | Three-net source continuation, signed-cover source formulas and the small fibre table are legible. |
| `sheet_07.jpg` | 37, 38, 39, 40, 41, 42 | Residue passage, counterexample matrices and nine-configuration table fit; archive-anchor separation and stretched title noted. |
| `sheet_08.jpg` | 43, 44, 45, 46, 47, 48 | Parameter diagram, faithful-period cases, square passage, support table and additive-envelope passage are clear. |
| `sheet_09.jpg` | 49, 50, 51, 52, 53, 54 | Envelope/symmetry displays and line-valued source passage are coherent; no clipped equations. |
| `sheet_10.jpg` | 55, 56, 57, 58, 59, 60 | Quadratic-cover bilingual block, Wood correspondence, invariant quadrics and Clifford displays fit the text area. |
| `sheet_11.jpg` | 61, 62, 63, 64, 65, 66 | PGL2 subgroup table, characteristic classes, current arithmetic matrix and Chapter 6 opening are coherent. |

Thus every PDF page from **1 through 66 inclusive** was visually inspected; no page in the assigned range was skipped.

## Individual page enlargements

The following exact PNG page indices were opened separately, beyond their contact-sheet views:

**3, 4, 5, 7, 9, 10, 11, 12, 13, 14, 19, 21, 24, 29, 30, 31, 33, 35, 37, 38, 39, 41, 43, 44, 45, 46, 47, 48, 53, 54, 55, 61, 64.**

These are 33 individual-page inspections. The specific checks were:

| Object | PDF page indices | Observation |
|---|---|---|
| Contents and archive-route table | 3–5, 7 | Leaders, page numbers, rows and column boundaries are readable; the sparse final contents page is an editorial layout issue, not clipping. |
| Initial course, finite-set and icosahedral passages | 10–12 | French/English headings are distinct; displayed formulas and equation tags are intact. The English finite-set passage and the icosahedral passage continue across pages without losing lines. |
| Flag/chamber figure | 13 | All vertex/edge/face labels and the three rank-change arrows are visible; the caption identifies it as an original diagram. |
| Recognition passage | 14 | The French and English blocks, intentional strikeouts and formula notation are legible. |
| Chapter 2 title and dense finite witness | 19, 24 | Matrix delimiters and entries are complete; the title has excessive interword stretching but no clipping. |
| Two twelve-cycle diagrams | 21 | Every numbered vertex, chord and caption is visible. The star-polygon crossings are visibly drawing crossings, consistent with the caption. |
| Exceptional-curve passage and root diagram | 29–30 | All source symbols, root labels and the vertical root edge are intact. |
| Three-net passage and continuation | 30–31 | Brace, products, deletions and uncertainty marks are coherent; both language blocks are complete across the break. |
| Signed-cover passage | 33 | Product notation and all arrow labels are readable; no arrow collides with adjacent prose. |
| Signed-cover fibre table | 35 | Three numerical rows, headings and rules fit with normal separation. |
| Residue-connectivity passage | 38–39 | Inline marginal notes are readable in both languages; the final English condition continues at the top of page 39 and is followed by the closing rule. |
| Nine integral configurations | 41 | All nine rows and all seven columns are visible; primes on the golden parameter and the object/group counts are legible. |
| Parameter conditions diagram | 43 | Boxes, text and vertical arrows are fully inside the text area; caption has no collision. |
| Faithful-period cases | 44 | The four-case coordinate-ring display, lower-divisor product and exceptional-fibre exponents are intact. |
| Characteristic-two square passage | 45 | Both displayed parameter-ring formulas, insertions/deletions and prose fit without clipping. |
| Adjoint generators and support counts | 46–47 | Matrix entries, norm equation and the four-row support table are readable; table columns do not merge. |
| Additive-envelope passage | 48 | Both long aligned presentations fit; the equation tags remain clear; marginal notes are inline and readable. |
| Line-valued form passage | 53–54 | French paragraph continues on the next page, followed by its margin note and English version; all text remains visible. This is a permissible page break, though keeping this short block together would be an optional polish improvement. |
| Quadratic-cover/affine-envelope passage | 55 | Both page excerpts and both languages fit; Hom formulas and tags (1), (9), (10) remain inside the rule width. The small struck-through material beside tag (10) is intentional source markup, not an overlapping added annotation. |
| Finite PGL2 existence table | 61 | All group names, roots of unity and the square/sum-of-squares conditions are legible. |
| Rank-five obstruction matrix | 64 | All 25 entries and both large parentheses are present and aligned. |

## Findings and recommended corrections

### Recommended before final delivery

1. **PDF page 9: almost blank orientation continuation.** Only one final line of the orientation text occupies the page. Remove or shorten the redundant closing paragraph, or adjust that section's pagination, so the line is absorbed into page 8. This was reported to root, who agreed to correct it.
2. **PDF pages 7–9: stale running header.** The header says “Contents” while the pages continue “What the detour gives.” Set the appropriate marks for that unnumbered orientation chapter. Root has agreed to correct it.
3. **PDF page 5: sparse third contents page.** Only two entries remain. Slightly tighten contents spacing or otherwise fit them onto the preceding contents page without reducing legibility. Root has agreed to correct it.
4. **Adjacent archive anchors lack separators.** Visible examples occur on PDF pages 10, 37, 53 and 59; the end of one scan range runs directly into “Montpellier archive” for the next citation. Add a consistent separator/space in the macro or at adjacent calls. This is a readability issue, even though no box is overfull.

### Optional typography improvements

5. **Fully justified long chapter titles.** PDF pages 19 and 37 have conspicuously wide spaces between words. A ragged-right chapter-title format would remove the stretching. The text is readable and not clipped.
6. **Short bilingual block split at pages 53–54.** The line-valued-form passage begins with a single French line at the bottom of page 53. Keeping that small source block together would improve continuity, if achievable without creating a larger layout defect. Other source blocks span pages normally and remain coherent.

## Visual conclusions for this audited hash

- No formula, matrix, mathematical table, diagram border, arrowhead, caption or source-language line was found clipped by the text area or page boundary in pages 1–66.
- No unintended overlap between prose, formulas, source blocks, headers or footers was found.
- French accents and mathematical glyphs appeared intact in the inspected source blocks. Intentional deletions, insertions, underlines and uncertainty marks are distinguishable from ordinary prose.
- The marginal notes in the selected passages are set inline with an explicit marginal-note label; they are readable and do not enter the page margins.
- The authored figures encountered are the flag/chamber figure, paired twelve-cycles, simple-root diagram and parameter-condition diagram. No accidental raster source illustration or unrequested archival figure was found. Archival formulas and arrows inside the deliberately selected bilingual blocks are intentional source content.
- The source and translation blocks are separated from the exposition by rules and language labels. Their page continuations preserve all content in the audited rendering.

This report approves the body layouts inspected at the stated hash **subject to the front-matter and separator corrections above**. It is not a blanket approval of a later PDF. After the agreed edits and rebuild, the changed pages must be rendered and checked; an archive-macro change may reflow more than the front matter. Root owns the final build and final-hash verification.
