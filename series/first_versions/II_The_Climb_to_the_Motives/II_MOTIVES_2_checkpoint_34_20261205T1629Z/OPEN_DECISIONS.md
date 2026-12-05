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
