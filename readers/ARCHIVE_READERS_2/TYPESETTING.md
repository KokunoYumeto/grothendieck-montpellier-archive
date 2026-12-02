# Typesetting and final PDF verification

Every count below concerns the delivered PDF hash. All 32 editions compiled in two successful LuaLaTeX passes. The log checks cover horizontal and vertical boxes; the allowed excess is at most 2pt. All final PDFs have zero overfull boxes above that limit, zero missing characters, and zero recorded ink beyond the sheet.

## How the evidence was collected

`scripts/audit_books.py` reads actual PDF annotation objects and their scan URIs, source-ID metadata, all page ink bounding boxes, and the final build logs. A quarter-point tolerance allows for MuPDF analytical bounding-box rounding at a sheet edge. Reading-edition text and vector drawing colors were checked for grayscale, with a one-unit tolerance on an 8-bit RGB channel for MuPDF conversion rounding. The three AR142 spans that triggered exact-channel inequality were independently traced to DeviceGray operators in the PDF, as documented in the color-operator evidence report. The source-order and source-hash checks are recorded alongside these results.

A mark can span several annotation rectangles; an inner mark can share a rectangle with its parent. Therefore the report gives both PDF annotation objects and unique expected/covered source marks. The reading denominator excludes source marks inside omitted deletions and nonprinting layout copies. Every scan entry, including each omission notice, has a scan link.

Every source span with a local repair, including its continuation and apparatus pages, was rendered, along with front matter, five spread samples, end tables, and omission notices. The per-edition lists use physical PDF page numbers, starting at 1 for the title; these differ from the printed page counter and archive scan number. Rendering is not counted as looking: the review ledgers record actual image views. Where a late local repair rebuilt AR10, byte-identical rendered images of previously viewed pages are separately identified; every changed selected page received a new image review.

## Before and after

“Initial” refers to the first saved build log, retained under `logs/*.initial.log`. A partial or failed initial log contains only the problems reached before compilation stopped, so its counts are lower bounds rather than a complete inventory. “Late baseline” is the snapshot in `reports/FINAL_REBUILD_BASELINE_LOGS.json`; the completed AR12 English full baseline with four further overflows is retained separately in `AR12_EN_FINAL_REPAIRS_BASELINE.json`. Intermediate historical reports are not final acceptance evidence.

| Edition | Initial build | Initial >2pt | Initial missing | Late baseline >2pt | Final >2pt | Final missing | Physical pages |
|---|---|---:|---:|---:|---:|---:|---:|
| AR10_EN_full | complete | 2 | 0 | 2 | 0 | 0 | 595 |
| AR10_EN_reading | complete | 0 | 0 | 0 | 0 | 0 | 208 |
| AR10_FR_complet | complete | 12 | 0 | 1 | 0 | 0 | 596 |
| AR10_FR_lecture | complete | 0 | 0 | 0 | 0 | 0 | 208 |
| AR12_EN_full | partial/failed | 0 | 0 | 4 (completed later baseline) | 0 | 0 | 393 |
| AR12_EN_reading | partial/failed | 0 | 0 | 0 (partial) | 0 | 0 | 181 |
| AR12_FR_complet | partial/failed | 4 | 1 | 4 | 0 | 0 | 388 |
| AR12_FR_lecture | complete | 5 | 0 | 0 | 0 | 0 | 180 |
| AR13_EN_full | complete | 0 | 0 | 0 | 0 | 0 | 126 |
| AR13_EN_reading | complete | 0 | 0 | 0 | 0 | 0 | 54 |
| AR13_FR_complet | complete | 0 | 0 | 0 | 0 | 0 | 126 |
| AR13_FR_lecture | complete | 0 | 0 | 0 | 0 | 0 | 53 |
| AR142_EN_full | complete | 1 | 0 | not captured | 0 | 0 | 284 |
| AR142_EN_reading | complete | 0 | 0 | not captured | 0 | 0 | 136 |
| AR142_FR_complet | complete | 0 | 0 | 0 | 0 | 0 | 282 |
| AR142_FR_lecture | complete | 1 | 1 | 0 | 0 | 0 | 134 |
| AR148_EN_full | complete | 2 | 0 | 2 | 0 | 0 | 163 |
| AR148_EN_reading | complete | 2 | 0 | 2 | 0 | 0 | 82 |
| AR148_FR_complet | complete | 3 | 0 | 2 | 0 | 0 | 162 |
| AR148_FR_lecture | complete | 1 | 0 | 2 | 0 | 0 | 82 |
| AR149_EN_full | complete | 1 | 0 | 0 | 0 | 0 | 254 |
| AR149_EN_reading | complete | 0 | 0 | 0 | 0 | 0 | 144 |
| AR149_FR_complet | complete | 0 | 0 | 0 | 0 | 0 | 254 |
| AR149_FR_lecture | complete | 1 | 0 | 0 | 0 | 0 | 144 |
| AR156-3_EN_full | complete | 0 | 0 | 0 | 0 | 0 | 117 |
| AR156-3_EN_reading | complete | 0 | 0 | 0 | 0 | 0 | 47 |
| AR156-3_FR_complet | complete | 0 | 0 | 0 | 0 | 0 | 117 |
| AR156-3_FR_lecture | complete | 0 | 0 | 0 | 0 | 0 | 47 |
| AR156-45_EN_full | complete | 4 | 0 | 1 | 0 | 0 | 433 |
| AR156-45_EN_reading | complete | 0 | 0 | 0 | 0 | 0 | 148 |
| AR156-45_FR_complet | complete | 5 | 0 | 1 | 0 | 0 | 434 |
| AR156-45_FR_lecture | complete | 1 | 0 | 0 | 0 | 0 | 147 |

A later complete audit also found a 3.57381pt English AR142 scan056 array overflow and an off-sheet handwritten leader on French AR10 scan060. These intermediate failures are retained in `reports/BOOK_AUDIT_FINAL_READY3.json` and the dedicated repair/probe records. The array received a local row break; the complete inserted clause and its original leader were kept together. The final full-document checks and fresh views of the affected source spans confirm both repairs. These later failures are additional to the initial/late snapshot counts in the table.

## Links and visual coverage

| Edition | Scan entries | Expected marks | Covered marks | PDF annotations | Verified selected/extra pages |
|---|---:|---:|---:|---:|---:|
| AR10_EN_full | 187 | 3102 | 3102 | 10845 | 74 |
| AR10_EN_reading | 187 | 1831 | 1831 | 1845 | 35 |
| AR10_FR_complet | 187 | 3102 | 3102 | 10828 | 75 |
| AR10_FR_lecture | 187 | 1831 | 1831 | 1839 | 35 |
| AR12_EN_full | 163 | 2014 | 2014 | 7013 | 83 |
| AR12_EN_reading | 163 | 1117 | 1117 | 1127 | 47 |
| AR12_FR_complet | 163 | 2014 | 2014 | 6994 | 84 |
| AR12_FR_lecture | 163 | 1117 | 1117 | 1124 | 49 |
| AR13_EN_full | 44 | 706 | 706 | 2488 | 21 |
| AR13_EN_reading | 44 | 410 | 410 | 410 | 18 |
| AR13_FR_complet | 44 | 706 | 706 | 2478 | 21 |
| AR13_FR_lecture | 44 | 410 | 410 | 410 | 17 |
| AR142_EN_full | 116 | 1462 | 1462 | 4791 | 30 |
| AR142_EN_reading | 116 | 922 | 922 | 946 | 22 |
| AR142_FR_complet | 116 | 1462 | 1462 | 4796 | 26 |
| AR142_FR_lecture | 116 | 922 | 922 | 952 | 21 |
| AR148_EN_full | 58 | 795 | 795 | 2626 | 50 |
| AR148_EN_reading | 58 | 526 | 526 | 536 | 28 |
| AR148_FR_complet | 58 | 795 | 795 | 2636 | 50 |
| AR148_FR_lecture | 58 | 526 | 526 | 534 | 28 |
| AR149_EN_full | 135 | 1340 | 1340 | 4316 | 21 |
| AR149_EN_reading | 135 | 931 | 931 | 945 | 18 |
| AR149_FR_complet | 135 | 1340 | 1340 | 4301 | 21 |
| AR149_FR_lecture | 135 | 931 | 931 | 945 | 18 |
| AR156-3_EN_full | 40 | 680 | 680 | 2335 | 25 |
| AR156-3_EN_reading | 40 | 359 | 359 | 360 | 18 |
| AR156-3_FR_complet | 40 | 680 | 680 | 2333 | 17 |
| AR156-3_FR_lecture | 40 | 359 | 359 | 359 | 15 |
| AR156-45_EN_full | 135 | 2674 | 2674 | 9328 | 48 |
| AR156-45_EN_reading | 135 | 1452 | 1452 | 1463 | 26 |
| AR156-45_FR_complet | 135 | 2674 | 2674 | 9303 | 48 |
| AR156-45_FR_lecture | 135 | 1452 | 1452 | 1463 | 26 |

The scan-entry columns repeat the same supplied pages in four forms. Across book groups there are 878 distinct supplied scan entries: 864 transcribed content entries and 14 linked omission notices for other-author or administrative printed sheets.

## Local repairs and page sizes

Repairs are recorded with exact match strings and reasons in `scripts/typesetting_patches.json`, with sheet changes in `page_layouts.json` and scoped wrappers in `local_wrappers.json`. They are applied only to generated book sources; the supplied French and aligned English page files keep their source text and line structure. Changes include valid TeX mode/group boundaries, local display breaks, diagram spacing, restored explicit path endpoints, short label moves, and long marginal notes moved into labeled text blocks. Raw cancellation graphics attached only to deleted content are full-only variants with bilingual matching IDs and apparatus descriptions.

No blanket book scaling was applied. The additional local font reductions are from 11pt to 10pt (about 91%); source-specified drawing scales remain as transcribed. AR148 scan031 uses a 594×450mm landscape foldout for its first large diagram; AR148 scans027 and043 use A3 portrait sheets (scan043 only for the first diagram). AR10 scan087 and AR12 scan106 use A4 landscape; the long displays on AR10 scan194 and AR12 scan120 occupy local A4 landscape sheets. The PDFs therefore intentionally contain mixed sheet sizes.

## Per-edition page evidence

### AR10_EN_full

PDF SHA-256: `15d8cbc64e20410c9a3f24181a3e8923db10e94c7a9f24dee02ce560a0d0dc76`.

Two-pass receipt: `reports/compile_receipts/AR10_EN_full_2026-12-02T140505.980427_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_root.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 20, 21, 22, 23, 32, 33, 34, 53, 79, 80, 81, 82, 111, 145, 146, 147, 148, 150, 151, 152, 153, 216, 231, 232, 233, 234, 235, 261, 262, 263, 264, 270, 271, 272, 273, 292, 293, 294, 303, 304, 305, 306, 307, 308, 309, 310, 321, 426, 452, 453, 454, 455, 456, 532, 560, 561, 562, 576, 577, 578, 579, 580, 581, 590, 591, 592, 594, 595.

Pages actually viewed from this final PDF: 261.

Additional full-size views within that set: 261.

Final rendered pages byte-identical to previously viewed images: 1, 2, 3, 4, 5, 6, 20, 21, 22, 23, 32, 33, 34, 53, 79, 80, 81, 82, 111, 145, 146, 147, 148, 150, 151, 152, 153, 216, 231, 232, 233, 234, 235, 262, 263, 264, 270, 271, 272, 273, 292, 293, 294, 303, 304, 305, 306, 307, 308, 309, 310, 321, 426, 452, 453, 454, 455, 456, 532, 560, 561, 562, 576, 577, 578, 579, 580, 581, 590, 591, 592, 594, 595. Their prior PDF hash, image paths, and matching SHA-256 values are recorded in the root visual ledger.

Final log: 1 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 3102/3102 expected marks covered in 10845 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR10_EN_reading

PDF SHA-256: `31ee585befd1d6f4402d589b617bafe97055c941f5173cd618f860ed4987b088`.

Two-pass receipt: `reports/compile_receipts/AR10_EN_reading_2026-12-02T140506.003596_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_root.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 11, 15, 22, 36, 41, 60, 61, 63, 77, 83, 88, 90, 91, 102, 106, 107, 112, 148, 154, 183, 189, 197, 198, 199, 203, 204, 205, 207, 208.

Pages actually viewed from this final PDF: 88.

Additional full-size views within that set: 88.

Final rendered pages byte-identical to previously viewed images: 1, 2, 3, 4, 5, 6, 11, 15, 22, 36, 41, 60, 61, 63, 77, 83, 90, 91, 102, 106, 107, 112, 148, 154, 183, 189, 197, 198, 199, 203, 204, 205, 207, 208. Their prior PDF hash, image paths, and matching SHA-256 values are recorded in the root visual ledger.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 1831/1831 expected marks covered in 1845 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR10_FR_complet

PDF SHA-256: `0f33a500bce3c65caed8e5cfff7de04ab4d8e4242644b66774f5d374e947ae6b`.

Two-pass receipt: `reports/compile_receipts/AR10_FR_complet_2026-12-02T143430.321021_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_root.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 20, 21, 22, 23, 32, 33, 34, 53, 54, 79, 80, 81, 82, 111, 145, 146, 147, 148, 150, 151, 152, 153, 217, 231, 232, 233, 234, 235, 261, 262, 263, 264, 270, 271, 272, 273, 292, 293, 294, 303, 304, 305, 306, 307, 308, 309, 310, 322, 427, 453, 454, 455, 456, 457, 532, 561, 562, 563, 577, 578, 579, 580, 581, 582, 591, 592, 593, 595, 596.

Pages actually viewed from this final PDF: 150, 151, 152, 153, 261.

Additional full-size views within that set: 150, 151, 152, 153, 261.

Final rendered pages byte-identical to previously viewed images: 1, 2, 3, 4, 5, 6, 20, 21, 22, 23, 32, 33, 34, 53, 54, 79, 80, 81, 82, 111, 145, 146, 147, 148, 217, 231, 232, 233, 234, 235, 262, 263, 264, 270, 271, 272, 273, 292, 293, 294, 303, 304, 305, 306, 307, 308, 309, 310, 322, 427, 453, 454, 455, 456, 457, 532, 561, 562, 563, 577, 578, 579, 580, 581, 582, 591, 592, 593, 595, 596. Their prior PDF hash, image paths, and matching SHA-256 values are recorded in the root visual ledger.

Final log: 1 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 3102/3102 expected marks covered in 10828 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR10_FR_lecture

PDF SHA-256: `227515af47ba8db1e6080439a682ebf5260a9ed363d710b6e84d51b6668841d8`.

Two-pass receipt: `reports/compile_receipts/AR10_FR_lecture_2026-12-02T144734.237125_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_root.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 11, 15, 22, 36, 41, 60, 61, 63, 77, 83, 88, 90, 91, 102, 106, 107, 112, 148, 154, 183, 189, 197, 198, 199, 203, 204, 205, 207, 208.

Pages actually viewed from this final PDF: 63, 88.

Additional full-size views within that set: 63, 88.

Final rendered pages byte-identical to previously viewed images: 1, 2, 3, 4, 5, 6, 11, 15, 22, 36, 41, 60, 61, 77, 83, 90, 91, 102, 106, 107, 112, 148, 154, 183, 189, 197, 198, 199, 203, 204, 205, 207, 208. Their prior PDF hash, image paths, and matching SHA-256 values are recorded in the root visual ledger.

Final log: 1 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 1831/1831 expected marks covered in 1839 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR12_EN_full

PDF SHA-256: `dfbd64c46487ddbca8da92f53d43cec12457922f3591818ddb639d2d2e533fad`.

Two-pass receipt: `reports/compile_receipts/AR12_EN_full_2026-12-02T142332.875332_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_root.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 75, 76, 144, 164, 165, 168, 169, 204, 205, 206, 213, 225, 226, 227, 231, 232, 233, 234, 235, 236, 237, 238, 239, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 282, 287, 288, 289, 290, 291, 292, 293, 294, 295, 299, 300, 301, 311, 315, 320, 323, 327, 330, 335, 351, 359, 362, 363, 364, 370, 371, 376, 379, 382, 386, 389, 390, 391, 392, 393.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 75, 76, 144, 164, 165, 168, 169, 204, 205, 206, 213, 225, 226, 227, 231, 232, 233, 234, 235, 236, 237, 238, 239, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 282, 287, 288, 289, 290, 291, 292, 293, 294, 295, 299, 300, 301, 311, 315, 320, 323, 327, 330, 335, 351, 359, 362, 363, 364, 370, 371, 376, 379, 382, 386, 389, 390, 391, 392, 393.

Additional full-size views within that set: 75, 164, 225, 231, 236, 249, 252, 253, 287, 288, 290, 370.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 2014/2014 expected marks covered in 7013 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR12_EN_reading

PDF SHA-256: `9e3888325f659db9c938e0cf1772c359d53e2422204ef44aab5f9189029cd428`.

Two-pass receipt: `reports/compile_receipts/AR12_EN_reading_2026-12-02T135919.603860_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_root.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 37, 68, 79, 81, 97, 98, 105, 106, 109, 110, 111, 113, 114, 115, 116, 124, 127, 128, 129, 130, 132, 135, 137, 139, 141, 143, 145, 147, 159, 160, 162, 166, 169, 171, 173, 175, 177, 178, 179, 180, 181.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 37, 68, 79, 81, 97, 98, 105, 106, 109, 110, 111, 113, 114, 115, 116, 124, 127, 128, 129, 130, 132, 135, 137, 139, 141, 143, 145, 147, 159, 160, 162, 166, 169, 171, 173, 175, 177, 178, 179, 180, 181.

Additional full-size views within that set: 79, 111, 115, 124, 127, 128, 129, 166.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 1117/1117 expected marks covered in 1127 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR12_FR_complet

PDF SHA-256: `99cc768210d18e4016ccc736ff8aabf123e3a4db1e7ca9d6bdb9adf6af0a1f4e`.

Two-pass receipt: `reports/compile_receipts/AR12_FR_complet_2026-12-02T141903.956116_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_motives.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 74, 75, 142, 163, 164, 167, 168, 203, 204, 205, 210, 224, 225, 226, 230, 231, 232, 233, 234, 235, 236, 237, 238, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 278, 285, 286, 287, 288, 289, 290, 291, 295, 296, 297, 307, 311, 315, 318, 322, 325, 330, 346, 354, 357, 358, 359, 365, 366, 371, 374, 377, 381, 384, 385, 386, 387, 388.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 74, 75, 142, 163, 164, 167, 168, 203, 204, 205, 210, 222, 224, 225, 226, 227, 230, 231, 232, 233, 234, 235, 236, 237, 238, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 278, 279, 284, 285, 286, 287, 288, 289, 290, 291, 295, 296, 297, 307, 311, 315, 318, 322, 325, 330, 346, 354, 357, 358, 359, 365, 366, 371, 374, 377, 381, 384, 385, 386, 387, 388.

Additional full-size views within that set: 2, 3, 222, 226, 227, 235, 248, 250, 251, 256, 279, 284, 285, 286, 288, 291, 385, 388.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 2014/2014 expected marks covered in 6994 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR12_FR_lecture

PDF SHA-256: `d7f5c35488475375149d18f2891d399cd10ed29bf4b5ce3acfa40e860a968744`.

Two-pass receipt: `reports/compile_receipts/AR12_FR_lecture_2026-12-02T135919.587342_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_motives.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 37, 67, 79, 81, 97, 98, 105, 106, 109, 110, 111, 113, 114, 115, 116, 127, 128, 129, 131, 134, 136, 138, 140, 142, 144, 146, 158, 159, 161, 165, 168, 170, 172, 174, 176, 177, 178, 179, 180.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 37, 67, 79, 81, 97, 98, 104, 105, 106, 107, 109, 110, 111, 113, 114, 115, 116, 123, 126, 127, 128, 129, 131, 134, 136, 138, 140, 142, 144, 146, 158, 159, 161, 165, 168, 170, 172, 174, 176, 177, 178, 179, 180.

Additional full-size views within that set: 2, 3, 97, 104, 105, 107, 109, 110, 111, 113, 114, 115, 116, 123, 126, 127, 128, 129, 177, 180.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 1117/1117 expected marks covered in 1124 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR13_EN_full

PDF SHA-256: `f676d88f6770e093f4b6925ef700b7d9cf5c5cccdb8e31e5cbd846facbeaa142`.

Two-pass receipt: `reports/compile_receipts/AR13_EN_full_2026-12-02T134557.138567_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_motives.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 27, 48, 70, 91, 105, 106, 107, 111, 112, 124, 125, 126.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 27, 31, 41, 42, 48, 70, 91, 105, 106, 107, 111, 112, 124, 125, 126.

Additional full-size views within that set: 2, 3, 31, 41, 42, 105, 111, 112, 125.

Final log: 1 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 706/706 expected marks covered in 2488 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR13_EN_reading

PDF SHA-256: `b2afd44abb7b98ab00b093c08d533be3b685d047534c3247c3270612c4ffcc98`.

Two-pass receipt: `reports/compile_receipts/AR13_EN_reading_2026-12-02T134634.953067_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_motives.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 14, 23, 31, 39, 46, 47, 48, 52, 53, 54.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 14, 16, 22, 23, 31, 39, 46, 47, 48, 52, 53, 54.

Additional full-size views within that set: 2, 3, 16, 22, 46, 48, 53.

Final log: 1 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 410/410 expected marks covered in 410 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR13_FR_complet

PDF SHA-256: `cc6f41c41071be9a6886dac044f40a5317a2a0ce73daf9ba2424d74899764150`.

Two-pass receipt: `reports/compile_receipts/AR13_FR_complet_2026-12-02T134856.704282_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_motives.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 27, 48, 70, 91, 105, 106, 107, 111, 112, 124, 125, 126.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 27, 31, 41, 42, 48, 70, 91, 105, 106, 107, 111, 112, 124, 125, 126.

Additional full-size views within that set: 2, 3, 31, 41, 42, 105, 111, 125.

Final log: 1 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 706/706 expected marks covered in 2478 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR13_FR_lecture

PDF SHA-256: `1e825acc637edcaad569d5923062fe8c0683866673ca355dc9e3a03c21799960`.

Two-pass receipt: `reports/compile_receipts/AR13_FR_lecture_2026-12-02T134905.153391_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_motives.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 14, 22, 30, 38, 45, 46, 47, 51, 52, 53.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 14, 16, 22, 30, 38, 45, 46, 47, 51, 52, 53.

Additional full-size views within that set: 2, 3, 16, 22, 45, 47, 52.

Final log: 1 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 410/410 expected marks covered in 410 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR142_EN_full

PDF SHA-256: `929567ecf9477683be953941a422947eeff38a35d032a6cad7748132a96aefa4`.

Two-pass receipt: `reports/compile_receipts/AR142_EN_full_2026-12-02T143656.883578_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_topology.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 52, 53, 54, 55, 56, 105, 125, 126, 134, 135, 136, 137, 154, 203, 248, 253, 275, 276, 277, 280, 281, 282, 283, 284.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 52, 53, 54, 55, 56, 105, 125, 126, 134, 135, 136, 137, 154, 203, 248, 253, 275, 276, 277, 280, 281, 282, 283, 284.

Additional full-size views within that set: 52, 53, 54, 55, 56, 125, 126, 134, 135, 136, 137, 154, 253, 275, 276, 277.

Final log: 1 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 1462/1462 expected marks covered in 4791 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR142_EN_reading

PDF SHA-256: `54189ece66847ee3f63be28a5123da7d009d59d9432777240ca7e0bfd70fb28b`.

Two-pass receipt: `reports/compile_receipts/AR142_EN_reading_2026-12-02T144935.563372_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_topology.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 29, 30, 31, 51, 61, 64, 74, 97, 115, 119, 130, 132, 133, 134, 135, 136.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 29, 30, 31, 51, 61, 64, 74, 97, 115, 119, 130, 132, 133, 134, 135, 136.

Additional full-size views within that set: 30, 31, 61, 64, 119, 130.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 922/922 expected marks covered in 946 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR142_FR_complet

PDF SHA-256: `4f4e07545132be485f14f61249edc33520e55d18891d730cdd9a935db75b809e`.

Two-pass receipt: `reports/compile_receipts/AR142_FR_complet_2026-12-02T135905.695760_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_topology.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 52, 53, 54, 55, 56, 104, 125, 126, 153, 202, 247, 251, 273, 274, 275, 278, 279, 280, 281, 282.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 52, 53, 54, 55, 56, 104, 125, 126, 153, 202, 247, 251, 273, 274, 275, 278, 279, 280, 281, 282.

Additional full-size views within that set: 52, 53, 54, 55, 56, 125, 126, 273, 274, 275.

Final log: 1 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 1462/1462 expected marks covered in 4796 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR142_FR_lecture

PDF SHA-256: `7aabcb989b3eff6c21a4c07cdddae1cf130f71ed1a94cacd02a94cf85135b84e`.

Two-pass receipt: `reports/compile_receipts/AR142_FR_lecture_2026-12-02T135905.693566_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_topology.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 28, 30, 31, 51, 59, 73, 95, 113, 118, 128, 130, 131, 132, 133, 134.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 28, 30, 31, 51, 59, 73, 95, 113, 118, 128, 130, 131, 132, 133, 134.

Additional full-size views within that set: 30, 31, 59, 118, 128.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 922/922 expected marks covered in 952 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR148_EN_full

PDF SHA-256: `3f927fd38375c4a53996414373a7b96bcb4eafa6b8cdc25ada438acf48e188e3`.

Two-pass receipt: `reports/compile_receipts/AR148_EN_full_2026-12-02T145229.974941_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_topology.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 34, 44, 45, 46, 47, 50, 51, 52, 53, 54, 55, 57, 58, 59, 60, 61, 71, 72, 73, 74, 83, 84, 85, 86, 87, 89, 117, 145, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 158, 159, 160, 161, 162, 163.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 34, 44, 45, 46, 47, 50, 51, 52, 53, 54, 55, 57, 58, 59, 60, 61, 71, 72, 73, 74, 83, 84, 85, 86, 87, 89, 117, 145, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 158, 159, 160, 161, 162, 163.

Additional full-size views within that set: 44, 45, 46, 47, 51, 52, 53, 54, 55, 57, 58, 59, 60, 61, 71, 72, 73, 74, 83, 84, 85, 86, 87, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 158, 159, 160.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 795/795 expected marks covered in 2626 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR148_EN_reading

PDF SHA-256: `616ef621817a201e57c088723ba266a727e3701f2af8495eafe068c72ee727ac`.

Two-pass receipt: `reports/compile_receipts/AR148_EN_reading_2026-12-02T145229.975109_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_topology.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 19, 29, 32, 33, 34, 35, 37, 38, 41, 45, 47, 48, 49, 59, 72, 75, 76, 77, 79, 80, 81, 82.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 19, 29, 32, 33, 34, 35, 37, 38, 41, 45, 47, 48, 49, 59, 72, 75, 76, 77, 79, 80, 81, 82.

Additional full-size views within that set: 29, 33, 34, 35, 37, 38, 41, 47, 48, 49, 75, 76, 77, 79.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 526/526 expected marks covered in 536 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR148_FR_complet

PDF SHA-256: `83c1d60ac34bd0808a7ad669d52ff1ce581b1b4bf07df0ab466c0321bcd2a4b6`.

Two-pass receipt: `reports/compile_receipts/AR148_FR_complet_2026-12-02T143035.332001_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_topology.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 34, 44, 45, 46, 47, 50, 51, 52, 53, 54, 55, 57, 58, 59, 60, 61, 70, 71, 72, 73, 82, 83, 84, 85, 86, 89, 116, 144, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 157, 158, 159, 160, 161, 162.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 34, 44, 45, 46, 47, 50, 51, 52, 53, 54, 55, 57, 58, 59, 60, 61, 70, 71, 72, 73, 82, 83, 84, 85, 86, 89, 116, 144, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 157, 158, 159, 160, 161, 162.

Additional full-size views within that set: 44, 45, 46, 47, 51, 52, 53, 54, 55, 57, 58, 59, 60, 61, 70, 71, 72, 73, 82, 83, 84, 85, 86, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 157, 158, 159.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 795/795 expected marks covered in 2636 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR148_FR_lecture

PDF SHA-256: `dfb3fd359b3721b52809abfab814742a0b89060bc163a66d180b0eb497b58a9b`.

Two-pass receipt: `reports/compile_receipts/AR148_FR_lecture_2026-12-02T144231.316003_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_topology.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 19, 29, 32, 33, 34, 35, 37, 38, 41, 45, 47, 48, 49, 59, 72, 75, 76, 77, 79, 80, 81, 82.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 19, 29, 32, 33, 34, 35, 37, 38, 41, 45, 47, 48, 49, 59, 72, 75, 76, 77, 79, 80, 81, 82.

Additional full-size views within that set: 29, 33, 34, 35, 37, 38, 41, 47, 48, 49, 75, 76, 77, 79.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 526/526 expected marks covered in 534 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR149_EN_full

PDF SHA-256: `86b2c819f130a990700e555593e97c94db7864d8767108a23dc6974b0c7f9442`.

Two-pass receipt: `reports/compile_receipts/AR149_EN_full_2026-12-02T143035.332657_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_other.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 50, 94, 138, 160, 161, 162, 182, 212, 213, 226, 250, 251, 252, 253, 254.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 50, 94, 138, 160, 161, 162, 182, 212, 213, 226, 250, 251, 252, 253, 254.

Additional full-size views within that set: 2, 3, 160, 161, 162, 212, 213, 251.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 1340/1340 expected marks covered in 4316 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR149_EN_reading

PDF SHA-256: `e920c751ab1ce392ffb4e81ee792abf44f0bda73f93fc6a0d7467eed406e0abb`.

Two-pass receipt: `reports/compile_receipts/AR149_EN_reading_2026-12-02T144328.951105_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_other.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 30, 54, 78, 91, 102, 122, 127, 140, 141, 142, 143, 144.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 30, 54, 78, 91, 102, 122, 127, 140, 141, 142, 143, 144.

Additional full-size views within that set: 2, 3, 78, 91, 122, 140, 141.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 931/931 expected marks covered in 945 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR149_FR_complet

PDF SHA-256: `e8da303fcac54c317aab5be3418573b145fc7fa4851fc464cb657970e6264b47`.

Two-pass receipt: `reports/compile_receipts/AR149_FR_complet_2026-12-02T143429.060318_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_other.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 50, 94, 138, 160, 161, 162, 182, 212, 213, 226, 250, 251, 252, 253, 254.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 50, 94, 138, 160, 161, 162, 182, 212, 213, 226, 250, 251, 252, 253, 254.

Additional full-size views within that set: 2, 3, 160, 161, 162, 212, 213, 251.

Final log: 1 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 1340/1340 expected marks covered in 4301 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR149_FR_lecture

PDF SHA-256: `9f4d23020eecfe31b0129bcdb414bf2b3e63a98a786356f89154e294c6368ec9`.

Two-pass receipt: `reports/compile_receipts/AR149_FR_lecture_2026-12-02T144536.869692_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_other.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 30, 54, 78, 91, 102, 122, 127, 140, 141, 142, 143, 144.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 30, 54, 78, 91, 102, 122, 127, 140, 141, 142, 143, 144.

Additional full-size views within that set: 2, 3, 78, 91, 122, 140, 141.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 931/931 expected marks covered in 945 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR156-3_EN_full

PDF SHA-256: `8077b4f6b90b1b3a831f387f1b5a8eca584ca5e1d65af9578a2e8d0876107944`.

Two-pass receipt: `reports/compile_receipts/AR156-3_EN_full_2026-12-02T135805.552309_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_motives.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 26, 45, 65, 84, 97, 98, 99, 104, 115, 116, 117.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 13, 14, 15, 16, 17, 26, 45, 65, 84, 97, 98, 99, 104, 110, 111, 112, 115, 116, 117.

Additional full-size views within that set: 2, 3, 13, 14, 15, 16, 17, 97, 104, 110, 111, 112, 115, 116.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 680/680 expected marks covered in 2335 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR156-3_EN_reading

PDF SHA-256: `5bd118039a0abad838d565a60cfc494bdc3abc09ba44f9a6cf5733d7d2d8c956`.

Two-pass receipt: `reports/compile_receipts/AR156-3_EN_reading_2026-12-02T135820.179785_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_motives.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 13, 20, 27, 34, 38, 41, 45, 46, 47.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 8, 9, 13, 20, 27, 34, 38, 41, 43, 45, 46, 47.

Additional full-size views within that set: 2, 3, 8, 9, 38, 43, 45, 46.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 359/359 expected marks covered in 360 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR156-3_FR_complet

PDF SHA-256: `05eac00815b7e054d7909f21b322d9b52b5c494b583be1e343d33912f6260681`.

Two-pass receipt: `reports/compile_receipts/AR156-3_FR_complet_2026-12-02T140130.973197_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_other.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 26, 45, 65, 84, 97, 98, 99, 104, 115, 116, 117.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 26, 45, 65, 84, 97, 98, 99, 104, 115, 116, 117.

Additional full-size views within that set: 2, 3, 6, 84, 97, 98, 116.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 680/680 expected marks covered in 2333 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR156-3_FR_lecture

PDF SHA-256: `58d9152b9724a2e5ad32be995b8970eef3b714e8853be712d62e413e23955deb`.

Two-pass receipt: `reports/compile_receipts/AR156-3_FR_lecture_2026-12-02T140228.284668_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_other.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 13, 20, 27, 34, 38, 41, 45, 46, 47.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 13, 20, 27, 34, 38, 41, 45, 46, 47.

Additional full-size views within that set: 2, 3, 6, 34, 38, 46.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 359/359 expected marks covered in 359 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR156-45_EN_full

PDF SHA-256: `49ae3c9f3ebc1336b84b373c09126ecf197e46da33805413827d02f6a1f8b0ce`.

Two-pass receipt: `reports/compile_receipts/AR156-45_EN_full_2026-12-02T132930.964855_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_other.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 82, 94, 95, 96, 97, 98, 158, 175, 176, 177, 234, 285, 286, 287, 311, 348, 349, 350, 351, 352, 353, 354, 355, 366, 367, 368, 387, 408, 409, 414, 415, 428, 429, 430, 431, 432, 433.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 82, 94, 95, 96, 97, 98, 158, 175, 176, 177, 234, 285, 286, 287, 311, 348, 349, 350, 351, 352, 353, 354, 355, 366, 367, 368, 387, 408, 409, 414, 415, 428, 429, 430, 431, 432, 433.

Additional full-size views within that set: 2, 3, 6, 9, 94, 97, 175, 285, 311, 348, 352, 366, 367, 387, 408, 414, 428, 430, 432, 433.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 2674/2674 expected marks covered in 9328 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR156-45_EN_reading

PDF SHA-256: `99e7563b428925715843694c895bea5edd239a57eb9bedfb1f248729ebdec28c`.

Two-pass receipt: `reports/compile_receipts/AR156-45_EN_reading_2026-12-02T140249.858508_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_other.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 7, 31, 38, 56, 64, 81, 98, 105, 118, 119, 124, 125, 130, 137, 139, 144, 145, 146, 147, 148.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 7, 31, 38, 56, 64, 81, 98, 105, 118, 119, 124, 125, 130, 137, 139, 144, 145, 146, 147, 148.

Additional full-size views within that set: 2, 3, 6, 7, 38, 64, 98, 118, 119, 124, 125, 130, 137, 139, 144, 147, 148.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 1452/1452 expected marks covered in 1463 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR156-45_FR_complet

PDF SHA-256: `2b4d2670cb298b7a7501d8c212b8e4c2cec136395f6f4b8698c99033b6d20002`.

Two-pass receipt: `reports/compile_receipts/AR156-45_FR_complet_2026-12-02T132930.965275_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_other.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 82, 94, 95, 96, 97, 98, 159, 175, 176, 177, 235, 286, 287, 288, 311, 349, 350, 351, 352, 353, 354, 355, 356, 367, 368, 369, 388, 409, 410, 415, 416, 429, 430, 431, 432, 433, 434.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 82, 94, 95, 96, 97, 98, 159, 175, 176, 177, 235, 286, 287, 288, 311, 349, 350, 351, 352, 353, 354, 355, 356, 367, 368, 369, 388, 409, 410, 415, 416, 429, 430, 431, 432, 433, 434.

Additional full-size views within that set: 2, 3, 6, 9, 94, 97, 175, 286, 311, 349, 353, 367, 368, 388, 409, 415, 429, 431, 433, 434.

Final log: 1 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 2674/2674 expected marks covered in 9303 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

### AR156-45_FR_lecture

PDF SHA-256: `bcbc277af22341626e569ac8db755b8e6f7cded1e665655e8f731ebc2ab55921`.

Two-pass receipt: `reports/compile_receipts/AR156-45_FR_lecture_2026-12-02T140354.672448_0000.json`. Visual ledger: `reports/VISUAL_REVIEW_FINAL_other.json`.

Rendered plan pages: 1, 2, 3, 4, 5, 6, 7, 31, 38, 55, 63, 80, 97, 105, 117, 118, 123, 124, 129, 136, 138, 143, 144, 145, 146, 147.

Pages actually viewed from this final PDF: 1, 2, 3, 4, 5, 6, 7, 31, 38, 55, 63, 80, 97, 105, 117, 118, 123, 124, 129, 136, 138, 143, 144, 145, 146, 147.

Additional full-size views within that set: 2, 3, 6, 7, 38, 63, 97, 117, 118, 123, 124, 129, 136, 138, 143, 146, 147.

Final log: 0 total overfull diagnostics (all at most 2pt), zero missing characters. Source links: 1452/1452 expected marks covered in 1463 actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.

## Limits of this check

This is a transcription/translation and typesetting verification, not a new reading of the manuscripts or a proof of every mathematical statement. The scans were not fetched or reread. Suspected readings remain unchanged in the books and are listed for the next scan pass. Mathematical check events are limited to the actual local checks described in `CHECK_EVENTS.tsv`. A visual sample can establish the inspected layouts; full-document log, annotation and sheet-boundary checks provide the separate automated coverage.
