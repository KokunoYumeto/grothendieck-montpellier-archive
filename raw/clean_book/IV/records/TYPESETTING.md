# Book IV working proofs, 9 December 2026

These four working proofs contain all 1,818 catalogue pages and 1,771 original decisions through IV-001686. At the 9 December freeze, a passage on 751 scans had been checked. The tick beside the scan number identifies those pages. All 148 first-only pages still awaited a full reading. The title pages carry the working-proof label and the original composition date of 4 December 2026.

| Form | Physical pages | Boxes over 2 pt before / after local repair | Greatest final excess | Missing characters | Low-fill pages (share) | Minimum local scale | Distinct visible marks linked to the correct scan |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| French reading | 968 | 0 / 0 | 0.04054 pt | 0 | 4 (0.413%) | 71.528% | 5,873 |
| French full | 1,056 | 0 / 0 | 1.69324 pt | 0 | 9 (0.852%) | 70.321% | 13,573 |
| English reading | 977 | 0 / 0 | 1.30255 pt | 0 | 4 (0.409%) | 71.527% | 5,873 |
| English full | 1,067 | 0 / 0 | 1.30255 pt | 0 | 8 (0.750%) | 70.012% | 13,573 |

All four builds settled references on two successful passes. The links on the printed page were matched to the expected source IDs and the catalogue viewer URLs for each scan. All 38,892 distinct visible marks matched. A mark may span several clickable runs. Low fill means that the last meaningful body text or drawing ends above 60% of the physical page height.

The scan-margin register now also records nine actually viewed scans that had lacked a tick, supported by their saved native evidence. These include the Part R text restorations on 70/099 and 85/015, six unchanged readings, and the 84/128 comparison used for IV-001553. The 83/092 restoration already had its tick. The amended marks were checked in all four masters.

The two diagrams on 69/085 and 69/088 now carry 36 manuscript corrections. In the complete forms, the longer alternatives had obscured a subscript on 69/085 and reached the vertex at 12 on 69/088. Eleven labels and one brace were shifted locally in the complete forms. A before-and-after rendering of the two scans confirmed pixel identity on all four tested reading-form pages. For each of the 36 labels, all four book PDFs were checked for the printed ξ or ζ, the order of the alternatives in the full forms, and the clickable annotation leading precisely to scan 85 or 88. The node coordinates, index labels and graph edges retain the manuscript information. The local spacing changes appear in FIXES.tsv.

The restored cancellation on 70/099 reads « les conditions deviennent » in the French full edition and “the conditions become” in the English full edition. Both reading forms suppress that cancellation. The antisquare paragraph on 74/085 now reaches the correspondence and the dual squares. On 83/092 the covering-of-solutions sentence introduces its formula. Corollary 1 on 85/015 again says « fini ou infini » and names the trivial group. The four passages were inspected in the output of each form, including their projected scan links. A complete inventory of bilingual pages confirmed that the 23 previous nonempty midline comments with preceding live content reduced to 19 in each language, all previously identified editorial annotations.

Rendered inspection covered the first three physical pages of every chapter, every low-fill page, the diagrams at 45/079, 69/085, 84/160 and 84/162, and all 226 physical pages associated with a source that had any logged excess. By form, 38 overflow-associated pages were reviewed in French reading, 69 in French full, 44 in English reading and 75 in English full. Of the 344 pages selected across these categories, 252 reproduced an earlier inspected page exactly above the folio line. The 92 changed pages received direct visual review. The sixteen restored-passage views and the 36 Greek-label detail views for each form were also opened. The PDF links and marks on all 1,818 source pages were checked independently of this visual sampling.

Physical page 3 finishes the contents and the last page finishes the notices in every volume. Chapter endings account for French reading pp. 46 and 88, French full pp. 51, 97, 737 and 810, English reading p. 256, and English full pp. 51, 280 and 745. The annotations and diagram on 75/010 follow p. 38 in both full forms. French full p. 45 precedes a brace display, French full p. 129 precedes the classification table on 69/062 and English full p. 563 precedes formula (42). The following leaves accommodate these displays intact. English reading p. 209 and English full p. 229 precede the large directed graph on 74/091. The graph fits intact on the following page. These 25 short pages have documented structural causes.

Earlier local repairs remain present in this proof. The IV-000819 build separated the TeX command `\partial` from the following `f` on 70/047. The existing readings supplied both symbols. A break at the equality keeps the checked final sigma formula on 70/037 in measure in each full form. It appears on one row in the reading forms. Paragraph and line breaks keep the deletion on 76/036 and the expression on 83/142 within the English full measure. Arrow-label grouping on 45/079 protects the internal rotation option in both languages. The two-line 78/110 display retains its compact operator spacing and remains above the 70% local-scale floor.

## Rebuilding from the checkpoint

Extract the original working package and overlay the checkpoint's `out/` directory in its root. Use Python 3, LuaLaTeX and the supplied `edition/` compositor. On this Debian TeX Live host the engine is LuaHBTeX 1.18.0. If the optional font and Lua packages or format are missing, run the following in the root. The first command checks the size and SHA-256 of every archive against `out/records/TEX_DEPENDENCIES.tsv` before unpacking it.

```sh
python out/scripts/install_runtime.py --restore-locked
python out/scripts/bootstrap_runtime.py
python out/scripts/rebuild_corrected_books.py ../book-iv-proof --working-proof
```

Choose a fresh build directory. The four masters, their PDF and log files are placed in its `books/` subdirectory. Its `BOOK_STATE.md` identifies the decision boundary. The build obtains source-location corrections from actual reading ledgers, supplemented by `out/records/SCAN_CHECK_LOCATIONS.tsv`. A full reading removes the first-reading label on that specific scan. At the end of the manuscript work rebuild the completed source, perform the remaining final image inspections including every logged overflow page, and run both supplied finish checkers. These working proofs preserve the Part R acceptance history below.

---

<!-- BEGIN CLEAN_BOOK_IV CONTINUATION STATUS -->
# CLEAN_BOOK_IV — continuation status

Updated 2026-12-06T00:57:54.731584+00:00.

**Current stage: Part R. 1 of four forms have current continuation acceptance.**

The remaining forms still require their current build, audit or authored visual review. Part A scan decisions have not been opened by this report.

## Input availability

At initial intake, `CLEAN_BOOK_IV_part02.zip` was unavailable: it contains 1,095 scan files needed by 8,834 TODO places and 83 first-only pages.

The present inventory has **0 missing scan files**, affecting **0 of 14,309 TODO rows** and **0 of 148 first-only pages**. Every manifest file is present; content verification is recorded separately.

The inventory uses exact cote/scan joins against `MANIFEST.tsv`, `TODO.tsv` and `records/PAGES.tsv`. The inherited English and markup work remains in place. No scan-reading check event is added by this report.

## Current rebuilt forms

| Form | Physical pages | Source pages | Boxes >2 pt | Missing characters | Low-fill pages | Low-fill share | Minimum local scale | Current acceptance |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| IV_FR_lecture | 968 | 1818 | 0 | 0 | 4 | 0.413% | 71.528% | Accepted |
| IV_FR_complet | pending current audit | pending current audit | pending current audit | pending current audit | pending current audit | pending current audit | pending current audit | Superseded; rebuild pending |
| IV_EN_reading | pending current audit | pending current audit | pending current audit | pending current audit | pending current audit | pending current audit | pending current audit | Pending |
| IV_EN_full | pending current audit | pending current audit | pending current audit | pending current audit | pending current audit | pending current audit | pending current audit | Pending |

Current figures require an after-audit whose PDF, master, log and sidecar hashes match, together with a compile manifest and all language-source hashes matching the latest frozen prepared pages and support. A PDF compiled before the current freeze is superseded even while its bytes remain at the canonical path. Acceptance additionally requires the corresponding current continuation-acceptance record. The inherited checkpoint audits alone do not populate this table.

## Before measurements and provenance

Inherited READERS_IV figures are carried with exact manifest hashes; its original baseline PDFs and images were omitted from the transport. An English-full baseline created during CLEAN_BOOK_IV is reported after its frozen files and audit inputs pass their recorded hashes. The provenance of each available baseline is listed below.

| Form | Physical pages | Source pages | Boxes >2 pt | Missing characters | Low-fill pages | Low-fill share | Minimum local scale |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| IV_FR_lecture | 968 | 1818 | 25 | 0 | 7 | 0.723% | 49.810% |
| IV_FR_complet | 1055 | 1818 | 0 | 0 | 4 | 0.379% | 66.087% |
| IV_EN_reading | 976 | 1818 | 0 | 0 | 3 | 0.307% | 71.527% |
| IV_EN_full | baseline not bound | baseline not bound | baseline not bound | baseline not bound | baseline not bound | baseline not bound | baseline not bound |

IV_FR_lecture: Carried READERS_IV baseline audit, exact supplied manifest hash; audit SHA-256 `070a8ffcbcf2f3e268ef7c67621359c3a754e96d32e4e47576cb827df15f66e9`.

IV_FR_complet: Carried READERS_IV baseline audit, exact supplied manifest hash; audit SHA-256 `1ad2ec9c144025b554813dff46da410a582c91aeaf0b3645ccbe030f76bcfaed`.

IV_EN_reading: Carried READERS_IV baseline audit, exact supplied manifest hash; audit SHA-256 `8081a4793cf0f74aec884e028c8522e3f194e13e45df70d6637c7b516d78fa77`.

## Current image inspections and bindings

### IV_FR_lecture

Current-freeze PDF, SHA-256: `23f4d6cad113a0f333a9e6d7b9d12aa904f286be744a38a406fa88c1ada4e13e`.

Latest source freeze: `out/records/SOURCE_FREEZE_017.json`; page/support tree SHA-256 `bf009d53914fa1dc763a65b125342e60c7ab1b8bf671b5df0030f97e9f221bcc`.

Preserved preceding candidate: **rejected_for_visual_defects**, PDF SHA-256 `eac8b8602e979244ce0003a137c5441889b97bb334a246bce69fa4369705fced`, record `out/continuation/candidates/IV_FR_lecture_007/CANDIDATE.json`. It retains 52 direct observations and 194 explicitly reused observations under its original source-freeze identity.

Preserved rejected-candidate defect pages: 201, 266, 672, 676.

Audit: `out/quality/after/IV_FR_lecture.json`; SHA-256 `efc20e845a9a1773e83d2dfdd65441b27f9d0bd22797d7a3fcb3e186db902e21`. Maximum logged box excess: 0.04054 pt. Runtime local-scale events: 87; events below 70%: 0.

Low-fill physical pages: 3, 46, 88, 968.

Current continuation acceptance: `out/continuation/quality_audit/IV_FR_lecture_CONTINUATION_ACCEPTANCE.json`.

Direct inspected physical pages for the current-freeze PDF (7): 201, 202, 266, 267, 670, 672, 676.

Earlier inspections carried by independently verified exact raster identity for that PDF (242 physical pages): 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 33, 34, 35, 36, 37, 38, 39, 40, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 118, 119, 120, 121, 122, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 181, 182, 183, 184, 185, 186, 187, 194, 195, 196, 197, 198, 199, 200, 205, 206, 207, 208, 209, 220, 221, 222, 223, 224, 225, 226, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 290, 291, 292, 293, 294, 295, 296, 297, 298, 299, 300, 301, 302, 303, 304, 305, 306, 307, 308, 309, 310, 314, 315, 316, 317, 339, 340, 341, 342, 343, 344, 345, 349, 350, 351, 352, 353, 354, 361, 362, 363, 364, 365, 366, 367, 368, 405, 413, 414, 415, 418, 419, 420, 421, 422, 423, 518, 519, 520, 564, 566, 567, 600, 601, 602, 645, 646, 647, 655, 656, 657, 671, 673, 674, 675, 677, 682, 683, 684, 685, 686, 687, 688, 689, 690, 691, 692, 693, 694, 695, 696, 699, 700, 701, 706, 707, 708, 723, 724, 725, 726, 736, 737, 738, 739, 748, 749, 750, 751, 752, 753, 754, 755, 756, 757, 758, 759, 760, 761, 762, 763, 764, 858, 859, 860, 897, 898, 899, 934, 935, 936, 937, 945, 946, 947, 952, 953, 954, 966, 967, 968.

### IV_FR_complet

PDF presently at the canonical path; current-freeze binding pending, SHA-256: `467a862653c9d82dd1b74d6c7717b25e7060c3e37df92192d58db16e15a61bc0`.

Latest source freeze: `out/records/SOURCE_FREEZE_017.json`; page/support tree SHA-256 `bf009d53914fa1dc763a65b125342e60c7ab1b8bf671b5df0030f97e9f221bcc`.

Preserved preceding candidate: **rejected_for_visual_defects**, PDF SHA-256 `467a862653c9d82dd1b74d6c7717b25e7060c3e37df92192d58db16e15a61bc0`, record `out/continuation/candidates/IV_FR_complet_002/CANDIDATE.json`. It retains 17 direct observations and 245 explicitly reused observations under its original source-freeze identity.

Preserved rejected-candidate defect pages: 140, 141, 142, 143, 283.

Superseded PDF measurements, retained as history: 1055 physical pages; 1818 source pages; 0 boxes above 2 pt; 0 missing characters; 4 low-fill pages (0.379%); minimum local scale 70.321%. These measurements do not establish acceptance on the latest freeze.

Direct inspected physical pages for the superseded PDF, retained historical evidence (0): none recorded with verified current bindings.

Earlier inspections carried by independently verified exact raster identity for that PDF (0 physical pages): none recorded with verified current bindings.

Observation-binding issues requiring resolution: 262; details are retained in `continuation/status/STATUS.json`.

Outstanding evidence: Publication requires current-freeze rebuild: Compilation predates the latest source freeze; 38 compiled source files differ from the current freeze.

### IV_EN_reading

Direct inspected physical pages for the superseded PDF, retained historical evidence (0): none recorded with verified current bindings.

Earlier inspections carried by independently verified exact raster identity for that PDF (0 physical pages): none recorded with verified current bindings.

Outstanding evidence: Current PDF is absent.

### IV_EN_full

Direct inspected physical pages for the superseded PDF, retained historical evidence (0): none recorded with verified current bindings.

Earlier inspections carried by independently verified exact raster identity for that PDF (0 physical pages): none recorded with verified current bindings.

Outstanding evidence: Current PDF is absent.

## Evidence scope

Direct observations are read from `continuation/review/OBSERVATIONS_*.tsv`, with current PDF/image hashes and timestamps after the current render. Marked reuse rows preserve the original reviewer, time and finding and are counted separately only after their current independent lineage-verification record and receipt bindings pass. Rendering supplies an image or an equivalence computation; it does not author an inspection. Publication measurements here cover typesetting and traceability. The scan-reading ledgers retain their own task requirements.

The full inherited report remains below as dated READERS_IV checkpoint 05 history. Earlier generated CLEAN_BOOK_IV status blocks are preserved in `continuation/status/history/` when superseded.

<!-- END CLEAN_BOOK_IV CONTINUATION STATUS -->

---

# Preserved READERS_IV checkpoint 05 history

The text below is retained verbatim from the supplied checkpoint report; its status statements describe that earlier run.

# Book IV — Typesetting record

Generated from the exact complete PDF audits, compiler manifests, runtime ledgers and explicitly authored visual observations. Rendering alone is never counted as viewing. These checks do not verify manuscript readings or mathematical statements.

## Method

Before means the first complete, successful, reference-settled build of each form, frozen before its subsequent publication repairs. Earlier compiler/runtime failures remain separate. After means the current rebuilt PDF and its current audit; acceptance additionally requires complete visual review and the final verification gates.

The page-fill measure is the lowest body-text, drawing or image ink divided by physical page height. Running headers, folios and the scan-reference margin are excluded from the ink measurement. Every physical page, including title and closing pages, remains in the denominator. A page is flagged when that endpoint is below 60%. This is an endpoint measure, not ink-area coverage. Necessary chapter endings, contents/closing tails, and remainders before indivisible diagrams or tables retain explicit observed reasons.

Every logged overflow is selected for image review, including harmless values at or below 2 pt. Every value above 2 pt must be repaired. The plan additionally includes ten consecutive physical pages from each of the six chapters, all low-fill pages, undersized objects, repaired sources and neighboring context. The 70% floor is enforced by runtime scale ledgers; no book-wide fitting is used. Physical ink bounds and exact uncertainty/scan-link coverage are checked separately.

When a later build renders an already inspected page to exactly the same complete PNG bytes, its existing authored finding may be rebound to the new PDF only after SHA-256 equality of both canonical rasters and the original inspected image is verified. The original reviewer and inspection time are retained, and IDENTICAL_IMAGE_BINDINGS records the correspondence. A changed image or a prior defect always requires a fresh actual inspection. This is reuse of an inspected identical image, not a claim that rendering constitutes review.

## Per-form measurements

| Form | Physical pages before → after | Overfull >2 pt before → after | Missing characters before → after | Low-fill pages before → after | Low-fill share before → after | Minimum local scale before → after | Actual views before → after |
|---|---:|---:|---:|---:|---:|---:|---:|
| IV_FR_lecture | 968 → 968 | 25 → 0 | 0 → 0 | 7 → 4 | 0.723% → 0.413% | 49.81% → 71.53% | 131 → 0 |
| IV_FR_complet | 1055 → 1055 | 0 → 0 | 0 → 0 | 4 → 4 | 0.379% → 0.379% | 66.09% → 70.32% | 133 → 210 |
| IV_EN_reading | 976 → 976 | 0 → 0 | 0 → 0 | 3 → 3 | 0.307% → 0.307% | 71.53% → 71.53% | 166 → 166 |
| IV_EN_full | pending → pending | pending → pending | pending → pending | pending → pending | pending → pending | pending → pending | pending → pending |

## IV_FR_lecture

### Before

**PDF SHA-256:** `8d13f1a152674868ba562ec1cba5e11d62a68f56fb9c54bead090780aff85eec`. Source pages: 1818.

Actual pages viewed: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 33, 34, 39, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 118, 121, 195, 196, 198, 199, 206, 207, 208, 221, 222, 223, 224, 225, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 298, 299, 304, 305, 306, 307, 308, 309, 315, 316, 339, 342, 343, 349, 350, 351, 365, 366, 404, 420, 421, 518, 563, 565, 566, 600, 645, 654, 655, 681, 682, 683, 684, 685, 686, 687, 688, 689, 690, 691, 699, 706, 723, 736, 737, 738, 749, 750, 751, 752, 753, 754, 755, 756, 757, 758, 759, 761, 829, 858, 859, 860, 934, 935, 946, 953, 966, 967, 968.

Of these, 0 retain an earlier actual inspection through verified exact raster identity; the other 131 have direct observations for this PDF hash.

Required pages without a current recorded view: none.

Linked visible marks: 6523 / expected 6523. Missing expected IDs: 2; linked suppressed IDs: 2.

Low-fill observations:

- Physical 3: The contents tail ends in the upper half before the required chapter opening on4; all six chapter entries and back-matter entries remain legible.
- Physical 46: The course-programme tail and its two finite-group identities end naturally before chapterIV.2; adjacent45 is full and47 begins the next chapter. No detachable heading is stranded.
- Physical 88: The affine-flag discussion closes chapterIV.2 around mid-page. Its preceding page is full and the next page beginsIV.3, so the low-fill remainder is a chapter ending.
- Physical 118: The basis-classification corollaries end above60percent. Viewed neighboring117–119 confirms that the next indivisible table needs more space than remains; no avoidable source-page break is inserted.
- Physical 681: A short numerical calculation, coordinate relations and three line sketches occupy the upper half, leaving substantial lower whitespace. The next reviewed sheet begins chapterIV.5, so this is a chapter-ending partial page; no content is clipped.
- Physical 749: Only the short continuation diagram and its quotient line occupy the top of this sheet, leaving almost the entire page blank before chapterIV.6. This is the flagged severe underfill; no clipping occurs.
- Physical 968: The short Rights and Absent or unreproduced pages sections are readable and contained. The substantial lower whitespace is on the terminal back-matter page; no content is clipped.

Observed defects in this measured state:

- Physical 39: The final inline drawing in the Cor paragraph forces the words about the combinatorial polygon beyond the body right edge; the local newline candidate addresses this visible defect.
- Physical 98: The final authorial heading Graphes cubiques C à sommet marqué u is left alone at the bottom, with its source69/18 discussion on99. A local keep-with-following reservation is needed.
- Physical 195: The long hexagon/triad classification display in source74/73 extends into the right gutter. It is the logged18.9003pt overflow being repaired locally.
- Physical 207: The large central correspondence chart is complete but its labels are undersized; runtime identifies the0.68917 reduction. The local spacing candidate restores the required minimum.
- Physical 299: A long source72/53 formula in the right margin extends beyond the physical sheet and is visibly clipped. The body equations remain intact; the marginal-note reflow is required.
- Physical 305: The coefficient continuation and institutional notice are readable, but the marginal f(a_0), f(a_1) condition at mid-right runs beyond the physical sheet and is clipped.
- Physical 306: The thesis notice and lower transformation equations remain visible; the right-margin f(a_1) condition beside the lower display crosses the physical page edge and is cut off.
- Physical 308: The bracketed t-system and university cover are intact, but the marginal Theta identity beside the middle paragraph runs past the physical right edge. Confirmed in the individual page image.
- Physical 309: The dated council table runs into the outer margin, with the rightmost council wording reaching the physical edge; lower coefficient equations and the diploma notice remain within the page.
- Physical 315: The long two-row subspace chain intrudes into the outer margin beyond the paragraph edge, although its final C and X labels remain on the physical sheet. The surrounding theorem and formulas are readable. Confirmed in the individual image.
- Physical 342: The large sparse matrix is contained, but the long sigma_i coordinate tuple directly beneath it extends beyond the paragraph right edge into the outer margin.
- Physical 343: The nilpotent systems and lower restriction cases are readable. The long sigma_0 sigma_1 composition tuple reaches beyond the text block at the right, creating a visibly overwide equation line.
- Physical 351: The ruled sigma coordinate block near the top extends into the outer margin, especially its long middle row. The subsequent titled subsection and face/edge incidence text fit normally.
- Physical 518: The brace labeled (57) runs from beyond the top paper edge almost to the lower formulas, while the intended a–d group occupies only the upper and middle page. A separate small brace is visible below source79/177. Keep these manuscript objects distinct; repair only the oversized margin-brace geometry. All displayed a–d text remains readable.
- Physical 645: Confirmed in the individual image: the diagram for83/136 has substantial collisions among Q_B, Psi_B and the top-row map formulas, plus overlapping explanatory labels below. It remains on the sheet but the collisions impair reading.
- Physical 683: The polygon sketch and main calculations fit, but the three-line C_i condition note from73/005 is visibly tiny in the outer margin, corresponding to the recorded0.4981 scale. This has a verified natural-size local repair.
- Physical 686: The continuation names note from73/009 at the top is visibly undersized, matching the recorded0.63262 scale. The subsequent sieve equations and configurations subsection are readable; the note has a verified natural-size local repair.
- Physical 699: The course-introduction prose and following Polygones réguliers heading remain readable and continuous. The remembered marginal path identified by the physical-bounds audit is not fully visible within the rendered sheet; its recorded leftmost segment lies outside the paper. Repair the local overlay anchor and horizontal placement, preserving the prose and trace paths.
- Physical 706: The unbreakable inserted sentence from78/021 visibly runs beyond the physical right edge, cutting off its transitivity ending. Surrounding corollaries and later source pages remain readable. A tested breakable-wrapper repair is applied.
- Physical 723: The ruled continuation from78/077 shares the heading line and extends beyond the physical right edge near the bottom. Its final words are clipped. A tested next-line placement repair is applied.
- Physical 749: Only the short continuation diagram and its quotient line occupy the top of this sheet, leaving almost the entire page blank before chapterIV.6. This is the flagged severe underfill; no clipping occurs.
- Physical 761: The full-width horizontal separator from45/062 is shifted right by paragraph indentation and protrudes beyond the paragraph edge. Its bracket diagrams and arrows are readable. The tested noindent repair restores alignment.
- Physical 934: The lower framed tensor-product identity from84/138 extends beyond the normal right text edge into the outer margin. The preceding exact-sequence diagram and separated identities are legible.
- Physical 935: The continuation contains a wide boxed multiplication formula near the bottom that extends beyond the text block into the margin. The middle commutative diagram and its labels remain visible on the sheet.
- Physical 946: The large multi-row exact-sequence diagram extends slightly beyond the normal right text edge, although all zero endpoints remain on the physical sheet. Its vertical connectors and lower Cartesian square remain visible.
- Physical 967: The final concordance rows are aligned. In the Credits text, the long EN_WRITTEN_HERE.tsv identifier extends into the outer margin, producing the reported back-matter overwide line; remaining paragraphs are readable.
### After

**PDF SHA-256:** `454da6644e5f68ca2b8183bd3390a4353fae08cd800e44a276571eb1c47f201e`. Source pages: 1818.

Actual pages viewed: none recorded yet.

Of these, 0 retain an earlier actual inspection through verified exact raster identity; the other 0 have direct observations for this PDF hash.

Required pages without a current recorded view: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 33, 34, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 121, 198, 199, 208, 221, 222, 223, 224, 225, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 350, 351, 366, 367, 405, 421, 422, 564, 566, 567, 601, 646, 656, 683, 684, 685, 686, 687, 688, 689, 690, 691, 692, 737, 738, 739, 750, 751, 752, 753, 754, 755, 756, 757, 758, 759, 858, 859, 860, 935, 946, 953, 966, 967, 968.

Linked visible marks: 6521 / expected 6521. Missing expected IDs: 0; linked suppressed IDs: 0.

Low-fill observations:

- Physical 3: actual review pending.
- Physical 46: actual review pending.
- Physical 88: actual review pending.
- Physical 968: actual review pending.

## IV_FR_complet

### Before

**PDF SHA-256:** `1c7f60843e8d044fe6d4835e5249978c65354c8e96f8fe690bc4010b90397ea0`. Source pages: 1818.

Actual pages viewed: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 25, 26, 37, 38, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 128, 129, 130, 131, 166, 202, 217, 218, 227, 242, 244, 245, 277, 278, 279, 280, 281, 282, 283, 284, 285, 286, 316, 317, 320, 321, 322, 324, 371, 372, 381, 382, 397, 398, 441, 442, 457, 458, 459, 460, 467, 468, 469, 609, 610, 611, 612, 613, 649, 650, 698, 699, 709, 737, 738, 739, 740, 741, 742, 743, 744, 745, 746, 795, 796, 797, 810, 811, 812, 813, 814, 815, 816, 817, 818, 819, 820, 825, 826, 831, 842, 843, 898, 928, 929, 930, 931, 1009, 1010, 1021, 1022, 1053, 1054, 1055.

Of these, 0 retain an earlier actual inspection through verified exact raster identity; the other 133 have direct observations for this PDF hash.

Required pages without a current recorded view: none.

Linked visible marks: 14276 / expected 14276. Missing expected IDs: 0; linked suppressed IDs: 0.

Low-fill observations:

- Physical 3: Short contents continuation is intentional front matter; provenance and backmatter entries are readable without crowding.
- Physical 50: Short chapter-ending body and group identities are readable; the remaining space results from the following mandatory new chapter page.
- Physical 96: Short ending of chapter II includes its final display and prose; low fill is caused by the required chapter III page break.
- Physical 1055: The final short catalogue block and Pages absentes ou non reproduites notice are complete and readable. The large remaining whitespace is the intentional closing-notice page, explaining the recorded below60percent fill rather than a lost body block.

Observed defects in this measured state:

- Physical 202: Viewed the contact, full page and a close actual-PDF render. In the bottom 74/44 diagram, long horizontal arrows run directly through the intervening canceled (tri?) and Tritria? node labels. The lower-left 2 and tribus labels are also crowded. These are interior routing/label defects despite clean external bounds; the upper sketches and formulas are otherwise clear.
- Physical 242: Viewed the contact and full page. The 74/121 table uses notably small, dense type; the baseline runtime records its resize scale as 0.69580076996929, below the required 70-percent floor. The table remains inside the margins, but needs the already-assigned enlargement/layout repair. The lower 74/122 diagram and equations are complete.
- Physical 795: The polygon-morphism discussion, Polygones cyclotomiques heading and recurrence definitions are complete on this page. This is the beginning of source78/110, whose continued full-form display is recorded at scale0.66086826741229, below the required0.70; the corresponding visibly small polynomial expansion is on796. Retained as the known baseline scale defect, not approved as final.
- Physical 796: The upper F_i/X-prime marginal lists and recurrence proposition are complete, but the full-form polynomial expansion across the middle uses conspicuously small text and cancellations. The78/110 runtime ledger confirms scale0.66086826741229, below0.70. The subsequent proof and prose are visible; the known undersized display remains a baseline defect.
### After

**PDF SHA-256:** `61ae04feae52c00d4f1900022446a874d7f5d94dfbcbe09b301d4a84636f84f3`. Source pages: 1818.

Actual pages viewed: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 25, 26, 37, 38, 39, 40, 41, 42, 43, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 128, 129, 130, 131, 132, 166, 201, 202, 203, 217, 218, 225, 226, 227, 241, 242, 243, 244, 245, 277, 278, 279, 280, 281, 282, 283, 284, 285, 286, 315, 316, 317, 318, 319, 320, 321, 322, 323, 324, 325, 370, 371, 372, 373, 374, 380, 381, 382, 383, 395, 396, 397, 398, 399, 441, 442, 444, 445, 446, 456, 457, 458, 459, 460, 466, 467, 468, 469, 470, 560, 561, 562, 609, 610, 611, 612, 613, 649, 650, 697, 698, 699, 700, 707, 708, 709, 710, 728, 729, 730, 737, 738, 739, 740, 741, 742, 743, 744, 745, 746, 754, 755, 756, 794, 795, 796, 797, 807, 808, 809, 810, 811, 812, 813, 814, 815, 816, 817, 818, 819, 820, 821, 822, 823, 824, 825, 826, 827, 830, 831, 832, 841, 842, 843, 844, 853, 854, 855, 856, 897, 898, 899, 927, 928, 929, 930, 931, 932, 951, 952, 953, 968, 969, 970, 971, 972, 973, 1009, 1010, 1011, 1012, 1021, 1022, 1053, 1054, 1055.

Of these, 208 retain an earlier actual inspection through verified exact raster identity; the other 2 have direct observations for this PDF hash.

Required pages without a current recorded view: none.

Linked visible marks: 14276 / expected 14276. Missing expected IDs: 0; linked suppressed IDs: 0.

Low-fill observations:

- Physical 3: Exact raster identity with the previously inspected candidate (SHA-256 fe449b3df86e1379833166bd311b16cfe6d5cb48fba8f099d4f01ef5a7d6f5e0); original inspection finding: Exact raster identity with the previously inspected candidate (SHA-256 fe449b3df86e1379833166bd311b16cfe6d5cb48fba8f099d4f01ef5a7d6f5e0); original inspection finding: Short contents continuation is intentional front matter; provenance and backmatter entries are readable without crowding.
- Physical 50: Exact raster identity with the previously inspected candidate (SHA-256 984ddc3713ed936cda5ab6dfb570d5cd7a93181c606e36089b3916b293f2c666); original inspection finding: Exact raster identity with the previously inspected candidate (SHA-256 984ddc3713ed936cda5ab6dfb570d5cd7a93181c606e36089b3916b293f2c666); original inspection finding: Short chapter-ending body and group identities are readable; the remaining space results from the following mandatory new chapter page.
- Physical 96: Exact raster identity with the previously inspected candidate (SHA-256 cd2c9397e0bb0acfe0b4675716d8d871708ded4e93c207ef0f1f9385902434b6); original inspection finding: Exact raster identity with the previously inspected candidate (SHA-256 cd2c9397e0bb0acfe0b4675716d8d871708ded4e93c207ef0f1f9385902434b6); original inspection finding: Short ending of chapter II includes its final display and prose; low fill is caused by the required chapter III page break.
- Physical 1055: Exact raster identity with the previously inspected candidate (SHA-256 a721d248fd4e36d91aaee66a7ba16ba9478c9377e09fa06ec79a9adf92b89e5a); original inspection finding: Exact raster identity with the previously inspected candidate (SHA-256 a721d248fd4e36d91aaee66a7ba16ba9478c9377e09fa06ec79a9adf92b89e5a); original inspection finding: The final short catalogue block and Pages absentes ou non reproduites notice are complete and readable. The large remaining whitespace is the intentional closing-notice page, explaining the recorded below60percent fill rather than a lost body block.

## IV_EN_reading

### Before

**PDF SHA-256:** `96f0926744b60db722a69725c347f799951d9dbee524790983f564250d362e32`. Source pages: 1818.

Actual pages viewed: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 33, 34, 35, 36, 37, 38, 39, 40, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 119, 120, 122, 131, 132, 133, 134, 135, 184, 185, 186, 187, 199, 200, 207, 208, 209, 222, 223, 224, 225, 226, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 352, 353, 363, 364, 365, 366, 367, 368, 369, 407, 416, 417, 421, 422, 423, 424, 425, 511, 512, 513, 514, 521, 522, 523, 567, 569, 570, 604, 624, 625, 626, 627, 628, 629, 649, 650, 651, 678, 679, 680, 687, 688, 689, 690, 691, 692, 693, 694, 695, 696, 703, 704, 705, 740, 741, 742, 743, 744, 753, 754, 755, 756, 757, 758, 759, 760, 761, 762, 763, 764, 765, 766, 767, 768, 863, 864, 865, 866, 867, 868, 904, 905, 906, 907, 942, 943, 944, 945, 961, 974, 975, 976.

Of these, 0 retain an earlier actual inspection through verified exact raster identity; the other 166 have direct observations for this PDF hash.

Required pages without a current recorded view: none.

Linked visible marks: 6521 / expected 6521. Missing expected IDs: 0; linked suppressed IDs: 0.

Low-fill observations:

- Physical 3: The short contents continuation holds chapters V and VI plus scan index, credits and notices; its low fill is a structural contents ending and the entries remain clearly spaced.
- Physical 46: This is the intentional short end of chapter IV.1: final prose and two group identities finish before the following chapter starts on a new page.
- Physical 976: Opened contact and full page explicitly. The Rights and Pages absent or not reproduced headings and their text are complete and legible. The notice identifies 72/070 and 74/012 and the supplied exclusion date. The large remaining blank area is intentional closing matter, not a missing-content or accidental pagination defect.

Observed defects in this measured state:

- Physical 13: The enlarged upper-left drawing ROOT_DETAIL_0013_TOP.png confirms a thick diagonal crossing the second literal 0≤i≤4 label, through its final inequality sign and 4. The underlying label and ray must be retained while their presentation is separated. The following equation column otherwise fits.
- Physical 92: Enlarged ROOT_DETAIL_0092.png confirms that the downward edge in the first unstruck lower polyhedron of69/007 passes through the literal s label. Repair only that presentation. The next lower drawing and upper canceled-pairs sketch have explicit supplied cancellation strokes, confirmed in source comments, and must remain untouched.
- Physical 97: Source69/014 small polyhedron: thin edges cross the complete alpha4, beta4 and gamma4 annotations; enlarged ROOT_DETAIL_0097 confirms the collisions. Canceled upper sketch and crossed lower table are supplied literal strokes and remain unchanged.
- Physical 131: Source69/082 enlarged labeled polygon: upper-left literal2 is crossed by its curve, right literal3 by a bold edge and xi35 subscript by an incident diagonal; adjacent xi34 and xi23 placements require the same finite local inspection. The separate upper unlabeled sketch is retained.
- Physical 133: Source69/085 large three-fan diagram: several complete alpha, gamma and central z-alias annotations intersect rays, and right beta4 equals annotation meets the open vertex circle. Enlarged ROOT_DETAIL_0133 confirms the finite label-position defects; vertex geometry must remain intact.
- Physical 200: Source74/078 enlarged covering network: lower G-to-F opp/2 annotation is crossed by the diagonal from lower trortria toward E. The central G-to-B literal2 also needs finite clearance inspection near its crossing. Preserve arrow endpoints and the existing >=70-percent scale.
- Physical 208: Opened the full page and enlarged the 74/090 diagram. The diagonal He-to-Hsx arrow crosses the literal u in the adjacent vertical arrow label containing 3 and u. The exact enlarged label crop confirms the shaft/glyph collision; reported to the lead agent.
- Physical 209: Opened the full page and enlarged the 74/091 graph. The central vertical arrow from the lower hex_d group toward Car passes through the intervening two-line S3 hex_tror / approximately trgep triaor node label. This concrete collision was reported.
- Physical 259: Opened the full page and enlarged the A2 diagram with five outward rays to o-prime. The rays cross the five nearby primed vertex labels s-prime_0 through s-prime_4, most clearly the vertical ray through s-prime_0. Reported the confirmed collision.
- Physical 265: In the shaded-triangle polygon diagram of source 86/016, the bold polygon edges pass through the sigma_0 label at the lower-right vertex and sigma_2 at the left vertex. The enlarged actual-book detail confirms both crossings; sigma_1 above the triangle is clear.
- Physical 678: The enlarged source 83/201 cube drawings show edge-label collisions: in the upper cube the lower horizontal back edge crosses the interior f-double-prime/a-prime label and the right-face diagonal runs through the f-prime label area; in the lower cube a horizontal back edge crosses the prime of a-prime. The full page and both enlarged cube crops were inspected.
- Physical 696: Opened contact, full page and a 4x diagram detail. Confirmed layout defect in source 73/019: strokes of the tall wireframe cross u3 and its retained uncertain 3, the uncertain suffix after s4, s3 and s7; u0 also sits across a diagonal. These are label/path collisions, not a reading change. The surrounding formulas and coordinate list are otherwise within bounds.
- Physical 768: Opened contact, full page and a 4x detail. Confirmed source 45/066 layout defect: the curved lower Module-to-lambda-ring arrow passes through the final letters of the intervening Module node, and its pi label touches that word. The remaining displayed quadratic/bilinear formulas and lower source marks are readable.
### After

**PDF SHA-256:** `96f0926744b60db722a69725c347f799951d9dbee524790983f564250d362e32`. Source pages: 1818.

Actual pages viewed: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 33, 34, 35, 36, 37, 38, 39, 40, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 119, 120, 122, 131, 132, 133, 134, 135, 184, 185, 186, 187, 199, 200, 207, 208, 209, 222, 223, 224, 225, 226, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 352, 353, 363, 364, 365, 366, 367, 368, 369, 407, 416, 417, 421, 422, 423, 424, 425, 511, 512, 513, 514, 521, 522, 523, 567, 569, 570, 604, 624, 625, 626, 627, 628, 629, 649, 650, 651, 678, 679, 680, 687, 688, 689, 690, 691, 692, 693, 694, 695, 696, 703, 704, 705, 740, 741, 742, 743, 744, 753, 754, 755, 756, 757, 758, 759, 760, 761, 762, 763, 764, 765, 766, 767, 768, 863, 864, 865, 866, 867, 868, 904, 905, 906, 907, 942, 943, 944, 945, 961, 974, 975, 976.

Of these, 0 retain an earlier actual inspection through verified exact raster identity; the other 166 have direct observations for this PDF hash.

Required pages without a current recorded view: none.

Linked visible marks: 6521 / expected 6521. Missing expected IDs: 0; linked suppressed IDs: 0.

Low-fill observations:

- Physical 3: The short contents continuation holds chapters V and VI plus scan index, credits and notices; its low fill is a structural contents ending and the entries remain clearly spaced.
- Physical 46: This is the intentional short end of chapter IV.1: final prose and two group identities finish before the following chapter starts on a new page.
- Physical 976: Opened contact and full page explicitly. The Rights and Pages absent or not reproduced headings and their text are complete and legible. The notice identifies 72/070 and 74/012 and the supplied exclusion date. The large remaining blank area is intentional closing matter, not a missing-content or accidental pagination defect.

Observed defects in this measured state:

- Physical 13: The enlarged upper-left drawing ROOT_DETAIL_0013_TOP.png confirms a thick diagonal crossing the second literal 0≤i≤4 label, through its final inequality sign and 4. The underlying label and ray must be retained while their presentation is separated. The following equation column otherwise fits.
- Physical 92: Enlarged ROOT_DETAIL_0092.png confirms that the downward edge in the first unstruck lower polyhedron of69/007 passes through the literal s label. Repair only that presentation. The next lower drawing and upper canceled-pairs sketch have explicit supplied cancellation strokes, confirmed in source comments, and must remain untouched.
- Physical 97: Source69/014 small polyhedron: thin edges cross the complete alpha4, beta4 and gamma4 annotations; enlarged ROOT_DETAIL_0097 confirms the collisions. Canceled upper sketch and crossed lower table are supplied literal strokes and remain unchanged.
- Physical 131: Source69/082 enlarged labeled polygon: upper-left literal2 is crossed by its curve, right literal3 by a bold edge and xi35 subscript by an incident diagonal; adjacent xi34 and xi23 placements require the same finite local inspection. The separate upper unlabeled sketch is retained.
- Physical 133: Source69/085 large three-fan diagram: several complete alpha, gamma and central z-alias annotations intersect rays, and right beta4 equals annotation meets the open vertex circle. Enlarged ROOT_DETAIL_0133 confirms the finite label-position defects; vertex geometry must remain intact.
- Physical 200: Source74/078 enlarged covering network: lower G-to-F opp/2 annotation is crossed by the diagonal from lower trortria toward E. The central G-to-B literal2 also needs finite clearance inspection near its crossing. Preserve arrow endpoints and the existing >=70-percent scale.
- Physical 208: Opened the full page and enlarged the 74/090 diagram. The diagonal He-to-Hsx arrow crosses the literal u in the adjacent vertical arrow label containing 3 and u. The exact enlarged label crop confirms the shaft/glyph collision; reported to the lead agent.
- Physical 209: Opened the full page and enlarged the 74/091 graph. The central vertical arrow from the lower hex_d group toward Car passes through the intervening two-line S3 hex_tror / approximately trgep triaor node label. This concrete collision was reported.
- Physical 259: Opened the full page and enlarged the A2 diagram with five outward rays to o-prime. The rays cross the five nearby primed vertex labels s-prime_0 through s-prime_4, most clearly the vertical ray through s-prime_0. Reported the confirmed collision.
- Physical 265: In the shaded-triangle polygon diagram of source 86/016, the bold polygon edges pass through the sigma_0 label at the lower-right vertex and sigma_2 at the left vertex. The enlarged actual-book detail confirms both crossings; sigma_1 above the triangle is clear.
- Physical 678: The enlarged source 83/201 cube drawings show edge-label collisions: in the upper cube the lower horizontal back edge crosses the interior f-double-prime/a-prime label and the right-face diagonal runs through the f-prime label area; in the lower cube a horizontal back edge crosses the prime of a-prime. The full page and both enlarged cube crops were inspected.
- Physical 696: Opened contact, full page and a 4x diagram detail. Confirmed layout defect in source 73/019: strokes of the tall wireframe cross u3 and its retained uncertain 3, the uncertain suffix after s4, s3 and s7; u0 also sits across a diagonal. These are label/path collisions, not a reading change. The surrounding formulas and coordinate list are otherwise within bounds.
- Physical 768: Opened contact, full page and a 4x detail. Confirmed source 45/066 layout defect: the curved lower Module-to-lambda-ring arrow passes through the final letters of the intervening Module node, and its pi label touches that word. The remaining displayed quadratic/bilinear formulas and lower source marks are readable.

## IV_EN_full

This form has not yet been built; the prescribed preceding-form review remains in progress.

## Evidence and scope

The per-page fill and overflow TSVs, exact PDF/source/mark bindings and runtime scale events are in `quality/`. The preserved first builds are in `baseline/`. Individual PNGs, contact sheets, review plans and timestamped authored findings are in `review/`. Each original reviewer ledger is retained; the consolidated ledger does not invent a viewing from a render. Local layout probes and their exact repair journals are in `evidence/`, `FIXES.tsv` and `records/`.

The source catalogue contains 1,818 Book IV pages, including 148 pages marked first reading. Typesetting does not upgrade that status. The two retained reading flags await a later scan/statement review; `CHECK_EVENTS.tsv` records none for mathematical checking.


## Current accepted form: IV_FR_lecture

Source freeze: SOURCE_FREEZE_020.json. The canonical book is byte-identical to the sealed, accepted review candidate. Earlier reports above remain historical.

Current metrics: `{"pdf_sha256": "651465a0ebdffa325dae2a3fd938c0f5076cb5b5004fca8620f4d4ab30dbe42f", "pages": 968, "source_pages": 1818, "over_2pt": 0, "max_over_pt": 0.04054, "missing_characters": 0, "low_fill_pages": [3, 46, 88, 968], "low_fill_count": 4, "low_fill_share": 0.004132231404958678, "minimum_local_scale": 0.71527582413682, "expected_visible_marks": 6521, "linked_logical_marks": 6521}`.

Required reviewed pages: 259; fresh direct observations: 3; independently verified exact-image carries: 256. The immutable review, standard certificates, before/after measurements and canonical-copy hashes are indexed by records/PUBLICATION_ACCEPTANCES.json. This accepts typesetting only; manuscript readings remain unchecked in this continuation.


## Current accepted form: IV_FR_lecture

Source freeze: SOURCE_FREEZE_021.json. The canonical book is byte-identical to the sealed, accepted review candidate. Earlier reports above remain historical.

Current metrics: `{"pdf_sha256": "e771931c577a34714736fa730f9d4805e2bd2cfaa50abb9dcfc3e952b8fe04a1", "pages": 968, "source_pages": 1818, "over_2pt": 0, "max_over_pt": 0.04054, "missing_characters": 0, "low_fill_pages": [3, 46, 88, 968], "low_fill_count": 4, "low_fill_share": 0.004132231404958678, "minimum_local_scale": 0.71527582413682, "expected_visible_marks": 6521, "linked_logical_marks": 6521}`.

Required reviewed pages: 259; fresh direct observations: 3; independently verified exact-image carries: 256. The immutable review, standard certificates, before/after measurements and canonical-copy hashes are indexed by records/PUBLICATION_ACCEPTANCES.json. This accepts typesetting only; manuscript readings remain unchecked in this continuation.


## Current accepted form: IV_FR_complet

Source freeze: SOURCE_FREEZE_023.json. The canonical book is byte-identical to the sealed, accepted review candidate. Earlier reports above remain historical.

Current metrics: `{"pdf_sha256": "77636346f897b27beb4f1fa3bbac3ad4143fbe3e6d5976d8515bf95c5d68c102", "pages": 1056, "source_pages": 1818, "over_2pt": 0, "max_over_pt": 1.69324, "missing_characters": 0, "low_fill_pages": [3, 38, 45, 51, 97, 1056], "low_fill_count": 6, "low_fill_share": 0.005681818181818182, "minimum_local_scale": 0.70320954700367, "expected_visible_marks": 14276, "linked_logical_marks": 14276}`.

Required reviewed pages: 307; fresh direct observations: 1; independently verified exact-image carries: 306. The immutable review, standard certificates, before/after measurements and canonical-copy hashes are indexed by records/PUBLICATION_ACCEPTANCES.json. This accepts typesetting only; manuscript readings remain unchecked in this continuation.


## Current continuation: Part R accepted for progression — 7 December 2026

The current user prompt and incoming message 011 supersede the older ordering and acceptance prerequisites above. The English full form has now been built once, and all four forms are accepted **as they stand for progression to Part A**. This transition changes no manuscript reading and applies no pending layout repair. It is not final publication acceptance, does not claim either original finish checker prints `complete`, and does not recreate the three PDFs intentionally omitted from the continuation package. The original masters and retained reports of those forms stand until the final rebuild.

### New English full build

The unchanged 1,818 source-page sections from canonical freeze 023 produced a 1,067-page PDF. The supplied builder ran one input-discovery pass and two ordinary production passes, all with exit code 0; reference files settled. The PDF, master, build log, recorder, auxiliary outputs and reports were copied byte-for-byte to `books/IV_EN_full.*` and `books/reports/`. Exact hashes and command/runtime bindings remain in `part_r_resume/build_EN_full/`; the transition and copy manifest is `part_r_resume/PART_R_TRANSITION.json`.

| Measure | Observed value |
| --- | ---: |
| Physical PDF pages | 1,067 |
| Generated source-page sections | 1,818 |
| Logged overfull boxes, all sizes | 57 |
| Logged boxes above 2 pt | 2 |
| Largest excess | 102.13858 pt |
| Missing-character reports | 0 |
| Pages ending above 60% of the physical page | 8 / 1,067 = 0.750% |

The inherited body-content measurement includes drawings and excludes headers, folios and scan-margin metadata. The low-fill physical pages are **3, 38, 51, 279, 562, 744, 818 and 1067**. Their purpose and any necessary repair remain to be decided at the final rebuild; measuring them is not visual inspection. Per-page measurements and every overflow excerpt are retained in `part_r_resume/measurements/IV_EN_full_fill.tsv` and `IV_EN_full_overflows.tsv`.

The builder's overall `ok` remains **false** because 20 newly generated Lua font-cache files were used after the input-discovery manifest was captured. `changed_inputs` is empty: no captured master, page, style, font or runtime input changed. These newly recorded cache inputs must be bound on the final rebuild. The actual failed gate and all three pass logs are retained unchanged; no success flag was substituted. This provenance issue is separate from the two measured layout defects and does not prevent carrying the built form forward under message 011.

### Layout and publication work deferred to the final rebuild

| Location / scope | Open point and required final action |
| --- | --- |
| French and English 75/027 | The inherited `scale=.34,transform shape` reduces picture text below the 70% requirement. The previously tested native-size candidate was not applied. The English arrow label also requires the tested 4 pt upward adjustment to keep “epimorphism” clear of the formula. Apply only as a layout repair and verify the resulting whole-book pages. |
| French and English 83/012 | Two alpha-label nodes remain at 65% and 60%. The previously tested 75% label-scale candidate was not applied. Preserve glyphs, positions and drawing paths, then check the resulting forms. |
| English full 76/036 | The new build reproduces **102.13858 pt** horizontal overflow (master lines 5091–5096; source markers on physical page 69). The prior paragraph-boundary candidate inside the deletion was not applied. Repair at final rebuild and inspect the actual resulting page. |
| English full 83/142 | The new build reports **5.63493 pt** horizontal overflow at master lines 53196–53198. This source occupies physical pages 709–710. Locate the exact box in the final build and repair its local layout. |
| English full low-fill pages | Assess physical pages 3, 38, 51, 279, 562, 744, 818 and 1067 against their chapter/front/back-matter purposes; fix accidental short pages. Pagination may change after the scan decisions. |
| All four final forms | Rebuild from corrected paired pages, measure every overflow and missing character, refresh the fill measurements, inspect every overflow page and the required consecutive chapter-page runs, and satisfy the unchanged finish checkers. |
| English reading final review | The current whole-book layout review remains unfinished. Retain the inherited located faults below as a final verification checklist; earlier repairs in freeze 020 may already have changed their sources, so these historical findings are not asserted to remain visibly present in current pagination. |
| Compile provenance | Bind the warmed font-cache inputs on the final build. Preserve this build's genuine `ok=false` result as history. |

The English reading verification checklist from the retained report comprises physical 13 (literal inequality label crossed), 92 / 69/007 (edge through `s`), 97 / 69/014 (alpha/beta/gamma label collisions), 131 / 69/082 (polygon labels crossed), 133 / 69/085 (fan annotations), 200 / 74/078 (covering-network labels), 208 / 74/090 (arrow through `u`), 209 / 74/091 (arrow through the central two-line label), 259 (five primed vertex labels crossed), 265 / 86/016 (sigma labels crossed), 678 / 83/201 (cube labels crossed), 696 / 73/019 (wireframe labels crossed), and 768 / 45/066 (curved arrow through “Module” and touching its pi label). The full historical descriptions above remain intact. Final review must use the corrected book's actual pagination rather than silently carrying these physical-page numbers as current.

No layout finding is closed by this transition. No image was counted as viewed merely because the PDF was built or measured. Part A now proceeds in the prescribed order, with these presentation matters retained for Part D.

## Part A source freshness for checkpoint 30

After the accepted-as-stand Part R transition, IV-000007 removed only the final-2 doubt in the row-5 table on 69/062, in both languages with equal line counts. Current masters/PDFs are the pre-Part-A forms and require the prescribed final Part D regeneration. No additional Part R rebuild, layout repair or publication acceptance is claimed during reading.

## Local preflight after IV-001900

On 2026-12-09 at 06:34 UTC, the restored generator on 77/050 was compiled in an isolated page trial for each of the four forms, using the accepted proof preambles and styles. All four logs reported zero overfull boxes and zero missing characters. The four rendered pages were inspected individually. Formula (93), its lower coefficient annotation and the checked unread sign all fit and render. Every printed mark had an exact archive-viewer annotation to cote77, scan50, with two distinct linked source marks in each reading form and eight in each full form. These local trials validate the new source display. The four published working proof PDFs retain the frozen through-IV-001686 state documented above.
