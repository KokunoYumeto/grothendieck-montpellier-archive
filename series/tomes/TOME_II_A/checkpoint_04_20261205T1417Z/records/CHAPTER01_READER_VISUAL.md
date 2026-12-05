# Chapter 1 reader-edition visual inspection

**Result:** no clipping, text/equation overlap, missing-glyph box or page-boundary loss was observed in the final reader edition described below. This is a separate-worker visual review, not a fresh mathematical proof check. The reviewer did not edit the chapters or the PDF during this task.

## Exact versions and method

The final PDF is `deliverables/TOME_WITH_HIS_TEXT.pdf`, **394,843 bytes, 64 pages**, SHA256 **`fa865d4fbf67a0c6ac6178953cc0599ffd88869478d76710d5a16803d1863dd6`**. It was frozen outside the deliverable tree as `referee_snapshot/TOME_WITH_HIS_TEXT_ch01_final.pdf` before rendering. The live deliverable was rehashed at **2026-12-05 12:52:49 UTC** and still matched this frozen version.

The preceding 64-page PDF, 393,964 bytes, SHA256 `39d75b6437b04e774a061389ec82dd1a99cf220138cf5eaf62311e050cae3717`, was separately frozen and rendered for a page-level comparison. It is not the edition certified by this report. Earlier Chapter 12-only images were not used as evidence for the current layout.

`deliverables/code/render_chapter01_reader.py` rendered every final page with Poppler `pdftoppm` at 110 dpi, then made eight contact sheets. The final images are in `deliverables/checks/page_images_ch01_reader/final/`; the comparison render is in its sibling `preliminary/`. Each directory's `manifest.json` records its PDF hash, renderer, page labels, and per-page image and extracted-text hashes. No external source PDF or image was copied into these directories.

## Images actually inspected

All eight **final** contact sheets were opened and visually inspected. They cover PDF pages **1–64**. Native-size rendered images were additionally opened for PDF pages **4, 13, 14, 15, 16, 17, 20, 22, 23, 24, 30, 33, 34, 35, 36, 37, 38, 46, 47, 48, 56 and 59** (22 pages).

| PDF pages / printed labels | Specific observation |
|---|---|
| 1–8 / i–vi, 1–2 | Title, front matter, contents, roadmap and the first displayed axioms remain inside the page. PDF 6 is an otherwise blank verso with its running header and page number; this is a pagination choice, not clipped content. |
| 4 / iv | The final New findings page has no overlap with its footer, and its displayed mathematical symbols and page references render visibly. This visual check does not independently validate every referenced assertion. |
| 13–17 / 7–11 | Digit formula, long envelope proofs, multiline ring relations, annihilator exponents and the changed fixed-ideal paragraph are legible. Equation numbers stay clear of formulas. The statement continuing from PDF 16 to 17 is complete across the break. |
| 20 / 14 | The piecewise coefficient-ideal formula, direct-sum indices and translated-power relations fit. The running header and last displayed equation are clear of the body and footer. |
| 22–24 / 16–18 | Both languages of the historical coefficient-ring passage and its labelled marginal note remain in the text area. The passage continues normally onto PDF 23. Both exponential/logarithm diagrams on PDF 24 are visible, with small but distinct arrow labels. |
| 30 / 24 | The revised Reported formalization paragraphs fit without collision; the following section heading, principal-parts definitions and displayed universal property remain clear. |
| 33–38 / 27–32 | Historical boxed qualifications, underlining and note blocks are visible; continuation across PDF 33–34 and 35–36 does not drop text. The extra-vertex contraction, bounded-shift quotient proof, revised formalization/cartesian-scope passage and completion statement fit. PDF 37's long source-scope paragraphs and PDF 38's inverse-limit sequences are legible. |
| 39–58 / 33–52 | Contact-sheet review found no page-boundary or header overflow in Chapter 12. Full images of PDF 46–48 show the historical matrix, boxed formula and their translations intact; the larger source-preserving gaps on PDF 47–48 do not obscure text. |
| 56 / 50 | Both historical curve diagrams and **all six French and all six English labelled note blocks** are visible inside the page. The earlier clipped-margin defect does not recur in this edition. |
| 59–64 / 53–58 | Bibliography entries, long URLs and wrapped source-locator prose remain within the page area. PDF 59 was also inspected at native render size. |

## Final-change comparison and build log

Both per-page rendered-image hashes and extracted-text hashes changed on exactly PDF pages **3, 4 and 17–38** between the frozen preliminary and final PDFs. The remaining pages have identical image hashes. All changed pages were inspected on the final contact sheets; PDF 4, 17, 20, 22–24, 30 and 33–38 were also inspected at native render size. The three requested final passages are on PDF **17** (fixed ideal), **30** (formalization), and **37** (formalization/cartesian scope).

The final `TOME_WITH_HIS_TEXT.log`, SHA256 `327caa238dcc35e63016f7f67607b853910c60300c5739fb40b7b8e99f6b49f2`, contains **zero overfull-box reports, missing-character reports, undefined-reference/citation reports or fatal TeX error lines**. It does contain font-shape/size substitution warnings (including `rsfs` at a small size and an `OMS/LatinModernRoman` shape). No visibly missing symbol was observed in the inspected renders; the log is therefore not described as warning-free.

**Disposition:** the final reader PDF passes this recorded visual gate. No repair request resulted from this pass. This report is tied to the exact final PDF hash above; a later PDF requires a new comparison of changed pages. Records and images were frozen for checkpoint packaging after this inspection.
