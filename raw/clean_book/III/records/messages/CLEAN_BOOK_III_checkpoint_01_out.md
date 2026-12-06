# CLEAN_BOOK_III checkpoint 01 — outgoing message

## Incoming messages

Message 001 has been taken in. Its attachment fallback instructions were recorded; all four attached archives are intact, and all 9,835 manifest entries match size and SHA-256. No replacement source was needed. The telegram folder is listed again at this checkpoint; the read result is retained with the checkpoint records.

## Work and concrete findings

Part R remains in progress. No Part A scan decision or Part B full-page reading has begun. The 11,440 TODO rows, 22 inherited reader flags, five new source flags and 258 first-only pages remain in the explicit ordered plan.

All 72 inherited standard-test input bundles matched the intake sources and styles. Fresh normalization and lint found zero edits and zero errors. All 85 English-maintenance pages and the 23 inherited new English pages were checked. Sixteen source-line alignment discrepancies were repaired without changing active text; all 2,891 bilingual page pairs have matching effective line counts.

The French reading edition was rebuilt with the restored native runtime and strictly audited: 1,406 pages, all 2,891 sources, no overflow above 2 pt, no missing character, settled references, all 22,298 visible marks linked, and a minimum printed local scale above 70 percent. All 228 pages of the initial visual queue were actually inspected. Two concrete layout defects were found and repaired in both languages: the arrow-label contact at140-2/344 and a single marginal note at140-2/331 that TeX emitted four times. The corrected production compile is certified: two successful passes, 1,406 pages, settled references, zero overflow above2pt and zero missing characters. Current PDF SHA-256 is242fa98224da12c86fb841d2f2f59849b38bbcf128e9079fe07a17e4f1e48079. Actual repair views confirm the one-time note and clear arrow-label gap; the independent whole-book comparison and consolidated acceptance are still in progress.

## Errors in inherited material and their tests

- **CB003 — translation-credit classification:** the old adapter would classify zero pages as newly translated because the CLEAN package already includes the 23 completed English pages. The explicit inherited23-page table corrects that classification. Test: regeneration before new layout fixes reproduces the entire supplied French master byte for byte.
- **CB006 — English line alignment:** 16 inherited page pairs had differing effective source-line counts. Whitespace-only reflow and exact relocation of three nonprinting comments correct the mismatch. Tests: active TeX equivalence, complete comment preservation, exact before/after hashes and all2,891 pairwise line counts.
- **CB007 — layout:** an arrowhead touched the hat/upper T of its own label, and one marginal-note payload inside a mathchoice-bearing text cell printed four times. A 2pt label offset and relocation of the exact note command after the diagram correct these defects. Tests: actual enlarged views, native before/after probes (note multiplicity4→1), inverse source transformations, unchanged payload hashes and source-line counts; the whole-book audit and actual changed-page views are pending or captured separately if completed before this checkpoint.
- **CB004/CB008 — historical evidence limits:** the input deliberately omits historical raw test and visual files. Their existence or inspection is not invented. Intake bindings are verified as inherited evidence; new build and visual claims use fresh hash-bound evidence.

Five possible source inconsistencies encountered during translation maintenance are recorded as CBRF001–CBRF005. They are questions for the prescribed scan review after the22 inherited RF rows, not corrected readings.

## Readings or mathematical claims proved or refuted

None in this checkpoint. CHECK_EVENTS retains the explicit none state. Translation correspondence and layout verification are not checks of manuscript ink or proofs of mathematics.

## Material that could help

No additional source is needed to continue. The omitted historical READERS_III French-reading016 visual ledger and its296-page review plan could clarify additional earlier review contexts, but all fresh mandatory overflow, chapter-run, low-fill and known repair obligations are being checked directly. Their absence does not suspend work.

## Next work

Finish French-reading repair validation and acceptance, then build and check French full, English reading and English full in that order. Part A starts only after the unchanged check_readers.py prints complete. Continue from this checkpoint without waiting for a reply.
