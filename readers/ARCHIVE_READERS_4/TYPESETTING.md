# Typesetting and PDF verification

Final build: 2 December 2026. All 36 forms are compiled, totaling 2,404 physical PDF pages. Audit state: **0 errors; 0 boundary-review notes**. Every final PDF has a complete build log, no overfull box greater than 2 pt, no missing character, and no text or vector bounds outside the sheet within the 0.5 pt coordinate tolerance used by the audit.

## Log counts before and after

“Before” is the first retained complete successful build (`logs/<name>.baseline.log`), before the subsequent layout repairs. It is not necessarily the earliest attempted build. `logs/<name>.initial.log` preserves the first attempt, which may have stopped before the end; all three histories are quantified in `qa/BUILD_COMPARISON.tsv`. “After” is the final two-pass build. Counts include horizontal and vertical overfull boxes. Small positive residuals up to 2 pt are permitted by the specification; no warning is hidden by a nonzero `hfuzz` or `vfuzz`.

| PDF | Before: all / >2 pt | Before max pt | After: all / >2 pt | After max pt | Missing glyphs after |
| --- | --- | --- | --- | --- | --- |
| AR-EGA-PLANS_FR_lecture | 2 / 1 | 70.34761 | 0 / 0 | 0.00000 | 0 |
| AR-EGA-PLANS_FR_complet | 4 / 2 | 143.33775 | 0 / 0 | 0.00000 | 0 |
| AR-EGA-PLANS_EN_reading | 2 / 1 | 70.34761 | 0 / 0 | 0.00000 | 0 |
| AR-EGA-PLANS_EN_full | 5 / 3 | 143.33775 | 0 / 0 | 0.00000 | 0 |
| AR36_FR_lecture | 15 / 14 | 19.80275 | 2 / 0 | 0.02255 | 0 |
| AR36_FR_complet | 8 / 7 | 287.02742 | 2 / 0 | 0.02255 | 0 |
| AR36_EN_reading | 17 / 16 | 19.80275 | 2 / 0 | 0.02255 | 0 |
| AR36_EN_full | 7 / 6 | 287.66696 | 2 / 0 | 0.02255 | 0 |
| AR53_FR_lecture | 1 / 0 | 0.03560 | 1 / 0 | 0.03560 | 0 |
| AR53_FR_complet | 2 / 1 | 66.15823 | 1 / 0 | 0.01814 | 0 |
| AR53_EN_reading | 1 / 0 | 0.03560 | 1 / 0 | 0.03560 | 0 |
| AR53_EN_full | 3 / 2 | 66.15823 | 1 / 0 | 0.01814 | 0 |
| AR71_FR_lecture | 2 / 0 | 0.03183 | 2 / 0 | 0.03183 | 0 |
| AR71_FR_complet | 4 / 1 | 2.43333 | 3 / 0 | 0.03183 | 0 |
| AR71_EN_reading | 2 / 0 | 0.03183 | 2 / 0 | 0.03183 | 0 |
| AR71_EN_full | 5 / 2 | 12.55046 | 3 / 0 | 0.03183 | 0 |
| AR75_FR_lecture | 2 / 1 | 88.14052 | 1 / 0 | 0.01135 | 0 |
| AR75_FR_complet | 1 / 0 | 0.03128 | 1 / 0 | 0.03128 | 0 |
| AR75_EN_reading | 2 / 1 | 75.45631 | 1 / 0 | 0.02359 | 0 |
| AR75_EN_full | 4 / 3 | 66.20259 | 1 / 0 | 0.00760 | 0 |
| AR104_FR_lecture | 1 / 0 | 0.03873 | 1 / 0 | 0.03873 | 0 |
| AR104_FR_complet | 1 / 0 | 0.01300 | 1 / 0 | 0.01300 | 0 |
| AR104_EN_reading | 1 / 0 | 0.00433 | 1 / 0 | 0.00433 | 0 |
| AR104_EN_full | 1 / 0 | 0.02333 | 1 / 0 | 0.02333 | 0 |
| AR141_FR_lecture | 0 / 0 | 0.00000 | 0 / 0 | 0.00000 | 0 |
| AR141_FR_complet | 1 / 1 | 40.25693 | 0 / 0 | 0.00000 | 0 |
| AR141_EN_reading | 0 / 0 | 0.00000 | 0 / 0 | 0.00000 | 0 |
| AR141_EN_full | 2 / 2 | 60.47125 | 0 / 0 | 0.00000 | 0 |
| AR39_FR_lecture | 0 / 0 | 0.00000 | 0 / 0 | 0.00000 | 0 |
| AR39_FR_complet | 0 / 0 | 0.00000 | 0 / 0 | 0.00000 | 0 |
| AR39_EN_reading | 0 / 0 | 0.00000 | 0 / 0 | 0.00000 | 0 |
| AR39_EN_full | 0 / 0 | 0.00000 | 0 / 0 | 0.00000 | 0 |
| AR151_FR_lecture | 1 / 1 | 57.33449 | 0 / 0 | 0.00000 | 0 |
| AR151_FR_complet | 1 / 1 | 16.65872 | 0 / 0 | 0.00000 | 0 |
| AR151_EN_reading | 1 / 1 | 57.33449 | 0 / 0 | 0.00000 | 0 |
| AR151_EN_full | 0 / 0 | 0.00000 | 0 / 0 | 0.00000 | 0 |

Discarded margin-note measurement boxes are excluded from the Lua warning callback; real typeset boxes remain audited. A long or wide margin note is set in the body with a label. A note originating inside a mathematical or boxed context has a reference at its origin and is flushed after the enclosing display, where paragraph text can be set safely. This does not omit its text.

## Source marks and actual PDF links

There are 12,012 instantiated source markers and 12,320 named PDF link rectangles. One source mark may wrap across lines, and nested marked material may share a rectangle; rectangle totals therefore need not equal mark totals. Every scan number links to its exact supplied viewer URL. The audit checks annotation URIs and `/NM` source-marker names against the Lua shipout trace rather than inferring links from visible text.

| PDF | Physical pages | Linked / expected scans | Markers | Linked markers | Rectangles | Unlinked |
| --- | --- | --- | --- | --- | --- | --- |
| AR-EGA-PLANS_FR_lecture | 24 | 15/15 | 98 | 98 | 99 | 0 |
| AR-EGA-PLANS_FR_complet | 57 | 15/15 | 174 | 174 | 180 | 0 |
| AR-EGA-PLANS_EN_reading | 24 | 15/15 | 98 | 98 | 99 | 0 |
| AR-EGA-PLANS_EN_full | 57 | 15/15 | 174 | 174 | 179 | 0 |
| AR36_FR_lecture | 100 | 82/82 | 669 | 669 | 677 | 0 |
| AR36_FR_complet | 249 | 82/82 | 1163 | 1163 | 1198 | 0 |
| AR36_EN_reading | 100 | 82/82 | 669 | 669 | 676 | 0 |
| AR36_EN_full | 250 | 82/82 | 1163 | 1163 | 1199 | 0 |
| AR53_FR_lecture | 41 | 32/32 | 405 | 405 | 408 | 0 |
| AR53_FR_complet | 134 | 32/32 | 767 | 767 | 801 | 0 |
| AR53_EN_reading | 41 | 32/32 | 405 | 405 | 410 | 0 |
| AR53_EN_full | 136 | 32/32 | 767 | 767 | 817 | 0 |
| AR71_FR_lecture | 18 | 10/10 | 74 | 74 | 75 | 0 |
| AR71_FR_complet | 40 | 10/10 | 170 | 170 | 175 | 0 |
| AR71_EN_reading | 18 | 10/10 | 74 | 74 | 75 | 0 |
| AR71_EN_full | 40 | 10/10 | 170 | 170 | 174 | 0 |
| AR75_FR_lecture | 39 | 30/30 | 256 | 256 | 257 | 0 |
| AR75_FR_complet | 83 | 30/30 | 412 | 412 | 422 | 0 |
| AR75_EN_reading | 39 | 30/30 | 256 | 256 | 256 | 0 |
| AR75_EN_full | 85 | 30/30 | 412 | 412 | 423 | 0 |
| AR104_FR_lecture | 28 | 16/16 | 142 | 142 | 145 | 0 |
| AR104_FR_complet | 54 | 16/16 | 235 | 235 | 243 | 0 |
| AR104_EN_reading | 28 | 16/16 | 142 | 142 | 146 | 0 |
| AR104_EN_full | 54 | 16/16 | 235 | 235 | 244 | 0 |
| AR141_FR_lecture | 21 | 11/11 | 82 | 82 | 83 | 0 |
| AR141_FR_complet | 30 | 11/11 | 102 | 102 | 103 | 0 |
| AR141_EN_reading | 21 | 11/11 | 82 | 82 | 83 | 0 |
| AR141_EN_full | 30 | 11/11 | 102 | 102 | 102 | 0 |
| AR39_FR_lecture | 24 | 16/16 | 48 | 48 | 50 | 0 |
| AR39_FR_complet | 48 | 16/16 | 151 | 151 | 156 | 0 |
| AR39_EN_reading | 24 | 16/16 | 48 | 48 | 50 | 0 |
| AR39_EN_full | 48 | 16/16 | 151 | 151 | 155 | 0 |
| AR151_FR_lecture | 78 | 63/63 | 415 | 415 | 417 | 0 |
| AR151_FR_complet | 131 | 63/63 | 643 | 643 | 664 | 0 |
| AR151_EN_reading | 78 | 63/63 | 415 | 415 | 418 | 0 |
| AR151_EN_full | 132 | 63/63 | 643 | 643 | 661 | 0 |

Source-level inventory and comparison files are in `records/*_marks.tsv`, `qa/SOURCE_MARK_COUNTS.tsv`, `qa/LINK_AUDIT.tsv`, and `qa/source_mark_audit/`. The independent source-to-master-to-actual-PDF audit reconciles all 12,012 live source-ID instances and records 3,256 justified reading suppressions. `PDF_NM_URI_AUDIT.tsv` validates each annotation against its own source page's exact URL; `PDF_MARK_LINK_COUNTS.tsv` reconciles per-marker rectangles and physical pages, including shared coverage for nested marks. `MARK_AUDIT_DIFFERENCES.tsv` has no data rows. The full form preserves source doubts and illegible places. The reading form suppresses marks wholly inside deleted/canceled material or unchosen alternatives; a first alternative with no remaining ink produces no phantom link. These are edition choices, not missing PDF links. Semantic reorders between languages are listed in `records/mark_reorders.json`.

## Actual visual inspection

407 distinct physical PDF pages are recorded as inspected across the 36 forms. The selection covers the source regions repaired for overflow, explicit graphical cancellations, wide or crowded diagrams, and samples spread through every book. Rendered-only pages are not counted as inspections. Contact sheets provide a spread review; critical diagrams are also inspected in individual images. The rows below list physical PDF page numbers, not printed folios or archive scan numbers.

| PDF | Rendered | Inspected | Physical pages actually inspected |
| --- | --- | --- | --- |
| AR-EGA-PLANS_EN_full | 4 | 4 | 7, 8, 32, 51 |
| AR-EGA-PLANS_EN_reading | 9 | 9 | 1, 3, 4, 7, 8, 14, 21, 23, 24 |
| AR-EGA-PLANS_FR_complet | 9 | 9 | 1, 3, 4, 7, 8, 32, 51, 56, 57 |
| AR-EGA-PLANS_FR_lecture | 4 | 4 | 7, 8, 14, 21 |
| AR104_EN_full | 9 | 9 | 1, 7, 19, 20, 27, 28, 40, 51, 54 |
| AR104_EN_reading | 7 | 7 | 1, 7, 14, 15, 21, 26, 28 |
| AR104_FR_complet | 9 | 9 | 1, 7, 19, 20, 27, 28, 40, 51, 54 |
| AR104_FR_lecture | 7 | 7 | 1, 7, 14, 15, 21, 26, 28 |
| AR141_EN_full | 9 | 9 | 7, 11, 16, 17, 18, 27, 28, 29, 30 |
| AR141_EN_reading | 7 | 7 | 7, 10, 14, 15, 19, 20, 21 |
| AR141_FR_complet | 9 | 9 | 7, 11, 16, 17, 18, 27, 28, 29, 30 |
| AR141_FR_lecture | 7 | 7 | 7, 10, 14, 15, 19, 20, 21 |
| AR151_EN_full | 20 | 20 | 7, 15, 16, 17, 18, 28, 29, 30, 31, 32, 33, 34, 35, 54, 90, 128, 129, 130, 131, 132 |
| AR151_EN_reading | 12 | 12 | 7, 12, 19, 20, 21, 22, 33, 54, 75, 76, 77, 78 |
| AR151_FR_complet | 21 | 21 | 1, 7, 15, 16, 17, 18, 28, 29, 30, 31, 32, 33, 34, 35, 54, 90, 127, 128, 129, 130, 131 |
| AR151_FR_lecture | 12 | 12 | 7, 12, 19, 20, 21, 22, 33, 54, 75, 76, 77, 78 |
| AR36_EN_full | 26 | 26 | 7, 8, 11, 12, 14, 15, 64, 100, 112, 116, 121, 129, 142, 143, 156, 159, 160, 163, 170, 199, 200, 201, 232, 241, 242, 247 |
| AR36_EN_reading | 28 | 28 | 1, 3, 4, 7, 8, 10, 11, 12, 13, 26, 37, 41, 43, 45, 49, 55, 60, 61, 62, 63, 66, 78, 79, 90, 95, 97, 99, 100 |
| AR36_FR_complet | 30 | 30 | 1, 3, 4, 7, 8, 11, 12, 14, 15, 64, 99, 111, 115, 120, 128, 141, 142, 155, 158, 159, 162, 169, 198, 199, 200, 231, 240, 246, 248, 249 |
| AR36_FR_lecture | 23 | 23 | 7, 8, 10, 11, 12, 13, 26, 37, 41, 43, 45, 49, 55, 60, 61, 62, 63, 66, 78, 79, 90, 95, 97 |
| AR39_EN_full | 9 | 9 | 2, 7, 8, 19, 33, 45, 46, 47, 48 |
| AR39_EN_reading | 6 | 6 | 7, 12, 17, 22, 23, 24 |
| AR39_FR_complet | 7 | 7 | 7, 19, 33, 45, 46, 47, 48 |
| AR39_FR_lecture | 6 | 6 | 7, 12, 17, 22, 23, 24 |
| AR53_EN_full | 15 | 15 | 1, 7, 23, 27, 58, 68, 69, 73, 90, 93, 100, 127, 128, 133, 136 |
| AR53_EN_reading | 12 | 12 | 1, 7, 10, 11, 20, 21, 27, 28, 36, 37, 39, 41 |
| AR53_FR_complet | 13 | 13 | 1, 7, 8, 22, 67, 68, 72, 92, 99, 125, 126, 131, 134 |
| AR53_FR_lecture | 10 | 10 | 1, 7, 10, 20, 21, 28, 36, 37, 39, 41 |
| AR71_EN_full | 10 | 10 | 1, 7, 9, 11, 18, 20, 21, 26, 37, 40 |
| AR71_EN_reading | 7 | 7 | 1, 7, 8, 9, 10, 16, 18 |
| AR71_FR_complet | 9 | 9 | 1, 7, 9, 11, 20, 21, 26, 37, 40 |
| AR71_FR_lecture | 7 | 7 | 1, 7, 8, 9, 10, 16, 18 |
| AR75_EN_full | 10 | 10 | 1, 7, 29, 30, 42, 43, 46, 75, 82, 85 |
| AR75_EN_reading | 8 | 8 | 1, 7, 19, 20, 21, 33, 37, 39 |
| AR75_FR_complet | 8 | 8 | 1, 7, 41, 42, 45, 73, 80, 83 |
| AR75_FR_lecture | 8 | 8 | 1, 7, 19, 20, 21, 33, 37, 39 |

Inspection source manifests: `qa/ega_sga/RENDER_MANIFEST.tsv`, `qa/groups_stacks/RENDERED_PAGES.tsv`, `review/groups_stacks/VISUAL_REVIEW.tsv`, `qa/topos_formal/RENDERED_PAGES.tsv`, `qa/root/INSPECTED_PAGES.tsv`. Reviewer visual reports explain findings and repairs. For the topos/formal-books group, final render hashes are in `qa/topos_formal/RENDER_SIGNOFF_HASHES.tsv`, with the prior checkpoint comparison retained and explained in `HISTORY_NOTE.md`; the four pages affected by the final enlargement of the qualifier in 151_scan007 were individually reinspected after that change.

The inspection checks readability, spacing, clipping, apparatus flow, source labels and retained drawing content on the listed pages. It is not a new scan transcription or a proof check, and does not claim that every physical PDF page was visually inspected.

## Size, local repairs and margins

The normal sheet is A4, with an 11 pt body and sufficient room for small scan and folio labels. Wide items were repaired at their source location using spacing changes, mathematical line breaks, label relocation, stacked content and local foldouts. The notation tables in 26_scan009 and a wide cote 36 diagram use A3 landscape sheets (1190.551 by 841.890 PDF points), retaining large diagrams at readable size. Exact non-A4 dimensions and physical pages are listed in `qa/NON_A4_PAGES.tsv`.

Every executed source `resizebox` records its natural width, target width and actual factor in `*.scales.tsv`; the merged table is `qa/SCALE_SUMMARY.tsv`. The minimum measured resize factor is **0.80827**, above the required 0.70 floor. Source-local diagram coordinate adjustments are reported separately because changing node separation does not reduce node fonts. For example, the broad relation diagram in 151_scan007 changes its horizontal unit from 0.8 cm to 0.65 cm (factor 0.8125), preserving node fonts. The source's 0.34 transform-shape factor in 75_scan027 was changed to 1.0; a too-small resized note in 104_scan006 was moved into readable body text. The originally tiny parenthetical diagram qualifier in 151_scan007 was enlarged locally to footnote size and repositioned for readability. The cote 36 wide-box helper rejects a resize below 0.70.

No whole-book scaling is used. Ordinary mathematical subscripts/superscripts retain their semantic TeX sizes. Exact local repairs, including the source text before and after each layout change, are in `records/*_source_repairs.tsv` and `scripts/layout_plugins/`. These transformations do not overwrite the source French or line-aligned English page files.

## Reproducibility and scope

`scripts/audit_package.py` verifies inventory, line counts, original manifest hashes, master coverage/order, bilingual source IDs, final logs, PDF annotation links, and actual text/vector coordinates. The coordinate test uses unrotated crop-box dimensions even for rotated pages. `scripts/write_documentation.py` derives these tables from the saved evidence. The final package manifest supplies sizes and SHA-256 values for the delivered files.

The supplied comparison checker and mathematical check ledger serve different purposes from this typesetting audit. Its 30 documented comparison flags remain visible in `REPORT.tsv`; no typesetting result is presented as proof of the manuscript's mathematical correctness.
