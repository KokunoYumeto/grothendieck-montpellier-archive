# Book VI of the Montpellier archive edition

The four Part R forms passed the supplied reader check. The dated receipt is verification/part_R_complete.json. The complete bilingual source inventory is under verification/part_r/.

| Edition | Current publication | Printed sheets | Source leaves | Required sheets visually reviewed |
|---|---:|---:|---:|---:|
| French reading | 14 | 1,807 | 3,565 | 211 |
| French full | 09 | 1,937 | 3,565 | 283 |
| English reading | 07 | 1,815 | 3,565 | 332 |
| English full | 07 | 1,943 | 3,565 | 342 |

## Transcription and scans

The working edition contains 3,565 leaves in both French and English. The inherited English update list contains 1,637 leaves. The edition has 195 recorded manuscript decisions, 465 additional observations in EXTRA.tsv, and 0 completed first-only page readings out of 1,115.

The original PDFs for all 37 cotes are recorded with their Montpellier addresses, byte counts and SHA-256 digests in verification/source_inputs/official_pdf_downloads.tsv. The separate citation and native-image records identify which original page supplied a crop.

The observation database records when each photograph was viewed, when the proposed reading was first opened and when the decision was committed. The page catalogues under verification/manuscript_observations/view_receipts/ preserve native coordinates, enlargement, rotation and image fingerprints for additional comparison views. Saved close-ups carry their own source receipts under verification/manuscript_crops/.

Telegram 001 supplied the exact JPEG recipe. Every one of the 3,565 native-size grayscale scans was regenerated and matched its file size and SHA-256 in MANIFEST.tsv. Together with the members read from the attached first ZIP, all 12,949 original payload files are accounted for. The per-cote tables are in verification/source_inputs/manifest_reconstruction/.

The entries below preserve the progress of the preceding READERS_VI run and this continuation. Their dates refer to those stages.

## Checkpoint 16 continuation, 6 December 2026

Report prepared at 2026-12-06T05:31:43.196378+00:00. The ordered Part A ledger now contains 195 of27,365 decisions, through VI-000195, and 465 additional observations. Part B remains0 of1,115 first-only pages. There are 198 French change records, 8843 English change/comparison records, 691 flags, and 973 check events. The 100 uncertainty rows describe examined places only. Neither Part A nor the complete task is finished.

New bilingual changes preserve the open e/é accent in the564 margin, the reinforced J/D index at606:44, the author's inclusion sign at608:33, and the actual Phi-prime at616:18. The adjacent563 marginal note remains unchanged after its complete continuation was exposed. Every changed mathematical mark and both new uncertainties have original-source close-ups and receipts. The earlier post15 authorial reference and index findings were replayed from their actual independent observations after the execution host was restored; replay transactions are distinguished from original observation times.

The strict-pullback Q06 counterexample has both a Python finite certificate and an independent JavaScript check. Its scope is explicit: it refutes the removal of Q/Q-prime tests under ordinary strict pullbacks, and does not establish a refutation under iso-comma products or an added isofibration assumption. Formula606(*) has a separate principal-filter counterexample to singleton membership; the cofinite corollary's conclusion remains valid with the corrected point criterion. The product notation k_J is explicitly defined earlier and is mathematically consistent despite its lowered index.

The inherited Part R acceptance stands. The restored French reading, French full and English reading PDFs have passed their complete historical-raster identity audits and have individual new promotion receipts. The English full rebuild settled at1,943 sheets at05:32:04UTC; its342-page identity audit is running, and promotion remains pending. The build recovery status and supplied reader-check receipt, when present, are under verification/continuation/restart_build/. These restored Part R masters do not yet incorporate the later manuscript corrections; integration into all four forms belongs to Part D.

Checkpoint15 was saved durably and was used for the second host recovery. All17,602 ordinary snapshot entries were verified exactly. Its generated inventory and omission metadata are preserved under restart_build/recovery_after_0449/checkpoint15_basis/ so the cumulative checkpoint retains the actual recovery basis. Earlier unavailable historical payloads remain explicitly identified; no vanished PDF bytes are claimed to have been recovered merely because a new PDF is equivalent.

Telegram001 is the latest consumed message; the checkpoint-time listing is recorded separately. Work proceeds from VI-000196 after this timed snapshot.

## Checkpoint 15 continuation, 6 December 2026

Snapshot prepared at 2026-12-06T04:40:42.459742+00:00. Part A is in progress: 184 of 27,365 ordered TODO decisions are committed, with 457 additional observations. Part B has 0 of 1,115 first-only leaves completed. CHANGES_FR has 194 records; CHANGES_EN has 8,839; CHECK_EVENTS has 950. The examined-place uncertainty register is not a census of all unread places. These figures do not assert completion.

The restart streamed all 12,949 original payloads from retained supplied archives and verified their original byte lengths and SHA-256 digests, with zero failures. Native manuscript photographs are restored from those archives on demand. The active tree was moved to temporary storage after the persistent volume ran short; source archives were not deleted. The interruption and locator-provenance corrections are recorded in OPEN_DECISIONS.md.

The accepted Part R editions stand. The current French reading and French full PDFs have been rebuilt from the accepted fixed inputs, with 1,807 and 1,937 pages respectively. All 211 and 283 historically inspected page images match their recorded hashes exactly, and the complete maps, fill tables, links and scale tables match. Their current PDF byte hashes differ from the historical PDFs; each restored PDF and log has a separate PROMOTED_RESTORATION.json. Historical acceptance receipts are unchanged. English restoration is in progress; the full four-book reader check will be rerun when both English outputs have settled. No new visual inspection is claimed by raster equivalence.

Decisions VI-000179 through VI-000184 preserve the actual ink. Three separate EXTRA observations retain the tiny zero at 157-5/382, the shortened reference at 386:26, and the indexed supremum at 386:31, with differentiated authorial flags and reasons. New candidate work on 157-5/384, 558, 562–564 remains uncommitted unless explicitly present in the decision ledgers.

The cumulative checkpoint is built from the two actual supplied checkpoint-14 split archives plus the current work. Four previously unlisted diagnostic omissions were recovered with exact historical hashes. Earlier PDFs and page images explicitly omitted from the supplied checkpoint remain identified as unavailable historical originals; this continuation makes no exact-parent-ZIP claim. INHERITED_UNMATERIALIZED.tsv and INHERITED_UNRESOLVED_DEPENDENCIES.tsv make those limits explicit. Original scans, source documents, downloaded runtime and earlier ZIPs are excluded.

Telegram 001 remains the latest consumed message. The checkpoint listing on 6 December found no higher-numbered telegram. Work continues after this checkpoint.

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

## Part R restoration completed after checkpoint16 freeze

At05:35:18UTC on6December2026, the supplied reader checker returned complete, exit0, with empty stderr. The fourth restored PDF, English full, was promoted at05:35:16. All four books cover3,565 source leaves; their1,168 historically required page-image hashes and complete source maps, fill, link and scale records match the accepted evidence. RESTORATION_COMPLETE.json and SUPPLIED_READER_CHECK.json under verification/continuation/restart_build/ preserve the exact results. These new receipts and the English full promotion postdate checkpoint16 and will enter checkpoint17. The source corrections made in Parts A–C remain for Part D integration.

## Checkpoint17 continuation state

At the checkpoint boundary preparation, the cumulative registers contain DECISIONS=209, EXTRA=469, CHANGES_FR=202, CHANGES_EN=8847, FULL_READ=0, READING_FLAGS=709, REMAINING=101, CHECK_EVENTS=998. All four PartR restorations and the successful supplied reader-check receipt are now present. Main decisions finish through209. The separately authenticated external210/211 observations are registered;210 is compared but neither is decided at this preparation time. The3,565 supplied page count and7,130 bilingual-file count remain unchanged. No first-only page has yet been completed and PartD integration remains outstanding. The work continues after the timed checkpoint.

## Continuation checkpoint18 (6 December2026)

Current cumulative work:222 main decisions,478 EXTRA rows,207 French changes,8852 English change/comparison records,0 first-only full rereads,731 reading flags,103 examined remaining doubts,1032 check events. The next main item is VI-000223. All four PartR restorations and their complete supplied reader check stand; PartA/B and corrected PartD integration are unfinished. The checkpoint18 outgoing message and state receipt distinguish new literal readings, mathematical counterexamples, meaningful unlocated report claims and future reader preparation. The work continues after this timed snapshot.

Checkpoint18 saved after byte-preserving ZIP-LZMA recompression:533922841 bytes; SHA256 764f2e60a3ee1ba9c245a474087d4940db1a161740e201c153144e74855389e8. Frozen snapshot contents are unchanged (222 main decisions,478 extras). Save receipt and complete recompression audit are under verification/continuation. Python zipfile readback verified all18712 member hashes. Next checkpoint due 2026-12-06T07:47:31+00:00.

## Scheduled checkpoint19 preparation

Current committed state:236 ordered main decisions,485 EXTRA rows,209 French and8854 English change/comparison rows,0 FULL_READ rows,752 reading flags and105 remaining decisions. CHECK_EVENTS now1084. The four restored PartR books remain available; their earlier supplied reader check printed complete. PartsA/B and final PartD integration remain unfinished. The237–240 registration scripts are prepared but unrun, and the241–244 contexts and conditional mathematical review are preserved. The due-time archive attempts and lossless bounded-memory policy refinements are recorded under verification/continuation/checkpoint19_packaging/; no durable checkpoint19 save is asserted in this preparation entry.

## Scheduled checkpoint24: cumulative state through254

Current committed state:254 ordered TODO decisions,500 EXTRA rows,211 French changes,8856 English change/comparison rows,0 full first-only rereads,785 reading flags,106 examined remaining doubts and1154 check events. The next main decision isVI-000255. All four accepted PartR PDFs remain unchanged and available; the earlier supplied reader checker returned complete. PartsA/B and corrected PartD integration are still in progress. No final-completion claim is made.

After execution-host loss, the last durable19 was restored and subsequent work through254 was reconstituted from surviving files, exact source identities and retained reading/proof records. New timestamps mark new registrations, not invented earlier image displays. The two paired changes since19 are012 F and052 doubled question punctuation; exact bilingual hashes and line checks are retained. The next255–257 native packet, completed reader stages and mathematical preparation are included without crediting uncompleted decisions or full rereads.

The complete24 logical capture uses the established supplied-CP14/current-overlay procedure. Its new compact representation has a separately documented exact restorer, full target-oracle comparison and physical readback. All four current book PDFs remain ordinary ZIP files; other exact outputs may use an original-attachment member or a fully verified native-crop/PDF-delta recipe. The seven original attachments and declared software runtime suffice for the new layer; checkpoint19 is not a restoration dependency. Use the final COMPACT_RESTORE_24 README and verification receipts to restore that layer before the inherited diagnostic aliases. No complete source PDF or original scan cache is redistributed. The final save identity is necessarily recorded after sealing this snapshot.

## Newest saved continuation checkpoint

Checkpoint24 was saved successfully at13:56:15UTC on6December2026. Its109,874,685-byte compact archive restores every captured logical member from this ZIP, the seven original supplied attachments and the declared software; it does not depend on an earlier checkpoint. The four PDFs can be opened directly. Full comparison and final physical verification are in the archive supplement. Current committed decisions remain254; subsequent reading and proof work is ongoing.

## Scheduled checkpoint25: cumulative state

At 2026-12-06T14:41:25.759320+00:00, the ordered record reaches VI-000257; counts are {"CHANGES_EN": 8856, "CHANGES_FR": 211, "CHECK_EVENTS": 1179, "DECISIONS": 257, "EXTRA": 506, "FULL_READ": 0, "READING_FLAGS": 794, "REMAINING": 106}. The four accepted PartR PDFs remain unchanged; PartA/B and final corrected PartD integration continue. No first-only full reread or final completion is asserted. The next main id is VI-000258.

All67 outer control/work members of the saved24 archive now accompany the current tree, including prior maps, proofs, code and diagnostic patches. The numbered successor tools retain the exact restoration contract, with an explicit number and v2 namespace binding. Root reviewed the complete diff and independent report;32 builder checks plus5 independent changed-gate cases passed. This does not substitute for25's own full production comparison and post-seal readback. The separate compression measurement did not change the writer.

## Checkpoint25 saved successfully

The complete scheduled25archive was confirmed saved at 2026-12-06T14:48:22+00:00:127,858,392bytes, SHA256398f371e1b3b758ae7007a7ef6ca27da88f92d4ea4e0c841b3b73bd9b023092b. All20,221logical members and1,132,209,342decoded bytes passed full immutable-capture comparison with metadata/order; all1,963final physical members passed post-seal hashing. Four current PDFs remain ordinary. The original-capture oracle is not a restoration input. The compact25layer uses only the seven original attachments and declared software. The complete prior24outerwork supplement is included.

The next timed26deadline is 2026-12-06T15:33:22+00:00; no milestone trigger or new idle exclusion is introduced. Telegram check at 2026-12-06 14:49:35 UTC still found only consumed001. Drive was not attempted because the verified artifact exceeds the known100MiBlimit by23,000,792bytes. Saved25contains the257/506capture state; later408exponent markup and258–260decisions are explicitly post-capture work. No earlier checkpoint or original ZIP was changed.

## Scheduled checkpoint26: cumulative state

At 2026-12-06T15:33:22.066610+00:00, the ordered record reaches VI-000264; current counts are {"CHANGES_EN": 8859, "CHANGES_FR": 214, "CHECK_EVENTS": 1196, "DECISIONS": 264, "EXTRA": 508, "FULL_READ": 0, "READING_FLAGS": 803, "REMAINING": 109}. The next main entry is VI-000265. The four accepted PartR books stand; ordered PartA, PartB and final corrected PartD integration continue. No final completion is asserted.

All67 outer control/work members of saved24 and all48 of saved25 accompany the current tree, including their maps, complete proof records, programs and patch blobs. The26 packaging programs, measurements and closed independent review are staged with exact file identities. A physical-payload encoding layer preserves the inner logical restoration contract and keeps the current four PDFs ordinary. Its actual production output must undergo the full logical comparison against this immutable snapshot and complete final physical readback before saving.
