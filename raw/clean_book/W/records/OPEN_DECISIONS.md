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

## OD-014 — continuation from checkpoint 19 on 6 December 2026

The continuation began at approximately 16:33 UTC (17:33 Europe/Berlin). The first scheduled checkpoint is 20 at 17:18 UTC, forty-five minutes of active continuation work after the start. The inherited run state is preserved verbatim in `work/continuation_cp20/inherited_run_state.json`. The checkpoint19 output tree was relocated without altering its source-page bytes to the package layout `out/`; scripts derive their root from that layout. Historical absolute paths remain historical records. New execution receipts use the current actual paths. All previously completed reading decisions stand and are checked by their saved integrity bindings; extracting records does not create fresh scan-review credit.

## OD-015 — missing continuation scan archive and observable attachment status

The attachment handoff reported these exact words:

> The following user attachments could not be made available in the workspace.

> See file entries with status unavailable below.

The missing file was `CLEAN_BOOK_W_SCANS_REMAINING_part01.zip`, metadata status `unavailable`, Library file id `libfile_d357a511a90c8191b568265fdb7465f9`; no local path or byte count was provided. This status preceded opening or unpacking the archives. The environment supplied no cause for that handoff failure. Its later authenticated Drive copy is 446,145,751 bytes, and the connector returned: `HTTP error prior to action invocation. HTTPException: 413: File too large to download: 446145751 bytes exceeds the 268435456-byte limit.` No approval window was requested. The attachment record and each available file's measured bytes and SHA-256 are in `work/continuation_cp20/ATTACHMENT_AND_RESTORE_RECEIPT.json`.

| Available attachment | Measured bytes |
|---|---:|
| `CLEAN_BOOK_W_CONTINUE_CP19_part01.zip` | 301,368,995 |
| `CLEAN_BOOK_W_CONTINUE_CP19_part02.zip` | 104,846,716 |
| `CLEAN_BOOK_W_CONTINUE_CP19_part03.zip` | 35,774,063 |
| `CLEAN_BOOK_W_part01.zip` | 23,772,789 |
| `PROMPT(20261206-163052).md` | 22,964 |

The 2,477 supplied nonimage manifest members verified exactly before scan recovery; all 1,039 scan members were absent from the successfully attached packages. Recovery uses the directly downloadable original third archive and, for other members, the cited university cote PDFs and the prescribed largest-image / grey / autocontrast cutoff 1 / JPEG quality 85 transformation. Each installed scan must match both its manifest byte count and SHA-256; recovery receipts record exact source URLs, PDF hashes, page/image locators and matches. Source PDFs, whole scans and original packages remain outside returned ZIP payloads.


## OD-016 — Exact recovery of the complete scan corpus and omitted evidence

The continuation attachment handoff and subsequent Drive size-limit failure are documented in OD-015. Recovery is now complete. Every one of the 1,039 scans matches both the byte count and SHA-256 in the original MANIFEST.tsv: 265 came from the original CLEAN_BOOK_W_part03.zip on Drive; 774 were reproduced from the university cote PDFs by the exact largest-image, L, autocontrast(cutoff=1), JPEG quality85 procedure prescribed by the prompt. Individual PDF addresses, hashes, source page numbers and output checks are in work/continuation_cp20/scan_recovery/SCAN_RECOVERY.tsv and source_<cote>.json. Temporary HTTP503 responses for cotes158 and22 were retried successfully. No replacement scan was used before exact verification.

The continuation transport also omitted51 frozen figure assets and four comparator crops referenced by DECISIONS.tsv. The original checkpoint19 transport manifest, central directory and relevant verified segments supplied those exact bytes. All51 figure hashes equal the coordinator source freeze; the four comparator entries pass their original ZIPCRC checks. See frozen_figures_recovery_receipt.json and comparator_crops_recovery_receipt.json in the same recovery directory. This is recovery of inherited evidence. It adds no manuscript reading or full-read credit. Source PDFs, supplied whole scans and original transport parts remain outside the deliverable tree.

## OD-017 — Specific decision explanations and a strict metadata successor

The inherited decisions contain26 groups of repeated decided_by text, affecting92 rows. The supplied checker reports the three groups repeated more than five times; the prompt prohibits every repeated reason, including the23 smaller groups. The continuation therefore reviewed all92 retained evidence locations and their actual TODO allegations. Reviewers displayed each retained crop separately and recorded the precise stroke, source position and candidate limit in its proposed explanation. For W-003163 and W-003164 a wider native context confirms that their tight crops share one dark cluster; the two new explanations explicitly retain that unresolved overlap. All previous indecipherable decisions remain in force. The retained seen cells are historical observations; the new receipts openly state that prior candidates were known.

Root accepted all92 proposals and applied only decided_by, in both the central table and each owning reviewer shard. Every other decision cell, all2,078 FR/EN source files, all51 figures, all full-read rows, both endpoint journals, all chronological journals and all uncertainty rows remain exact. The complete before/after cell mapping and original table copies are under work/continuation_cp20/integrity/. The final source-freeze receipt and original export directories are preserved verbatim. A new coordinator receipt, work/FINAL_SOURCE_FREEZE_20261206_CP20_METADATA.json, binds the amended explanation hashes. Successor export directories copy the exact historical maps, replay receipts and endpoint/current tables; their strict guards bind this new metadata state. The guard program and supplied checker were unchanged. Both guards pass after installation. No source certainty or new proof credit is inferred from this metadata amendment.

## OD-018 — Relocated historical visual evidence

Original checkpoint19 page images and PDFs omitted by the continuation are being recovered by their original archive entries and hashes. The earlier actual-view receipts remain unchanged. The carry-forward tool now resolves the single explicitly supplied old out-root prefix to the present out root and verifies the original observation-file hash; its prior program is preserved under continuation_cp20/integrity. A visual pass can be carried only when every byte of the new rendered PNG, its dimensions and its DPI equal a previously actually inspected passing image. Prior issue pages receive no such credit. Changed pages require actual display and a new observation. This path relocation changes no historical observation or image hash.


## OD-019 — Measured low-fill repairs and rejected orientation trial

Candidate03 strict French/English reading builds pass their log/input gates, but actual low-fill images reveal oversized stock-table reservations, isolated program-array endings and residual empty paragraphs from deleted French83/77 material. The permitted change is an explicit reversible master-only layout map. The complete source pages, source rows, fonts and semantic marks remain frozen. A repeat of the stock-table header is a presentation copy of its exact seven original header cells, with an explicit projection back to those cells. The32 original113/11 rows gain legal page boundaries without changing row text.

A shared105 landscape scope from19 to41 was tested with an exact inverse and13,712 unchanged monospaced glyph/font/size entries. Actual output increases page count and moves the short six-row ending to105/41. This trial is rejected; its artifacts and observations remain in the output history. Smaller row-boundary repairs will be tested against the accepted narrower orientation. The whole native107 coordinate drawings, the five-tigers image and the162-1/3 tall canvas keep their connected source geometry. For63/97 the preceding page has45.8pt available while the surviving heading alone measures59.3pt, so the final sparse chapter-ending reading page remains. All these dispositions are layout decisions with measured evidence; no manuscript reading or new mathematical proof is asserted.


## OD-020 — Telegrams002 and003 received at checkpoint20

The authorized folder listing at17:17:48UTC exposed messages002 and003; both were read and their exact contents preserved in work/continuation_cp20/checkpoint_prep/. Message002 adds an agent-memory reconstruction procedure only after loss of a workspace holding this run's own files. Message003 limits that procedure further: available files must be obtained as files. This run's working files exist, so that reconstruction procedure has not been invoked. All present recovery used archive/PDF bytes with manifest verification.

Message003 supplies PRO_SOURCES/ARCHIVE/40_CLEAN_BOOK_W_CONTINUE_CP19/split/, containing200MiB consecutive transport parts and SPLIT_MANIFEST.json with part/whole sizes and SHA-256 values. The continuation already obtained the original CLEAN_BOOK_W_part03.zip and the original checkpoint19 transport parts from Drive, as recorded in SCAN_RECOVERY_RECEIPT.json and all_cp19_omitted_assets_recovery_receipt.json. It regenerated the remaining native scans through the original prompt's prescribed university method and verified all1,039 scans. The newly supplied split route will also be used to retrieve and verify the missing consolidated scan attachment after the current checkpoint snapshot; no retrieved byte will replace an already verified scan without an equality check. No source reading is reconstructed from agent memory.


## OD-021 — Retry of the same scheduled checkpoint20 preparation

The first scheduled checkpoint20 invocation reserved20 and wrote its progress report, but stopped before ZIP creation at the inventory path. A new specimen-filter loop reused the script's top-level `name` variable, replacing the checkpoint stem with the final PNG path. The exact exception, prior scripts, reserved run state and reports are preserved under work/continuation_cp20/checkpoint_prep/failed_attempt_01. No checkpoint20 ZIP or persistent save existed. Correct the shared predicate variable names, verify that it preserves the checkpoint's control variables, and retry this same reserved20 with the original17:18UTC due boundary and next18:03UTC boundary. This does not create an extra checkpoint or alter any manuscript/source-review record.


## OD-022 — Telegram003 verified split archive received

At2026-12-06 17:28UTC the continuation retrieved `CLEAN_BOOK_W_SCANS_REMAINING_part01.zip` through the newly supplied Drive folder `PRO_SOURCES/ARCHIVE/40_CLEAN_BOOK_W_CONTINUE_CP19/split/`. The retrieved `SPLIT_MANIFEST.json` is2,189bytes, SHA-256 `ca191270636cd0665757218234e02772d0a78607882f51c493251c04e92ed323`. All three numbered parts passed their listed byte counts and hashes; their joined ranges were reread and verified before each temporary part copy was removed. The completed archive is446,145,751bytes, SHA-256 `f2280c7d5b8c74e13dd2c7b9c52e7b52c7b2ea379033bab677e62a77b63655e0`, matching the manifest exactly. The source URLs, sizes and hashes for all three retrieved files are retained in `work/continuation_cp20/scan_recovery/TELEGRAM003_SPLIT_RECOVERY_RECEIPT.json`.

The joined archive contains765 image entries and no other entries. Every image was read with its ZIP CRC check, compared byte-for-byte to the existing scan, and matched to the supplied source-manifest size/SHA-256. No existing scan was overwritten, no extra scan was extracted, and no new reading or visual-review credit was created. The earlier recovery of all1,039 scans remains in place. The archive's765-entry scope is explicitly recorded and does not replace the earlier1,039-file manifest audit. No workspace was lost and no agent-memory reconstruction was used.

The original attachment handoff failure and subsequent413 error remain historical facts under OD-015. This later successful split download resolves access to the consolidated source archive through a different, documented transport route. The joined source archive stays under `/tmp/clean_book_w_recovery/telegram003/`, outside the deliverable tree. The previously verified original part03 source ZIP and all original checkpoint19 transport segments remain intact; available space made their removal unnecessary.

## OD-023 — Preserve authored flow trials with exact render bindings

The existing checkpoint predicate recognized the first CP20 specimens and the broad candidate04 orientation trial, but did not yet recognize the later authored flow trials under `cp20_flow_trials57_40` and `cp20_flow_trials105`. Their page images document both successful repairs and rejected alternatives and therefore belong in every later checkpoint and final payload. The predicate and its verbatim helper now admit PNGs only in those two exact directories after checking every authored TeX hash, every compiled PDF hash, each image hash, its physical page,120dpi and pixel dimensions, with equality between the present PNG set and the binding-row set. Uncompiled TeX proposals remain explicit null-PDF entries and cannot qualify an image. This introduces no whole-source scan exception and grants no actual-view credit.

The original selector programs remain under `integrity/before_flow_render_filter`. An initial code-compilation check found an indentation error in the new statement before any checkpoint or archive ran; the failed program pair and error are preserved under `flow_filter_failed_attempt_01`. The corrected pair compiles, and `FLOW_RENDER_PAYLOAD_EQUIVALENCE.json` proves identical ordered included paths and excluded path/reason rows on the actual current tree. A new comparison will bind the final stable tree before sealing. Checkpoint20 remains unchanged; these later trials and selector records enter subsequent preservation and the final deliverable.

At17:46UTC this same gate was extended to the separate, exact `cp20_flow_trials57_42` directory, whose four authored TeX/PDF pairs and20 PNGs have the same complete bindings. The preceding two directories and all their referenced binding files remain unchanged. `STOCK42_RENDER_FILTER_EXTENSION.json` preserves the old/new program hashes; `STOCK42_RENDER_PAYLOAD_EQUIVALENCE.json` records exact ordered predicate/helper equality on the current tree. The final stable-tree check remains required.


## OD-024 — Telegram004: smaller checkpoints and one whole saved archive

Message004 was discovered in the authorized folder after checkpoint20 publication and read from its exact raw1,180bytes, SHA-256 `1de9ad08eaa9091c105d0b954519a968d2b5b00d71c0caa22df1fb69c0002922`. It was sent at17:38UTC while checkpoint20 transport uploads were underway. The first whole-file save had failed explicitly at the direct tool’s536,870,912-byte limit; checkpoint20’s1,014,407,075bytes were therefore preserved as13verified83,886,080-byte-or-smaller transport parts under standing OD-009. Publication finished before this message was read. The sealed ZIP, existing saved parts and all receipts remain unchanged; checkpoint20 will not be posted again. Chat delivery gave the whole-file link and download index, with no individual part postings.

For the next checkpoint, audit the exact archive members and compressed-size contributors, remove actual unchanged input copies from the selected payload, and use the documented Library prepared-upload method for the single whole ZIP. The private-file helper is the supported route for a request the direct file action could not handle; its actual outcome must be verified before claiming a successful whole-file save. Drive transport remains one numbered set of parts, each below100MB, with one whole/part SHA-256 manifest and the outgoing message. The45-minute schedule remains unchanged.

The original prompt explicitly requires every post-run French and English page and says requested transcriptions, translations, editions, notes, programs and figures always go in; telegrams cannot authorize a smaller final deliverable. Accordingly all1,039FR and1,039EN output pages remain represented. Their exact map from the supplied source corpus consists of the recorded frozen edits and the byte-identity map on unchanged pages. Separate supplied scans, original source archives, previous checkpoint archives, external papers and caches remain outside the selected payload. This resolves the phrase “pages you changed” without discarding the complete output corpus expressly required by the task. All authored evidence remains recoverable with its exact path and bytes; any storage transformation requires a complete inverse and verification.

The exact size audit is now complete in CP20_PAYLOAD_SIZE_AUDIT.json. No supplied whole scan, knowledge image or external sourcePDF matched the selected archive. Its size is chiefly authored build history and visual evidence.129historical source-identical build programs total500,144compressed bytes and remain represented as the requested program/build history. The selected file set is retained. From checkpoint21 onward the ZIP compressor uses DEFLATE level9 instead of6; decompressed member bytes and paths remain the same and are checked. The previous packager programs are preserved under checkpoint_prep/before_cp21_narrative. No unmeasured size saving is asserted.


## CP20-OD025 — Checkpoint 21 whole-file save unconfirmed

The trusted current Library prepared-upload writer was invoked once for the verified 1,226,824,828-byte checkpoint21 ZIP (SHA-256 dd74c613c424066d451521e88a928b8e5d890e89aecc66d04d4ab7218e298b8a). It returned `Library write did not complete successfully; do not retry`. The runner discarded the child output on its nonzero exit; no more specific cause is claimed. No identity xattrs were applied and the subsequent metadata list contained no file created after18:00UTC. This does not establish a successful save or authorize a duplicate attempt. The Library skill prepared-upload instruction forbids retrying or changing routes after an unconfirmed outcome, so that single-file save is left unconfirmed while the intact local ZIP and separately authorized Drive parts are retained. The task and book checks continue. Evidence: work/continuation_cp20/publication/checkpoint21/CP21_WHOLE_LIBRARY_UNCONFIRMED.json. No checkpoint is replaced or reposted.


## CP20-OD026 — Exact historical storage sharing and verified source-transport release

At2026-12-06 18:19–18:24UTC, root authorized reclaiming storage only from the bounded192-group immutable historical duplicate set and two verified downloaded source transports. The first rule required equal stored modification times as well as equal bytes, mode, owner/group and xattrs; it admitted four pairs and saved57,720,832 allocated bytes. Root then explicitly authorized differing stored mtime in that same immutable scope only through a per-path before/after record and exact copy-out inverse. This extension admitted409 further atomic replacements, saving258,809,856 allocated bytes. No current book, current source page, current reviewer receipt or canonical ledger became part of the link set. The605 retained historical paths have identical content hashes before and after, totaling316,530,688 allocated bytes recovered.

The full metadata mapping and executable inverse are in work/continuation_cp20/integrity/ARCHIVED_HARDLINK_METADATA_MAPPING.json and restore_archived_hardlink_metadata.py. The inverse was actually exercised on all605 paths in a separate temporary tree:519,909,731 bytes were reconstructed independently and reread with exact SHA-256, mode, uid, gid, original mtime_ns, original atime_ns and xattrs. Only those newly created verified test copies were then removed. Historical inode numbers and ctime remain recorded evidence; the operating system does not allow restoring them, and no such claim is made. The actual inverse check is bound in ARCHIVED_HARDLINK_INVERSE_ACTUAL_READBACK.json.

Both source transports were rehashed immediately before removal: CLEAN_BOOK_W_part03.zip,135,702,290 bytes,SHA-2560bb44baeaa5e70b5f7cbdc30f2ac256025de6fb41792c3611c9977a5540c1879; and the telegram003 joined CLEAN_BOOK_W_SCANS_REMAINING_part01.zip,446,145,751 bytes,SHA-256f2280c7d5b8c74e13dd2c7b9c52e7b52c7b2ea379033bab677e62a77b63655e0. Current Drive metadata confirmed the original object and all three split parts with their exact sizes and SHA-256 values. All1,039 local scans were rechecked against MANIFEST.tsv both before and after transport removal. Source ZIP removal recovered581,853,184 allocated bytes. The original source routes, split order and all hashes are retained; no reading or visual-review credit is created.

All uploaded attachments, prior checkpoint ZIPs, original checkpoint19 transport segments and unique authored evidence remain intact. Total allocated recovery from this operation is898,383,872 bytes. Free-space snapshots may also reflect concurrent work and are not used to inflate that measured total. POST_RECLAMATION_SPACE_INVENTORY.json records the read-only inventory and remaining cache candidates without deleting any additional file.


## CP20-OD027 — Preserve and supersede two French reading dispositions

Later individually displayed images of candidate05 physical pages51 and52 identified frame32/33 strokes touching the following live text. The first proposed row transfer stopped on its image-SHA assertion before changing the view receipt: the supplemental renderer was PyMuPDF and the original assigned renderer was Poppler. Root then freshly displayed both original assigned Poppler PNGs and directly confirmed the two collisions. The earlier transferred pass rows remain verbatim in `work/continuation_cp20/integrity/before_FR05_known_issue_supersession/VIEW_RECEIPT.json`. The successor substitutes exactly two new root issue observations; all92 other observation rows remain unchanged. The complete old/new row map, PDF/image hashes and observation provenance are in `FR05_KNOWN_ISSUE_SUPERSESSION.json`. The current94-page receipt has issues51,52,149,150 and is withheld from final acceptance. The source pages and images are unchanged. Supplemental pages346,437,438 retain their separate exact assignment and observations.


## CP20-OD028 — Four observed French heading breaks

After final_build identified the analogous French breaks, root freshly displayed the original assigned candidate05 PNGs36,47,50,81. They show, respectively, a bare Corollaire1 heading, the first convexity theorem heading, the second convexity theorem heading, and the Preuve de a) lead-in at the bottom of their pages. The previous pass rows and whole receipt are preserved under `before_FR05_heading_issue_supersession/`; the exact four-row old/new map and unchanged historical PDF/image bindings are in `FR05_HEADING_ISSUE_SUPERSESSION.json`. All90 other rows remain unchanged. Candidate06 receives local measured keep-with-first-block mappings for these four actual sites. This adds no source-reading or mathematical-proof claim.


## CP20-OD029 — Preserve authored diagnostics and state the fill computation exactly

The payload selector now additionally admits the eight candidate06 frame/listing specimen PNGs through the existing TeX/PDF/image/page/DPI/pixel binding gate, and exactly seven ENfull05 context/closeup PNGs through their preserved-PDF and unchanged actual-view bindings. The original selectors, extension programs and actual-tree equivalence results remain under `work/continuation_cp20/integrity/`. The current selection-body SHA-256 is bc333bef02e4a047149f1703b24c3628aa5cb799eb81608f98f4f2efb3ae1a95. This gives no new visual credit.

The unchanged supplied fill implementation includes drawing rectangles only when their physical-coordinate bounds intersect the body band. On the actually displayed FRfull05 page421, three long horizontal/vertical account rules have zero-area path rectangles and positive stroke width, so their rectangle intersection returns false. The saved content-bottom fraction is0.563485290128137, although the visible rules continue below60%. `FRFULL05_NATIVE_RULE_FILL_MEASURE_NOTE.json` binds the exact PDF, implementation, coordinates and computation. The final report will describe this measured limitation explicitly and retain the same before/after metric; no audit code, PDF or source is changed.


## CP20-OD030 — Retained native107marker/canvas boundaries

Actual views show a107source marker immediately before a page boundary and its fixed annotated program canvas on the next page: French reading06marker107/9on231then canvas232; English reading06marker107/7on229then canvas230; English full06marker107/7on250then canvas251, and107/9on251then canvas252. The exact source-anchor/canvas spans and absence of an intervening different source are being bound by the integration reviewer. The glyphs, code rows, arrows, circles and paths remain in their preserved native geometry; no body clipping or missing character was observed.

Options were to insert further layout reservations around these inherited native canvases or to retain the finished-master boundary with its explicit adjacency record. The latter preserves the prompt's instruction to leave established layout beyond necessary corrections in place. The visible marker/body separation is recorded, not concealed; existing issue observations are preserved in any subsequent exact supersession map. The same disposition applies to all four forms. This grants no new manuscript reading or mathematical proof. It does not dispose of the separate observed Corollary2lead-in/formula break, whose local repair remains active.


## CP20-OD031 — Checkpoint22 whole-file save preparation failed

The verified1,484,689,820-byte checkpoint22 ZIP,SHA-2566d162fbbfa7f0c9a386e4f0421d78065ce6ae904bf388584f916a51f10bc480a, was passed once to the unchanged trusted Library writer. A thin wrapper captured the exact child result while returning it unchanged to that writer. Child exit1 reports `library upload failed: prepare_uploads failed`; the runner reports `Library write did not complete successfully; do not retry`. No more specific service cause is exposed and no successful whole-file save is claimed. This does not meet the skill's explicit permitted pre-transfer fallback receipt, so no alternate whole-file route or duplicate write is attempted. The authorized Drive parts/manifest/outgoing route continues, and the intact local whole ZIP remains unchanged. The available Space attachment writer advertises a10MiB limit, which does not accommodate this archive; no Space upload was attempted. Evidence is under publication/checkpoint22/CP22_WHOLE_LIBRARY_FAILURE.json. No automatic approval rejection occurred.


## CP20-OD032 — Exact later-history deduplication and retained archive capacity

After checkpoint22 was sealed, the coordinator authorized a measured227-group extension confined to immutable historical PNG/PDF/TeX/style files. All676 paths retain their exact bytes; atomic hardlinks released91,840,512 allocated bytes. The complete before/after mode,uid,gid,mtime_ns,atime_ns,xattrs and inode history are in work/continuation_cp20/integrity/CP22_FROZEN_HISTORY_HARDLINK_MAPPING.json. The executable link_frozen_history_cp22.py provides verification, separate copy-out and exact per-path restoration. Its inverse was actually exercised on all676 paths, reconstructing153,000,449 bytes in independent files and rereading every SHA-256, size and recorded caller-settable metadata field. Only that new verified test copy was removed. CP22_FROZEN_HISTORY_ACTUAL_INVERSE_READBACK.json preserves the result. Inode/device/ctime changes are recorded and are not claimed restorable. The earlier CP20 metadata mappings remain intact and compose in reverse chronological order.

A separately authorized relocation of the609,239,040-byte scan cache stopped at its capacity guard before any source copy, symlink change or removal. Shared workspace free space fell below the cache size plus64MiB reserve. All1,039 scans remain at their prior paths. Read-only inspection found a separate empty /dev/shm tmpfs with5,225,701,376 available bytes and2,583,736,320 bytes of host memory available at the recorded check. The coordinator selected that location for a later final whole ZIP, with a fresh filesystem/RAM check requiring the expected archive size plus512MiB headroom immediately before sealing. No final archive creation or successful external save is asserted here. No prior checkpoint, attachment, source byte, current master, canonical source page or unique authored evidence was removed. The measured snapshots and the unexecuted relocation preflight are documented in CP22_STORAGE_CAPACITY_DISPOSITION.json.


## CP20-OD033 — Verified redundant CP19 input-transport cache release

The checkpoint23 capacity check found insufficient temporary space. The attempted source-scan cache relocation had stopped at its capacity guard before any copy, symlink change or removal. Following OD026’s verified input-download-cache procedure, the coordinator authorized release of only the eleven downloaded local copies `/tmp/clean_book_w_recovery/cp19_parts/CLEAN_BOOK_W_checkpoint_19.zip.part001` through `.part011`. All eleven permanent Drive files were freshly read through metadata and matched the local size, SHA-256 and MD5 exactly. Local bytes were freshly rehashed individually and in001–011 order:914,541,798 bytes, whole SHA-256 `de4898a743ea4509578cd7baf6ca7fcf047cd0c21fcd6e38539bc01a4800e333`.

Exactly914,542,592 allocated bytes were released. The original small transport manifest remains locally; CP20,CP21 andCP22 whole archives were freshly hash-checked before and after and remain unchanged. All1,017 restored authored assets were individually hash-checked before and after. Uploaded attachments, all1,039 scans, source paths and unique authored evidence were untouched. No Drive file or checkpoint was deleted.

The exact per-part paths, Drive IDs, sizes, SHA-256/MD5, filesystem metadata and complete fresh metadata responses are preserved in `work/continuation_cp20/integrity/CP23_CP19_INPUT_CACHE_RELEASE_MANIFEST.json` and `CP23_CP19_INPUT_CACHE_REMOTE_METADATA.json`. `release_cp19_input_cache_cp23.py --restore-from STAGED_DIRECTORY` is the executable inverse after raw re-fetch from those exact Drive IDs; it checks every part and the whole concatenation before restoring original paths, bytes and recorded mode,owner,group,mtime,atime,xattrs. Original inode,device andctime are recorded without a claim that those identities can be restored. Full prior OPEN_DECISIONS bytes are preserved under `before_cp23_input_cache_release/`. No CHECK_EVENTS row or view/source-reading credit is added by this storage operation.


## CP20-OD031 addendum — Checkpoint23 whole-file save outcome

The1,648,092,352-byte checkpoint23 archive was sealed with22,717members, every CRC and SHA matching the frozen working tree. One whole-file save used the unchanged official prepared-upload writer. At19:38:20UTC it reported “Library write did not complete successfully; do not retry”; the child exited1 with exactly “library upload failed: prepare_uploads failed\n”. No more specific service cause was supplied. A subsequent read-only metadata list for files created after19:37:56UTC returned no items. The outcome remains unconfirmed; no retry or alternate whole-file write was made.

The authorized Drive route proceeds once with parts at most80MiB, a complete whole/part SHA and size manifest, reassembler, outgoing message and one index. The earlier saved checkpoints remain unchanged. The exact raw diagnostic and status response are in work/continuation_cp20/publication/checkpoint23/CP23_WHOLE_LIBRARY_FAILURE.json. This adds no manuscript reading or image-view credit.


## CP20-OD034 — Bounded frozen-history hardlink reclamation

A measured workspace capacity shortage before the paired full-form cancellation builds required additional space. The coordinator authorized exact hardlinks confined to immutable `final_candidate*history*` files and direct canonical `page_*.png` files in folders with frozen VIEW and RENDER receipts. This operation released105,111,552 allocated bytes and replaced398 redundant physical file paths, then stopped at the authorized approximately100MiB target. No active book, canonical source, current staging file, checkpoint ZIP, upload or Library-identified file was changed. The separately prepared scan-relocation fallback remains unexecuted.

Every replacement passed SHA-256 and direct byte comparison, compatible mode/uid/gid/xattrs, and atomic hardlink replacement. Timestamp differences are preserved in an explicit per-path metadata map, together with all original inode/device/ctime and alias topology. Every replaced file was actually reconstructed from its keeper in one temporary physical-copy slot, with exact original mode,uid,gid,mtime,atime,xattrs and original alias count, then independently hashed and directly compared; only those verified test duplicates were released. All frozen VIEW/RENDER receipts and every recorded canonical PNG were rehashed unchanged after linking. Exact mappings, operations and executable topology-preserving inverse are in `work/continuation_cp20/integrity/CP23_FROZEN_HISTORY_HARDLINK_MAPPING.json`, `CP23_FROZEN_HISTORY_ACTUAL_INVERSE_READBACK.json` and `link_frozen_history_cp23.py`. The complete prior OPEN_DECISIONS bytes are preserved under `before_cp23_history_hardlink`. OS-assigned inode/device/ctime identities are recorded without a claim to restore those identities. No CHECK_EVENTS row, manuscript reading or view credit is added.


## CP20-OD035 — Current checkpoint24 staging and persistent reconstruction

The scheduled 20:18 checkpoint boundary was captured at 20:19:52 UTC after the two running strict builds stopped and the newly diagnosed French duplicate-stroke issue was preserved. Candidate10 is unaccepted; its complete files and exact diagnostic belong in this checkpoint. The next scheduled boundary remains 21:03 UTC.

The current writable workspace has less than one whole archive of free disk space. The separate temporary mounts consume the same available RAM. Creating both a retained local checkpoint24 copy and the final ZIP would exhaust the measured capacity. Prior whole checkpoint20,21,22,23 files, uploaded attachments, every source scan and all authored working bytes remain in place. A read-only /opt mount advertised more capacity but rejected creation with exact error: [Errno 30] Read-only file system; no directory or file was created there.

The coordinator selects a new, explicitly temporary checkpoint24 staging path under /dev/shm/clean_book_w_checkpoint24_staging/. The exact whole ZIP will receive full CRC/member verification and a SHA-256 seal. Its whole-file persistent save is attempted once through the official writer. The authorized Drive publication writes parts of at most 80 MiB plus the complete size/hash manifest, executable reassembler, outgoing message and single index. Only after every persistent object is verified and the exact reconstruction manifest is recorded may this newly staged local copy be released before final ZIP creation. Every earlier local and persistent checkpoint remains unchanged. This checkpoint is posted once through its verified persistent index; any unsuccessful whole-file save is stated exactly. No release has yet occurred.

For the recorded ZIP byte string B, each ordered transport part is B[o_i:o_i+n_i], where o_1=0 and o_(i+1)=o_i+n_i. The inverse writes those exact parts in order; the intervals are disjoint, adjacent and exhaust [0,len(B)). The manifest binds every offset, size, SHA-256 and remote object identity, plus the whole size/SHA and sealed member inventory. Local bytes are checked before upload, remote stored-byte metadata is independently read back, and the inverse verifies each part and the assembled whole. The staging-release receipt must bind that exact partition/inverse, all publication results, the whole seal and fresh hashes of the unchanged earlier checkpoints. No manuscript reading, image-view credit or final-book acceptance follows from this storage operation.


## CP20-OD036 — Exact checkpoint20 storage relocation with unchanged access paths

The frozen checkpoint24 payload has a measured raw DEFLATE9 total of 1,765,348,341 bytes and a conservative whole-archive bound of 1,813,395,103 bytes, including ZIP structure and 32 MiB for later metadata. Its required 512 MiB memory reserve gives 2,350,266,015 bytes; the actual available memory was 1,510,592,512 bytes. This capacity gate stopped before any checkpoint24 ZIP was created. Another task has concurrently consumed shared temporary memory; its files are untouched.

The current workspace has room for the exact existing 1,014,407,075-byte checkpoint20 archive plus a 64 MiB disk reserve. The selected reversible map copies that complete byte string to deliverables/checkpoint_storage/CLEAN_BOOK_W_checkpoint_20.zip, compares every byte, verifies its original SHA-256, preserves mode/uid/gid/mtime/atime/xattrs, and atomically makes its established /tmp pathname a forwarding symlink to the new regular copy. The established deliverables link continues through that same pathname. Both old access paths therefore read the same entire archive and the same basename; no persistent checkpoint object is edited. The source inode storage changes, and that change is explicitly recorded.

The program actually exercises the inverse once: copy the verified regular destination back to a temporary regular file beside the old path, compare every byte and SHA, restore all recorded caller-settable metadata, then atomically restore the original pathname as a regular file. It checks both established access paths again before applying the forward map for final storage. All other earlier checkpoint archives are freshly hashed before and after. Original and successor inode/device/ctime are recorded without a claim that those kernel identities are recoverable. The exact receipt is CP24_CHECKPOINT20_EXACT_STORAGE_RELOCATION.json; no new reading or review credit is added.


## CP20-OD037 — Bounded frozen-history hardlink reclamation

A measured workspace capacity shortage after a failed CP24 staging write required additional space. The coordinator explicitly authorized proposal SHA fd94c177e9fa6c9119cd3eabe645b8e05c0fb04417a4fde77d920cb0478db558 as a bounded exception to the paused output tree; no archive writer was active. The coordinator authorized exact hardlinks confined to immutable `final_candidate*history*` files and direct canonical `page_*.png` files in folders with frozen VIEW and RENDER receipts. This operation released104,894,464 allocated bytes and replaced515 redundant physical file paths, then stopped at the authorized exact 104,894,464-byte, 396-group, 1,026-path and 515-replacement selection. No active book, canonical source, current staging file, checkpoint ZIP, upload or Library-identified file was changed. The separately prepared scan-relocation fallback remains unexecuted.

Every replacement passed SHA-256 and direct byte comparison, compatible mode/uid/gid/xattrs, and atomic hardlink replacement. Timestamp differences are preserved in an explicit per-path metadata map, together with all original inode/device/ctime and alias topology. Every replaced file was actually reconstructed from its keeper in one temporary physical-copy slot, with exact original mode,uid,gid,mtime,atime,xattrs and original alias count, then independently hashed and directly compared; only those verified test duplicates were released. All frozen VIEW/RENDER receipts and every recorded canonical PNG were rehashed unchanged after linking. Exact mappings, operations and executable topology-preserving inverse are in `work/continuation_cp20/integrity/CP24_FROZEN_HISTORY_HARDLINK_MAPPING.json`, `CP24_FROZEN_HISTORY_ACTUAL_INVERSE_READBACK.json` and `link_frozen_history_cp24.py`. The complete prior OPEN_DECISIONS bytes are preserved under `before_cp24_history_hardlink`. OS-assigned inode/device/ctime identities are recorded without a claim to restore those identities. No CHECK_EVENTS row, manuscript reading or view credit is added.


## OD-038 — Verified original-input scan cache release

At 2026-12-06T20:42:25.271351+00:00, release exactly the 1,039 original-input JPEG cache files enumerated by prepared-map SHA-256 4dfa7c783db34586d5717d3088b42a9f413daa392d8465e9cca579643a5d738b. Every file was freshly checked against supplied MANIFEST size/SHA-256 and its recorded metadata immediately before unlink. The released cache held 607,108,059 logical bytes and 609,239,040 allocated bytes. All cache directories and the literal work/images alias remain; the JPEG paths are now locally absent.

The exact original part02/part03 archives and original part02 split metadata provide persistent MANIFEST-owner routes for all 1,039 images. The previously exercised inverses remain recorded: 774 exact university PDF transformations and 265 exact original-archive entries, with an additional exact consolidated-archive readback for 765 images. This operation performed no new source archive/PDF download and claims no new inverse execution. The retained executable inverse verifies source bytes, exact output size/SHA-256 and restorable file metadata; inode/device/ctime changes are expressly mapped rather than represented as unchanged.

The four current TeX recorder input lists and the compiler/checker owner inspections establish no current final-build/checker dependency on this whole-scan cache. Before/after guards confirm exact bytes for all 2,078 authored pages, 51 figure assets, eight current PDF/master files and 10 central TSV ledgers. No authored closeup, figure, uploaded attachment or earlier checkpoint was removed.

Evidence and exact prepared-file relocation: work/continuation_cp20/integrity/cp24_scan_cache_disposition/. Release receipt SHA-256 3f2a4b874fe443f0a22aed2ef52b21070a1a30377fc3f97332a855aab19b02b3. Per-file verification and release events, original metadata, persistent-source URLs/IDs/hashes, and the executable inverse remain retained.


## CP20-OD039 — Retrying the same scheduled checkpoint after an incomplete archive

Checkpoint24 was due at 20:18 UTC. The production boundary was captured at 20:19:52 after the running strict jobs completed. A measured archive upper bound of 1,813,395,103 bytes plus 512 MiB reserve initially blocked creation. After the exact checkpoint20 storage relocation and repeated capacity measurements, the actual retry preparation began at 20:28:13 with 2,488,033,280 bytes available, exceeding the then-required 2,350,266,015 bytes. The archive-writing process nevertheless exited137 with the observed diagnostic Killed. No complete ZIP, central directory, seal or persistent publication existed.

The 1,293,959,168-byte failed staging file had SHA-256 1bd982dd1ce8ad74e51a3c1fa01824f9c6981880ecf6487c7a598bfe09752164. Every one of its 21,206 completed local entries passed decompression, exact retained-source byte comparison and CRC verification; the last incomplete entry's 2,611,712 decoded bytes matched the exact prefix of its still-retained French/English full-history source PDF. The detailed header/compressed/source hashes, failed output reports and reservation state remain under checkpoint_prep/failed_cp24_archive_attempt01. Only this verified failed staging duplicate was released. All complete earlier checkpoints remain unchanged through their established access paths.

The same scheduled checkpoint24 is now retried with a 1.5 GiB available-memory reserve, after OD037's bounded exact storage sharing and OD038's manifest-verified original-input cache release. The failed historical boundary remains explicit; the retry will include all newly completed work. The next45-minute interval is anchored to the actual retry preparation, with both the original due time and failure receipt retained in run_state. This records the actual failed interval and gives the next checkpoint its full required45-minute interval; it does not create an extra checkpoint or renumber the failed attempt. No completed checkpoint has been posted twice. The original payload-selection predicate and supplied checker remain unchanged.


## CP20-OD040 — Retained French full45/46 paragraph continuation

Both current full-page images were independently displayed and inspected by the coordinator. Source1_scan072.tex line67 is the separate paragraph `Prouv\unsure{ons|er} le`, followed by a blank line; line69 begins the underlined Théorème2 and its complete hypothesis, followed by formula15 on lines71–73. The first paragraph is visible at the bottom of physical45, and the complete theorem heading, hypothesis and first formula are together at the top of physical46. The exact output spans, page rectangles and raw text/image dictionaries on both pages match preserved FR09 identically. The current cancellation repair changes the documented four line strokes above that lead; it changes no glyph or paragraph position.

The coordinator retains this existing source-paragraph boundary under the instruction to preserve unaffected layout. The text is complete, the theorem opening remains together, both pages pass the bounds/character/fill requirements, and the source scan links remain exact. The visible short lead at the page bottom is expressly accepted; no claim is made that every introductory paragraph is kept with the following paragraph. This disposition changes no source page, master, PDF or image. It preserves the initial issue, its actual observations and its VIEW receipt, then supersedes only the current physical45 review status with this explicit acceptance and passing two-annotation cancellation check. Supplemental actual inspection of46 adds no assigned-page count. ROOT_FR11_45_46_RETAINED_BOUNDARY_DISPOSITION.json contains the exact identity mappings, source lines, image hashes and decision.


## CP20-OD041 — Telegram 005 and the final ZIP volumes

Authorized message 005, dated 20:28 UTC, withdraws the storage restrictions in earlier messages and asks only that its number be noted. Its exact 709 bytes and the authorized-folder fetch records are preserved in `work/continuation_cp20/integrity/telegram005_adoption/`. Its adoption changes no manuscript reading and adds no check event.

The observed single-file persistent-save ceiling is 536,870,912 bytes. The coordinator selects a few independent ZIP volumes capped at 480,000,000 bytes each, with `CLEAN_BOOK_W_FINAL.zip` first and numbered evidence volumes following. The core deliverables go in the first volume. A complete inventory maps every selected member to exactly one volume with its size and SHA-256. All volumes extract into the same directory. The disjoint union of their member maps equals the complete selected authored payload; extracting each entry reconstructs its recorded bytes, verified by full CRC and SHA-256 readback. The original source-exclusion predicate and its equivalence gate remain unchanged. No completed work is omitted to meet the cap.

Each new volume is created, fully verified and saved before staging the next. Only its new staging copy may be released after a confirmed persistent save and identity receipt; the saved object and exact member/volume maps provide its recorded restoration route. Earlier completed checkpoints remain unchanged. The old whole-file and small Drive-part programs remain preserved as unexecuted alternatives for this final publication.

The incomplete checkpoint 24 attempt remains recorded with its actual failure, retained source bytes and verified partial-file disposition. It has no completed ZIP or publication. The next complete publication is being prepared from the finished final evidence gates and the unchanged supplied checker. Final completion will be recorded only after the actual checker result; publication completion will be recorded only after all volumes have their successful save receipts. The delayed scheduled checkpoint is documented without inventing a completed checkpoint or a successful save.


## CP20-OD042 — Actual final content completion and publication boundary

The supplied checker, verified against its original manifest entry, actually ran at 2026-12-06T21:11:18.882327+00:00 and printed `complete` at 2026-12-06T21:11:19.400390+00:00. It exited 0 with empty stderr; every captured input remained unchanged. The final records audit has no errors or input drift and records 5,343 decisions, 628 of 628 required full readings, 1,963 paired endpoint changes, 3,081 current uncertainty sites and 7,240 check events. The last eight computational events preserve the exact preceding 7,232-row byte prefix and grant no new source-reading or image-display credit.

All four final PDFs pass settled strict builds, with zero boxes above 2 pt and zero missing characters. The final independent audit reproduces all 714 assigned images byte for byte and validates their actual-observation or exact-transfer chains. The 37 measured short pages have individual dispositions. The complete-production cancellation gate resolves all 36 recorded annotation sites while preserving the original source payloads, glyphs, geometry, marker links and existing paths through the documented maps. The retained French full 45/46 paragraph boundary remains explicit under OD040.

Content completion is now accepted for final sealing. Persistent publication is a separate recorded operation with its actual volume save receipts. The final package includes all post-checkpoint-23 work and the failed checkpoint-24 attempt evidence. Earlier successful checkpoints remain unchanged; checkpoint 24 is not relabeled as complete. The before-state and its exact values are preserved under `work/continuation_cp20/integrity/final_completion_state/before/`; the final state records the actual last completed checkpoint as 23 and archives the inherited precontinuation retry fields explicitly.


## CP20-OD043 — Telegram 006 requires the complete final data on Drive

Authorized message 006, dated 21:11 UTC and found in the pre-final folder check at 21:15:09 UTC, requires every checkpoint and the final archive data in full on Drive, using parts where needed. It replaces message 005's Drive instruction and requests no reply. Its exact 502-byte markdown and authorized fetch/folder receipts are preserved under `work/continuation_cp20/integrity/telegram006_adoption/`. Its adoption changes no content check, reading, PDF, source page or CHECK_EVENTS row.

Completed checkpoints 20–23 already have verified complete Drive publications and remain unchanged. The final package retains the few independent ZIP volumes, with every selected authored member included exactly once across them. Each sealed volume is saved in Library and also transported in full to Drive before its newly-created staging copy is released. The previously exercised Drive transport uses ordered contiguous parts of at most 80 MiB, a whole-file and part SHA-256/size map, server byte-count and MD5 metadata readback, and an executable reassembler. The inverse concatenates each exact adjacent interval in order and verifies the recorded whole ZIP size and SHA-256. A combined final Drive index identifies the entire volume family. Individual saved PDFs are additional deliverables.

Runtime publication manifests, raw provider results and seal/release receipts remain outside the frozen payload; the complete final publication record is saved separately after every volume succeeds. The existing per-volume member verification, complete union gate and original payload-selection predicate remain unchanged. The report and outgoing-message wording is amended through the exact preserved text-span maps. The actual checker result remains `complete`, with the same stable input bytes.
