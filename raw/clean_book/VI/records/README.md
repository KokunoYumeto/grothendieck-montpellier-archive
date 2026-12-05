# Book VI of the Montpellier archive edition

Part R is in progress. The table identifies the PDFs currently in books/ by their acceptance records. Later proofs remain under verification/ until their printed pages have passed review.

| Edition | Current publication | Printed sheets | Source leaves | Required sheets visually reviewed |
|---|---:|---:|---:|---:|
| French reading | 14 | 1,807 | 3,565 | 211 |
| French full | 08 | 1,937 | 3,565 | 283 |
| English reading | 07 | 1,815 | 3,565 | 332 |
| English full | In proof | — | — | — |

The french full PDF in books/ has a subsequent inspection finding on physical sheet 814. The closing angle around IBMUPDATE touches the original listing's number column at 00090/00100. The four comparison crops are in verification/reader_handoff/107_15_printer_label/. A local correction is in progress.

## Transcription and scans

The working edition contains 3,565 leaves in both French and English. The inherited English update list contains 1,637 leaves. The edition has 0 recorded manuscript decisions, 0 additional observations in EXTRA.tsv, and 0 completed first-only page readings out of 1,115.

The original PDFs for all 37 cotes are recorded with their Montpellier addresses, byte counts and SHA-256 digests in verification/source_inputs/official_pdf_downloads.tsv. The separate citation and native-image records identify which original page supplied a crop.

Telegram 001 supplied the exact JPEG recipe. Every one of the 3,565 native-size grayscale scans was regenerated and matched its file size and SHA-256 in MANIFEST.tsv. Together with the members read from the attached first ZIP, all 12,949 original payload files are accounted for. The per-cote tables are in verification/source_inputs/manifest_reconstruction/.

The entries below preserve the progress of the preceding READERS_VI run and this continuation. Their dates refer to those stages.

<!-- end current Book VI report -->

# READERS_VI — production in progress

Status at 2026-12-04T22:04:23.651220+00:00. Part A and Part B are complete and independently gated. Part C is in progress in the required four-form order. Accepted forms are identified only by their work/book_completion receipts; attempts and pending visual reviews remain explicitly labeled.

The immutable input manifest contains 8,968 verified files. The output contains 3,565 French and 3,565 English pages. All 1,637 English TODO pages have been updated, two missing English bibliographic leaves supplied verbatim, and twelve additional whitespace-only line alignments repaired. CHANGES_EN.tsv contains 8,581 exact change records. The independent audit verified 37,439 unchanged English lines and all original source hashes.

STANDARD_TESTS.tsv records actual complete-cote compilation attempts in French/English and full/reading modes. Current results: `{"after": {"pass": 148}, "before": {"fail": 118, "pass": 30}}`. All 148 current after cases pass, with complete expected source-page reach and zero missing characters. Historical failed and interrupted attempts remain documented. The independent Part B gate replays every edit and verifies immutable input hashes. FIXES.tsv points to exact reversible journals. READING_FLAGS.tsv retains unresolved reading questions for later scan review.

The four-form production order is VI_FR_lecture, VI_FR_complet, VI_EN_reading, VI_EN_full. Each form must pass log, coverage, scale, fill and actual image inspection gates before the next begins. TYPESETTING.md will report measured results, not inferred completion. PAGES_IN_BOOK.tsv will be produced from compiled traces and PDF evidence.

Programs in scripts/ adapt the supplied edition-2 metadata, update English, apply and journal normalization, run the supplied standard tester, build current books, audit them and package the work. The attached source ZIP remains required to reconstruct unchanged supplied tools and input records. Packages exclude unchanged input sources and prior checkpoint ZIPs. All requested final transcriptions and translations are included.

No mathematical statement was checked in this typesetting run; CHECK_EVENTS.tsv records none. Incoming telegram numbers consumed: none. The read-only Drive listing at the first timed checkpoint again found no READERS_VI folder under PRO_SOURCES/TELEGRAMS.

## CLEAN_BOOK_VI continuation, 5 December 2026

Work began from the included READERS_VI checkpoint 06. The initial input verification covers the 9,384 listed Part 01 files. The four unavailable attachment parts account for every one of the 3,565 listed manuscript images. The input verification is in verification/source_inputs/manifest_check.json. The exact initial inventory and line-pair comparison are in verification/reader_handoff/english.json.

At intake, all 7,130 bilingual source files matched the checkpoint source hashes. The supplied English change ledger covered every one of the 1,637 English TODO pages. Subsequent changes to the cote 109 markup and 28 author-English pages are recorded below. The ledger remains in its original order. The original French reading master is publication 05. Publication 06 was restored from the retained repair programs, and its master and book style match the independent checkpoint hashes. The restoration program is scripts/recover_french_reading.py. The new machine and visual evidence for the readers will be recorded as it is produced.

The project message folder CLEAN_BOOK_VI was absent from PRO_SOURCES/TELEGRAMS when the continuation started. No incoming message was consumed.

The records under verification/FR_lecture/ distinguish a historical diagnostic PDF from the later reader candidate. A PDF in a diagnostic build folder is evidence of a particular build. An accepted form and its matching source and log belong together in books/. The independently reinstated pre-layout baseline has a 11,916,072-byte master, SHA-256 6585cc63e64db2241d59c6a73b44c9491e2190f2a27a17251570169c3fb9ef33. Its three style/link dependencies also match the historical checkpoint hashes.

The 37 public Montpellier PDFs have been acquired in full. Their checksums and addresses are recorded in verification/source_inputs/official_pdf_downloads.tsv. These source files are excluded from returned packages. Sources used to verify page registration are identified separately. A file-inventory check carries no claim of reading a manuscript page.

## CLEAN_BOOK_VI original-English corrections

The English pages now preserve 41 original words, phrases or marked textual forms on 28 leaves of *Pursuing Stacks* and the letters to Quillen. The French transcription supplies each restored line. The English file keeps its line count, strikeouts, insertions, uncertainty marks and surrounding wording. The historical 8,581 English ledger rows remain first, followed by 41 corrections.

- `verification/english/AUTHORED_ENGLISH_CORRECTION_JOURNAL.json` groups the exact English text before and after by page and line. It records the original and corrected English SHA-256 hashes, the corresponding French hash, and an evidence statement for each decision. `scripts/verify_authored_english_journal.py` reconstructs the corrected pages from the supplied English bytes and checks them against the journal and the French record.
- `verification/english/pursuing_stacks_english_receipt.json`, `pursuing_stacks_typescript_pages.tsv` and `pursuing_stacks_english_line_review.tsv` record the 594 leaves with explicit typescript descriptions, the 53 differing lines, the 37 restored lines and the 16 separate French annotations or strings whose translations were retained.
- `verification/english/pursuing_stacks_quillen_original_english.json` records the two copies of the provisional contents entry, the quoted “transposés” in the first Quillen witness and “discs” in the second witness, corroborated by the first. The Breen appendix explicitly credits Ronnie Brown with translating the July 1975 letter, with assistance from Larry Breen and Jean-Louis Loday.
- `verification/part_b/CLEAN_BOOK_VI_AUTHORED_EN_01/` and `verification/part_b/CLEAN_BOOK_VI_AUTHORED_EN_QUILLEN_01/` contain the 14 English standard-after checks for the seven affected cotes. All 814 source leaves were reached in each mode. Both the missing-character count of zero and the raw overfull-box counts matched the earlier standard tests. Each book’s typesetting results are reported separately.

To resume from a timed checkpoint, extract the available original archive parts and then the newest checkpoint into the same directory. The manifest CHECKPOINT_FILES.tsv lists the checkpoint's delivered files and their hashes. The complete working bilingual edition is under out/pages/. Running `python out/scripts/restore_checkpoint_aliases.py .` restores diagnostic paths from their recorded byte-identical sources. From checkpoint 02 onward, DIAGNOSTIC_RECIPES.tsv also records exact PDF deltas and reproducible diagnostic images. The restore command uses the zstd CLI for deltas, PyMuPDF for page PNGs and Pillow with the included DejaVu font for contact sheets. The recipe records native rendering-library versions and verifies the restored byte length and SHA-256. To recreate public-source inputs for checking manuscript evidence, run python out/scripts/obtain_archive_witnesses.py and compare official_pdf_downloads.tsv with the saved receipt. The edition's supplied edition/scripts/bootstrap_tex_runtime.py documents the isolated LuaTeX dependency setup. The downloaded source PDFs and TeX dependency archives are not redistributed.

Original full-book baseline evidence was recovered by regenerating the exact baseline08 master and matching both the stored event-table and physical-map SHA-256 hashes. The 37 overflows above 2pt occupy 28 manuscript scan IDs and the credits paragraph. The corresponding files are in verification/FR_lecture/baseline08_pass02/. The historical publication 06 final comparison map also matches its recorded hash in verification/FR_lecture/publication06/RECOVERED_OVERFLOW_SOURCE_MAP.tsv.

## French reading publication 09

The French reading edition has passed source coverage, log, scale, margin, fill and visual checks. Its 1,808-page PDF, individual build inputs and settled log are together under `books/`. The other three forms remain in production. The accepted PDF covers 3,565 manuscript pages, with one compiled trace entry per source in `PAGES_IN_BOOK.tsv`. Its receipt and 164-page visual plan are in `verification/FR_lecture/publication09/`. The existence of a page in this reader records typesetting and source coverage. Individual manuscript reading decisions are recorded separately.

The current French reading edition is publication 10. Its 197-page inspection plan includes locations of all positive box warnings, and cote 135/19 now prints the two distinct arrows clearly. The accepted reader and its sources are in `books/`; its audit is in `verification/FR_lecture/publication10/settled/`. The French full master was independently regenerated from this accepted predecessor and its typesetting inputs match the exact files used for production.

The inherited English TODO audit verified all 8,567 linked journal rows across the 1,637 affected leaves and matched the old and updated bilingual source hashes. The independent vocabulary check identified seven English corrections on six leaves. Their line-specific French source, previous and corrected English, and current SHA-256 values are in `verification/english/INHERITED_TODO_ENGLISH_CORRECTION_JOURNAL.json`. The hunk replay, notation and lexical reviews are in `verification/english/inherited_todo/`. All three affected cotes passed both English standard modes, reaching 1,437 source pages per mode with zero missing characters; see `verification/part_b/CLEAN_BOOK_VI_TODO_EN_01/`.

The accepted French full edition, publication 04, prints all 3,565 manuscript leaves in 1,936 physical pages. All 29,667 distinct marks have physical scan annotations. The build log, complete TeX inputs, 247-page visual inspection and scan-mark reconciliation are bound in `verification/FR_complet/publication04/settled/ACCEPTED.json`. Both French PDFs are under `books/`. The four-form file `PAGES_IN_BOOK.tsv` is extended on acceptance of each edition.

Two French ordinal suffixes on inherited changed English lines were translated on 157-2/330 and 157-3/257. The exact before and after text and hashes are in `verification/english/ENGLISH_ORDINAL_CORRECTION_JOURNAL.json`. All four fresh standard tests passed, reaching 784 leaves per English form with no missing characters. Their logs and source manifests are in `verification/part_b/CLEAN_BOOK_VI_ORDINAL_EN_01/`.

French reading publication 11 replaces publication 10. The authorial cross on 134-3/19 and the folio on 107/4 are now legible beside their source labels. The rule on 157-3/152 keeps its printed length while the paragraph resumes normal spacing, saving one sheet. All 3,565 scan index rows and actual PDF destinations were checked. Its settled receipt and per-entry table are in verification/FR_lecture/publication11/settled/.

French full publication 05 replaces publication 04. Seven localized source layouts were revised, including the superscripted marginal note on 134-6/58, the inserted arrow label on 134-8/65 and the diagrams on 157-1/135, 137 and 158/5. The 290 physical observations, scan-index and complete apparatus correspondence, and the three page-reflow comparisons are recorded under verification/FR_complet/publication05/settled/.

Checkpoint 03 additionally compresses large diagnostic TeX masters and compilation tables with byte-verified zstd deltas. Their full byte length, SHA-256, base paths and compressed patch hashes are in DIAGNOSTIC_RECIPES.tsv. The same restoration program handles the existing PDF and text delta format. Every item under out/ remains an ordinary ZIP entry.

The English reading baseline prints 1,811 sheets and has 37 overflows above 2 pt. Publication 05 fits the text on 1,815 sheets and clears those overflows. Its first proof also separates the printed source number 157-1/154 from the preceding marginal direction “make the proof explicit.” The whole-book source, font, scale, margin and diagram checks are in verification/EN_reading/publication05/. Acceptance is recorded separately on the settled PDF.

The English reading edition passed its 288-page inspection on the settled 1,815-page PDF. The acceptance, scan index, corrections-table geometry, margin clearances, individual page observations and low-fill explanations are in verification/EN_reading/publication05/settled/. The accepted master, PDF, build log and three dependencies are in books/.

### Historical diagram corrections in the successors

The English full proof 03 cleared its 56 initial overflows and retains all 29,667 linkable diplomatic marks. Its inspection identified collisions within diagrams, a corollary margin stroke crossing text on 157-5/549 and an administrative letterhead attached to a mathematical sentence on 158/84. The four successors are being rebuilt in the original order. Earlier acceptance receipts identify the earlier files. The English full third proof is a diagnostic.

From checkpoint 04, an exact reconstruction recipe may store a printed review raster or a closely related diagnostic PDF more compactly. Each recipe references content in that same checkpoint and records the expected SHA-256. The ZIP retains all current source leaves and deliverables. Use out/scripts/restore_checkpoint_aliases.py on an extracted checkpoint to materialize its diagnostic copies.
