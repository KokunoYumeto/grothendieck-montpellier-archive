# Alexander Grothendieck · Book II

The French and English editions cover 2,193 manuscript leaves in 33 archive cotes. For each leaf, `pages/fr/` and `pages/en/` give the corrected texts. The two reading forms follow the preferred readings. The two full forms also print the alternatives, additions and cancellations. In each PDF, the scan reference in the margin identifies the manuscript leaf and a linked doubtful reading opens its scan.

## Where to begin

| File under `out/` | What it contains |
| --- | --- |
| `books/II_FR_lecture.pdf`, `books/II_EN_reading.pdf` | French and English reading editions |
| `books/II_FR_complet.pdf`, `books/II_EN_full.pdf` | French and English full editions, including the apparatus |
| `books/*.tex`, `books/*.log`, `TYPESETTING.md` | The masters, compiler records, measurements and visual checks |
| `DECISIONS.tsv`, `closeups/` | Individual observations, competing readings and photographed details |
| `REMAINING.tsv` | Every unresolved occurrence in the corrected French edition, listed by leaf and line |
| `pages/fr/`, `pages/en/`, `CHANGES_FR.tsv`, `CHANGES_EN.tsv` | The parallel texts and their amendment history |
| `FULL_READ.tsv`, `EXTRA.tsv`, `READING_FLAGS.tsv` | Whole-leaf second readings, additional corrections and passages flagged for their wording or mathematics |
| `PAGES_IN_BOOK.tsv`, `FIXES.tsv`, `STANDARD_TESTS.tsv` | Source coverage and inherited typesetting checks |
| `CHECK_EVENTS.tsv`, `OPEN_DECISIONS.md`, `FEEDBACK.md` | The evidence behind individual judgments, editorial choices and comparisons of handwriting |

## Editorial record

`DECISIONS.tsv` contains all 21,177 numbered places and the 13 inherited reading flags. Across the 21,190 entries, 3,912 are read, 5,802 inferred, 9,967 open, 516 indecipherable, 645 already in the text, 110 absent from the cited leaf and 238 superseded. Each status refers to a listed decision. Several decisions can concern the same inscription.

The final French text contains 14,344 unresolved occurrences. Of these, 13,826 remain open to another reading and 518 have been checked and judged indecipherable. This count includes nested marks and occurrences uncovered during the whole-leaf comparison. Each line of `REMAINING.tsv` identifies its page, line and reason. A fresh count from all 2,193 French leaf files reproduced its totals.

All 503 leaves previously recorded as “first only” underwent a line-by-line comparison. The register contains 970 additional amendments. The 104 leaves whose English had used an earlier French text received a parallel-text check. The French journal contains 15,919 amendment occurrences. The English journal contains 16,311 from this continuation and preserves the 636 earlier rows at its beginning.

The immutable source and journal comparison is in `evidence/continuation_20261206/final-journal-projection/`. An independent replay matched every final text and linked 268 decisions to interacting amendments. A later reading of an overlapping passage can change which wording survives on the leaf. Both dated observations remain recoverable.

The five source archives were recovered from the supplied copies and the authorized Drive folder. The intake manifest lists 7,216 files. The account of the four initial transfer failures, the archive sizes, the subsequent recoveries and their checksums is in `OPEN_DECISIONS.md`. References to earlier states below are dated working records.

## Corrected book production

All four books in `books/` are the corrected editions. The French and English reading editions have 1,107 and 1,112 physical pages respectively. The full editions have 1,241 and 1,257. The compiler logs, PDF boundary checks, source coverage and physical inspections are reported in `TYPESETTING.md`. Both supplied validators printed `complete` on these files. Their original outputs and the hashes of the four PDFs, masters and compiler logs are recorded in `evidence/part_d/FINAL_ACCEPTANCE.json`. Open `evidence/part_d/BUILD.md` to reproduce the four masters.

# READERS II — working record

This edition is being made from the manifest-verified attached READERS II
package. The target is all 2,193 source pages in four complete flowing books:
French reading, French full, English reading, English full. The supplied
`tools/check_readers.py` remains unchanged and is the final required finish gate.

## Current work

Part A is complete: all 104 stale English pages are updated and all 15 absent
English files are supplied. The latter comprise five close translations and
ten verbatim carries (nine supplied redaction notices and one source-English
page). The 634-row `CHANGES_EN.tsv` retains the literal changes. Only changed
French hunks were translated again. Original English and supplied redaction
notices were retained; the immutable supplied French remains the authority.

Part B is complete: all 4,386 language files are normalized, linted and aligned
through their last content line. All 132 whole-cote tests now pass and reach
every expected page, with no missing characters; the initial matrix had 52
passes and 80 failures. All failed phases remain in the evidence. The 997
remaining lint warnings concern required mathematical uncertainty alternatives
and each has a current-source disposition. No static error remains.

An independent exact replay reconstructs all 4,386 current page files. An
independent diplomatic comparison covers 3,048,409 tokens and confirms the
preservation of words, symbols, indices, diagrams, marks and alternatives. The
13 reading flags remain undecided; this run does not reread their scans.

Part C is in progress, beginning with the French reading form. A book is not
accepted merely because TeX produced a PDF: complete source coverage, stable
compiler inputs, overflow and glyph limits, scale, fill, actual image review
and mark-link checks must all pass. `TYPESETTING.md` and the per-form acceptance
records give the current measured status. Subsequent forms are built only after
the preceding form is accepted.

The first corrected French reading iteration has been measured and all202
required physical pages were actually viewed. It has zero overfull boxes above
2pt, zero missing characters, zero ink outside the physical sheet, all2,193
source pages, all13,011 expected visible scan/uncertainty links, and a passing
whole-PDF scale certificate. One residual15/61 annotation collision was found
visually, repaired in an independently checked local fixture, and is awaiting
confirmation in the next complete build. Closed iterations and all findings
remain in the evidence; this form is not yet accepted.

The detailed source authority, inclusion and map decisions are in
`OPEN_DECISIONS.md`. `evidence/` contains exact translation changes, validations
and source hashes. `scripts/` contains the authored replay and checking tools.
`pages/` holds the current deliverable page tree.

## External messages

Google Drive is not connected through an available tool in this session. No
Drive telegram has been received. No permission or connection flow was opened.

## Scope of verification

Translation alignment, markup, compilation and visual checks do not check the
mathematical assertions or reread the manuscripts against scans. No proof
verification is claimed; see `CHECK_EVENTS.tsv`. Any possible reading problem
is retained in `READING_FLAGS.tsv` for a later scan-based decision.

## CLEAN BOOK II continuation

The following records describe the new run. Sections above describe the inherited READERS II checkpoint. The initial Google Drive lookup found the parent TELEGRAMS folder and no CLEAN_BOOK_II subfolder. No incoming telegram was available.

The 1,917 scans belonging to the two unavailable ZIP uploads were recovered from the corresponding university PDFs. `evidence/RESTORED_INPUTS.json` records the SHA-256 checks of all 7,216 manifest entries, including 2,193 grayscale scans. The tables in `evidence/source_recovery/` give the PDF addresses and hashes and the pages used. Run `python out/scripts/recover_scan_inputs.py` from the package root to recreate absent scan files; `python out/scripts/check_restored_inputs.py` checks integrity. The complete proof-of-origin inventory and checkpoint page hashes can be checked independently of the restored TeX engine. Source files are identified by hash in the return archives.

Cote 137, scan 072, received two English line corrections after verification of the inherited translation. `CHANGES_EN.tsv` starts with the earlier checkpoint's 634 rows. The working output does not imply completion of a form or a scan reading.

The French reading master can now be rebuilt from the prepared pages with `python out/scripts/build_readers_clean.py --source-root . --page-root out/pages --out out --style-dir edition/books --word-projection out/scripts/restored_word_projection.py --form II_FR_lecture --no-compile`. Its word-sign source is `evidence/RESTORED_WORD_SIGNS.json`. Each book-specific overlay records the hash and the reversible changes. The original and newly verified English revision entries are documented in `evidence/ENGLISH_PAGE_CHECKS.tsv`.

The two English cote-137 standard tests were rerun after translation correction. Both reached all 84 source pages and reported zero missing glyphs. The raw single-cote tests each retain one 61.86 pt overflow for the book layout stage. The current rows in `STANDARD_TESTS.tsv` point to the new logs in `evidence/standard/clean_137_072/`.

The updated French reading PDF has 1,103 physical pages and contains all 2,193 source scans. It retained 13,011 verified viewer links. The independent regeneration exactly matched the 6,853,872-byte master, SHA-256 c68b691c9c5ab0352c37faf05b9eff04f1416095f3285f0563c58f55c14cfbfc. Its detailed coverage, page-fill, glyph, geometry, visual observations and PDF hash are in `evidence/II_FR_lecture/ACCEPTANCE.json`. The full French proof and both English forms have their own production states in the continuation directories.

The first French full acceptance records 1,208 physical pages, 21,733 checked viewer links, no overflows above 2 pt and fourteen pages below the 60% fill threshold. English typesetting has since revealed additional places where text and lines touched in more than one form. The source-specific repairs and their successor proofs are documented by edition. Four notebook-level entries cite three physical leaves outside the Book II selection. Their citations and original-image hashes are in `evidence/context_scans/`.

## December 5 manuscript revision, through II-000444

Part R passed the supplied readers checker. Each of its four forms contains all 2,193 manuscript leaves. The four PDFs together cover 4,648 physical pages. The later manuscript readings belong to Parts A and C. The Part R books preserve the point at which manuscript revision began. The final four corrected books belong to Part D.

The tables currently contain 444 consecutively numbered manuscript decisions, 159 incidental findings, 78 French amendment rows, 718 English revision rows including inherited changes, and 674 check events. No first-only leaf has yet received a Part B full-reading credit. Per-place physical observations, crop coordinates, comparisons, source checks and transaction receipts are filed under `evidence/`. The outgoing telegram gives the individual decisions up to its checkpoint boundary. Incoming telegram 001 was read and incorporated.

The original SA09 research bundle and the separate SA15 study and SA15_Cristaux transcription archives supplied textual witnesses for the cotangent-complex and crystals entries. Individual source receipts identify their members and checksums. Where an exact historical report was unavailable, the ledger distinguishes attribution from the mathematical test the present edition performed.

## Checkpoint 12 of the December 6 continuation

The accepted sequence reaches II-002819. The original checkpoint 11 ends at II-001578. Its 902 successor records through II-002480 were authenticated against the earlier run’s evidence. This continuation has made 339 further scan assessments. The next listed place is II-002820. Of 21,177 numbered TODO entries, 18,358 still await a decision. The 13 additional READERS flags have 0 recorded RF decisions. Part B has 0 full-reading rows for 503 first-only leaves.

The current ledger contains 983 French amendment rows and 1,589 English change rows. The fresh assessments account for 10 French amendments across 10 numbered decisions. Their English changes and 3 English-only adjustments account for 13 English amendments altogether. The separate Part R English verification covers all 104 entries in ENGLISH_TODO.tsv.

| Reader | PDF pages | Manuscript leaves | Largest box overflow | Missing glyphs |
|---|---:|---:|---:|---:|
| II_FR_lecture | 1,107 | 2,193 | 0.35095 pt | 0 |
| II_FR_complet | 1,209 | 2,193 | 0.33832 pt | 0 |
| II_EN_reading | 1,112 | 2,193 | 1.52962 pt | 0 |
| II_EN_full | 1,220 | 2,193 | 1.52962 pt | 0 |

The four files in `books/` are the hash-verified Part R readers. Their PDF and master fingerprints are in `../r_verified/PART_R.json`. The later French and English readings are in `pages/fr/` and `pages/en/`. The Part D build from those corrected pages remains pending. The supplied readers checker reports “complete”. The clean-book checker reports “not complete: 18864 failures”. Both verbatim logs are in `evidence/continuation_20261206/`.

`evidence/continuation_20261206/CHECKED_SINCE_11.tsv` gives every subsequent numbered disposition and incidental finding, its provenance, literal reading, ink observation, mathematical test, proposed correction and the evidence supporting it. It also records the French and English changes and check events for each ID. The top-level `READ_CHECKPOINT.md` gives the single-archive restoration command.

## Checkpoint 13 of the December 6 continuation

Since II-002819, the readers have recorded 551 numbered decisions through II-003370. The new records contain 258 French amendment rows and 261 English amendments, including 3 English-only adjustments. The reading-flags ledger gained 290 rows and the check-events ledger gained 552 rows.

The four Part R PDFs each cover 2,193 original leaves and together contain 4,648 physical pages. Their hashes still match the Part R freeze. The corrected French and English pages are stored separately under `out/pages/`. The supplied readers checker reports “complete”. The clean-book checker reports “not complete: 18315 failures”.

The annex `out/evidence/continuation_20261206/CHECKED_SINCE_12.tsv` identifies every new disposition, original claim and error by ID, together with the ink actually observed, the proposed correction or qualification, its mathematical test, attribution, bilingual changes and check events. Rows for separately recorded statements retain their original IDs. The previous annex through II-002819 is `CHECKED_SINCE_11.tsv`. Earlier versions of the small number of working documents updated since the last checkpoint have their own retrieval paths under `work/checkpoint_versions/12/`. All current-session decision close-ups and their secondary details have ordinary ZIP member paths. Some pre-session manuscript details use source rectangles and exact JPEG encodings, independently verified against their original SHA-256.

The next numbered place is II-003371. Of the 21,177 listed places, 17,807 remain. The additional READERS flags have 0 of 13 decisions, and 503 first-only leaves still await an entry in FULL_READ.tsv. The final English concordance and the Part D rebuild remain pending.

## Checkpoint 14 of the December 6 continuation

Since II-003370, 449 numbered places have been accepted through II-003819, together with 13 additional reader-flag dispositions. The French ledger gained 380 rows and the English ledger 385, including 5 English-only adjustments. There are 69 new flags, 470 check events and 6 incidental findings.

The four verified Part R PDFs still cover 2,193 original leaves each and 4,648 physical pages in total. Their SHA-256 values match PART_R.json. The amended language files are under `out/pages/`. The readers checker reports “complete”. The clean-book checker reports “not complete: 17868 failures”.

The annex `out/evidence/continuation_20261206/CHECKED_SINCE_13.tsv` gives each new place, prior claim, ink observation, decision, confidence, mathematical test, bilingual amendments, likely correction, attribution and check event. Additional ledger flags have their own rows when their wording was recorded separately.

Current public and secondary close-ups after II-002947 have ordinary ZIP paths. Earlier images use literal members, exact duplicates or byte-verified source-crop recipes. Run the instructions in READ_CHECKPOINT.md to produce all of the ordinary historical filenames from this archive and the original inputs. The earlier checkpoint ZIPs and the relocated local image folder are unnecessary for recovery.

The next numbered place is II-003820. There are 17,358 listed places remaining, 0 additional READERS flags without a decision and 503 first-only leaves still awaiting full reading. The final English concordance and Part D rebuild remain open.

## Checkpoint 15 of the December 6 continuation

Since checkpoint 14, 650 tier-4 places have reached the ordered ledger, through II-004469. The new French ledger contains 554 amendment rows and the English ledger 552, including 1 English-only adjustments. Readers added 25 flags, 657 check events and 7 incidental findings. All 13 additional flag decisions preceded II-003820.

The four verified Part R PDFs each cover 2,193 original leaves and have 4,648 physical pages in total. Their byte streams match PART_R.json. The newly edited French and English pages are under out/pages. Supplied checkers report “complete” and “not complete: 17220 failures”.

The per-place annex out/evidence/continuation_20261206/CHECKED_SINCE_14.tsv records all 663 disposition, flag, incidental and additional check entries. It gives the exact retained reading, the old assertion, the observed ink, status and confidence, amendment in each language, any likely correction, and the reason for assigning the difficulty to the source or the transcription.

The four active PDFs and the latest public and secondary close-ups after II-003370 have ordinary ZIP entries. Earlier views may share bytes or use lossless, checksum-verified reconstruction from a supplied scan. Running READ_CHECKPOINT.md restores the complete file tree, including earlier outgoing telegrams and cases, from this cumulative ZIP and the original volumes. The six active evidence roots were verified by relative path, size and SHA-256 during local storage relocation (28,315 files, 385,762,322 bytes). The archive restores ordinary directories and files at the public paths. The file-level proof is in out/evidence/storage_relocations.

The next listed place is II-004470. There are 16,708 listed places remaining and 503 first-only leaves awaiting full reading. The English concordance and final synchronized Part D rebuild remain open.

## Checkpoint 16 of the December 6 continuation

Since checkpoint 15, 575 tier-4 places have reached the ordered ledger, through II-005044. The new French ledger contains 436 amendment rows and the English ledger 444, including 8 English-only adjustments. Readers added 33 flags, 580 check events and 5 incidental findings. All 13 additional flag decisions preceded II-003820.

The four verified Part R PDFs each cover 2,193 original leaves and have 4,648 physical pages in total. Their byte streams match PART_R.json. The newly edited French and English pages are under out/pages. Supplied checkers report “complete” and “not complete: 16649 failures”.

The per-place annex out/evidence/continuation_20261206/CHECKED_SINCE_15.tsv records all 585 disposition, flag, incidental and additional check entries. It gives the exact retained reading, the old assertion, the observed ink, status and confidence, amendment in each language, any likely correction, and the reason for assigning the difficulty to the source or the transcription.

The four active PDFs and the latest public and secondary close-ups after II-003819 have ordinary ZIP entries. Earlier views may share bytes or use lossless, checksum-verified reconstruction from a supplied scan. Running READ_CHECKPOINT.md restores the complete file tree, including earlier outgoing telegrams and cases, from this cumulative ZIP and the original volumes. The six active evidence roots were verified by relative path, size and SHA-256 during local storage relocation (28,315 files, 385,762,322 bytes). The archive restores ordinary directories and files at the public paths. The file-level proof is in out/evidence/storage_relocations.

The next listed place is II-005045. There are 16,133 listed places remaining and 503 first-only leaves awaiting full reading. The English concordance and final synchronized Part D rebuild remain open.

## Checkpoint 17 of the December 6 continuation

Since checkpoint 16, 519 tier-4 places have reached the ordered ledger, through II-005563. The new French ledger contains 438 amendment rows and the English ledger 440, including 2 English-only adjustments. Readers added 33 flags, 1,891 check events and 5 incidental findings. All 13 additional flag decisions preceded II-003820.

The four verified Part R PDFs each cover 2,193 original leaves and have 4,648 physical pages in total. Their byte streams match PART_R.json. The newly edited French and English pages are under out/pages. Supplied checkers report “complete” and “not complete: 16131 failures”.

The per-place annex out/evidence/continuation_20261206/CHECKED_SINCE_16.tsv records all 1,895 disposition, flag, incidental and additional check entries. It gives the exact retained reading, the old assertion, the observed ink, status and confidence, amendment in each language, any likely correction, and the reason for assigning the difficulty to the source or the transcription.

The four active PDFs and the latest public and secondary close-ups after II-004469 have ordinary ZIP entries. Earlier views may share bytes or use lossless, checksum-verified reconstruction from a supplied scan. Running READ_CHECKPOINT.md restores the complete file tree, including earlier outgoing telegrams and cases, from this cumulative ZIP and the original volumes. The six active evidence roots were verified by relative path, size and SHA-256 during local storage relocation (28,315 files, 385,762,322 bytes). The archive restores ordinary directories and files at the public paths. The file-level proof is in out/evidence/storage_relocations.

The next listed place is II-005564. There are 15,614 listed places remaining and 503 first-only leaves awaiting full reading. The English concordance and final synchronized Part D rebuild remain open.

## Checkpoint 18 of the December 6 continuation

Since checkpoint 17, 231 tier-4 places have reached the ordered ledger, through II-005794. The new French ledger contains 192 amendment rows and the English ledger 194, including 2 English-only adjustments. Readers added 18 flags, 756 check events and 3 incidental findings. All 13 additional flag decisions preceded II-003820.

The four verified Part R PDFs each cover 2,193 original leaves and have 4,648 physical pages in total. Their byte streams match PART_R.json. The newly edited French and English pages are under out/pages. Supplied checkers report “complete” and “not complete: 15901 failures”.

The per-place annex out/evidence/continuation_20261206/CHECKED_SINCE_17.tsv records all 759 disposition, flag, incidental and additional check entries. It gives the exact retained reading, the old assertion, the observed ink, status and confidence, amendment in each language, any likely correction, and the reason for assigning the difficulty to the source or the transcription.

The four active PDFs and the latest public and secondary close-ups after II-005450 have ordinary ZIP entries. Earlier views may share bytes or use lossless, checksum-verified reconstruction from a supplied scan. Running READ_CHECKPOINT.md restores the complete file tree, including earlier outgoing telegrams and cases, from this cumulative ZIP and the original volumes. The six active evidence roots were verified by relative path, size and SHA-256 during local storage relocation (28,315 files, 385,762,322 bytes). The archive restores ordinary directories and files at the public paths. The file-level proof is in out/evidence/storage_relocations.

The next listed place is II-005795. There are 15,383 listed places remaining and 503 first-only leaves awaiting full reading. The English concordance and final synchronized Part D rebuild remain open.

## Checkpoint 19 of the December 6 continuation

Checkpoint 18 accepted the incoming receipt at 07:15:01 UTC and acquired the canonical writer lock at 07:15:01.067878 UTC with II-006044 last. The executor then went offline; its temporary filesystems were empty when service resumed at 07:45 UTC. The durable checkpoint 17 and the disk-backed edition preserve the signed history and accepted decisions. No complete, verified checkpoint 18 ZIP was recovered. Its timing and the subsequent working-file audit are recorded in out/evidence/recovery_after_6044.

The ordered decision ledger reaches II-006106, with 543 numbered decisions since checkpoint 17. The French and English ledgers gained 420 and 428 rows. There are 43 new reading flags, 4 incidental entries and 2007 check events. Both supplied checkers were run. Readers: complete. Clean book: not complete: 15589 failures.

The 481 post-checkpoint-17 places ending at II-006044 have 1036 original source-evidence bodies verified against the historical transaction SHA-256 values, out of 1,443. 324 places retain all three exact bodies. 300 paths have a different current body and 107 of the recorded original bodies were unavailable at this cut. The inventory separates byte-identical recovery, independently reexamined substitutes and missing proofs. Next numbered place: II-006107; 15,071 numbered places and 503 first-only leaves remain.

Checkpoint 19 is cumulative against the signed checkpoint 17 and the original manuscript bundle. The four reader PDFs remain directly readable, with 4,648 physical pages. Public and secondary close-ups after II-005563 with a surviving body are direct members. Earlier represented images and PDFs can be restored at their exact checksums using the included restore program.

## Checkpoint 20 of the December 6 continuation

The ordered numbered register now reaches II-006419, with all 13 original reader-flag decisions retained. This interval adds 313 numbered decisions, 213 French and 214 English changes, 22 reading flags, 2 incidental findings and 1035 checks. 103 new numbered readings remain open. There are 14,758 numbered places and 503 first-only leaves remaining. The next numbered place is II-006420.

The current scan-evidence audit for the 481 numbered places II-005564 to II-006044 found 1,037 of 1,443 active bodies byte-identical to their historical transaction digests, 406 active replacements and 0 absent bodies. 325 places have all three original streams. Each changed or absent path and both digest fields appear in out/evidence/recovery_after_6044/checkpoint-20-optical-audit.tsv. Newly photographed and enlarged details have their actual reinspection date, source box and output digest.

The four directly readable PDFs have 4648 physical pages in total. II_FR_lecture 1107 pp., II_FR_complet 1209 pp., II_EN_reading 1112 pp., II_EN_full 1220 pp..

Each eligible prior crop is represented by a verified recipe only after reproducing its original JPEG digest. New public and secondary decision crops after II-006106 have ordinary archive paths. The checksum-indexed restoration program recreates the cumulative edition from this archive and the original source files.

## Checkpoint 22 of the December 6 continuation

The serial register reaches II-006819 with all 13 earlier reader flags retained. Since checkpoint 20 the team examined 400 more numbered cases, recorded 312 French and 314 English changes and added 28 reading flags, 9 incidental findings and 1136 check events. 186 newly decided places retain alternative readings. II-006820 is next. 14,358 numbered places and 503 first-only leaves remain.

The preceding native cut occurred at 08:45:00.975770 UTC on 6 December 2026 at II-006419. Its complete authenticated logical inventory comprises 150,243 paths and 78,909 unique objects. The six live evidence roots were recovered using its immutable tables and the verified checkpoint 19. All 49,377 restored paths passed SHA-256 verification. The recovered ZIP is byte-identical to the 524,412,933-byte native transport, SHA-256 fe89257b4744bb479356bac70e5c31ebe6596b5e10c334eae7d6afc798eff74f. Independent cold regeneration verified every logical file and every unique object, the 3,171 PDF raster pages, and all four final PDFs.

At 09:30:00 UTC the native checkpoint 21 probe received a gateway error. The independent incoming-folder query completed at 09:30:03.402 UTC and found only the previously read message 001. The last confirmed numbered decision prior to that interruption was II-006469. The recovered incoming receipt is preserved in telegram-boundary-21.json.

The four PDFs span 4648 physical pages. II_FR_lecture 1107 pp., II_FR_complet 1209 pp., II_EN_reading 1112 pp., II_EN_full 1220 pp.. complete not complete: 14879 failures.

Ordinary archive entries retain the four books and the new public and secondary decision crops after II-006419. Earlier byte streams can be reconstructed using this archive and the original source files. Each emitted byte stream has a recorded SHA-256 digest.

## Checkpoint 23 of the December 6 continuation

The serial register reaches II-007219 with 13 earlier reader flags. The team examined 400 numbered cases since checkpoint 22, made 319 French and 319 English changes, and recorded 34 reading flags, 15 incidental findings and 417 check events. 175 new decisions retain alternative readings. II-007220 is next. 13,958 numbered places and 503 first-only leaves remain.

Four reader PDFs contain 4648 physical pages. II_FR_lecture 1107 pp., II_FR_complet 1209 pp., II_EN_reading 1112 pp., II_EN_full 1220 pp.. Reader checker: complete. Clean-book checker: not complete: 14479 failures.

The four PDFs and new public and companion close-ups after II-006819 are ordinary ZIP entries. Earlier crops and ledger versions encoded as recipes are reconstructed with their exact recorded SHA-256 values. Many earlier objects are also directly accessible as ordinary members. Earlier per-decision administrative transaction receipts are held in small internal blocks, with a digest and exact address for every individually restored receipt. The two large plain-text inventory tables use bzip2 ZIP compression. The originals together with this single ZIP suffice for restoration.

## Checkpoint 24 of the December 6 continuation

The serial register reaches II-007319 with 13 earlier reader flags. The team examined 500 numbered cases since checkpoint 22, made 384 French and 384 English changes, and recorded 38 reading flags, 15 incidental findings and 691 check events. 227 new decisions retain alternative readings. II-007320 is next. 13,858 numbered places and 503 first-only leaves remain.

Four reader PDFs contain 4648 physical pages. II_FR_lecture 1107 pp., II_FR_complet 1209 pp., II_EN_reading 1112 pp., II_EN_full 1220 pp.. Reader checker: complete. Clean-book checker: not complete: 14380 failures.

The four PDFs and new public and companion close-ups after II-006819 are ordinary ZIP entries. Earlier crops and ledger versions encoded as recipes are reconstructed with their exact recorded SHA-256 values. Many earlier objects are also directly accessible as ordinary members. Earlier per-decision administrative transaction receipts are held in small internal blocks, with a digest and exact address for every individually restored receipt. The two large plain-text inventory tables use bzip2 ZIP compression. The originals together with this single ZIP suffice for restoration.

## Checkpoint 25 of the December 6 continuation

The serial register reaches II-007619 with 13 earlier reader flags. The team examined 300 numbered cases since checkpoint 24, made 217 French and 217 English changes, and recorded 12 reading flags, 11 incidental findings and 1078 check events. 145 new decisions retain alternative readings. II-007620 is next. 13,558 numbered places and 503 first-only leaves remain.

Four reader PDFs contain 4648 physical pages. II_FR_lecture 1107 pp., II_FR_complet 1209 pp., II_EN_reading 1112 pp., II_EN_full 1220 pp.. Reader checker: complete. Clean-book checker: not complete: 14083 failures.

The four PDFs and new public and companion close-ups after II-007319 are ordinary ZIP entries. Earlier crops and ledger versions encoded as recipes are reconstructed with their exact recorded SHA-256 values. Many earlier objects are also directly accessible as ordinary members. Earlier per-decision administrative transaction receipts, crop and ink metadata, and historical proof tables are held in small internal blocks, with a digest and exact address for every individually restored receipt. 482 historical PNG inspection sheets have lossless WebP pixel payloads and individually verified recipes for the original PNG streams. This saved 9,872,368 bytes. Current public JPGs preserve their requested encoding. The two large plain-text inventory tables use bzip2 ZIP compression. The originals together with this single ZIP suffice for restoration.


## Checkpoint 30 recovery

Checkpoint 30 restores the authenticated checkpoint 25 base plus the recovery evidence present at 2026-12-06T16:15:01.760019+00:00. Its official ledger ends at II-007619. See CLEAN_BOOK_II_checkpoint_30_out.md and CHECKED_SINCE_25_AT_30.tsv under evidence/continuation_20261206.


## Conditional recovery instruction from telegram 002

Telegram 002, sent 6 December 2026 at 16:58 UTC and read at the 17:00 UTC checkpoint, adds an instruction conditional on the loss of the workspace. If the workspace has been deleted and its working files are gone, ask each active agent for a full account of its decisions, evidence, edits and work at interruption before it loses context. Save the accounts together as RECOVERED_FROM_AGENTS.md in the recovered workspace. Rebuild from the newest checkpoint and those accounts, check each recovered item against its scan or text, and identify the recovered and unrecoverable work in OPEN_DECISIONS.md. At intake the workspace exists. Its files continue to be the record.


## Checkpoint 31

The 17:00 UTC checkpoint has 8,119 numbered decisions and 18 new or revised flag rows. The per-decision and reading-flag annexes for checkpoint 31 accompany its outgoing telegram.


## Checkpoint 32

The 17:45 UTC checkpoint has 8,644 numbered decisions and 39 new or revised flag rows. The per-decision and reading-flag annexes for checkpoint 32 accompany its outgoing telegram.


## Checkpoint 33

The 18:30 UTC checkpoint has 9,219 numbered decisions and 9 new or revised flag rows. The per-decision and reading-flag annexes for checkpoint 33 accompany its outgoing telegram.


## Checkpoint 34

The 19:15 UTC checkpoint has 9,819 numbered decisions and 10 new or revised flag rows. The per-decision and reading-flag annexes for checkpoint 34 accompany its outgoing telegram.


## Checkpoint 35

The 20:00 UTC checkpoint has 10,069 numbered decisions and 6 new or revised flag rows. The per-decision and reading-flag annexes for checkpoint 35 accompany its outgoing telegram.


## Checkpoint 36

The 20:45 UTC checkpoint has 10,648 numbered decisions and 13 new or revised flag rows. The per-decision and reading-flag annexes for checkpoint 36 accompany its outgoing telegram.


## Checkpoint 37

The 21:30 UTC checkpoint has 11,114 numbered decisions and 6 new or revised flag rows. The per-decision and reading-flag annexes for checkpoint 37 accompany its outgoing telegram.


## Checkpoint 38

The 22:15 UTC checkpoint has 11,447 numbered decisions and 3 new or revised flag rows. The per-decision and reading-flag annexes for checkpoint 38 accompany its outgoing telegram.

## Telegram 006 and continuity of the working edition

Telegram 006 was read from the designated mailbox at the 23:45 UTC checkpoint on 6 December. It corrects the recovery procedure in earlier telegrams. If the working tree is deleted, obtain each reader’s recollection immediately, assemble RECOVERED_FROM_AGENTS.md in the new workspace, restore the latest saved checkpoint, and verify each reconstructed item against its scan or text. Record what was recovered and what could not be recovered in OPEN_DECISIONS.md. Inputs and saved archives are recovered from their original source. At intake the shell was unavailable and filesystem deletion was unconfirmed. All four readers were asked to preserve their accounts.

The native workspace became readable again on 7 December with the canonical ledger still at II-011616, the same last committed entry witnessed before the interruption. The pages, reading transactions and private source evidence survived on the project volume. Temporary mounts were empty, including the physical CP38 ZIP. The frozen CP38 reconstruction records and stage files survived. No edition row has been created or changed on the strength of recollection. The four witness accounts are precautionary records under recovery/telegram-006-witnesses. The saved checkpoint 37 and older complete checkpoint 11 were individually located and their complete SHA-256 hashes verified as donors.


## Checkpoint 44

The mailbox was checked for the 2026-12-07T02:45:00+00:00 boundary. The native edition was pinned at 2026-12-07T02:45:00.030578+00:00, through II-013419. The outgoing report and annexes identify the new source readings and mathematical flags.


## Checkpoint 46

The UTC capture 2026-12-07T04:15:00.002478+00:00 contains 13,919 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 47

The UTC capture 2026-12-07T05:00:00.003736+00:00 contains 14,644 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 48

The UTC capture 2026-12-07T05:45:00.005939+00:00 contains 15,294 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 49

The UTC capture 2026-12-07T06:30:00.056487+00:00 contains 15,790 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 50

The UTC capture 2026-12-07T07:15:00.000436+00:00 contains 16,349 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 51

The UTC capture 2026-12-07T08:00:00.000973+00:00 contains 16,969 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 52

The UTC capture 2026-12-07T08:45:00.008872+00:00 contains 17,469 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 53

The UTC capture 2026-12-07T09:30:00.000658+00:00 contains 17,994 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 54

The UTC capture 2026-12-07T10:15:00.001661+00:00 contains 18,444 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 55

The UTC capture 2026-12-07T11:00:00.842429+00:00 contains 18,901 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.

## Telegrams 007 and 008

Both numbered messages were read from the designated Google Drive folder on 7 December. Telegram 007 discontinued all individual-file deposits. Telegram 008 confirmed the 45-minute schedule. The team now retains working files locally and publishes only the whole scheduled checkpoint, in transport pieces where the provider requires them, with the outgoing telegram prescribed by the original prompt. OPEN_DECISIONS.md records the 11:44–14:11 UTC interruption, four unavailable complete cuts, and verification of the recovered archive and edition.


## Checkpoint 60

The UTC capture 2026-12-07T14:45:00.927663+00:00 contains 19,946 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 61

The UTC capture 2026-12-07T15:30:00.001645+00:00 contains 20,619 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 62

The UTC capture 2026-12-07T16:15:00.001999+00:00 contains 21,177 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 63

The UTC capture 2026-12-07T17:00:00.001002+00:00 contains 21,177 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 64

The UTC capture 2026-12-07T17:45:00.007769+00:00 contains 21,177 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.


## Checkpoint 65

The UTC capture 2026-12-07T18:30:00.004851+00:00 contains 21,177 admitted numbered decisions. The outgoing telegram and its two annexes report source rechecks, arguments, and restoration progress.
