# Decisions during the second Book II preparation

## D001 — Scope and reading order (3 December 2026)

The delivered French directory is the page inventory: all 2,196 files must be read, including covers and reused supports. Aggregate `all` map rows do not create duplicate readings. Cotes are dispatched in first-appearance order in the map to parallel readers; each reader finishes and records a cote before beginning a further cote. The French and available English are read together. Missing English is recorded explicitly; it is not reconstructed and attributed to the supplied edition.

## D002 — Records and prior drafts (3 December 2026)

Existing notes, index entries, anchors and research papers are consulted only after the relevant primary-page reading. Old records are evidence about previous work, not new check events. New rows are authored by the reader after viewing each complete page; programs may validate, collate or write those authored rows but may not generate their mathematical content from source text.

## D003 — Section references during Part A (3 December 2026)

Part A needs destinations before the final outline is settled. Readers use descriptive candidate labels (`sec:crystals`, `sec:barsotti-tate`, `sec:gauss-manin`, `sec:fourier-duality`, `sec:cycles-standard`, `sec:motives`, `sec:tensor-categories`, `sec:arithmetic-duality`, `sec:operations`). Part B must refine and resolve every such destination against the completed outline; these candidates are not evidence that a section has been written.

## D004 — Completion is substantive (3 December 2026)

A successful structural checker is necessary but does not certify reading, proof correctness, mathematical coverage, or visual inspection. Those claims require individually documented work and independent audits. No row will be invented to satisfy a checker. Files and statuses will distinguish reading completed, comparison completed, exposition written, and independently audited.

## D005 — Proof sources omitted from the book package (3 December 2026)

Some anchors point to research archives absent from the attached book package. The task requires their proofs, not only index summaries. Search the user's existing files and public primary sources for the exact cited version; retrieve it when found, record its identity, SHA-256 and ranges actually read, and keep it outside all returned ZIPs. Do not inherit its earlier audit labels. Unavailable source text remains an explicit research task; it is not a reason to invent a proof or silently omit an anchor.

## D006 — Accidental cross-cote exposure (4 December 2026)

Broad comparison searches after a completed primary reading sometimes displayed index entries for another cote. Such exposure is documented, not treated as a primary reading or hidden. Where substantive statements were exposed, assign that cote's full primary reading to an unexposed reader. Thus cote18 moved from reader5 to reader10 after the former opened the PERIODS introduction; cote137 moved from reader10 to root after stray index entries; cote153 moved from reader5 to root after two correction entries. A title-only inventory exposure is metadata and does not invalidate an otherwise substantive primary-first reading, but is recorded in provenance. Further index searches must select exact cote fields or exact page prefixes.

The same rule subsequently moved cote136 from reader5 to reader54 after a155 comparison query displayed a136 correction. Reader54 confirmed no prior136 secondary exposure. Cote133 then moved from reader10 to reader54 after the former, retrieving the missing SA17 proof for completed130, encountered substantive133 summaries in an intake. Reader54 confirmed no known133 secondary exposure and will complete133 before136. These reassignments preserve an independent primary-first reading; an exposed reader's later work does not retroactively count as that primary layer.

## D007 — Refutation anchors and theorem status (4 December 2026)

An anchor's status can describe the manuscript claim refuted by a later theorem rather than the status of that later theorem. Read the exact linked statement and proof, and record both separately. In particular E:RESEARCH_SA05:prop:B-continuity is a proved incompatibility result that refutes the proposed simultaneous requirements; the anchor's 'refuted' field does not mean the incompatibility proof was refuted.

## D008 — Continuation, immutable primary work and timed saves (4 December 2026)

The continuation archive was extracted once to source/ and every one of its 5,634 manifest entries was checked against its size and SHA-256 prefix, with no mismatch. The checkpoint05 deliverables were copied intact to deliverables/. The 1,978 inherited page rows are retained without duplicate readings or rewritten records. The remaining218 pages of cote136 are split into three disjoint consecutive supplied-page lists (73,73,72) for primary readers; none may inspect secondary materials before all assigned primary pages have been read. The root will merge only authored rows and reconcile the complete cote before PartB. The previous restriction on rereading is understood to concern redoing PartA; PartC explicitly requires a section writer to inspect the primary pages used, and this separate editorial reading will be logged as such.

The source-copy exclusion applies to the attached source corpus, downloaded sources and generated his/ modules. It does not erase the checkpoint05 authored deliverables that this continuation explicitly requires preserving. Returned archives therefore carry those prior deliverables plus all continuation work, but no original corpus, source-paper extraction or earlier ZIP. This resolves the apparent conflict between carrying every prior deliverable and excluding unchanged attached sources.

The continuation timer starts at2026-12-04T12:57:31.668436+00:00; checkpoint06 is due45 minutes later. Checkpoints thereafter are spaced45 minutes and do not end the task. The machine-readable state contains the exact next deadline. No source or mathematical status is promoted by a successful structural check.

## D009 — Manuscript scope and chapter-level reading destinations (4 December 2026)

The supplied volume corpus contains12 actual TeX manuscripts; all their main results are mandatory, together with the20 standalone projects and129 anchor relations. The240 earlier-work metadata rows describe relationships to24 projects and are not themselves240 additional theorem obligations. Every anchored or relied-on result remains mandatory, and relevant earlier-work leads are followed. This distinguishes the actual manuscript corpus from an automatically expanded research-library closure.

The nine broad labels inherited in the primary reading ledger will label the nine chapters. Refined section labels identify the mathematical lines and result explanations. This preserves all1,978 inherited row values while making their destinations precise at the chapter level. A row is audited against its actual content within that chapter; a label alone does not establish coverage.

The new source2612.00257 was read from the public source API and reconstructed locally because direct file transfer returned403. Its recorded SHA-256 identifies that reconstruction, not the original deposited bytes; the deposit's published prefix is separately recorded. Restored research-library UNITS records contain actual statements and proofs but are selective extractions. A missing unit is not proof that the original result did not exist, and a unit's inherited check label is not a new check.

## D010 — First-section gate and parallel composition (4 December 2026)

The first mathematical section, sec:infinitesimal-transport, was written in full before any later mathematical section. An independent instance, read_136_a, checked all15 primary pages in both languages, every one of its79 assertion/page/record outcomes, and the original classical sources at the scopes recorded in its report. After revisions it read the whole rendered section as a newcomer and visually inspected every page of both11-page PDFs. It explicitly released the gate as PASS; the exact file hashes are recorded in work/book/unit1/audit_a/INDEPENDENT_AUDIT_A.md. The writer's additional EGA reading through line4640 resolves the final provenance boundary.

Only after that pass, the remaining assigned chapters were authorized for parallel composition. Each writer completes one mathematical section before starting the next, writes its records from actual work, and submits it to a different instance for the same row/page/source audit. This uses the prompt's permission for parallel section work without treating the first audit as a certificate for any unwritten unit. The whole-book expert and newcomer readings remain separate final obligations.

The posted ordinary-crystal paper and the supplied expanded volume are distinct versions: the latter contains stronger automatic-flatness, horizontal-morphism and relative cuspidal results. Results will be attributed to their actual version, and unposted extensions will appear in TO_POST.tsv. No later manuscript theorem is silently attributed to the public preprint.

## D011 — Exact English ranges for older translations (4 December 2026)

The prompt describes the French and English files as line-aligned, but it also requires comparison of every page marked older in STATUS.tsv. Actual complete bilingual readings of137/038 and137/051 establish different line breaks and corresponding passage ranges; selecting the French line numbers in the older English would truncate or change the passage. The options were to omit these useful passages, rewrite or reflow the supplied English, or preserve both witnesses and record the independently checked English range. The last option fulfills the editorial purpose without changing the source text.

HIS_PASSAGES.tsv retains its required six-column schema and French line numbers. The supplemental HIS_ENGLISH_ALIGNMENT.tsv records exact separately selected English ranges, keyed by passage id, cote and page file, with the comparison reason. tools/fill_his.py uses an override only where that explicit record exists, validates its selected-page key and prints both locators. Otherwise it retains the original same-range behavior and output. All selected strings are taken directly from the supplied source files, with only the already specified comment and scan-page marker filtering. This applies to every later older-English alignment case in the same way.

The first three override records are the independently audited O4 selections:137/044 French3–17 and English3–17;137/051 French30–37 and English36–43;137/038 French3–22 and English3–29. Complete source-page reading, exact string comparisons and all actual historical page images are recorded in unit_a04/audit_root. Generated his/ remains excluded from all returned ZIPs. No transcription, translation or immutable PartA row is altered.

## D012 — A theorem reused in a later audited unit (4 December2026)

The accepted O3 and O4 packets both contain a row with id CLASSICAL:DOLD_PUPPE:3.6. Inspection of both complete rows and the frozen exposition confirms that O3 gives the classical normalization theorem and O4 explicitly reuses it for its separately recorded finite-cofree construction. Renaming the latter as a new theorem would misrepresent the mathematics, while deleting the audited source row would lose the work record.

The canonical merger therefore has an explicit, manually reviewed REFERENCE_REUSES entry for this exact pair. It retains the O3 theorem row as the single canonical result, maps both audited source rows to it in the provenance table, and keeps every O4 application and check event. It validates that the designated canonical unit is present before writing any global ledger. Similarity of wording never creates such a mapping automatically. This implements the instruction to state a result once and refer back, without changing frozen mathematical artifacts.

## D013 — Correcting preliminary page placement after actual editorial reading (4 December2026)

The proposed universal-extension range6/008–023 ended before the construction itself and its explicit later retraction. The complete writer reading was extended through032. Cote8/002–014, initially grouped with it, actually concerns derived co-Lie triangles and finite-group reconstruction, with interleaved cancelled proper-base-change backs and a printed singularity leaf. Its entire content has been read and recorded; the mathematical pages are assigned to the deformation/reconstruction treatment, and the supports to PLACEMENT.md. The initial proposed idea rows are corrected; immutable PartA rows and already accepted unit records are unchanged. Final coverage is checked against the actual pages and exposition, not the preliminary range string.

## D014 — Co-Lie results in the Lefschetz manuscript (4 December2026)

Reading the entire2989-line PaperIV manuscript showed that its last group of results concerns derived co-Lie obstructions, finite-group representations and their propagation through complete intersections. Its natural mathematical home is sec:bt-deformation with cote8, not sec:integral-lefschetz. OUTLINE.md changes the three headline placements accordingly and retains every subsidiary theorem as a later obligation. The writer has read the entire source, but this reading alone neither writes nor audits that later section.

## D015 — Bounded external-proof diagnosis and classical foundations (4 December2026)

An external result may remain valid when a specific inspected proof step fails. Record the exact version, the failed intermediate assertion and a complete bounded argument separately in NEW_FINDINGS notes, and seek independent checking before giving the diagnosis a final status. Do not promote it to a refutation of the theorem. If an independently read classical proof establishes the result used, cite that proof at its actual scope. The prompt requires proof ideas and precise citations for classical results and expressly excludes re-proving all of their foundations; recursive reading stops at those clearly identified imports. Failed downloads and publisher landing pages are not readings of mathematical articles, and author manuscripts are not silently given the inaccessible journal version's pagination.

## Temporary source-cache relocation after disk exhaustion

On4December2026 UTC an original journal-volume download exhausted the workspace filesystem. The incomplete download alone was removed. The read-only research-archive cache was copied to a temporary filesystem, every file was independently SHA-256 compared, and a symlink preserved all original logical source paths before the redundant workspace copy was removed. Authored deliverables and every book checkpoint remain untouched. This preserves source identity and permits the required timed checkpoints; no source-reading credit follows from the copy. Exact counts and paths are in work/SOURCE_CACHE_RELOCATION.json.

## New checkpoint output directory under low workspace capacity

Before checkpoint21 the workspace filesystem had92MiB free, less than the preceding complete checkpoint ZIP. The next archive will therefore be created directly under /tmp/hexagon_f08f6784064f_checkpoints and persisted at its scheduled45-minute boundary. make_checkpoint.py now accepts an explicit output directory while retaining its refusal to overwrite an existing archive. No earlier checkpoint is moved, renamed, deleted or overwritten. The checkpoint content and exact hash verification are unchanged; this choice changes only where a new temporary ZIP is first written before its durable save.

## D016 — Environment loss, delayed scheduled save, and exact recovery (5 December 2026)

The execution environment failed after checkpoint25. The scheduled checkpoint26 could not be made at04:42:31UTC; further45-minute boundaries also passed while execution and file transfer were unavailable. After execution returned, the newest durable checkpoint25 was recovered with its exact SHA-256, the attached source archive was extracted again in the empty replacement environment, and all5,634 source-manifest entries were verified. All1,978 inherited reading rows remain unchanged. Exact retained authored payloads were separately restored and their bytes verified; historical receipts without surviving manuscript or ledger bytes do not recreate those artifacts.

The alternatives were to wait for another boundary while the recovered work remained unsaved, to issue multiple fictitious backfilled checkpoints, or to fulfil the one outstanding timed save as soon as the complete restoration was coherent. The third is adopted. Checkpoint26 is the delayed scheduled full save, not a chapter or recovery-note-only checkpoint. The schedule resumes at45-minute intervals from its actual snapshot time, without backfills. The creation and save receipts give the actual times. Work continues after saving.

The current canonical records are those actually restored from checkpoint25:147 ideas,1,150 results,315 literature works,109 field decisions,75 selected passages,40 source rows,14 posting rows and4,011 check events. The later transient Lefschetz acceptance is not present. Its lost revisions, row decisions and final page reviews must be redone before a new acceptance. The operations/powers and incidence/heights bodies and bibliographies were not in checkpoint25 and were not retained exactly: their authors will write fresh versions from the recovered original sources and exact surviving proof notes. The p-curvature draft is the older915-line version; the latest exact period/derived-torsor draft was retained and has been restored. No current completion or review status is inferred from a remembered later hash.

Original page images and raw source responses recovered from memory are placed outside deliverables. Their authored receipts retain historical planned paths, and new explicit mappings provide the actual external-cache paths. A source-exclusion scan also found three generated his modules inside an old O9 revision directory. The checkpoint writer now excludes every path component named his, including historical nested copies. Earlier durable checkpoints are never modified. Required supporting styles and authored historical drafts remain included, as the prompt expressly requests them. Recovery, hash comparisons, and archive creation earn no new reading, mathematical checking, or final-PDF viewing credit.

## D017 — Expand a source claim after its dependencies are actually read (5 December 2026)

The original O12 writer accurately left the general integer-valued-polynomial classification B.062 as dependency-unchecked. Root's independent audit subsequently read the complete B.055–B.062 proofs, their exact earlier support, and the operative classical originals. Keeping only the earlier proof architecture would no longer satisfy the requested explanation of every main result. The entire original frozen candidate was therefore preserved byte for byte, and root authored a full explanation of localization/completion, epimorphic splitting, the nilpotent detector, affine punctured spectra, finite differences and faithful-flat descent. A different instance must audit that new exposition and its changed rows before canonical integration; root's audit of the unchanged text does not certify its own added prose. This rule applies to any similar substantive expansion during an independent audit. The theorem remains identified as an unposted source claim while that gate is open.

Two bounded observations about proof steps in Bhargava1997 were also recorded with their complete arguments outside the book. They are provisional until a different reader checks them; they neither refute the cited theorem nor affect the chapter's DVR/PID specialization. No priority assertion or source criticism is inserted into the exposition.


## D018 — Checkpoint35 uncertain save and scheduling deviation

Checkpoint35 captured all8155 payloads plus its manifest at2026-12-05T17:13:36.792152+00:00,49.68seconds before the45-minute due time. This was a scheduling error, not a section-boundary checkpoint. No earlier archive was overwritten, renamed or deleted. The archive passed member-by-member byte verification and source-exclusion review. Its save helper then returned an unsuccessful process result without a receipt; the observed exact-title search and local metadata do not establish whether an unreported remote operation exists. The current Library prepared-upload instruction forbids repeating or switching an uncertain write. Decision: retain the exact archive/failure evidence, do not repeat that write, continue all authorized book work, and create the next cumulative numbered checkpoint at the next45-minute interval. Checkpoint34 remains the latest confirmed persistent save. Future save calls must retain the execution failure output for diagnosis rather than lose it behind a helper exception. No user question or task termination is warranted.

## D019 — Lossless solid encoding of a complete checkpoint

Checkpoint36 is a complete byte-verified704,547,679-byte ZIP. Direct saving was
explicitly rejected before transfer because the per-file ceiling is536,870,912
bytes; the documented prepared uploader then failed before yielding a receipt.
Its failed save is not retried. The next scheduled checkpoint is a distinct new
cumulative snapshot, due45 minutes after checkpoint36's actual snapshot.

The options were to omit historical evidence, split the checkpoint into several
deliveries, continue creating files known to exceed the ceiling, or change the
lossless encoding while retaining one complete ZIP. The last option best meets
the prompt's preservation and one-ZIP requirements. A read-only probe of the
existing checkpoint36 measured a solid TAR/XZ encoding at416,356,392 bytes for
all8,983 files and841,951,986 uncompressed bytes. It created no new checkpoint
or upload and changed no earlier archive. Full SHA-256 and exact byte comparison,
not CRC alone, identified1,835 duplicate payloads.

Starting with the next scheduled snapshot, `make_solid_checkpoint.py` can encode
the full current authored tree inside one `DELIVERABLES.tar.xz` member of the
named checkpoint ZIP. The outer ZIP also carries every restored path's size
and SHA-256, standalone restoration code and instructions. Every payload is
verified against the captured source bytes after encoding. The usual exclusion
of original sources, all generated `his` directories, temporary files and
earlier ZIPs is unchanged. No file or frozen historical byte is discarded.

Internal TAR hard-link entries are solely an encoding of identical bytes.
`restore_solid_checkpoint.py` writes every path as an independent regular file,
verifies all bytes and refuses an existing destination. The small encoding
fixture checked exact restoration, distinct restored inodes, preservation of
a historical copy after an in-place working-file edit, and refusal to overwrite
the destination. That fixture is an implementation check, not an additional
scheduled checkpoint. The measured full-source probe and test receipt are in
`work/SOLID_CHECKPOINT_COMPRESSION_PROBE.jsonl` and
`work/SOLID_CHECKPOINT_ENCODING_TEST.json`.

This encoding decision changes no mathematical status and grants no reading
or page-view credit. The work continues during compression and after saving.

## D020 — Recovering the unsaved scheduled checkpoint39 after encoder termination

The scheduled39 snapshot began at20:18:20 UTC, after its due boundary,
and captured10318 payloads/1029223620 bytes. The encoder was subsequently
killed with exit137 before completing its ZIP or its full-byte verification.
No save was attempted. The cause of termination has not been established;
reducing peak process memory is the chosen robust implementation response.
The205MiB incomplete archive, its SHA256, initial manifest and all failure
evidence are retained unchanged under their original paths or a separately
bound history directory. It is not represented as a valid or saved checkpoint.

Waiting until the next scheduled boundary would leave the current work
without the required scheduled save. Overwriting the incomplete archive
would discard diagnostic evidence. Instead, fulfil this same outstanding
checkpoint39 occurrence using a fresh output directory and a bounded-memory
writer, retaining the exact numbered deliverable name. This is recovery of
the failed scheduled save, not an additional chapter-boundary checkpoint.
As with D016, the next45-minute interval starts from the actual successful
replacement snapshot; no fictitious backfilled checkpoints are created.

The new writer snapshots every authored payload into immutable, hash-keyed
local blobs, comparing duplicates byte for byte, and streams the same
complete solid TAR/XZ-in-ZIP format. It then compares every decoded regular
payload byte with those captured blobs, verifies duplicate references and
all hashes/sizes, and checks the outer ZIP CRC. The tested restoration code
and independent-regular-file semantics are unchanged. A small fixture
verified empty/binary files, duplicate restoration, distinct inodes,
historical independence after a working-file edit, and refusal to replace
an existing destination. The test is an encoding fixture, not a checkpoint.
No source payload, previous ZIP or generated his directory is added.
The work continues during encoding and after the scheduled save.

## D021 — Finish checkpoint40 after two encoder terminations and a workspace reset

Both40 encoders ended with exit137 before full verification, and no save was attempted. The second termination coincided with the observed offline/502 interval; its cause is not established. The restored persistent workspace retained the authored deliverables and all47 integrated-unit records, but its volatile tmp filesystem was empty. The initial and recovery40 incomplete archives/blobs and two relocated source caches were therefore lost at that reset. Their surviving manifests, failure receipts and known hashes remain historical evidence; unknown final hashes are not invented. The last confirmed saved full checkpoint is39.

Fulfil the same outstanding scheduled40 occurrence from the surviving complete deliverables, using a fresh archive name path,2MiB LZMA dictionary/preset3 and a clean temporary footprint. This is recovery of the failed scheduled checkpoint, not an extra section-boundary checkpoint. No surviving prior archive or durable saved checkpoint is overwritten, renamed or deleted. Source caches are restored only as needed against their identities, with no additional reading credit. The next45-minute interval begins with the actual replacement snapshot. Full archived-byte/CRC/manifest verification and the source-exclusion review remain prerequisites to the one save attempt.

## D_BT_EMPTY_POSTING_SCHEMA — empty local posting table

During BT integration the pre-mutation schema gate rejected its header-only local TO_POST table (section/what/where/status). The canonical table uses id/title/identifier/status/section/source. All eleven canonical files remained byte-identical. The options were to modify the frozen writer packet or reconcile the empty table in the assembler. The assembler now recognizes only this exact BT header with zero rows and supplies the canonical header without creating any row. This preserves the reviewed frozen packet and every existing posting record, and applies the established explicit-schema reconciliation principle. No posting authorization or posting status is inferred. The failed program and receipt are retained in bt_towers/acceptance_root_20261205.

## D022 — Bounded lossless recompression for the next scheduled checkpoint

Checkpoint42 is complete and saved once at517,698,460 bytes, close to the536,870,912-byte per-file ceiling. A read-only probe recompressed its exact captured inner TAR with LZMA2 preset6 and an8MiB dictionary. The probe is not a checkpoint or a save; it altered no earlier archive. Its481,636,032-byte XZ stream decodes to the identical852,449,280-byte TAR, SHA2562d6d6b44e33fd71a3fd959410befb5cd768a8cd5a9115f41b2e61c04f387078c. The measured peak resident memory was114,760KiB, and elapsed time364.37seconds. The complete receipt is work/CHECKPOINT_42_READONLY_CODEC_PROBE.json.

Use these measured settings for checkpoint43 and later scheduled full snapshots. Preserve the earlier encoder in work/checkpoint_encoder_history/before_preset6_8MiB_20261205. All captured payloads, historical drafts, manifests and exact-byte verification remain unchanged in scope; no file is omitted to meet the ceiling. If a future complete archive still exceeds the ceiling, decide the next lossless preservation method from actual measurements before attempting a known-oversize save. The earlier137 terminations have no established cause; this successful probe establishes feasibility of these settings, not a diagnosis of those terminations. Compression grants no mathematical or page-view credit.

## D024 — Prior remote-preservation block, retained from the lost post43 record

The pre-reset conversation records Library capacity failure beginning with scheduled44, followed by an automatic approval rejection of the first96MiB Drive transport part. Only an empty transport folder was observed in the current Drive search. No later checkpoint save was confirmed;43 is the newest located durable complete archive. Do not repeat that Drive action, alter its route to bypass the rejection, or ask for approval. This paragraph records surviving historical observations; the exact lost post43 receipt is not represented as restored. Read-only original-source retrieval on Drive remains available and has required no approval.

## D025 — The overdue checkpoint59 during the executor outage

Checkpoint59 was due2026-12-06T15:41:51.755799+00:00. The executor was unavailable then, and no snapshot was captured. Continue59 as the same outstanding scheduled occurrence after restoration; do not invent60 merely because another interval passed. The next interval begins45minutes after the actual59 capture. The retained runtime/probe record is under work/recovery/reset_20261206. The user requested continuing through outages without a partial final; no relaxation of any reading or proof gate follows.

## D026 — Exact baseline restoration and explicitly different source backups

When execution resumed, the original project path and former temporary files were absent. The latest located saved full archive43 was restored into a new directory with all12973 hashes verified and independent regular files. Exact retained authored payloads were then restored with separate manifests. Historical later completion records remain historical; absent final bodies, tables, audit packets and PDFs must be rewritten and revalidated. No hash alone reconstructs a lost file or supplies a page observation. The original CP05 attachment could not be materialized (HTTP404Library file not found). Two user-owned TOMEIIA/B source backups were fetched read-only, outerSHA256checked, and inspected before extraction. Their2196French pages cover the required page set; all tested French identities match, while92English identities in636current TSV bindings differ and2169English files are present rather than2160. Preserve these as separately identified sources, compare changed English before use, and retain the original immutable PartA record. Do not call their union the exact original package. Retrieve the original validator and anchor table; do not rewrite the validator to make a gate pass. Full details and outstanding work are in work/CONTINUATION_CP59.md.

## D027 — Required build programs and own prior work in byte-match exclusion checks

The checkpoint62 equal-byte check found the explicitly required archive.sty build macro, the monograph's own existing PREAMBLE.tex, and two newly created empty process logs. The options were to omit necessary requested build programs/own work or retain them with exact provenance. Retain them: the prompt explicitly requests archive.sty and states that requested programs and work documentation always go in. The preamble matches the already retained authored preamble; matching copies in later draft source packages are this run's own work. Empty files contain no source material. This rule does not authorize copying another author's mathematical text, scans, source-page images or extraction. CP62_VERIFICATION_AND_SOURCE_EXCLUSION.json records all raw matches and dispositions; all other source exclusions remain in force.

## D028 — Correcting a nominal primary-range assignment without inventing reading order

The ordinary-deformation writer read all thirty assigned pairs before consulting the reading notes. That comparison revealed that 8/015–023 mostly belongs elsewhere, and that the actual ordinary connection packet is 8/025–027,029,031. The old note for this newly added packet was therefore seen before its fresh original reading. The options were to conceal that order or record it and require a fresh independent primary-first audit. Record the actual order, read every new French/English pair completely, and require the independent reader to begin from all actual source leaves. The additional seven available pairs 8/025–027,029–032 are fully read and individually journaled; absent scans024,028,033 receive no credit. No duplicate PartA rows or retrospective primary-first claim is created. Derived leaves016,018,020,022 are assigned to a new co-Lie writer revision, proper-descent015 and inertia032 to their real homes, and printed support leaves retain explicit outside-subject dispositions.

## D029 — Exact original attachment remains unavailable after targeted reacquisition

The exact original continuation-package attachment was searched by its full filename and a simpler equivalent; both returned no result. One materialization using the attachment identifier supplied with this task returned HTTP404 before any action. The exact responses are preserved in work/recovery/reset_20261206/ORIGINAL_CP05_EXACT_REACQUISITION_20261206.json. No download occurred. Do not repeat the unavailable-identifier call or substitute another identifier under the same identity. Continue the mathematical work using the separately identified source backups from D026. The missing original anchor and twenty-paper inventories remain explicit completion gates: recover their full contents from verified provenance before running the original validator for acceptance. Its silent skip of absent input grants no completion credit. This decision does not alter a theorem status or manufacture reading evidence.

## D030 — Finish the captured checkpoint64 without recapturing work

The scheduled64 snapshot captured all15289 files at2026-12-06T20:52:53.469005+00:00. Its first encoder was killed by SIGKILL (child returncode-9; wrapper247); no save occurred. A second encoding of those exact immutable blobs with a4MiB dictionary was also killed (137). The cause is not established. Both incomplete archives, all captured blobs, their hashes and failure observations remain unchanged. Continue this same outstanding checkpoint occurrence by encoding the exact existing snapshot into a fresh disk-backed workspace path with the already measured8MiB codec, reducing temporary-memory filesystem growth without claiming a diagnosis. Every decoded byte and outer ZIP metadata must still be checked before the single save attempt. The capture time and next scheduled boundary remain those of the genuine original snapshot; no new checkpoint or retrospective reading credit is created. Existing immutable historical revision files were directly compared and hardlinked only to other identical revision files to recover disk space; all paths and bytes remain and no current writer file or prior ZIP is included in that maintenance.

## D031 — Remove invalid encoder fragments only after exact complete-snapshot verification

The fourth64 recovery produced a complete ZIP whose15289 payloads were all decoded and compared byte for byte, but its538703540 bytes exceed the512MiB transfer ceiling by1832628 bytes. No save was attempted. Keep that complete archive and every captured immutable blob. Four earlier64 encoder outputs were individually checked: none is a valid ZIP, none was saved or carries Library identity, and every size/hash matches its failure receipt. They are disposable failed-process fragments of this same outstanding occurrence, not earlier numbered checkpoints. To finish the lossless re-encoding without exhausting both shared filesystems, remove only those four invalid temporary fragments after recording their exact identities. No valid archive or earlier numbered checkpoint is overwritten, renamed or deleted. Retain all failure logs, scripts, hashes and the full verified same-snapshot candidate. CHECKPOINT_64_TEMP_FRAGMENT_DISPOSAL.json binds the guards and exact paths. This changes storage of invalid transient process output only, and grants no reading or mathematical credit.
