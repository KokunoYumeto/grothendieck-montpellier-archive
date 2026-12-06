# Book VI checkpoint 07

At 16:19 UTC the project telegram folder held CLEAN_BOOK_VI_in_001.md alone. Its recovery instruction is already recorded and all 3,565 grayscale photographs have their supplied manifest hashes.

## Edition and manuscript readings

- VI_FR_lecture contains 3,565 manuscript leaves on 1,807 sheets. Its largest overflow is 1.44067 pt, missing glyphs total 0, and 211 required printed pages have individual inspection records.
- VI_FR_complet contains 3,565 manuscript leaves on 1,937 sheets. Its largest overflow is 1.44067 pt, missing glyphs total 0, and 283 required printed pages have individual inspection records.
- VI_EN_reading contains 3,565 manuscript leaves on 1,815 sheets. Its largest overflow is 1.44067 pt, missing glyphs total 0, and 332 required printed pages have individual inspection records.
- VI_EN_full contains 3,565 manuscript leaves on 1,943 sheets. Its largest overflow is 1.92929 pt, missing glyphs total 0, and 342 required printed pages have individual inspection records.

The original Part R reader check returned complete on the four accepted books.

The manuscript decision register holds 7 decisions. The full-read register holds 0 first-only leaves. Every recorded change and its English counterpart is included in the checkpoint.

## New findings since checkpoint 06

- R-CHECKPOINT06-DELIVERY. Checkpoint 06 is a single 499,987,871-byte cumulative ZIP with 15,702 stored payloads, 18,001 diagnostic aliases and 3,108 lossless recipes. Every stored payload was rehashed. No complete university PDF, embedded photograph or manifest scan is present. Its durable save succeeded under libfile_71677b75efb48191a1f77f40ce5bbcdb.
- R-PUBLISHED-FR_COMPLET-09. VI_FR_complet was published with 1,937 physical sheets derived from 3,565 source leaves. All 3,565 printed scan references have the correct folio, manuscript mark and original archive link. The largest extension is 1.44067 pt, with 0 missing characters. Every one of the 283 required sheets has an individual observation bound to this PDF. The 15 short sheets have their page-specific explanations in verification/FR_complet/publication09/settled/LOW_FILL_REASONS.tsv. PDF SHA-256 24e666beecd12da7f5740989164b7b430adb449e5c594038a1058d4f22f784b4.
- R-CLOSED-REVIEW-AND-FROZEN-SOURCE-STORAGE. The closed review raster operation released 7,467,008 allocated bytes. A second pass over checkpoint-05-authenticated immutables consolidated 1,520 paths and released 221,356,032 bytes. Both operations preserved their source SHA-256; the original and donor timestamps are recorded under verification/storage/. A further 26 inactive objects (368,788,706 bytes) were moved out of RAM with both paths preserved and reverified.
- R-FRFULL09-NATIVE-COMPARISON. The settled native comparison stopped after writing 1,891 sheets. The continuation verified both PDF identities and the contiguous numbering of 1,883 preserved rows against the hash-bound partial table; the last eight written sheets and all following sheets were checked in the resumed process. The complete result identified only physical sheet 814 as changed among 1,937. See verification/FR_complet/publication09/settled/NATIVE_COMPARISON_CONTINUATION.json.
- R-EN07-PRINT-AFTER-FRENCH-FULL09. The English reading master and three support files were regenerated after French full09 was accepted. Its new settled PDF (6517edc80c44baeca5080ed9eba466f9fc1ea211e8254cb03623dba806746d0b) agrees with the delivered English reading in all 1,815 pages’ text, drawings and links. All 3,565 leaves were printed. The French receipt and supporting hashes were independently matched to the actual deliverables. See verification/EN_reading/publication07/after_FRfull09/ACCEPTED.json.
- SOURCE-CACHE-EXACT-REFILL. The four largest university source PDFs were fetched a second time and compared byte by byte with their retained copies. All 763,461,422 bytes and four SHA-256 values agreed. A real empty-cache request for cote 114 restored the complete 2,102,792-byte source with its recorded SHA. The two native scan paths now restore an absent source atomically after checking its size, SHA and page count. Four temporary RAM cache entries were released; their university URLs and exact digests are in verification/source_inputs/FOUR_ON_DEMAND_WITNESSES.json.
- R-PUBLISHED-EN_FULL-07. VI_EN_full was published with 1,943 physical sheets derived from 3,565 source leaves. All 3,565 printed scan references have the correct folio, manuscript mark and original archive link. The largest extension is 1.92929 pt, with 0 missing characters. Every one of the 342 required sheets has an individual observation bound to this PDF. The 16 short sheets have their page-specific explanations in verification/EN_full/publication07/settled/LOW_FILL_REASONS.tsv. PDF SHA-256 0086ad530294909955ee34c55241017037c93725c1a455afd3eb2b3cb4a964b4.

## Readings checked on the photographs

- Read. VI-000007. Each place has its own ink observation, evidence and reasoning in DECISIONS.tsv.
- Not on the page. VI-000001, VI-000002, VI-000003, VI-000004, VI-000005, VI-000006. Each place has its own ink observation, evidence and reasoning in DECISIONS.tsv.

## Material that would resolve open source questions

All 12,949 listed source files have verified identities. The contents of the four unavailable direct uploads were recovered from the University PDFs under telegram 001 and matched byte for byte. Retrying CLEAN_BOOK_VI_part02.zip, CLEAN_BOOK_VI_part03.zip, CLEAN_BOOK_VI_part04.zip and CLEAN_BOOK_VI_part05.zip would also permit comparing the four ZIP containers. Their Drive metadata and individual member receipts are in verification/source_inputs/.

Please supply the original record for RF33 if a separate thirty-third flag exists. The preserved seven-column table contains 32 logical records, including one with a quoted line break.

For VI-000001 through VI-000005, the full N46 note from MPL_33_098-146_unzipped and its intended cote and scan would identify where the algebraic examples belong. They are absent from 111/5. For VI-000006, the body of the Slips entry in K111-01, with the words or formula it questions, would identify any intended place on 111/17.

VI-000007. The photograph at 162-5/30 confirms the last pair is (X,X). This makes the value of an alternating two-form zero; evaluation on the left uses (X,Y). The French and English retain the two handwritten Xs. The missing K162-5-01 Slips note would identify which formula that editorial heading intended.
