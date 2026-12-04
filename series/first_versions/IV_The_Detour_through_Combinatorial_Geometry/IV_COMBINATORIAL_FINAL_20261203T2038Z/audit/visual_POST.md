# Visual audit of POST.pdf

**Historical build audit.** The findings below concern the original 114-page PDF. The corrected 111-page artifact was inspected in full and passed the final visual review recorded in `visual_POST_FINAL.md`; that report identifies the final hash and resolves every finding below.

## Audited file and scope

- File: `deliverable/POST.pdf`.
- SHA-256: `e640810039eb2b5097d7a025a013ff59355333ee652c13e04e031114f37893e5`.
- Length: **114 PDF pages**; A4 page size, approximately 595.276 × 841.890 PDF points.
- Review date: **3 December 2026**.
- Reviewer: maps agent, independent of the final assembly and build.
- This is a visual layout audit of that exact PDF. It is not a new mathematical proof review, a bibliography metadata validation, or a claim that external formal proofs were replayed.

Every page was inspected as a rendered image. The complete contact-sheet series `work/rendered/POST/sheet_01.jpg` through `sheet_19.jpg` was reviewed, followed by full-page image inspection of selected diagrams, tables, formulas, and reference-formatting defects. No source or PDF was modified by this reviewer. The SHA-256 was checked again after the visual pass and remained the value above.

Page references below are **physical PDF page indices**. The printed page is given separately where useful. In this build, body printed page numbers are five less than physical PDF page indices. The front matter uses Roman numerals. A rebuild that removes front-matter or chapter-end pages will change subsequent physical indices; the passages identified below should then be located by their text.

## Complete page coverage

| Rendered contact sheet | Physical PDF pages inspected | Result |
|---|---:|---|
| `sheet_01.jpg` | 1–6 | Cover and front matter inspected; sparse final contents page noted. |
| `sheet_02.jpg` | 7–12 | Introductory header/orphan issue noted; beginning of Chapter 1 inspected. |
| `sheet_03.jpg` | 13–18 | No clipping or overlap observed. |
| `sheet_04.jpg` | 19–24 | Triangulation diagrams and formulas inspected; no clipping or overlap observed. |
| `sheet_05.jpg` | 25–30 | Literal `qquad` found on page 26; cubic-incidence diagram inspected. |
| `sheet_06.jpg` | 31–36 | Adjacent archive locators concatenate on page 33; integral-configuration table inspected. |
| `sheet_07.jpg` | 37–42 | Archive-locator concatenation on page 39; parameter diagram and support table inspected. |
| `sheet_08.jpg` | 43–48 | Two-line chapter-end page 47 noted; archive-locator concatenation on page 48. |
| `sheet_09.jpg` | 49–54 | No clipping or overlap observed. |
| `sheet_10.jpg` | 55–60 | No clipping or overlap observed. |
| `sheet_11.jpg` | 61–66 | Contact-enumeration table and displayed formulas inspected; no clipping or overlap observed. |
| `sheet_12.jpg` | 67–72 | No clipping or overlap observed. |
| `sheet_13.jpg` | 73–78 | Surgery formulas and radius plot inspected; no clipping or overlap observed. |
| `sheet_14.jpg` | 79–84 | No clipping or overlap observed. |
| `sheet_15.jpg` | 85–90 | No clipping or overlap observed. |
| `sheet_16.jpg` | 91–96 | Convolution formulas, cases, and comparison table inspected; no clipping or overlap observed. |
| `sheet_17.jpg` | 97–102 | Three-line chapter-end page 98 noted; field chapter inspected. |
| `sheet_18.jpg` | 103–108 | Stale chapter number in authorship running header and duplicate Dolgachev records noted. |
| `sheet_19.jpg` | 109–114 | Duplicate Hua records noted; bibliography wraps remain inside the page margins. |

Full-page images additionally inspected: **12, 19, 26, 27, 33, 36, 38, 39, 42, 48, 63, 78, 93, 106, 108, and 110**. This additional inspection used the corresponding `page_XXX.png` files, rather than text extraction. It confirmed the literal formula defect and all three examples of concatenated archive references. The small plot labels on page 78 and the dense tables on pages 36, 42, 63, and 93 are legible at full-page scale.

## Findings and proposed corrections

| ID | PDF page(s) | Printed page(s) | Finding | Proposed correction | Priority |
|---|---:|---:|---|---|---|
| V01 | 26 | 21 | The display defining the 27 exceptional-line classes visibly reads `a_i=e_i,qquad` before the `c_{ij}` class: the missing backslash produces literal mathematical letters. | In `chapters/03_cubic_nets.tex`, replace `a_i=e_i,qquad` with `a_i=e_i,\qquad`. | Required formula typesetting correction. |
| V02 | 33, 39, 48 | 28, 34, 43 | Consecutive archive locators join without a separator, for example `114–120Montpellier archive` on page 33 and `2–29Montpellier archive` on page 39. The dense locator paragraphs on pages 33 and 48 are noticeably harder to parse. | Add an explicit separator between adjacent archive macros, or give the macro an appropriate terminating delimiter that is also correct for single uses. Recheck affected paragraphs after reflow. | Required reference-formatting correction. |
| V03 | 7–9 | 2–4 | Running headers still say “Contents” during the introductory essay “What the detour gives us.” | Set the introductory essay's running mark explicitly. | Minor editorial correction. |
| V04 | 9 | 4 | The introductory essay's final line occupies an otherwise empty page. | Omit the redundant closing paragraph or shorten the end of the essay enough to avoid this continuation page. | Pagination correction recommended. |
| V05 | 5 | iv | The final contents page contains only two remaining entries. | Slightly tighten contents spacing or otherwise balance the contents pages without reducing the main text's readability. | Pagination correction recommended. |
| V06 | 47 | 42 | The final two lines of Chapter 4 occupy an otherwise empty page. | Tighten or omit the short concluding transition. | Pagination correction recommended. |
| V07 | 98 | 93 | The final three-line paragraph of Chapter 8, beginning “As with relative-position surfaces,” occupies an otherwise empty page. | Omit this redundant closing comparison or tighten the preceding end section. | Pagination correction recommended. |
| V08 | 106 | 101 | The running header says “9. Authorship, sources, and verification,” carrying a chapter number into an unnumbered back-matter section. | Give this unnumbered section an explicit running mark without the inherited chapter number. | Minor editorial correction. |
| V09 | 108 | 103 | The bibliography contains two records for Dolgachev's *Classical Algebraic Geometry: A Modern View* (2012a and 2012b), with the same title and publisher; one has an additional reading note. | Canonicalize the citation keys and merge reading notes unless two genuinely distinct editions are intended. | Bibliography cleanup recommended. |
| V10 | 110 | 105 | The bibliography contains two records for Hua's same `2611.00125v3` work (2026a and 2026b), distinguished by reading and provenance notes rather than by title or version. | Canonicalize the citation keys and preserve both kinds of source-status annotation in one entry, unless deliberate separate editions can be identified. | Bibliography cleanup recommended. |

Long multiline chapter titles are fully justified, producing wide word spaces in some first lines (especially pages 17 and 33). This is visible but does not obscure the titles or intrude on margins. A ragged-right title style would be optional design polish; it is not a condition of acceptance and may change pagination.

## Positive findings and limits

No cropped text, clipped equations, overlapping labels, formulas running outside the text block, missing mathematical glyphs, or accidental blank pages were observed. The nearly empty pages listed above contain continuation text and are pagination defects rather than missing content. Ordinary partial chapter-end pages were not treated as defects.

The flag-chamber diagram (page 12), the paired twelve-cycle diagrams (page 19), the E6 simple-root diagram (page 27), the three-stage parameter diagram (page 38), and the two-panel radius/tensor plot (page 78) have readable labels and captions. The figure on page 78 uses smaller text than the book's main prose, but its axes, legends, and limits remain legible on the full-page rendered image. The bibliography's long URLs wrap within the margins. Some entries naturally continue across a page boundary; no material is visibly clipped.

This audit cannot establish that every mathematical assertion or citation is correct. The earlier independent mathematical/editorial review is recorded separately in `records/maps/ROOT_CHAPTER_REVIEW.md`, with its actual proof-reading and check events in the companion TSV files. The present conclusions concern the visible artifact only.

## Disposition at this checkpoint

**All 114 pages have been visually inspected.** The artifact needs the formula correction V01 and archive-reference separators V02. The additional pagination, running-header, and duplicate-bibliography cleanups are recommended before final delivery. Root has been notified of every finding. The final rebuilt PDF must be identified by its own hash and page count and the changed pages must be visually checked; this report does not silently certify a later build.
