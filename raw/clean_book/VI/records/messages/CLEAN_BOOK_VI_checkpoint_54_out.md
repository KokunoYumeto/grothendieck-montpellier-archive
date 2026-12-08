# CLEAN_BOOK_VI checkpoint 54 — ongoing work

## Incoming messages and scope

Messages001–011 consumed; latest poll01:29:32 UTC found no later message. Messages010–011 confirm that all omitted historical crops are held by the user except nine explicitly named IDs:022,055,063,069,077,127,129,150,151. These nine now receive fresh, dated source checks. They are not reconstructed historical crops or renewed checks of the other completed items. Message011 also requires encoding and evidence audits throughout the output. Published FR/EN text, alternatives, struck text and DECISIONS.reading remain the math-format scope; working notes remain as written under009.

## Findings and repairs since checkpoint53

| Defect kind / counting unit | Found | Fixed or current status |
|---|---:|---|
| Mathematical notation in DECISIONS reading cells |166 cells|166 repaired:150 outer math wrappers and16 special TeX fragments; actual render review for special fragments, including corrected label-side handling for119.|
| Editorial notices occupying reading fields |53 cells|53 notices preserved exactly in NONREADING_CONTEXT.tsv; reading cells cleared only for accepted `not on the page` entries. No manuscript passage invented;11 earlier empty absence cells remain empty.|
| Missing own saved crop for current-run decision |5 IDs|5 repaired and actually viewed:446–449,452; all12 current main decisions and15 current EXTRA rows have valid own JPEGs.|
| Definite published-text math formatting, committed paired batch |44 French physical lines plus44 English lines;176 master occurrences|264 exact line repairs committed for reviewed103/104/105 passages and the repeated135 heading. All four masters mapped within source blocks; line alignment and prior accepted change spans preserved.|
| Specifically identified historical evidence deficiency |9 IDs|Fresh native crops actually viewed for6 IDs covering4 physical targets; observation events registered. Final decision reconciliation/REPAIR entries remain pending for all9. IDs022,127,129 still await fresh views.|
| Encoding suspect characters in initial published-text scan |3 lines among7134 files|All3 are literal Â inside explicit reading alternatives; no encoding repair inferred. Broader escaped-character and whole-output audit remains pending.|
| Scanner false-negative examples |EGr across deletion markup; sentence-final variables; variables adjacent to abbreviation|EGr source and master occurrences corrected in the committed batch. Two exclusion-rule/cache issues require a supplementary scan; no full-book audit completion claimed.|
| Incomplete master mapping procedure |1 procedure|Exact matching missed edition-transformed lines. Replaced by source-block edition projection for every committed source repair; all264 line repairs include paired propagation.|

REPAIR.tsv has488 rows:166 math cells,53 reading-context removals,5 crop-reference cells,88 source lines and176 master lines. Each record gives exact before/after and its check. Uncommitted proposals are explicitly pending, not counted as fixed. Parser bracket/half-open-interval false alarms were also corrected; diagnostic histories are retained. Historical source decisions remain unchanged except reading-field formatting/context cleanup. Six new native-observation events certify only their actual views, not completed re-adjudications.

## State and next work

PartR had reached the supplied reader checker’s `complete` before PartA began. The four PDFs currently remain that last accepted PartR build. The masters now include the264 formatting repairs and require rebuilding/inspection; the PDFs are not claimed synchronized to those latest master bytes. PartD integration of manuscript reading changes remains pending.

No new main decision was added during this audit interval. The next ordered row isVI-000455 (117/021); its source-only observations and mathematical certificates are already saved. PartA resumes after the required corrective audit. FULL_READ remains0/1115; no native crop view has been counted as a full leaf reading.

Pending exact proposals include the resolved original-English134-2 batch and shared134-5 five-pair batch, both requiring root review before commit. Continue the corrected scanner’s coverage review, the six-target/nine-ID native adjudications, the whole-output evidence audit and rebuilds; then resume the saved117/004 and117/010 incidentals and ordered117/021 decisions. The needed six source JPEGs for the nine-ID correction are present and matchMANIFEST; no additional source request suspends work.

No mathematical statement was newly proved or refuted in this interval; the previously registered455–458 certificates stand as dated checks, not new discoveries. No scan-source reading is promoted merely because its mathematics suggests it.

Checkpoint54 is a complete cumulative capture of current deliverables and documentation, with supplied archives/full scans and previous checkpoint ZIPs excluded. Work continues after the save.

## Exact live ledger counts

- DECISIONS: 454
- EXTRA: 708
- CHANGES_FR: 329
- CHANGES_EN: 8976
- FULL_READ: 0
- READING_FLAGS: 1242
- REMAINING: 207
- CHECK_EVENTS: 2088
- REPAIR: 488
- Remaining ordered TODO rows:26911


### Scheduled capture storage recovery

The first checkpoint54 ZIP attempt at the01:31 boundary failed with `OSError: [Errno 28] No space left on device`. The incomplete attempt is retained outside deliverables with size/SHA receipt. Duplicate downloaded CP14 source packages were relocated to the separate temporary filesystem with exact hash verification and original-path links; no accepted checkpoint, attachment, source scan or deliverable was deleted. This retry is the same scheduled checkpoint, not an additional early checkpoint.
