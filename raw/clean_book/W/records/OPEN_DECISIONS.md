# Decisions about execution

## OD-001 — unavailable second attachment
The session reported CLEAN_BOOK_W_part02.zip unavailable. All 774 missing manifest entries are scan images. Recover each required image from its university PDF by the transformation established on a supplied image, and install it only after matching the manifest SHA-256 and size. Source PDFs and whole scan images stay outside every deliverable ZIP. Source retrieval records document URL, hash, page and image transformation. This preserves the exact intended scan witness.

## Response to CLEAN_BOOK_W message001 — W-T1

Message001, dated 2026-12-05 14:28 UTC, was discovered and read during the checkpoint07 message check, at approximately15:00 UTC. Its file is `CLEAN_BOOK_W_in_001.md`, Drive id `1u2kukApzLpX8qah4I2T5Spy1C1aUBLaW`, in the newly present `TELEGRAMS/CLEAN_BOOK_W` folder. The previously checked folder listings through checkpoint06 did not contain that Book W folder. The message accepts the exact scan recovery and requests the attachment failure record below.

### Exact status wording and stage

The attachment handoff in this session reported:

> The following user attachments could not be made available in the workspace.

It also stated:

> See file entries with status unavailable below.

The exact file metadata supplied with that status was:

```json
{"attached_files":[{"uploaded_name":"CLEAN_BOOK_W_part02.zip","status":"unavailable","library_file_id":"libfile_ef531a52807c8191a3b2162c2f0f034b"}]}
```

This was the environment's attachment listing/materialization handoff, before this run opened or unpacked an attachment. It did not supply a workspace path for part02. It did not report a ZIP parsing error, a decompression error, an exception code, or a cause for the unavailable status. The original part02 ZIP has never been available to this run, and it has not been read or unpacked. The quoted status words remain visible in the session's attachment record; they have not been reconstructed from a later filesystem error.

### Every attachment named at the start and the observable byte counts

The start-of-session attachment metadata named the following four files. The handoff records supplied availability and, for the three available files, their workspace paths; they did not include byte sizes. The sizes below were measured from those still-present original upload copies on2026-12-05 at approximately15:00 UTC. They are current exact byte counts. No separate initial-time size log has been located, so this table does not claim a historical size measurement that was not recorded.

| Uploaded filename | Handoff status | Exact bytes observable now | Original upload path |
|---|---|---:|---|
| CLEAN_BOOK_W_part01.zip | available | 23,772,789 | /workspace/scratch/7b633c901510/upload/CLEAN_BOOK_W_part01.zip |
| CLEAN_BOOK_W_part02.zip | unavailable | unknown: no size was reported and no local ZIP is present | no path was supplied |
| CLEAN_BOOK_W_part03.zip | available | 135,702,290 | /workspace/scratch/7b633c901510/upload/CLEAN_BOOK_W_part03.zip |
| PROMPT(20261205-095119).md | available | 19,731 | /workspace/scratch/7b633c901510/upload/PROMPT(20261205-095119).md |

The sum471,438,603 bytes recorded elsewhere is the size of the774 recovered image members. It supplies no compressed ZIP byte count. The current attachment inventory and hashes are preserved in `work/telegram_W_T1_attachment_inventory.json`. The recovery status remains accepted: all774 reconstructed scans match their manifest byte counts and SHA-256 values; all3516 manifest members subsequently verified exactly. The underlying attachment-transfer failure remains unexplained by the available status information.

## OD-002 — scope of returned page corpus
The prompt requires every French and English page after the run and separately excludes unchanged source copies from returned ZIPs. Its explicit exception says requested transcriptions and translations always go in. Return the complete required post-run page corpus, with unchanged readings identified as carried, while excluding other attached sources and scans.

## OD-003 — messages at run start
Read-only Drive discovery found PRO_SOURCES and its TELEGRAMS folder. The latter listed nine subfolders, with no CLEAN_BOOK_W folder and no continuation token. Exact CLEAN_BOOK_W and broader CLEAN_BOOK searches returned no W messages or source package. No message was taken in at that initial check. At the checkpoint07 check, the new CLEAN_BOOK_W folder contained message001; it was read and its W-T1 attachment-status request was implemented under OD-001 and in the outgoing checkpoint message.

## OD-004 — built masters
Use the supplied finished masters and their exact source blocks. The generic edition regeneration script references unbundled archive-wide records; no substitute records will be invented. Targeted integration preserves the supplied edition layout and source projection.

## OD-005 — wrong source pointers and report headings
Several tier1 entries quote report headings or identify a different cote from the table pointer. A source pointer is tested on its actual scan; a misallocated claim receives an individually supported not-on-the-page decision. Generic report headings are linked to identified constituent claims when available and never treated as an authorial mathematical assertion. Original PDF pages1 and2 of cote1 were inspected solely to verify the three out-of-inventory pointers: institutional cover, then blank leaf. No new book pages are introduced.

## OD-006 — source-only claims outside the book inventory
A relocated quotation may be outside the1039-page Book W corpus. Read and document that source with URL/hash/page provenance and small evidence crops, but introduce no extra transcription page into the finished book. An open overwritten source letter is recorded explicitly in the decision and remaining ledger with its actual external location. The nominal book page is unchanged.

## OD-007 — checkpoint packaging of temporary image derivatives
Whole-page rotated/upright scan copies used as temporary viewing aids remain source copies. Exclude them from each ZIP and retain their reconstruction and source provenance. Include requested transcriptions, translations, authored preflight specimens, logs, scripts, calculations and small evidence crops.

## OD-008 — source figures requested as edition content
The two native halftone figures on138/2 replace the supplied schematic renderings in both language pages. Their individually cropped assets and provenance are edition deliverables under out/figures. The checkpoint exclusion for whole-page viewing derivatives explicitly exempts these figure assets.


## OD-009 — recovery provenance and durable checkpoint pieces

The original reviewers reconstructed their retained work after the environment interruption. The recovery receipts distinguish byte-preserved records, reconstructed explanations and later fresh image observations. Recovered inputs were checked against all3,516 manifest entries. A fresh complete verification after checkpoint17 again matched every entry.

The observed Drive upload limit and saved-file single-file limit require transport pieces for the larger checkpoint ZIPs. One exact logical ZIP is split into bounded consecutive byte ranges. The manifest gives each range's size, SHA-256 and MD5 plus the complete ZIP's SHA-256; the supplied reassembly script verifies every range and the resulting ZIP. Each Drive range is read back for size and MD5. Exact archive contents and the prior persistent checkpoints remain preserved. The checkpoint indexes link all parts and verification companions.

Only redundant local transport copies with fully verified persistent copies, fetched source-PDF caches with recorded URLs/hashes, and temporary whole-page viewing caches proven exactly reconstructible from retained native images have been released under disk pressure. Their individual receipts record the checks and exact reconstruction maps. Authored evidence and native manifest files remain preserved. The checkpoint17 disk-full interruption produced an empty transport-copy attempt and one reviewerA JSON; the failed attempts and their repairs are explicit, and the underlying page and ledger boundaries are recorded.

## OD-010 — primary web reference byte provenance

Some primary references were opened through a parsed web retrieval interface that exposes page text and a retrieval identifier without the original response bytes. Their notes give the exact primary URL, section or theorem and retrieval identifier. No SHA-256 of unavailable original bytes is asserted. For fetched PDFs and local source images, the provenance records give the measured original-byte hashes and exact pages or crop transformations. This preserves the actual distinction in available evidence without inventing a hash or packaging another author's source text.

## OD-011 — chronological changes and current-line export

The paired edit journals retain every actual transition, including multiple changes on a single physical line. The supplied finish checker tests each published after-text against the current page. Preserve the complete chronological French and English TSV bytes in a separate historical directory; replay each line from the manifest-bound supplied baseline through its exact ordered edges to the current line; publish one paired current endpoint for each touched line and retain every contributing decision ID and original row index in the endpoint map. The original journal and map preserve each intermediate state. The unchanged finish checker receives exact current after-lines. A hash-bound post-export merge guard prevents later checkpoints from reintroducing intermediate rows or silently accepting source changes.

## OD-012 — current uncertainty inventory and historical records

The final current inventory locates each printed unresolved macro in the corrected page corpus, using balanced arguments and excluding TeX comments. Historical remaining rows, external source pointers, replaced readings and nested aliases remain preserved with explicit mappings. Current rows use the requested open or indecipherable status only where the underlying evidence supports that status. The export retains exact source and ledger hashes, and a separate merge guard preserves its published table across subsequent checkpoints. The inventory process creates no fresh image-view credit and changes no manuscript reading.

## OD-013 — completing the interrupted checkpoint19 after verified recovery

The03:26UTC preparation reserved19, but its process exited137 and its394231808-byte temporary file had no ZIP central directory. No checkpoint19 upload or complete archive existed. Access resumed04:12:11UTC. All3516 supplied manifest entries,2078 frozen source pages,51 assets, recorded journals and the checked post-CP18 plans, scripts, receipts and renders survived exactly. The complete prior preparation is preserved under work/recovery_20261206_0412/interrupted_checkpoint19_preparation. Complete the same reserved scheduled checkpoint19 through the unchanged checkpoint script, preserving the temporary counter18-to19 retry explicitly; do not invent a completed19 or a missed20. The next45-minute work interval is04:57:11UTC. The exact state transition and audit hashes are in CHECKPOINT19_RESUMPTION_DECISION.json. The authored cloud recovery records, their duplicates and their exact text snapshots are also preserved. No source or ledger change is authorized by this recovery decision.
