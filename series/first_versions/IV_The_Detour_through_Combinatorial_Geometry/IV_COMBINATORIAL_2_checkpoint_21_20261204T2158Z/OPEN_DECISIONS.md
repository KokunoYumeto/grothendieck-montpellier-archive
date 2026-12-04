# Editorial decisions

## 2026-12-03: sources, reading order, and parallel work

The attached prompt is the task specification. The archive was extracted once into a separate source directory. All 5,338 manifest entries match both their recorded byte counts and their SHA-256 prefixes. The manifest itself is an additional file. Supplied source files remain unchanged and will be excluded from returned ZIPs.

The prompt both prescribes the map's cote order and explicitly permits parallel readers on different cotes. We interpret these together as preserving map order within each reader's assigned stream, with one reader responsible for every page and the completed record of a cote. Supporting cotes absent from this book's map (67, 68, 154) follow the mapped cotes in their assigned streams. Every supplied page, including covers and leaves allocated elsewhere, remains in scope for the reading register.

Four GPT-6 Astra instances share the work. The root reads 161-6, 119, 75, 154; the maps reader reads 76, 81, 88, 70, 69, 74, 89, 87; the rings reader reads 86, 72, 85, 79, 83; the quadratic reader reads 73, 78, 64, 77, 45, 82, 84, 67, 68. These assignments partition all 2,134 supplied French pages. Reading rows are authored after viewing full page contents. Programs may display and validate records, but do not compose semantic reading entries.

At 22:55 UTC, after completing its initial four cotes and their derivatives, the root took over supporting cotes 67 and 68 from the quadratic reader, who had not begun either. This balances the remaining primary reading without duplicate or omitted pages. The maps stream contains 477 pages (the initial informal assignment message overstated its count by 100); the manifest and global required total remain unchanged.

Reading-stage section labels are provisional editorial destinations. They will be reconciled with the actual manuscript labels during the outline and writing stages, without discarding any reading row. No record is treated as evidence that an unwritten section already covers its material.

## 2026-12-03: claims about the recent field

Statements in the supplied field-state document are evidence of the commissioning context, not a substitute for checking their cited sources. Before using a recent result as a theorem, we will read the source and verify what it actually establishes, including the scope of any formal certificate. A source that cannot be retrieved or does not establish a claim will be recorded with that limitation; the exposition will not silently promote it to a proved theorem.

## 2026-12-03: preservation

Checkpoint ZIPs will include all original deliverables and work documentation then present, and no unchanged supplied sources, no generated `his/` directory, and no earlier ZIP. The first is due 45 minutes after work began, approximately 22:06 UTC; subsequent checkpoints follow at 45-minute intervals. Checkpoints do not mark completion. Only a genuinely complete audit and the specified completion checker can authorize the final package.

## 2026-12-04 01:17 UTC: first-section gate and parallel writing

The independently audited first mathematical section passed after four concrete coverage revisions. The maps reader checked all assigned rows, the actual source pages and drawings, the coordinate tables and symmetry groups, and both expert and newcomer readability. The root compiled and personally inspected all five pages of the temporary unit PDF; there are no overfull boxes or missing characters. Its temporary final bibliography and cross-references are resolved only on full-book assembly. The source hash and exact computation are retained with the audit.

The remaining ordered units are now allocated for parallel writing. A writer completes each unit before beginning its next unit. The rings reader takes the whole of unit002, reopening the root's assigned source pages as well as its own, then continues with003 and its later lead units. The root will independently audit002. The first named reader leads other shared units and incorporates separately authored inserts, after rereading the pages needed for the integrated explanation. Each theorem is stated once; subsequent units refer back. All assigned record rows remain obligations until the independent audit verifies their treatment.

New primary sources checked during writing are added to the literature and field records and to the relevant outline assignment before reliance. They do not replace or silently narrow existing obligations. The six chapters retain the ordering of the completed outline.

## 2026-12-04 02:36 UTC: scheduled checkpoint storage recovery

The scheduled07archive attempt failed before creating a ZIP because the workspace volume was full. Its only partial output was a new zero-byte inventory, removed before the retry. No earlier checkpoint or authored content was removed. Two reproducible source/cache trees owned by this task, external_sources and source_reading_maps, were copied byte-for-byte to the existing task transient directory under /home/agent, verified, then replaced by symlinks at the original paths. This freed73MBfor the checkpoint and continuing authored work. The retry is the same scheduled checkpoint, not an extra checkpoint; next08remains03:21UTC.

## 2026-12-04: concurrent LuaTeX memory pressure

Two independent unit builds were killed by the host during package loading. Their return codes remain recorded; no output was marked current. A task-specific advisory lock now serializes build_unit.py and render_source.py LuaTeX invocations across all readers, retaining parallel reading and proof work. This is an environment scheduling repair; each affected build is retried and its actual successful PDF must still be viewed.

## 2026-12-04: discoveries first made during this run

The unit016writer identified an outline promise to include the quotient-freeness candidate first discovered during the present reading. The prompt forbids the reference book from claiming any new result of this run, including one later independently verified. The IDEA M70-04and reader-plan promise have therefore been corrected to the source question, exact fixed-orbit criterion and checked classical FLAGS-Rcondition. The candidate and its argument remain in NEW_FINDINGS/work records. The same rule applies to newly discovered research assertions or substantive counterexamples. Ordinary notation and translation repairs remain recorded as flags while the exposition uses consistent definitions. Pre-existing supplied dossier results remain eligible with their original status and locator.

## Checkpoint08 time metadata

The immutable08 archive was saved at03:22:55UTC (clock-tool reading), scheduled for03:21UTC. Its internal created_utc was mistakenly entered as03:24:00Z before the next authoritative clock read. The receipt records the observed save time; the archive is not rewritten. Subsequent checkpoints use a freshly obtained session clock for the internal creation field.

## 4 December 2026 — source render directory in checkpoint14

During the independent063audit, root found that the writer's temporary source-render directories had been created under the deliverable tree. The generic checkpoint14capture consequently included28consultation files: seven derived source transcriptions and their renders/wrappers/build outputs. These are not authored book deliverables and should have been outside the ZIP under the user's source-exclusion requirement. The available choices were to alter/delete checkpoint14, leave the same files in subsequent packages, or preserve that historical checkpoint while removing the consultation directory from future captures. The first conflicts with the explicit never-overwrite/rename/delete rule, and the second would repeat the packaging error. Root therefore preserved checkpoint14unchanged, moved both directories to workspace scratch outside book, corrected live receipt paths, and added a directory exclusion to the checkpoint builder. All28file hashes and old/new paths remain in work/063_source_render_relocation.json. Future checkpoints and the final ZIP exclude these source renders. The historical checkpoint inventory is retained as a true account of what was actually captured, not rewritten to conceal the error.
