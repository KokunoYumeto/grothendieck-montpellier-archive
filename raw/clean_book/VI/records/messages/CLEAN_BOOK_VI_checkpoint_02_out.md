# CLEAN_BOOK_VI checkpoint 02

No incoming telegram was available. The complete listing of the TELEGRAMS parent at 12:32:55 UTC contained nine entries and no CLEAN_BOOK_VI folder.

## Books and evidence

- VI_FR_lecture covers 3,565 manuscript pages in 1,808 printed pages. The largest logged overflow is 1.44067 pt, no character is missing, the lowest compounded scale is 0.70, and 197 printed pages received recorded visual review. The accepted PDF digest is `79ad06baf7f52bc9477168221ff82da3606a86483d87b7fd1a9ece89bbdfb979`.
- VI_FR_complet covers 3,565 manuscript pages in 1,936 printed pages. The largest logged overflow is 1.44067 pt, no character is missing, the lowest compounded scale is 0.70, and 247 printed pages received recorded visual review. The accepted PDF digest is `5283962a4d6180613a5cfc3c9899db9f67b0342da31845c2a08a047f029ec02a`.

The French full baseline had 49 overflows above 2 pt, with a maximum of 349.54834 pt. The current whole-book proof from settled contains 1,936 physical pages, 0 overflows above 2 pt, 0 missing characters and 15 pages ending above the 60 percent line. Its source-mark check compares each diplomatic mark to the URI annotations in the PDF. Each of the 29,667 distinct marks occurs in the source and the runtime register.

The latest recorded whole-book VI_EN_reading attempt is EN_reading_baseline01, pass 1, with 1,810 printed pages. Its recorded reference status is still converging.

The first English reading master, generated against both accepted French publications, binds 3,565 source leaves and both English correction journals. Its digest is `42d731b1402d3558fc9809e2aa0f9269bd54ef49126f46b7d28d79c9602f3b7c`. The first whole-book build uses this initial master to measure the English layouts.

Completed manuscript decisions in this run total 0. First-only pages reread in full total 0.

## Findings since checkpoint 01

- R-FR-135-19-ARROW and R-FR-LECTURE-P10. The source diagram’s two very thick arrowheads touched in the French reading edition. An actual printed measurement changed from −1.39 pt of overlap to 28.85 pt of visible shaft. The lighter return arrow measures 47.07 pt. All six arrow specifications, the markings and the diagram’s original vertical dimensions passed separate checks. The French full chart and both English versions already had enough shaft.
- R-FR-FULL-P04-INPUTS. Repeating the full French generation after the corrected French reading edition was accepted reproduced the same full master and all three style and link inputs. Their hashes are in FRENCH_READING_SUCCESSION.json.
- The 49 baseline overflows are individually located in verification/FR_complet/baseline01/settled/overflow_sources.tsv. The full-edition proofs keep cancellations, every marked alternative and the original text while fitting the expanded material. Detailed changes to the printed figures, formulae and tables across 79 source leaves are in build_probe/FR_complet_master04/full_candidate_changes.tsv. The publication proofs bind their effects to the original source contexts.
- The complete-mode 161-2/91–92 dictionary and the 134-8/41 Pursuing Stacks cover each forced a short separate sheet. Layout tests with their adjoining text preserved both and removed the two isolated sheets. In 161-3/45 and 162-5/17, four forced line breaks stretched words across the text measure; the same breaks now preserve natural word spacing.
- The 162-5/24 frames and the 157-1/242 extended diagram now have independent source, physical link and compounded-scale proofs. The full 109 charts recover all fourteen numeric references and their 34 long strokes in the settled PDF clear the text. All of these are layout checks. The authoritative manuscript readings await their ordered checks in Parts A and B.

- R-EN-TODO. The prior and updated French and English page hashes were recovered for all 1,637 inherited stale English pages. All 8,567 inherited update rows were traced. Reading 125 unchanged English targets and 72 French-dominant word contexts exposed seven translation corrections on six leaves across three cotes. They restore Groups on 157-3/23, implies on 157-3/103, accessible on 157-5/620, the cancelled cases on 157-2/66, essentially twice on 157-2/126, and if and only if on 157-5/427. All six new standard tests passed. The before/after text, reasons and input hashes accompany the supplemental English journal and independent assurance report.

## Requested source files

Please retry CLEAN_BOOK_VI_part02.zip, CLEAN_BOOK_VI_part03.zip, CLEAN_BOOK_VI_part04.zip and CLEAN_BOOK_VI_part05.zip if the exact grayscale derivatives are available. The 37 official Montpellier PDFs and the native photographs at all 3,565 mapped page numbers have been identified and verified. Tests of several grayscale conversion methods did not reproduce the deposited checksum for the test page. The PDF and original image hashes, URLs, page numbers and image dimensions are listed under verification/source_inputs/.

The checkpoint contains the current bilingual edition, books and audit evidence. No external source PDF or scan is redistributed.
