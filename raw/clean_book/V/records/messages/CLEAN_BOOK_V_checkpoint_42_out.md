# CLEAN_BOOK_V_checkpoint_42_out

**Incoming message 009 is acknowledged. It ends the formatting pass and withdraws the repair hold. Part A resumes in the prescribed file order, with mathematical places first and each page's places handled together.** Numerals, prose words, labels and names are not queued for rewrapping. A mathematical formula or symbol outside math mode is corrected when its page is open for its places.

## Current, verified state

At 2026-12-08T03:25:06.315619+00:00, the restored canonical tables contain **4,577 of 14,451 original identities**, with **9,874 still absent**, and **4,993 total decision rows** including EXTRA records. The paired change journals contain **2,675 French and 2,675 English entries**. `REPAIR.tsv` contains **4,985 events**, a delta of **9** from the saved checkpoint 41. Repair events may update the same cell more than once and are not manuscript-decision counts.

There are **62 of 84 first-only full-read records**, with no new full-read claim or new original decision from restoration. The previous checkpoint's temporary repair hold is superseded by message 009; recovery itself does not confer additional reading credit. Four final editions remain unfinished.

## Outage boundary and recovery

The executor failed during the attempted checkpoint 42 capture. The unverified partial capture and work stored only after checkpoint 41 did not survive. The coordinator restored checkpoint 41 and verified all **6,502 payload files** against its recorded manifest. The source inputs were restored separately from authenticated originals. This checkpoint is based on those restored bytes and the explicitly recorded narrow recovery below.

The lost interval had reported 1,502 formatting operations, 606 source-write events and 307 paired journal entries. **Those changes and their lost probe receipts are not claimed as current or preserved.** The withdrawn numeric/label/axiom rewrapping is not replayed. Prior audits and documentation carried in checkpoint 41 remain historical, with their original scopes and timestamps.

Two specific syntax defects were recovered in both languages: the grouped exponent in `121/121_scan004.tex` and the terminated arrow command in `156-5/156-5_scan043.tex`. The four exact source preimages and both journal preimages are retained in `run_support/recovery_cp42_v_syntax/`. Two paired standard journal entries record these changes. The two affected current reading cells were refreshed by the coordinator, and the reading-only missing delimiter was separately recovered. Neither recovery changes the manuscript ink, alternatives, statuses or decision count.

The initially unavailable runtime was recorded honestly as a blocked probe. After the coordinator restored the exact pinned dependencies, a **fresh four-current-page LuaLaTeX probe passed**, with all four page markers and no missing-character report. Its receipt is `CURRENT_SOURCE_PROBE.json`. This current result does not reinstate the lost whole-table probe or certify a final edition layout.

Message 009's two named records, V-001648 and V-002914, already carry the full actual current French text of **150/150_scan014.tex** in the restored checkpoint. The coordinator verified their exact source equality; no synthetic reading or repeated patch is needed.

## Active reading boundary

The preserved `continuation_cp38_1564_018019` shard is active only for **156-4/019**: 31 original places, 45 recorded actual crop observations and a detailed provisional review, with zero committed019 decisions or edits. Its French/English stage bytes still exactly match the current canonical baselines. After restoration, the whole source and the three lower-note rotated context crops were actually viewed again, and the current paired text was read. The intersecting lower annotation still needs exact word-to-target mapping; it is not credited as resolved merely because a crop exists.

Ordered disjoint allocations are lead019, root022–023 and helper024–025. These staged reviews do not count as new decisions until their page-coherent records and paired edits are genuinely completed and integrated. No repair queue blocks this source work. Existing omitted historical crops remain governed by the archive's explicit retention exception; they are not recreated.

`PROGRESS_CP42.json` records exact current counts, table hashes and the fresh syntax scope. The coordinator records the actual delayed capture, incoming poll and durable save receipts. Continue Part A after the brief capture freeze. This is unfinished work, not a completion claim.
