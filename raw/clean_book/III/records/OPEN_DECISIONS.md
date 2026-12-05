# Decisions for READERS III

This is an edition and translation-maintenance run. No manuscript scan has been
read again and no mathematical statement has been verified by this run.

## RIII-001 — Source and scope authority

The supplied `records/PAGES.tsv` is the authoritative list of 2,891 Book III
scan identities. Its fields differ from the full-edition record schema expected
by edition 2's production code. Use an explicit Book III metadata adapter while
reusing its normalizer, linter, mark projection, book presentation, and builder.
Keep the supplied records and finish checker unchanged. Verify every source
against `MANIFEST.tsv`; all 2,891 listed files passed at intake.

## RIII-002 — LM packet headings and five unallocated scans

The four LM French readers and one English master contain 1,588 scan identities.
The supplied Book III list allocates 1,583: four institutional covers and the
blank 140-1/22 are outside that list. Preserve the exact omission inventory.
Extract the 1,583 allocated identities in both languages by the existing
`edition/scripts/index_lm.py` parser. Remove only English reader-generated
“Scans n--m” packet headings, their contents entries, packet comments and old
reader clear-page commands; these are not words of the manuscript. Record all
such removals. The manuscript's headings and readings stay unchanged.

## RIII-003 — External telegram channel

Read-only plugin discovery found Google Drive uninstalled on 4 December 2026.
No callable Drive listing tool is available, so no telegram could be read and
no Drive write is attempted. This follows the prompt's explicit instruction to
continue without Drive when access would require setup or review. Telegrams
taken in: none. Checkpoint messages will be included in their ZIPs.

## RIII-004 — Credits and mathematical checks

Current work is by GPT-6 Astra Pro in ChatGPT. The runtime does not expose a
reasoning-effort setting; do not invent one. Preserve supplied prior-model and
effort attributions, including LM's French first and second readings and English
translation. Setting and translating a statement does not prove it.
`CHECK_EVENTS.tsv` therefore records `none` unless an actual mathematical check
is separately undertaken and documented.

## RIII-005 — Packaging requested page deliverables

The prompt both forbids source duplication and explicitly requests every final
page transcription/translation, the masters, style files and scripts. Include
those requested deliverables even where an individual page did not need an
edit; do not include the attached archive, the prompt, old reader masters,
unmodified historical documentation or a duplicate source tree. Rebuild
instructions identify the original attachment as the input for metadata.

## RIII-006 — Every allocated page and independent printed sheets

The current request explicitly requires all 2,891 allocated pages in all four books. Historical ADVICE A5.1 recommends excluding independent third-party printed sheets from the body. The options were exclusion with a back-matter pointer, or inclusion at the mapped position with provenance made explicit. This run follows the current all-pages requirement: the eleven identifiable independent notices are included, each with a neutral heading identifying an external printed sheet. They are not attributed to Grothendieck. Mixed printed supports bearing autograph mathematics remain intact. This is a publication decision, not a reading or authorship inference from an unseen scan. PAGE_DISPOSITIONS.tsv enumerates the eleven identities. The five unallocated LM cover/blank scans are separately listed among pages not assigned to the book, and do not enter the 2,891-page count.

## RIII-007 — French manuscript word signs in the reading edition

The current request expressly expands the short barred-m sign and an equals sign used between French words to “même”. The supplied diplomatic page files remain unchanged by this projection. WORD_SIGN_EQUALS.tsv records individual decisions for all 229 isolated equals-sign candidates (dollar and parenthesized math delimiters); 185 prose word signs expand and 44 mathematical or unresolved uses remain literal. WORD_SIGN_PLAIN.tsv records the text-mode census and sixteen explicit lexical expansions. WORD_SIGN_INTERNAL.tsv records one hundred reviewed token expansions within doubt marks, display prose, and plural forms, retaining each surrounding mark and alternative. Barred-m word tokens expand under the requested convention. The full preflight records 877 token projections, including tokens in alternatives or deletions that may not be visible in the reading form. The reading master retains the original token as an argument of ArchiveWord and the printed expansion as its second argument. Mathematical expressions containing other barred letters are not classified as prose. Retained ambiguous equals signs remain literal and can be revisited only in a later scan-reading run. The full edition retains the source signs.

## RIII-008 — Mathematical underline grouping

The standard previously scoped mathematical uline/uuline with TeX groups that did not form an atom. An external subscript therefore attached to the last indexed symbol inside the underline and failed at LM 140-4/215. These recurring macros now return a grouped mathematical atom. This repairs attachment of the existing indices without editing any manuscript token. The journal and final whole-cote tests bind the changed style.

## RIII-009 — Evaluated but unprinted mathchoice branches

The scale hook reports every evaluated graphicx operation, including branches that TeX later discards. Source144/147–148 constructs a double-mu glyph with mathchoice; its54% scriptscript variant is evaluated but never shipped in these pages. Eight source/language/form-specific dispositions are bound to the exact source hashes, style bundle, instrumented probe master and actual shipout logs. Each form independently ships six100% glyphs from147 and one72% glyph from148, and no54% glyph. The28 raw below-floor records remain in the scale evidence. No general exemption is granted to a page, cote, font, or mathematical object. The final gate distinguishes the requested branch sizes from printed sizes.

## RIII-010 — Balanced, reversible word-sign projection

Independent review caught an over-permissive barred-m regex that could consume a surrounding doubt-mark brace, and one rotated mathematical equality at142/011 incorrectly classified as prose. Both were corrected before any production book was built. Projection tokens now use strictly balanced brace alternatives, and the equality table retains that mathematical relation. An independent balanced-argument parser reverses every generated ArchiveWord macro to the exact supplied token stream, and verifies that all editorial mark counts and nesting are unchanged across every French page. The first unbarred m-superscript-s alternative at140-2/440 remains literal; only the declared barred-word alternative expands. This conservative case is flagged for a later reading decision.

## RIII-011 — Checkpoint snapshots without redundant input copies

All requested page files, editions, reports and programs are included. Redundant diagnostic work snapshots are represented by SHA-256-bound restore references to identical delivered bytes or the original attachment. restore_work.py reconstructs them and verifies the hashes. Original ZIPs, external source papers/scans, dependency archives, and earlier checkpoint ZIPs are excluded. Diagnostic logs still being written can be captured prefixes; completed-book claims always require the settled production manifests and audit, never the mere presence of a partial PDF.

## RIII-012 — Strict compilation provenance after font-cache discovery

The first French reading compile produced a complete PDF, but two previously absent Latin Modern font-cache files appeared during its accepted passes. The builder therefore rejected its input-provenance gate. Keep that attempt and its diagnostics, rerun the unchanged master after the caches exist, and accept only a settled compilation whose input bytes are bound before and after the run. The first accepted PDF is frozen as the before baseline. Preview images may reveal defects, but preview provenance never qualifies a publication as complete.

## RIII-013 — Repairs found by actual page inspection

The required rendered-page review found arrow/label collisions in 138/010, 140-1/010, 140-3/440–441, 143/010, 144/134 and 144/138, marginal notes stranded after the large chart in 140-2/344, and avoidable blank space caused by thin marginal strokes in 140-4/131–132. Repair only geometric routing, label offsets, grouping and placement. Keep diagram endpoints, arrow directions, all source tokens and the complete stroke geometry. Apply each repair to both languages and verify both forms at the production width. Exact inverse journals and source hashes prove the changes are markup only. Also brace 26 single-token uncertainty arguments per language in cote 138: TeX's original argument and every following token remain unchanged, while the link inventory can now recognize the existing marks.

## RIII-014 — Reader-facing allocation captions

The MAP value `all` is an allocation selector, not manuscript text. Printing “scans all” in French obscures the heading. Keep the allocation data unchanged and display “tous les scans” in French and “all scans” in English. This affects only the editorial caption and is recorded separately from page-source repairs.

## RIII-015 — Repeated institutional footer blocks

The supplied LM page sources repeat the archive's URL, institutional address and printed folio inside 180 active footer blocks per language. Another 57 blocks per language are already wholly commented out. Keeping the active blocks inline repeatedly interrupts the reading text; omitting them would discard supplied content. The reading editions therefore relocate each exact active literal block, including its wrapper and folio, once to a source-linked appendix after the scan index. All active wrapper variants follow the same rule. The full editions retain the exact original inline blocks, and inactive comments remain unchanged and unprinted. No authorial text, mathematical symbol or editorial reading mark qualifies as footer furniture. A strict literal-template census, source hashes and UTF-8 byte-offset reconstruction verify every affected source; the appendix retains each payload byte-for-byte. The delivered page files remain unchanged by this reading-only projection.

## RIII-016 — Diagram numbers at a page boundary

The second production review found number (115) separated from its drawing. A whole-PDF terminal-label search then identified further candidates. Actual two-page inspection confirmed eleven separated numbers in cotes 140-3, 140-4 and 147. Keep each literal number with its complete following display in a local full-width minipage, preserving every contained byte, the original geometry, endpoints and marks. This gives TeX one indivisible object; it adds no forced page break or global scale. The paired French and English changes receive exact inverse journals and four-form production-width probes, followed by rebuilt-book inspection. The heuristic is not a reading or defect verdict: 140-3/411 legitimately retains number (51) outside a suppressed deletion, and physical 693's number (45) already shares its diagram's page; both remain unchanged. The new review also moves crowded degree labels at 144/136 and 138 and diverts the existing hook arrow at 140-3/440 without changing its endpoints or arrowhead.

## RIII-017 — Unconfirmed checkpoint save

Checkpoint 02 was created once at 21:26:49 UTC with SHA-256 4be00e16dd7ef26e8b4bb5a44b4640bf87ebb6ac30a5544e1a7d0fde59b5660c. The persistent writer returned “Library write did not complete successfully; do not retry.” Read-only title search and the recent-file listing did not find that checkpoint; no local version identity was applied. Those observations cannot prove that no write ever committed. Do not retry an uncertain create, switch upload routes, or overwrite the ZIP. Record the failed or uncertain save, retain checkpoint 01 as the latest confirmed persistent copy, and continue the requested work and the next regularly scheduled cumulative checkpoint. The available Space attachment interface is limited to 10 MiB and cannot accept this 377,263,752-byte checkpoint. Future ZIPs embed their own capture number and time with an explicitly unconfirmed save status, so restoration cannot mistake a completed capture for the preceding checkpoint.

## RIII-018 — Interrupted compilation and generated reference files

The execution session for attempt 004 disappeared during its second pass, leaving a truncated auxiliary label and recorder file. Keep the interrupted outputs and stale earlier reports explicitly marked unaccepted. Attempt 005 exposed the incomplete label. Restore only generated aux/toc/out seed bytes from the immutable, converged intermediate 003; this changes no manuscript page or master. Copying those seeds with snapshot permissions made them read-only, so attempt 006 correctly failed to rewrite aux. Retain that recovery error and make only the three generated reference files writable, with unchanged byte hashes. Attempt 007 then completed two clean, converged passes, but the unchanged compiler rejected 140 newly discovered dependencies because its initial recorder inventory came from the earlier early-exit run. No captured input changed. Retain the full diagnostic PDF and every raw manifest, and rerun the exact master with the complete recorder inventory. Do not rewrite a failed manifest, waive a provenance check, or treat a diagnostic PDF as accepted. The attempt folders contain the exact failure, recovery and dependency-discovery records. Three additional diagnostic images were actually inspected, and the terminal-label heuristic now returns only the two previously confirmed harmless cases; these observations do not replace formal final-book acceptance.

## RIII-019 — Checkpoint 03 preparation failure

Checkpoint 03 was captured at 22:11:49 UTC, exactly one 45-minute interval after checkpoint 02, and its complete ZIP passed CRC validation (460,179,343 bytes; SHA-256 b4cc9bca69bbd17ce02ef1a730bfaaa1ce4d4e90b8912bdbf1196c96f8591013). The persistent writer failed with exit code 1 and the specific diagnostic “library upload failed: prepare_uploads failed”. Its unchanged wrapper could not return a successful file identity or metadata receipt. An exact-title read-only search found no item, which is not proof of a never-committed write. Keep the immutable local ZIP and failure receipt, do not repeat or switch the uncertain write, and continue the complete editions and next authorized cumulative deliverable. Checkpoint 01 remains the last confirmed persistent save. The first book completion certificate was created after checkpoint 03’s capture time, so that ZIP honestly retains the complete review with acceptance still pending; later captures include the completed certificate.

## RIII-020 — Every logged overflow, including values below the tolerance

The supplied PDF auditor retains every logged overfull box in its raw sidecar but populates overflow_sources only for boxes exceeding 2 pt. The prompt separately requires looking at every page that had an overflow. Interpret that visual requirement literally, including sub-tolerance rounding protrusions. Add all physical pages named by every raw overflow row to each form’s actual-view queue, with source-mapped context where needed. A zero count above 2 pt remains the numeric acceptance condition; it is not permission to omit the smaller warnings from visual review.

The first French reading form already had an immutable accepted certificate when this coverage gap was identified during the French full audit. Preserve that certificate and its original evidence unchanged, and record the additional before/final actual observations in a separate immutable all-overflow supplement with their true later dates. Do not claim the additional pages were inspected earlier. Require a complete, verified supplement for all four forms in the final gate and report. For the remaining forms, include all logged-overflow pages before accepting the form. No source reading, style or PDF changes follow from this coverage correction alone.


## RIII-021 — New geometric findings after an earlier acceptance

The expanded all-overflow inspection found two further collisions in the French reading PDF: a diagonal through the product node in diagram (37), source 140-3/637, and adjacent annotation text in the drawing plate 148/027. Actual French full inspection also found the first marginal note overlapping manuscript folio 2 at 140-1/006, a projection label crossed by a diagonal at 140-1/010, a separated number (374) at 140-4/175, crowded edges and degree labels at 144/126, and an avoidable short last leaf caused by the narrow note at 159/034. Keep every original visual finding and its true inspection time. Repair only markup, spacing, edge routes with unchanged endpoints, and local flow; preserve all manuscript words, signs, alternatives, marks and drawing strokes. Stage paired French and English candidates with exact inverse journals and byte-bound before snapshots; probe both forms before application, then refresh the affected whole-cote standard cells.

An earlier acceptance is historical evidence, not a reason to leave a newly observed defect. Preserve the first French reading certificate and its entire capture byte-for-byte. Rebuild and re-audit the corrected reading form before resuming completion of the full form, and create a new immutable acceptance revision explicitly bound to its predecessor. The final delivery gate must select the newest valid revision and verify current PDFs, sources and evidence. Reuse earlier observations only through exact full-page pixel equivalence; inspect every changed required page and repair context. The all-overflow supplement must bind the corrected current PDF and retain the unresolved findings on its predecessors, with explicit resolution evidence. No old certificate or audit is rewritten to pretend the later checks happened earlier.

## RIII-022 — Local deduplication of immutable historical copies

Exact duplicate historical files now share local hardlink storage. The two recorded passes reclaimed **363,536,384 bytes** across **5,042 replacements**. Every affected path remains present, and SHA-256 checks before each replacement, immediately afterward, and in a final combined pass confirm unchanged literal bytes. No manuscript, formula, translation, current book, live report or production_005 compiler file was eligible. The closed scope comprises frozen baselines, completed capture stores, closed older standard-test phases and raw immutable production-attempt snapshots. Unknown links outside that scope were excluded.

An initial pass stopped on a read-only directory; its committed operations were verified, and the next pass skipped protected directories without changing any permissions. Inode/mtime metadata may now agree with the canonical historical copy; the operation ledgers retain the prior identities. This is a local filesystem storage optimization only, with no editorial or evidential content change. Old deduplicated standard phases must not be rerun in place; future diagnostics use new phase directories.

Machine-readable evidence: `out/evidence/IMMUTABLE_HARDLINK_DEDUP_A.json`; individual before/after operation ledgers and retained helper versions: `out/work/immutable_hardlink_dedup_001/` and `out/work/immutable_hardlink_dedup_002/`.

### Later closed visual evidence sharing

The closed plan renderer preserves content-named PNGs: cached bytes are hashed, and an existing newly generated target must match the full PNG SHA-256. PDF snapshots are named by their full SHA-256 and are created only when absent, then checked.

After explicit authorization to adopt an existing immutable canonical inode's more restrictive mode, the second storage pass linked 600 closed plan PNG/PDF paths to byte-identical captured copies. Each target changed from0644 to0444 through that link; no chmod operation ran, no permission was loosened, and protected directories were not changed. Plans, ledgers, arbitrary crops, current books/pages and candidate probes were excluded.

The operation stopped immediately after reclaiming200,052,736 allocated bytes. All600 target paths remain present; their complete before/after SHA-256 values match, and every final target/canonical pair was rechecked. Free space at completion was355,729,408 bytes; concurrent unrelated writes can change that value.

Evidence: `out/work/immutable_visual_dedup_001/INVENTORY.json`, `OPERATIONS.tsv`, `RESULT.json`, and the exact executed `HELPER_USED.py`; consolidated receipt `out/evidence/IMMUTABLE_VISUAL_HARDLINK_DEDUP_A.json`. This is local storage sharing only; no text, image, PDF or historical acceptance content changed.


### New supplemental captures reuse immutable bytes

With about 229 MB free when reading build 010 started, further redundant image copies threatened the remaining production reviews. The all-overflow supplemental capture now reuses an existing known-store blob only after full SHA-256, exact size, read-only mode and store-containment checks, by exclusive hardlink on the same filesystem. Otherwise it creates a new read-only file exclusively and verifies both source and target afterward. This changes only local allocation: proof schema v2, original path descriptors, certificate binding, raw event ledgers, actual observations and exact pixel checks are unchanged. Existing captures and permission bits are untouched. The original and revised helper, exact diff and focused checks are retained in `out/work/overflow_capture_storage_patch_001/`; root independently reviewed the diff. No supplement or inspection was invented by that validation.


### Bounded sharing after the closed 012 capture

A read-only inventory of the newly closed 012 capture found 28 conservative single-link immutable-input duplicates eligible under the same policy. The approved operation linked only those paths to same-mode, same-device, full-hash-identical canonical copies, reclaiming 50,196,480 allocated bytes. Protected parents, live files and private original compilation paths were excluded; no chmod or reciprocal replacement occurred. All before/after paths, hashes, modes and devices were verified, and the complete 7,313-file 012 capture was reverified with its unchanged manifest hash. Receipt: `CLOSED_012_DEDUP_A.json`; operation ledger: `out/work/closed_012_dedup_001/OPERATIONS.tsv`. Storage work stopped after this bounded set.

## RIII-023 — Confirmed cumulative checkpoint 04

Checkpoint 04 was captured at 2026-12-04 22:56:49.468694 UTC, one 45-minute interval after checkpoint 03. Its ZIP is 348,231,823 bytes, SHA-256 856dc04c2e143bbd6116592087ddf4d25d4c07dc3ab20e0d7a82256fcfd32f23, and passed CRC, duplicate-entry, nested-archive and 2,891-files-per-language checks. One authorized new save through freshly read unchanged trusted helpers succeeded at 22:59:08.599185 UTC, with identity libfile_6787d1a49ba48191a7688664e2b8567f, version 0 and local metadata applied. The receipt is READERS_III_checkpoint_04_SAVE.json. Checkpoint 04 is now the latest confirmed persistent copy; the next scheduled checkpoint is due at 23:41:49.468694 UTC.

Checkpoints 02 and 03 were neither retried, renamed nor overwritten. The smaller cumulative checkpoint 04 uses verified lossless historical-PDF patches, but its success does not establish why the earlier preparation failed. The passive error observer retained the unmodified helper behavior, made no independent network call and observed no error. The embedded checkpoint state correctly says its own later save was not yet confirmed; the subsequent receipt and live run state record the confirmed outcome. No approval or account setup was opened, and Google Drive remains unavailable without such setup.

## RIII-024 — New archive destination when the working volume is nearly full

The shared working volume approached its quota during checkpoint 04. Exact immutable deduplication recovered local space for compilation; the separate temporary volume has additional capacity. Permit an explicit existing absolute output directory for a newly due checkpoint or the final archive, preserving the required filename, cumulative contents, 45-minute checkpoint gate and all final acceptance checks. The destination must have no symlink in its path; creation refuses a same-named archive at either that destination or the original default directory and rechecks directory identity. A final archive keeps exclusive partial creation and atomic publication in the same directory. The subsequent authorized durable save uses the exact validated generated path. Existing checkpoints remain at their original paths.

The packager's default destination is unchanged. Its optional --output-directory argument is documented and covered by 21 focused in-memory checks, including the actual checkpoint/final entry points; no extra on-disk test archive was created. Evidence: PACKAGE_OUTPUT_DIRECTORY_SELFTEST_B.json and PACKAGE_OUTPUT_DIRECTORY.md. Choosing a temporary working location does not qualify as durable saving; only a successful persistent-file receipt does.

## RIII-025 — Keep graphic printer banners whole and clear diagram38 labels

The corrected reading build009 converged numerically and completed its required visual review, but actual inspection found additional defects. In diagram38 at140-3/638, the left dashed route crosses the printed number38; a separate long central dashed route crosses the node1 and the adjacent horizontal degree2. Move the unchanged number locally and route the existing central dashed edge clear of the glyphs, retaining its endpoints, arrowhead and every mathematical label. In67/092 and67/096, contiguous monospaced graphic banners are divided across physical pages1277–1278 and1279–1280. Preserve every banner byte, space and row in a local unscaled full-width keep-together box. These twelve-row graphic objects follow the prompt's drawing exception when they do not fit in the space remaining on a page. The already indivisible FATAR tabular banner and printer-fit boxes keep their existing markup.

Finish all observations before another repair/build cycle. Retain build009, its complete input closure and actual findings as an explicitly unaccepted immutable diagnostic capture, then apply paired French/English layout-only candidates after four-form probes and exact inverse verification. Refresh the affected whole-cote tests and rebuild the French reading edition before resuming later forms. No acceptance revision was issued for009, and no manuscript reading or mathematical statement is altered or checked by these repairs.


### Final candidate review for diagram (38)

Enlarged inspection of all four candidate forms also exposed upper degree labels meeting horizontal crossings, a solid hook through the central alternative node, an upper curved dashed edge through the intervening M-zero node, and a left route through the deleted L-rho visible in full form. The final candidate uses local node offsets, edge bends and label positions to clear these glyphs. Twenty exact replacements across the paired French/English files preserve all forty arrow commands, endpoint identities, directions, hooks, mathematical labels, alternatives, deletions and line counts. No new scale is introduced. Earlier candidate versions and their adverse observations remain retained. The final four-form probes have no overflows or missing glyphs, and actual whole-page plus entire-diagram inspections pass; the rebuilt production pages still require inspection. The applied receipt is `APPLIED_production_b_round4.json`.


## RIII-026 — Transient output I/O failure in reading build 010

Reading build 010 stopped during its first pass while shipping physical folio 1248 near source 67_scan014, after CJK font loading. The exact fatal diagnostic is `(file io): fwrite() failed`; the compiler result has return code 1 and unsettled references, and no current PDF exists. The wrapper process returning zero is not a successful-book result. Inputs remained stable with no changed or uncaptured dependencies. Free space was about 225 MB at the preceding observation and about 1.3 GB after the failure, with available inodes and no file-size limit. Those observations do not establish the cause of the I/O failure.

Retain the failed pass, generated artifacts and exact diagnostics under an explicitly unaccepted attempt record, including the absence of a PDF. Since space is currently available and no source-syntax error was reported, retry the same master and source/style bytes as a new numbered attempt. If generated reference seed files are truncated, retain them and restore only the corresponding exact converged 009 auxiliary bytes before retrying, following RIII-018. Do not edit manuscript pages, rewrite failed manifests, count a missing PDF as complete, or loosen any compile/provenance gate. No new visual observation or acceptance follows from build 010.


The failed attempt is retained in `out/work/production_attempts/III_FR_lecture_010_write_failure/`: 33 exact files, about 21.4 MB, with capture SHA-256 `896b287e4425780d84909c19fbf25881e09b83dc40ca83b4b313771c536aacf3` and explicit PDF absence. Its AUX ends at 67/014 without final-page markers, TOC is empty, OUT ends at bookmark 48, and FLS is truncated after CJK cache inputs. Restore only AUX/TOC/OUT from frozen converged 009. After retaining the truncated FLS, remove only that live generated dependency-cache file so the unchanged compiler performs its normal input-discovery pass before the next production passes. This preserves complete dependency capture rather than accepting the truncated inventory. The attempt dossier records the exact generated-cache actions and hashes.


## RIII-027 — Complete the interrupted checkpoint 05 capture without overwriting it

The checkpoint 05 capture began at its scheduled 23:41:49 UTC deadline. While it enumerated the current output, reading attempt 011 failed during its second production pass and the live PDF disappeared. The packager stopped with `FileNotFoundError` at its read of `out/books/III_FR_lecture.pdf`. Its 21,863,470-byte local ZIP (SHA-256 `b11667e2dcc108d467d995681582b8555da8a9337d7746962573f2ebed64c07e`) contains only 5,807 entries and lacks the final packaging inventory, captured run state and root telegram. It is an incomplete capture, not a checkpoint deliverable. No persistent save was attempted, no package receipt was issued, and the run state remains at checkpoint 04.

Retain that incomplete ZIP untouched at its original path, with a hash-bound diagnostic record; exclude it from all delivered ZIPs. Complete this same overdue checkpoint cycle using the unchanged packager and the required `READERS_III_checkpoint_05.zip` name in a fresh real output directory. This creates no second completed checkpoint and neither overwrites nor renames an earlier archive. Hold compilation stopped during capture so generated book files cannot disappear between enumeration and reading. The new archive records the actual later completion-capture time and the failed first attempt honestly. Only the complete validated archive may receive the one new persistent-save attempt. This is recovery of an interrupted scheduled capture, with no prior external write to repeat.

Attempt 011 itself completed dependency discovery and one production pass before the second pass stopped with `fwrite()` at physical page 594 near source 140-3_scan399. Its contemporaneous record shows about 4.9 MB free on the working volume, and its current PDF is absent. All 34 retained files (20,347,903 bytes; capture SHA-256 `a97d93814a551325807b5b540926fb282bf0714fcd2c8494394b39e668146723`) were initially preserved on the separate temporary volume because the working volume was nearly full. They will be included from the hash-verified project copy before this checkpoint completes. No source, style or master changed. A storage investigation precedes another production retry.


## RIII-028 — Use the existing alternate output directory for production compilation

Repeated output-I/O failures occurred during large production passes while the shared working volume's free space fluctuated sharply. Read-only inspection found no large new owned TeX cache or packager temporary allocation on that volume: the Lua cache was about 46.7 MB with no files modified since attempt 011 began, and the packager's temporary bases/decode streams use the separate temporary volume. These observations do not establish the underlying cause. The existing book adapter already supports `--output PATH`, and the unchanged compiler runs in that output directory. Use a new private directory on the temporary volume for the next production attempt, without changing compiler code, manuscript pages, styles or the master.

Generate the master there first and require byte identity with the current canonical master; copy the exact three style/Lua files. For reading retry 012, retain and seed only generated AUX/TOC/OUT from converged 009 and the complete recorder from successful 011 pass 1. Compile through the unchanged supplied compiler with its full stable-input, recorder and convergence checks. Retain all raw manifests and recorder paths, including their real temporary working directory. After successful convergence, copy every book-stem artifact and corresponding report back to `out/books` with `copy2`, preserving timestamps as well as bytes. Independently compare every transfer hash and record the private-to-published mapping. Preserving AUX/TOC/OUT modification times is required by the existing audit's compile-window checks.

Run the publication audit, coverage, navigation and acceptance against canonical `out/books`, so the existing final gate and its sibling `out/pages` source inventory remain unchanged. Keep the private input/report tree until acceptance captures its absolute manifest references. This is a documented transfer of exact completed artifacts; no compiler manifest or recorded path is rewritten to pretend the compilation happened elsewhere. Apply the same rule to later forms when this alternate output location is used.


## RIII-029 — Confirmed checkpoint 05 after completion of its interrupted capture

The same scheduled checkpoint 05 cycle completed its local capture at 2026-12-04 23:47:03.580246 UTC, after the interrupted first attempt documented in RIII-027. The complete archive at `/tmp/READERS_III_delivery/checkpoint05_completed/READERS_III_checkpoint_05.zip` is 379,496,388 bytes, SHA-256 `1d4afbe39d164f51ce51080466a1e605721b2c783369b43035577d6f8efa7c91`. Independent validation fully streamed all 12,084 entries with CRC, hash and size checks, verified all 5,782 current page files and required diagnostics, and found no duplicate entries, unsafe paths, nested archives or raw unchanged attachment copies.

One new persistent save succeeded at 23:51:41.350422 UTC with identity `libfile_33771279c920819184c6557789a2c8b9`, version 0 and local metadata applied. The save receipt is `READERS_III_checkpoint_05_SAVE.json`. The failed first local ZIP remains untouched and was not included in the complete archive. No external save was attempted for that partial file, and the completed archive received exactly one external save attempt. Checkpoints 02 and 03 were not retried. The latest confirmed persistent checkpoint is now 05; the unchanged time gate schedules the next checkpoint at 2026-12-05 00:32:03.580246 UTC. No cause for the older save or compile failures is inferred from this success.


## RIII-030 — Bind both original and published furniture reports after private compilation

The successfully compiled and hash-verified published reading attempt 012 passes the core PDF, coverage and navigation checks. Its first enhanced furniture audit rejected a path assumption: the immutable book manifest correctly binds the production furniture report in the private compilation directory, while the owned auditor looked only for a manifest binding to the canonical published copy. Both report files have identical bytes. The initial storage assessment's claim of compatibility with every unchanged audit was therefore too broad; retain that assessment and an explicit dated follow-up rather than rewriting it.

Preserve the failed enhanced audit and prior auditor implementation. Correct only the report lookup: read and verify the exact production report path and hash declared by `manifest.inputs.book_furniture_placements`, using the existing strict manifest-binding helper. Independently snapshot and require the canonical published report to be byte-for-byte identical to that declared report, so both paths are bound in the new audit. Helper/inventory exact-path checks and every master, source, payload, projection and placement assertion remain unchanged. Focused matching and mismatch-rejection checks precede the fresh enhanced audit; an independent diff review is also required before accepting its result. No raw compiler manifest, recorder, PDF, source page, adapter or style is edited, and no general alias exemption is introduced.


## RIII-031 — Two remaining degree-label collisions in diagram (37)

Actual complete-page inspection of reading build 012, physical page 740, and a separately rendered and actually viewed 288 dpi crop of the whole diagram identify two further glyph/edge collisions in source 140-3_scan637. The middle horizontal degree label 2 is crossed by the vertical edge from 1 to M-prime; the adjacent horizontal degree label 3 is crossed by the vertical edge from mu to M-prime-times-mu. The corrected diagram (38) on the same page is clear. The two graphic printer banners and their neighboring pages also pass actual review. These are new observations; earlier passing observations remain retained with their true dates.

Keep reading build 012 unaccepted despite its successful convergence and clean numeric audit. Close its complete current visual ledger, preserve its entire input/review/publication closure and the new adverse finding immutably, then adjust only the two existing horizontal label positions in each language. Four ordered markup replacements retain every literal degree, node, edge, endpoint, arrowhead, mark and line count. Preserve the prior bend-right45 repair and introduce no new scale or reading change. Require all four local probes, actual entire-diagram views and exact forward/inverse replay before application; then refresh the four affected whole-cote 140-3 standard cells and the current global gate. Rebuild the French reading form on the temporary volume and inspect the changed page/context before acceptance and the next form. No r002 certificate is created for the unresolved 012 PDF.


## RIII-032 — Preserve input identity when reusing already read-only capture blobs

The first attempt to freeze the complete unaccepted 012 evidence stopped before commit because a rendered PNG's ctime changed during capture. Its bytes and SHA-256 were unchanged. The renderer had correctly reused a known immutable 0444 blob by hardlink; the freezer's unconditional `chmod(0444)` on that already read-only target changed the shared inode's ctime and therefore triggered the strict source-signature check. Retain the failed-capture evidence, same-inode comparison and prior helper.

Apply one condition: call chmod only when the target's current permission bits differ from 0444. Existing read-only shared blobs are left untouched; newly created writable copies still become read-only. Full hash, byte count, source identity, signature and final capture verification gates remain unchanged. The focused fixture reproduces the former ctime change and confirms the existing-blob and new-copy cases. Root reviewed the exact diff before authorizing it. The applied freezer SHA-256 is `950829ae16cfb4d774d29499ec3839f7256cf56975c1d18a085065960c71ed18`; evidence is retained in `out/work/freeze_readonly_guard_012/`.

The subsequent 012 freeze committed and independently verified 7,313 retained files and 434,196,380 logical bytes, including all 5,782 current sources and the retained private compilation inputs. Receipt: `UNACCEPTED_III_FR_lecture_012.json`; capture-manifest SHA-256: `38d7fb96132ece630ce31b97704e4fc9d866418f88e60399102e4d2109b18651`. It remains explicitly unaccepted with page 740 open, and no acceptance certificate was created.


## RIII-033 — Include active private compilation work in a scheduled checkpoint

The alternate output route in RIII-028 may still be compiling when a scheduled checkpoint becomes due. Its generated files then exist outside `out/`, while only the start/progress records are already in the project. Waiting for convergence would delay the scheduled capture; treating a transient PDF as a completed book would misstate the work. Preserve a separate provisional observation of that one explicitly named private compilation tree immediately before checkpoint packaging.

The owned `snapshot_private_work.py` helper creates a fresh destination under `out/work`, rejects symlink traversal and overwriting, and reads each enumerated regular artifact once, capped at the opened file's initial size. It records timestamps, before/after identity and size information, changes, missing files, short reads and the hash of the bytes actually copied. Files are observed independently; a hash does not assert a coherent original version, simultaneous capture or convergence. Files created after enumeration and later growth may be absent. The receipt explicitly forbids semantic or acceptance use. All copied files and the receipt become read-only, and the source tree, compiler and packager are untouched.

Root read the complete helper and approved this limited checkpoint use. The actual source directory, capture interval, byte count and any incomplete observations will be recorded by the real preflight invocation. Completed books continue to require their ordinary unchanged compile checks, exact canonical publication and full immutable acceptance; this provisional snapshot supplies only otherwise omitted work-in-progress documentation. It does not create an extra checkpoint ZIP or alter the 45-minute schedule.

The actual checkpoint06 preflight used that helper on the active French full002 tree at 2026-12-05T00:32:03.605127+00:00. It captured 14 per-file observations totaling 21030291 bytes, with no interrupted or rejected artifact. The provisional receipt is `out/work/checkpoint06_private_full002/CAPTURE.json`, SHA-256 `d2ede277182db3b998d42d92a90d35a0594d6d0ddacece67c1148754979c61d5`; its flags remain accepted=false, converged=false and simultaneous=false.


## RIII-034 — Confirmed cumulative checkpoint 06

The scheduled checkpoint06 capture started at 2026-12-05 00:32:22.315958 UTC after the provisional private-artifact snapshot at the deadline. The unchanged packager completed one archive, `/tmp/READERS_III_delivery/READERS_III_checkpoint_06.zip`, 403,990,249 bytes, SHA-256 `63eb3b344a1a3b825722def8a6544721bb3a67668657bbe00bf2418721cbbcda`. Independent verification fully streamed all 12,385 members for CRC, size and SHA, checked all 5,782 current page files, the current 72-cell standard gate, r002 and its complete capture, the exact-certificate v2 supplement, all 14 provisional artifacts, the root telegram and the embedded unconfirmed checkpoint06 state. All 121,184 file references and 182 lossless PDF delta dependencies were checked transitively. No unsafe path, duplicate member, symlink, nested ZIP or prohibited unchanged input copy was found.

One authorized save succeeded at 00:36:03.862715 UTC with identity `libfile_18c5bc042740819185f933d19dddd10d`, version0 and local metadata applied. The helper was invoked once and its passive observer recorded no error. No earlier failed or uncertain save was retried. The save receipt and validation report are `READERS_III_checkpoint_06_SAVE.json` and `READERS_III_checkpoint_06_ZIP_CHECK.json`; the latest confirmed checkpoint is now06, and the next recorded deadline is01:17:22.315958UTC.

The five authorized closed-blob consolidations completed and passed full r002 and v2 re-verification around this capture. Their final receipt, `CLOSED_R002_DEDUP_A.json` (SHA-256 `760be6199798b49b70c4e6bd85484e5bf52648c68a931aa38cf15196351e07d8`), is present literally in checkpoint06, as the independent ZIP check confirms. The preparation-time telegram's pending-verification wording is superseded by that completed receipt; no historical byte or proof was changed.


## RIII-035 — Use an available temporary volume for later archive creation

Checkpoint06 completed, but the original temporary volume had less than400MB available afterward, and the working volume also had limited, fluctuating headroom. Earlier checkpoint archives must remain untouched. A read-only filesystem-capacity inspection identified `/dev/shm` as a separate mounted temporary volume with more than4GB available at the observation. Create only a new task-owned real directory, `/dev/shm/READERS_III_8c7c9bc1e069_delivery`, and its private `packager_tmp` child. No unrelated file or earlier archive is moved, renamed, deleted or inspected for content.

Use the packager's existing `--output-directory` option for a later scheduled checkpoint or final archive when capacity permits there. Its standard temporary-file directory may also be directed to that owned child through the normal `TMPDIR` setting, so compression working files and the archive use the available volume. This is a storage-location configuration, with no compiler, packager, delta format, provenance guard, time gate, file-selection rule or final-validation change. The archive keeps its required filename and receives the same full validation and one authorized persistent-save attempt. Creating the empty directory does not create an off-cycle checkpoint. `ALTERNATE_PACKAGE_VOLUME.json` records the actual location, ownership and observed capacity.


## RIII-036 — Keep independently printed diagram numbers with their drawings

French full build002 converged cleanly at1,503 pages, with all2,891 source identities, all33,025 visible editorial marks linked, no missing character and no overflow above2pt. Its complete review still found new typesetting defects. The closed234-page union has60 actual views and174 strict whole-page RGB carries; all146 normal required pages, all48 raw overflow events mapped to64 pages, all20 low-fill dispositions and all historical issue mappings are covered. Seventeen pages remain marked as issues. No acceptance certificate was issued.

Eight independently printed numbers are separated from the following diagrams:140-3/438(109),543(52),545(61);140-4/075(142),081(169);147/043(51),154(251),156(254). The terminal-label heuristic's remaining candidate,144/065(24), is a documented false positive: the complete oval drawing and its number are together on physical1183, followed by ordinary continuation prose on1184. Actual page and enlarged-diagram observations establish these classifications; the heuristic alone is not a defect finding.

Group each confirmed number with its complete following diagram in a local, unscaled minipage, retaining the entire original payload, newline convention and line count. Associated aligned continuation or inline definitions may remain in the same local group when they form the object's continuation. Preserve every word, sign, degree, alternative, deletion, insertion, node and arrow; introduce no new mathematical reading. The same source positions are repaired in both languages and probed in both forms. A bounded inventory of structurally equivalent number/diagram pairs elsewhere is being assessed before deciding any wider pagination treatment; this paragraph does not authorize an unreviewed global style change.

Three further geometry cases are retained: the long arrow annotation in140-3/545 diagram(59) overlaps its endpoints; the curved table annotation in138/019 crosses the first order numeral; and the drawing labels in138/020 intersect curves. Their local candidates move only intact label or annotation positions, with no scaling or content change. Later detailed observations are dated separately from the closed full002 review. Every candidate requires exact forward/inverse replay, current four-form compilation and actual rendered inspection before application.

Full002 was preserved and independently verified before any live-source change. The unaccepted capture manifest is `9f70496d717303ae8e3775df73d660a8a33f17e9c24f45c08a461e654a4e7a64`, with all5,782 current source aliases, all24 private artifacts and the complete review graph. Receipt: `UNACCEPTED_III_FR_complet_002.json`. After reviewed source fixes are applied, refresh the affected whole-cote tests and all current source-preservation proofs. Rebuild and reaccept the French reading form first, retaining r002 immutably as history, then rebuild and check the French full form before starting English. A previous certificate is never relabeled as covering changed source bytes.

## RIII037 — Uniform association of standalone diagram numbers

The full002 review found eight labels stranded from their drawings. The read-only inventory binds all 5,782 sources and identifies 124 clear unbound adjacent pairs per language on 84 pages, plus three genuine special cases; 381 already unified pairs and prose/comment/nonadjacent exclusions remain untouched. A restricted explicit paired-source pass is adopted to prevent equivalent separations after reflow. The association is encoded locally because a generic diagram macro cannot infer which preceding prose or number belongs to it. Only unscaled wrappers with exact inverse journals may be inserted; all original payloads, marks, visibility boundaries and newlines remain unchanged. The three special cases retain their deletion or combined-label structure and require measured group height in all four forms. No blanket regex or global style scaling is used. Reviewed local repairs are applied first; the remaining allowlist is rebased on their exact resulting hashes. Current Part B and every subsequent book visual audit must be refreshed. The former reading r002 remains a historical acceptance of production007 and is not represented as current after these edits.

## RIII038 — Preserve historical proof endpoints and verify their later transitions

The unchanged cote138 content proof describes its earlier production endpoint. New geometry repairs must not make that proof silently claim current bytes. The preservation index now requires its reported endpoint to occur uniquely on the complete verified receipt chain, binds the actual retained checkpoint bytes, and records every later transition to the current source. Absent or ambiguous endpoints, broken or reordered chains and wrong current hashes reject. The old proof is unchanged. Root reviewed the staged helper diff and 252 real checkpoint cases, including four later suffixes, plus focused rejection cases; the exact old and new helper bytes and review are retained under `work/source_preservation_index_008_patch/`.

The production008 replay driver likewise checks each new receipt against its own candidate and verifies the complete later suffix separately. Several repairs can therefore affect one page without pretending an intermediate candidate is the final page. All 5,782 final raw hashes must still match, and phase-specific proof outputs are created only after all checks pass. Root reviewed the complete driver diff and its concrete replay and rejection evidence. Literal footer metadata is recounted after the final source batch because byte offsets may move, while all retained payloads, activity classes, counts and French/English equality must remain exact. These are provenance adaptations, not relaxed content or typesetting requirements.

## RIII039 — Retire captured duplicate working aliases of unaccepted full002

The remaining whole-cote tests require about87.5MB of retained output, while the working volume had about124MB free. The full002 attempt is already closed as unaccepted and independently captured with every source, artifact and visual finding. Its24 generated canonical aliases contain34,252,984 duplicate bytes. Their immutable copies have different frozen metadata, so replacing the aliases with hardlinks was rejected: it would alter mode and timestamps, including reference-file compilation times.

After fresh exact hash/size checks and capture verification, retire only the24 stale, unaccepted full002 working aliases listed in `FULL002_CANONICAL_RETIREMENT_PLAN_C.json`. Every byte remains at its recorded captured path under `out/`, and the untouched private002 tree retains its actual compilation metadata and seeds. Shared styles, source files, historical plans, immutable PDFs and source maps are untouched. The plan records former names, exact bytes, modes and mtimes for reversible recreation if needed. Ordinary checkpoint restoration retains these captured bytes but does not automatically repopulate the retired canonical names; this limitation is explicit. Full003 publication normally recreates those names with the new attempt. No accepted current full form is claimed during this interval. No earlier checkpoint or unique historical work is removed.

## RIII040 — Preserve old test PDFs through individual file aliases on an available volume

After the32 current cote tests and preservation refreshes passed, the workspace had about5.8MB free. French reading014 had converged privately, but publication and image/capture evidence needed more room. Repeated cleanup of unique historical work, changes to protected snapshots, and relocation of book/capture directories were rejected. A bounded inventory instead identified205 old, noncurrent native Part B `test.pdf` files in ordinary writable job directories, all single-link regular files. The entire72 current-matching job folders, every production008 job, source/style snapshots, captures, stores and active proof/signature inputs are excluded.

Root reviewed the exact205-file plan and complete operation helper; B independently checked the unchanged packager, restorer and evidence-path constraints. Each PDF was exclusively copied with `copy2` to a distinct path under the owned `/dev/shm/READERS_III_8c7c9bc1e069_delivery/native_part_b_pdf_cache_008` directory. Every full hash, size, mode, ownership and mtime was verified before any old entry changed. Only then was each individual old PDF entry atomically replaced by a file symlink. No directory symlink or chmod was used. The operation and independent root postcheck verified all205 logical byte streams and all current guards; old and new device/inode/ctime are recorded explicitly rather than claimed unchanged.

All269,149,476 logical bytes remain available at their original logical paths. The old single-link files occupied269,557,760 allocated bytes; the operation observed268,521,472 bytes of additional free space after new aliases and evidence. Other shared-volume fluctuations are not assigned a cause. Records: `PARTB_OLD_PDF_RELOCATION_INVENTORY_A.json`, `PARTB_OLD_PDF_RELOCATION_APPLIED_A.json`, `PARTB_OLD_PDF_RELOCATION_POSTCHECK_ROOT.json` and `OLD_STANDARD_PDF_FILE_ALIAS_REVIEW_B.json`.

The unchanged packager reads these individual file aliases and stores regular ZIP bytes or its existing exact references/deltas under the original logical names. It does not store filesystem symlink entries. A fresh extraction therefore reconstructs ordinary files and has no dependency on the temporary backing volume. The unchanged restorer intentionally rejects running over the live externally aliased tree; use a fresh tree for restoration. No earlier checkpoint, unique historical byte stream, current source/style, gate, protected parent or closed evidence file is deleted or altered. The current book publication and acceptance paths remain unchanged.

## RIII041 — Close reading014 and repair its eighteen visual issue pages

The complete visual review and immutable unaccepted capture are closed. The capture binds7,876 exact files, all5,782 paired sources and the complete current/origin visual evidence graph; its manifest SHA-256 is41dcd5d6af28b7325d7dd2b01693da4beb496602ecff1fb47514d009217ef2ae. Candidate repairs are now staged in four disjoint paired batches. Application is held until every batch passes and checkpoint08 has captured the current production008 state. The current sources and72-cell gate therefore still describe production008.

The 286-page review union is fully covered:234 unique directly inspected pages and52 carried-only pages after strict whole-page RGB equality;235 actual events include one repeated context view. All25 raw-overflow events on38 physical pages were included. Eighteen physical pages have open layout defects. Mathematical readings were not checked.

| Paired source | Observed defect | Selected layout treatment |
|---|---|---|
|146/128|Opposite-arc description crosses its node/loop; graph loop crosses g2|Move intact label nodes; retain graph and loop paths|
|140-2/252|Two separate TikZ option lists expose column sep=small as printed text|Merge the two option lists, retaining both exact option values; census all adjacent-list matches and preserve literal bracketed mathematical cells|
|140-2/417|Non-commutativity and right-triangle commutativity labels meet a dashed edge and each other|Increase local matrix spacing and place intact labels in their proper clear triangle regions|
|140-3/208|Long map label meets its source-node subscript|Lower the intact label node|
|140-3/524|Bare section III remains alone at the bottom of physical672|Retain the complete heading line and keep it with a short following opening; exact-construct census distinguishes titled headings and metadata|
|140-3/557|Dashed route crosses delta_sigma|Move the intact delta label along its existing edge|
|140-3/561|Two epsilon descriptions are crossed by vertical routes|Place intact descriptions on clear sides of their associated arrows|
|140-3/562|Long hook arrows cross intermediate node glyphs|Route the same hook edges around intermediate nodes, preserving endpoints, direction and hook kind|
|147/136|fini etale meets the star on the source node|Move the intact arrow description|
|147/152|Formula246 separates its opening limit expression from the diagram and closing parenthesis|Keep the complete unchanged composite construction together at native size|
|147/171|A large parenthesis touches the descending arrow in280|Move the parenthesis glyph without changing the diagram or intentional cancellation|
|144/129|Two rotated lattice labels meet diagonal paths|Move intact label nodes, preserving their marked readings and the lattice|
|144/138|Dashed route crosses mu_tau and brace1; two degree2 labels meet vertical routes on the next plate|Adjust local route/label geometry with exact payloads and mathematical topology retained|
|144/170|Formula extends across its hand-drawn box boundary|Move the intact formula node inside its unchanged box|
|64/013|Upper c meets dashed symmetry axis|Move only the c label anchor|
|67/051|Sphere ellipse and meridian cross0 and infinity|Move only the two labels, retaining points and all sphere paths|

Rejected alternatives: changing or deleting a reading, omitting uncertain labels, reducing a whole book, masking the relevant path contacts, or accepting the014 version with unresolved observations. Every candidate must retain all alternatives and marks, preserve original line endings and line counts, have exact before/candidate bindings, and invert through its explicit journal to its original source bytes. Local diagrams remain at least70% of their original size; proposed repairs add no scale reduction.

After the four independent candidate batches close, apply only reviewed hashes through the existing candidate application tool, rerun the native whole-cote tests for every affected language/form cell, refresh global preservation/word-sign/footer proofs, and rebuild the French reading form before advancing to the next whole form. No unaccepted version receives an acceptance certificate. The reading014 review and immutable capture remain permanent evidence for later issue-resolution mapping.

Checkpoint08 local packaging note: the first scheduled package was rejected by the unchanged required-telegram check because root placed the outgoing message in `out/` rather than `out/checkpoint_messages/`. No remote save was started and the checkpoint counter stayed7. Preserve the failed local ZIP unchanged and complete the same due checkpoint08 under its original basename in the fresh real `checkpoint08_completed` output directory, using the existing unchanged packager. The corrected required message and exact failure receipt are included. This does not create an off-cycle checkpoint or retry an uncertain remote write.

## RIII042 — complete the scheduled checkpoint08 after a terminal-message omission

The first local archive captured the due checkpoint at 2026-12-05T02:02:55.048541+00:00, wrote every inventoried member and both reconstruction tables, then failed because the prepared outgoing telegram was in out/ instead of the packager’s expected checkpoint_messages directory. The ZIP context closed normally. A second full local attempt terminated with observed exit137 and no diagnostic cause; it is not a completed archive and was never uploaded. Both originals are retained unchanged.

Options considered: repeat full compression, or validate and complete only the omitted final member in a separate exclusive copy. Independent review verified every literal member CRC, size and SHA-256, all5782 captured source bindings, all reference/delta dependencies and the exact captured008 gate. The only missing standard final member is the top-level outgoing telegram; its complete original bytes already exist in the archive. We therefore retain the original capture and stream-copy the first archive to a fresh directory, append that telegram alone, and verify unchanged compressed member bytes, member metadata, inventory and capture state. The original packager and codec remain unchanged. This is completion of the same due checkpoint, not a new off-cycle snapshot. A separate recovery receipt records the route and actual completion time; independent full validation is still required before one new remote save. Later work will enter the next scheduled checkpoint or final archive. The normal PACKAGE/SAVE receipts and this recovery evidence necessarily postdate their archive and enter subsequent deliverables.

The abandoned codec cache contained110 task-owned ephemeral base copies, each reverified byte-for-byte against retained source/capture data. With the failed process confirmed closed, only that exact inactive directory was removed as normal temporary cleanup; no source, capture, diagnostic or earlier archive was removed. The environment’s termination cause remains unestablished.

## RIII043 — restore exact temporary bytes and rebuild the same outstanding checkpoint08

The execution transport was lost during the reviewed terminal-message completion. No completion receipt or remote write was observed. The workspace survived, while the owned /tmp and /dev/shm trees were cleared by the environment restart; no archive deletion was performed by the run. The original failed local08 archives and the unconfirmed copy are therefore absent, and their prior validation/failure records remain historical evidence. Neither exit137 nor the restart establishes a cause. The complete account and rejected alternatives are in out/work/RIII043_DRAFT_C.md, with the later interruption record in out/evidence/READERS_III_checkpoint_08_LOCAL_COMPLETION_INTERRUPTION.json.

Decision: restore exact missing private and historical working bytes from immutable captures and the confirmed saved checkpoint07. Preserve current sources, reviewed candidates, raw FLS/compile manifests, historical observations and all existing logical aliases. The99 private files have already been restored and verified (PRIVATE_TMP_RESTORED_A.json, SHA1d901563296c112714bfce1af7e74c8d014d4672759e02eec13ff9de8e685acc); fresh inode/ctime values are explicitly distinguished from their original recorded identities. Of205 old PDF backing targets,60 payloads are local and145 require the exact saved07 archive. Their reconstruction remains pending at this decision entry and will receive a separate verified closure receipt. No PDF is regenerated to substitute for lost evidence.

After restoration, rebuild the already due checkpoint08 through the unchanged packager, with its true new capture time and a complete outgoing message at the correct path. This is completion of the same scheduled interval; it is neither an extra checkpoint nor a retry of an uncertain remote write. No08 upload has begun. The checkpoint07 saved identity and exact438,297,437-byte SHA-bound archive remain authoritative for retrieval. Production009 remains approved but unapplied until the complete local checkpoint and recovery guards close.

## RIII044 — reclaim only exact closed duplicates for checkpoint retrieval staging

The surviving workspace lacks enough available, nonreserved blocks to retrieve the saved438MB archive. The previous approved visual-evidence helper has reclaimed182,910,976 allocated bytes by linking819 exact closed PNG/PDF copies to their existing immutable payloads. All paths and literal bytes remain present; its complete inventory/operation ledger records the authorized readonly adoption.

Decision: use a further explicit, reviewed allowlist of closed source-map, acceptance, historical-attempt and noncurrent native-job duplicates only, with exact immutable canonical SHA/size equality. Exclude every current source/style/book, every selected current native job, all current matching source bundles, active candidate probes, protected target parents, and every inode shared by current guarded files. Canonicals and targets must be disjoint. No protected directory is made writable and no source text, PDF content, ledger or historical claim is rewritten. Every changed inode, mode and mtime is recorded as a storage operation, with literal bytes checked before and after. The final allowlist/helper and application receipt will bind the executed subset; this entry does not claim that pending operations have succeeded.

Retrieve the exact saved07 version into a fresh workspace staging directory as required by the transfer interface. Once its SHA, byte count and returned identity metadata are verified, copy that retrieved archive to its original now-absent owned /dev/shm location and verify both bytes and identity metadata. Only the newly created download staging copy may then be removed as ordinary transfer cleanup. No pre-existing checkpoint file, saved version, original local name or historical archive is renamed, overwritten or deleted. This avoids permanently occupying workspace capacity with a second local retrieval copy while retaining the exact earlier checkpoint.

### RIII043 / RIII044 — verified restoration and capacity closure

The99 private files and all205 old PDF backing targets are now restored with exact payloads and the supported original metadata. The PDF restoration receipt is out/evidence/LOST_OLD_PDF_ALIAS_RESTORATION_B.json (SHAdfcfedf36a71bc90c5d8a513d6cae55a86436bcbbcf6b47d1bb3001e482f4939); it verifies269,149,476 bytes, unchanged logical aliases and all9current guards. The145 missing PDFs were decoded from the exact saved07 archive through the unchanged graph/codec and full target SHA/size checks. The archive itself was restored to its original owned local name with returned identity metadata; only the newly created download staging copy was removed, as recorded in out/evidence/CHECKPOINT07_DOWNLOAD_STAGING_CLEANUP_ROOT.json (SHA45ccd83f0593e96eb397ac23132a9e9e730ee627791c63afe22e09fb21836ba5). No earlier extant archive or saved version was changed.

The additional fixed132-file hardlink operation has completed:267,493,376 allocated bytes reclaimed, all literal paths/bytes retained, and all24,446 current logical-file signatures/hashes identical before and after. Its receipt is out/work/closed_input_dedup_post014_a/APPLY_RECEIPT.json (SHA85ffcd6e5ef523c35a2acc25b322eb9322d612bdc3756e473bfdc19f25e97868). The earlier819-file visual dedup and this fixed set retain complete operation ledgers and explicitly recorded mode/mtime adoption. The workspace now has enough ordinary available capacity for the pending production work. Checkpoint08 will be rebuilt with its actual new capture time; no08remote save has yet been attempted.

## RIII045 — apply the four reviewed reading014 layout batches as production009

The immutable unaccepted014 capture was closed before staging, and the rebuilt checkpoint08 is now verified and durably saved. Apply the four exact reviewed manifests in root/A/B/C order through the existing hash-guarded application tool:8/6/6/12 files and16/8/10/22 journal operations,32 distinct files and56 operations in total. The complete affected-source/defect table is retained in out/work/PRODUCTION_009_DECISION_DRAFT.md. Final reviews, including all four probe forms and explicit actual/RGB-carried observations, are bound beside each manifest. Source paths, literal words, mathematical payloads, alternatives, deletions, insertions and raw line endings are retained; the exact inverse journals recover every previous file byte.

The final choices include placing the entire finite-etale alternative above its horizontal arrow in both languages/full and reading forms; routing both original dashed plate edges through narrow clear cubic paths; grouping the complete unchanged formula246 construction; and moving only the relevant labels/parenthesis nodes. The bareIII heading receives a bounded keep-with-opening constraint so ordinary page breaking keeps it with the next short opening. The TikZ-option census separates four malformed adjacent option lists from six legitimate bracketed mathematical cells; only the malformed syntax is merged, retaining its values. No scale reduction is added.

Actual application is bound in out/evidence/PRODUCTION_009_APPLICATIONS_ROOT.json (SHA9b3ff6089230e07243e4f5c3b80fae60002e686ad1ca0fc24fac8a2249371314). The filename/stem difference in A/C versus root/B journals was verified against the unchanged replay and preservation parsers before application; all56 operations are consumed exactly once. All seven affected cotes now require their28 fresh native cells and a current72-cell gate, followed by refreshed source, word-sign and footer proofs. Whole-book015 compilation waits for that closure. Reading014 remains unaccepted historical evidence; its18 issue observations require explicit resolution in the next actual whole-book review.

## RIII046 — extend the bounded old-PDF capacity procedure after production 009

The 28 fresh native cells, current 72-cell gate, authoritative source/word-sign/footer proofs, C confirmation and A preservation index have all closed successfully. The workspace has about 336 MB available for the next whole-book publication, review and immutable acceptance. The remaining seven old four-form job sets are now stale and have clean selected production 009 replacements.

Apply the existing RIII040 storage decision to an exact additional allowlist of 28 old native `test.pdf` files. Root read the complete operation helper and reviewed the bound inventory and successful read-only preflight. The plan excludes all 72 current or matching job folders, guards 74 current proof/result/helper files and records that the 55 JSON inputs referenced by the current preservation index contain no direct reference to these target PDFs. All 28 originals are single-link regular files; their 39,177,244 literal bytes occupy 39,243,776 allocated bytes. Each exact payload is also represented in the already validated and saved checkpoint 08.

Only after every exclusive cache copy has passed complete SHA, size, mode, owner/group and mtime checks may an individual old PDF entry be replaced atomically by its file alias. No directory alias, source/style/current job, protected capture, earlier archive or proof file may be changed. The unchanged packager retains ordinary reconstructible bytes at the logical paths. New inode/ctime identities are recorded honestly, and the operation ledger retains each transition. This decision authorizes only plan SHA `f9940dd0fe31a38abf2f99c36b315107070ac6b20bbf0f55dbcd35938c3c659e` and helper SHA `520b7dc54ea7f86f3b560b1a5a9150cb0a945629492332a74b794c3176742014`, as bound by `evidence/PARTB_OLD_PDF_RELOCATION_POST009_REVIEW_ROOT.json`. Success requires the separate completed application receipt; this entry alone is not a claim of completion.

Application completed once at 2026-12-05T03:06:24.659808 UTC, with all 28 logical byte streams and all 74 guard files verified unchanged. `evidence/PARTB_OLD_PDF_RELOCATION_POST009_APPLIED_B.json` (SHA `53822c0c7dfe4d3bd0266b521063ff99793acaeeb6d03b9f7b6e4f4d161f2152`) and its complete operation ledger retain the copy and alias transitions. The operation released 39,243,776 source allocation bytes and introduced 114,688 symlink allocation bytes; the separately observed free-space delta is not equated with that exact accounting because other activity shares the volume. The previous 205 aliases remain intact, bringing this explicitly documented old native-PDF set to 233.

## RIII047 — preserve the failed reading 015 orchestration and restart in a fresh directory

The unchanged adapter generated the reading 015 master successfully. C's additional preparation guard then resolved manifest `source_bindings.path` values against the project root, although the adapter explicitly declares those paths relative to `out/`. This caused the guard to compare some original attached source paths and stop before style/reference-seed preparation. A separate orchestration error nevertheless allowed the compiler command to start. Its actual discovery log reports `File archive.sty not found`, exit 1 and no PDF. Nothing was published or accepted.

Root read the adapter's path-base declaration, an actual 015 manifest binding and the failed compiler log. The correct guard resolves the same declared paths against `out/`; C's corrected read-only check verifies all 2,891 selected source bindings. The generated master differs from 014 only in the sixteen approved French source blocks. This is a correction to orchestration validation, with no source, style, compiler or gate change.

Retain the complete failed 015 private tree, preparation/guard/compile transcripts and a failure receipt before proceeding. Do not overwrite or retry that directory. Use a fresh reading 016 directory with the same verified production 009 inputs. Generation, guarded preparation and compilation must be separate dependent steps, and compilation may start only after the complete source/master/style/seed validation and start receipt succeed. The prior 014 PDF remains the last actual whole-book visual input; the next plan must await the real converged 016 PDF and audit. No visual review or acceptance is inferred from the failed attempt.

Failure retention is closed: `work/production_attempts/III_FR_lecture_015_preparation_error/CAPTURE.json` has SHA `f60b9e9abbf96231329dbafc8ce57f9dd1737bda9e256f089a4228e00bedf41d`, and `evidence/FAILED_III_FR_lecture_015_PREPARATION_C.json` has SHA `f40272534aaa83090a1933a98096e50b065fdbe8f54c2debcebaaf4998544862`. All 13 private files and five orchestration files, 14,831,633 bytes in total, are retained with the actual guard transcript and diagnosis. The original private 015 tree remains untouched, its PDF is absent and the current production 009 proof hashes are unchanged.
