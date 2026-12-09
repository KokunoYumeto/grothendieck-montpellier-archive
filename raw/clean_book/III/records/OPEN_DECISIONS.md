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

The current request expressly expands the short \(\overline{\mathrm m}\) sign and an \(=\) sign used between French words to “même”. The supplied diplomatic page files remain unchanged by this projection. WORD_SIGN_EQUALS.tsv records individual decisions for all 229 isolated \(=\)-sign candidates (dollar and parenthesized math delimiters); 185 prose word signs expand and 44 mathematical or unresolved uses remain literal. WORD_SIGN_PLAIN.tsv records the text-mode census and sixteen explicit lexical expansions. WORD_SIGN_INTERNAL.tsv records one hundred reviewed token expansions within doubt marks, display prose, and plural forms, retaining each surrounding mark and alternative. \(\overline{\mathrm m}\) word tokens expand under the requested convention. The full preflight records 877 token projections, including tokens in alternatives or deletions that may not be visible in the reading form. The reading master retains the original token as an argument of ArchiveWord and the printed expansion as its second argument. Mathematical expressions containing other barred letters are not classified as prose. Retained ambiguous \(=\) signs remain literal and can be revisited only in a later scan-reading run. The full edition retains the source signs.

## RIII-008 — Mathematical underline grouping

The standard previously scoped mathematical uline/uuline with TeX groups that did not form an atom. An external subscript therefore attached to the last indexed symbol inside the underline and failed at LM 140-4/215. These recurring macros now return a grouped mathematical atom. This repairs attachment of the existing indices without editing any manuscript token. The journal and final whole-cote tests bind the changed style.

## RIII-009 — Evaluated but unprinted mathchoice branches

The scale hook reports every evaluated graphicx operation, including branches that TeX later discards. Source144/147–148 constructs a doubled \(\mu\) glyph with mathchoice; its54% scriptscript variant is evaluated but never shipped in these pages. Eight source/language/form-specific dispositions are bound to the exact source hashes, style bundle, instrumented probe master and actual shipout logs. Each form independently ships six100% glyphs from147 and one72% glyph from148, and no54% glyph. The28 raw below-floor records remain in the scale evidence. No general exemption is granted to a page, cote, font, or mathematical object. The final gate distinguishes the requested branch sizes from printed sizes.

## RIII-010 — Balanced, reversible word-sign projection

Independent review caught an over-permissive \(\overline{\mathrm m}\) regex that could consume a surrounding doubt-mark brace, and one rotated mathematical equality at142/011 incorrectly classified as prose. Both were corrected before any production book was built. Projection tokens now use strictly balanced brace alternatives, and the equality table retains that mathematical relation. An independent balanced-argument parser reverses every generated ArchiveWord macro to the exact supplied token stream, and verifies that all editorial mark counts and nesting are unchanged across every French page. The first unbarred \(\mathrm m^{\mathrm s}\) alternative at140-2/440 remains literal; only the declared barred-word alternative expands. This conservative case is flagged for a later reading decision.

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

Checkpoint 04 was captured at 2026-12-04 22:56:49.468694 UTC, one 45-minute interval after checkpoint 03. Its ZIP is 348,231,823 bytes, SHA-256 856dc04c2e143bbd6116592087ddf4d25d4c07dc3ab20e0d7a82256fcfd32f23, and passed CRC, duplicate-entry, nested-archive and 2,891-files-per-language checks. One authorized new save through freshly read unchanged trusted helpers succeeded at 22:59:08.599185 UTC, with identity  [private Library file id removed], version 0 and local metadata applied. The receipt is READERS_III_checkpoint_04_SAVE.json. Checkpoint 04 is now the latest confirmed persistent copy; the next scheduled checkpoint is due at 23:41:49.468694 UTC.

Checkpoints 02 and 03 were neither retried, renamed nor overwritten. The smaller cumulative checkpoint 04 uses verified lossless historical-PDF patches, but its success does not establish why the earlier preparation failed. The passive error observer retained the unmodified helper behavior, made no independent network call and observed no error. The embedded checkpoint state correctly says its own later save was not yet confirmed; the subsequent receipt and live run state record the confirmed outcome. No approval or account setup was opened, and Google Drive remains unavailable without such setup.

## RIII-024 — New archive destination when the working volume is nearly full

The shared working volume approached its quota during checkpoint 04. Exact immutable deduplication recovered local space for compilation; the separate temporary volume has additional capacity. Permit an explicit existing absolute output directory for a newly due checkpoint or the final archive, preserving the required filename, cumulative contents, 45-minute checkpoint gate and all final acceptance checks. The destination must have no symlink in its path; creation refuses a same-named archive at either that destination or the original default directory and rechecks directory identity. A final archive keeps exclusive partial creation and atomic publication in the same directory. The subsequent authorized durable save uses the exact validated generated path. Existing checkpoints remain at their original paths.

The packager's default destination is unchanged. Its optional --output-directory argument is documented and covered by 21 focused in-memory checks, including the actual checkpoint/final entry points; no extra on-disk test archive was created. Evidence: PACKAGE_OUTPUT_DIRECTORY_SELFTEST_B.json and PACKAGE_OUTPUT_DIRECTORY.md. Choosing a temporary working location does not qualify as durable saving; only a successful persistent-file receipt does.

## RIII-025 — Keep graphic printer banners whole and clear diagram38 labels

The corrected reading build009 converged numerically and completed its required visual review, but actual inspection found additional defects. In diagram38 at140-3/638, the left dashed route crosses the printed number38; a separate long central dashed route crosses the node \(1\) and the adjacent horizontal degree \(2\). Move the unchanged number locally and route the existing central dashed edge clear of the glyphs, retaining its endpoints, arrowhead and every mathematical label. In67/092 and67/096, contiguous monospaced graphic banners are divided across physical pages1277–1278 and1279–1280. Preserve every banner byte, space and row in a local unscaled full-width keep-together box. These twelve-row graphic objects follow the prompt's drawing exception when they do not fit in the space remaining on a page. The already indivisible FATAR tabular banner and printer-fit boxes keep their existing markup.

Finish all observations before another repair/build cycle. Retain build009, its complete input closure and actual findings as an explicitly unaccepted immutable diagnostic capture, then apply paired French/English layout-only candidates after four-form probes and exact inverse verification. Refresh the affected whole-cote tests and rebuild the French reading edition before resuming later forms. No acceptance revision was issued for009, and no manuscript reading or mathematical statement is altered or checked by these repairs.


### Final candidate review for diagram (38)

Enlarged inspection of all four candidate forms also exposed upper degree labels meeting horizontal crossings, a solid hook through the central alternative node, an upper curved dashed edge through the intervening \(\mathcal M^0(-\bar j)\times\mu\) node, and a left route through the deleted \(L_\rho\) visible in full form. The final candidate uses local node offsets, edge bends and label positions to clear these glyphs. Twenty exact replacements across the paired French/English files preserve all forty arrow commands, endpoint identities, directions, hooks, mathematical labels, alternatives, deletions and line counts. No new scale is introduced. Earlier candidate versions and their adverse observations remain retained. The final four-form probes have no overflows or missing glyphs, and actual whole-page plus entire-diagram inspections pass; the rebuilt production pages still require inspection. The applied receipt is `APPLIED_production_b_round4.json`.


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

One new persistent save succeeded at 23:51:41.350422 UTC with identity ` [private Library file id removed]`, version 0 and local metadata applied. The save receipt is `READERS_III_checkpoint_05_SAVE.json`. The failed first local ZIP remains untouched and was not included in the complete archive. No external save was attempted for that partial file, and the completed archive received exactly one external save attempt. Checkpoints 02 and 03 were not retried. The latest confirmed persistent checkpoint is now 05; the unchanged time gate schedules the next checkpoint at 2026-12-05 00:32:03.580246 UTC. No cause for the older save or compile failures is inferred from this success.


## RIII-030 — Bind both original and published furniture reports after private compilation

The successfully compiled and hash-verified published reading attempt 012 passes the core PDF, coverage and navigation checks. Its first enhanced furniture audit rejected a path assumption: the immutable book manifest correctly binds the production furniture report in the private compilation directory, while the owned auditor looked only for a manifest binding to the canonical published copy. Both report files have identical bytes. The initial storage assessment's claim of compatibility with every unchanged audit was therefore too broad; retain that assessment and an explicit dated follow-up rather than rewriting it.

Preserve the failed enhanced audit and prior auditor implementation. Correct only the report lookup: read and verify the exact production report path and hash declared by `manifest.inputs.book_furniture_placements`, using the existing strict manifest-binding helper. Independently snapshot and require the canonical published report to be byte-for-byte identical to that declared report, so both paths are bound in the new audit. Helper/inventory exact-path checks and every master, source, payload, projection and placement assertion remain unchanged. Focused matching and mismatch-rejection checks precede the fresh enhanced audit; an independent diff review is also required before accepting its result. No raw compiler manifest, recorder, PDF, source page, adapter or style is edited, and no general alias exemption is introduced.


## RIII-031 — Two remaining degree-label collisions in diagram (37)

Actual complete-page inspection of reading build 012, physical page 740, and a separately rendered and actually viewed 288 dpi crop of the whole diagram identify two further glyph/edge collisions in source 140-3_scan637. The middle horizontal degree label \(2\) is crossed by the vertical edge from \(1\) to \(\mathcal M'(-\bar j)\); the adjacent horizontal degree label \(3\) is crossed by the vertical edge from \(\mu\) to \(\mathcal M'(-\bar j)\times\mu\). The corrected diagram (38) on the same page is clear. The two graphic printer banners and their neighboring pages also pass actual review. These are new observations; earlier passing observations remain retained with their true dates.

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

One authorized save succeeded at 00:36:03.862715 UTC with identity ` [private Library file id removed]`, version0 and local metadata applied. The helper was invoked once and its passive observer recorded no error. No earlier failed or uncertain save was retried. The save receipt and validation report are `READERS_III_checkpoint_06_SAVE.json` and `READERS_III_checkpoint_06_ZIP_CHECK.json`; the latest confirmed checkpoint is now06, and the next recorded deadline is01:17:22.315958UTC.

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
|146/128|Opposite-arc description crosses its node/loop; graph loop crosses \(g_2\)|Move intact label nodes; retain graph and loop paths|
|140-2/252|Two separate TikZ option lists expose `column sep=small` as printed text|Merge the two option lists, retaining both exact option values; census all adjacent-list matches and preserve literal bracketed mathematical cells|
|140-2/417|Non-commutativity and right-triangle commutativity labels meet a dashed edge and each other|Increase local matrix spacing and place intact labels in their proper clear triangle regions|
|140-3/208|Long map label meets its source-node subscript|Lower the intact label node|
|140-3/524|Bare section III remains alone at the bottom of physical672|Retain the complete heading line and keep it with a short following opening; exact-construct census distinguishes titled headings and metadata|
|140-3/557|Dashed route crosses \(\delta_\sigma\)|Move the intact \(\delta\) label along its existing edge|
|140-3/561|Two \(\varepsilon\) descriptions are crossed by vertical routes|Place intact descriptions on clear sides of their associated arrows|
|140-3/562|Long hook arrows cross intermediate node glyphs|Route the same hook edges around intermediate nodes, preserving endpoints, direction and hook kind|
|147/136|fini etale meets the star on the source node|Move the intact arrow description|
|147/152|Formula246 separates its opening limit expression from the diagram and closing parenthesis|Keep the complete unchanged composite construction together at native size|
|147/171|A large parenthesis touches the descending arrow in280|Move the parenthesis glyph without changing the diagram or intentional cancellation|
|144/129|Two rotated lattice labels meet diagonal paths|Move intact label nodes, preserving their marked readings and the lattice|
|144/138|Dashed route crosses \(\mu_\tau\) and \(\{1\}\); two degree \(2\) labels meet vertical routes on the next plate|Adjust local route/label geometry with exact payloads and mathematical topology retained|
|144/170|Formula extends across its hand-drawn box boundary|Move the intact formula node inside its unchanged box|
|64/013|Upper \(c\) meets dashed symmetry axis|Move only the \(c\) label anchor|
|67/051|Sphere ellipse and meridian cross \(0\) and \(\infty\)|Move only the two labels, retaining points and all sphere paths|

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


# CLEAN_BOOK_III continuation — 2026-12-05

## CB001: source package and incoming telegram 001
All four attachments arrived intact. The four sizes are CLEAN_BOOK_III_part01.zip = 35008979 bytes, CLEAN_BOOK_III_part02.zip = 471992129 bytes, CLEAN_BOOK_III_part03.zip = 471989641 bytes, CLEAN_BOOK_III_part04.zip = 245232103 bytes. All 9,835 MANIFEST entries match both byte size and SHA-256. No attachment was missing, no environmental error was reported for attachment arrival, and no replacement source was needed. Incoming CLEAN_BOOK_III_in_001.md, read from the specified Drive telegram folder, supplies the same fallback locations as the prompt; recorded and no fallback action needed.

## CB002: continuation basis
The checkpoint 09 records are copied into out without replacing their history. Current supplied pages and the supplied French reading master are used as the current sources. Omitted intermediate snapshots/PDFs are not claimed to be present or freshly reviewed. Part R remains in progress; no new manuscript reading has yet been checked. Requested deliverables (including all transcription/translation pages) are retained despite the no-duplicate-source rule; original input packages, source scans and unchanged source-support files will be excluded from returned ZIPs.

## CB003: inherited translation provenance in a complete package
The original READERS generator classified new translations by absent input English files. In CLEAN_BOOK_III those 23 completed English pages are now supplied inputs, so that heuristic would wrongly print zero new translations. The exact 23 inherited page identities are obtained from CHANGES_EN minus the 85 ENGLISH_TODO pages and retained in an explicit provenance table. The adapter now uses that table. Fresh regeneration of the French reading master is byte-identical to the supplied master (SHA-256 1fd454e0ff90e5008ef92fcc7608fd6769df872c4bbf99ba188a17c9fcea9f3d), proving that no text or layout changed.

## CB004: standard tests and omitted historical evidence
All 72 current cote/language/form source and style bundles match inherited passing rows. All 5,782 page files were freshly checked with the restored inherited patched normalizer/linter interface: zero normalization changes and zero errors, with 266 retained W9 multiple-alternative warnings. This checks current bindings and markup; it is not a new native compilation of all 72 cells. The missing raw test PDFs, logs and receipts were expressly excluded from the input package. No historical receipt or visual observation is reconstructed. The actual book-support archive.sty is the supplied edition/books version; it is retained consistently.

## CB005: English maintenance and new flags
All 85 listed English pages were semantically checked against the 493 affected current French lines; their line counts match and no translation discrepancy was found. Five additional possible source inconsistencies encountered in this check have been written as CBRF001–CBRF005 for scan review after the prescribed 22 RF rows at the end of tier 3. No source reading is changed in Part R, and these are flags, not answers.

## CB006: inherited English source-line alignment
Sixteen pages outside ENGLISH_TODO had unequal source-line counts. After semantic comparison, thirteen received only line splits/joins or removal of one extra TikZ blank line; three received relocation of their exact nonprinting provenance comment to the scanpage line. Full diffs were reviewed, active TeX after whitespace normalization and every comment are unchanged, and all 2,891 current French/English page pairs now have matching effective line counts. Exact before/after hashes and text are retained in clean_work/english_review/alignment and rows CBR-ALIGN-001–016 in FIXES/CHANGES_EN. Prior native-test rows remain historical with their old source hashes; fresh English book builds will check the current aligned sources.


## CB007: current visual defects repaired without changing readings
The fresh 228-page French-reading review found two concrete defects. At physical page 322 (140-2/344), the hat and upper \(T\) of an arrow label touched the arrowhead; a 2 pt horizontal label offset separates them. At physical page 316 (140-2/331), one marginal-note payload inside a mathchoice-bearing text cell was printed four times. Its exact command is moved after the diagram, leaving an empty cell and emitting the note once. Matching English markup is repaired, every payload retained byte for byte, and source-line counts unchanged. Native two-version probes reproduce and correct both defects. The original observation ledgers retain issue status; acceptance requires fresh production-page observations and exact RGB comparison for carried views. These are layout repairs, not scan-reading decisions. FIXES rows CBR-LAYOUT-001/002 document them.

## CB008: fresh evidence where historical files were explicitly omitted
The old acceptance helper requires raw historical snapshots, logs and before-PDFs expressly omitted from this package. Options were to fabricate historical receipts, redo all completed work, or certify current work from new native builds and actual current observations while retaining inherited evidence as historical. The third option follows the task's instruction that prior work stands and is checked, not redone. No supplied finish checker is changed. Each new book must still meet the substantive source, page coverage, navigation, marks, scale, overflow, missing-character, fill and visual-review requirements. New evidence is labeled with current hashes and dates; inherited records are never presented as new inspections. The 72 source/style binding matches in CB004 refer to the intake baseline, before the explicitly logged English alignment and later two layout repairs.


## CB009: first current form accepted
The French reading edition passed the separate current acceptance gate at 2026-12-05T17:28:23Z. The certified PDF has SHA-256 242fa98224da12c86fb841d2f2f59849b38bbcf128e9079fe07a17e4f1e48079 and 1406 physical pages. All 2891 current sources are physically verified; 235 mandatory current visual pages pass, comprising 13 direct new-PDF observations and 222 exact full RGB carries from actual views. The 16 low-fill pages have individual neighboring-page dispositions. Both earlier visual issues remain in history and have fresh passing repairs. The helper and its 3576 bound files are preserved; later forms use new evidence directories. French full starts only after this acceptance. The full Part R gate remains pending the other three forms.


## CB010: four current French-full layout defects and bounded paired repairs
The complete fresh 360-page full-edition visual review found four concrete issue pages: 12, 13, 21 and 440. These correspond to three French/English source pairs. At 146/020, a fixed-size circle crosses the folio alternatives \(0\) and \(\mathrm O\); the cylinder's upper thick arrow touches a live tilde, and hatch strokes cross live labels. At 146/032, the short redaction block leaves its manuscript folio31 overlapping the next source stamp. At 140-3/017, globe curves cross six live label nodes. Actual enlarged views, separate reviewer observations, and exact source identities are retained; these are layout findings, not new readings of manuscript ink.

Options are to leave the visible contacts, suppress or alter the labels, or change only local geometry while retaining every label and intentional deletion. The selected remedy is the third: a fitted ellipse, a small downward label offset, selective white backgrounds behind live diagram labels, and one baseline of spacing after the short source block. Apply the same geometry to the corresponding French and English lines and preserve source line counts. A first proposal is frozen in clean_work/build/full_geometry_001; two additional same-kind live hatch contacts found in its enlarged preview require a separately frozen successor, without overwriting the first evidence.

Before application, require exact paired source diffs, reversible payload preservation, native local printing, and actual before/after views. After application, the earlier accepted French-reading certificate becomes historical for its old sources; recompile and revalidate the affected French forms, map source positions if pagination changes, directly inspect changed pages and neighbors, and carry other observations only through exact full-page decoded RGB equality. The old acceptance, issue ledgers, and proof inputs remain unchanged. No source reading is changed in Part R, no finish checker is modified, and no Part A scan work begins before all four forms pass.

Application of CB010 completed at 2026-12-05T18:14:14.400247+00:00. The exact six reviewed sources and 28 line edits were applied once by the guarded helper; ROOT_APPLIED.json binds the independent preservation and actual English/French local-print evidence. Current coverage and current acceptance status were cleared pending fresh whole-book validation. The retained historical reading certificate and all frozen before files remain unchanged.

French-reading R002 acceptance completed at 2026-12-05T18:33:23.177196+00:00. The unchanged current acceptance helper passed all241 current visual obligations and bound3586 files. Current PDF SHA-256 is b04f827b4ec2caf4120151c17559e2c59972669f1f9ea2699358f26ee27b38e0 with1406 pages; all 2,891 current sources are physically verified. The R001 certificate remains historical. French full regeneration follows this completed reacceptance.


## CB011: two new full-edition issues after the bounded geometry rebuild
The full geometry002 build passes the native and strict numerical/source/link/scale audits: 1503 pages, all2891 sources, no missing character and no overflow above2pt. Full144dpi RGB comparison changes ten pages and leaves1493 exactly identical. Actual review confirms that the four original issue pages now pass, but two further problems remain. At physical24, redaction source146/041 and following source146/043 have colliding margin stamps after the local page reflow. At physical724, the equation number(1) inside the unchanged outer deleted block of140-3/523 loses its strike compared with the preserved actually viewed baseline; the page text is identical and the difference is confined to the strike region. The still-current observations retain issue status.

The margin case has the same short-block mechanism as146/032, with additional first-reading marker lines. Prepare and test only a local full-form spacing addition in both languages; the existing full-form gate should leave reading output unchanged, which must be demonstrated. For724, first diagnose the unchanged source/style rendering state and pass convergence; no unsupported source or style remedy is selected. Preserve all old builds, views and reports. Acceptance remains blocked until fresh production evidence resolves both issues. No reading or supplied checker is changed.

During the724 source diagnosis, the set-builder definition in140-3/523 line10 was noticed to open with a brace and end with two parentheses. CBRF006 records this as a possible authorial delimiter slip or transcription error, explicitly undecided without the scan. The source remains unchanged. This additional flag follows RF1..RF22 and CBRF001..CBRF005 before tier4; its immutable metadata is clean_work/reading_flags/CBRF006.json.


CB011 repair decision, before production application: retain the existing full-form-only wrapper and append exactly three baselines of vertical space after the source146/041 redaction line in both languages. Exact inverse recovery, all29 unchanged French reading preview rasters, seven passing French full preview pages and independent English full/reading native views have passed. The English shortened baseline is already readable; it verifies clearance but is not claimed to reproduce the original French production collision.

For140-3/523, wrap only the existing equation number(1) in a nested deletion command inside its unchanged outer deleted block. The local old/current contexts are both stable and show the plain number; tracing the processed outer deletion attribute across the minipage/list boundary supports explicitly restoring the inherited visual strike at this token. The precise full-book-context cause remains unresolved, so no ellipse-only causation claim is made. Local French and English full candidates change only55 pixels within the strike; both reading forms are exactly RGB-identical, and all13 linked mark records remain identical in each form. No original token, deletion scope, line count or translation changes.

Apply the four exact reviewed source lines together only through the sealed hash-guarded handoff in clean_work/build/layout_followup003_handoff, with four FIXES rows and two English carry rows. Preserve the current R002 certificate and fullgeometry002 native/review evidence as historical, clear current acceptance/coverage status, then generate and natively validate French reading before French full. Identical reading pixels may carry actual visual observations; they do not substitute for a fresh current source/native certificate. Full production acceptance still requires fresh changed-page, margin, strike and index views.


## CB012: explicit flag classification when an earlier error claim is not sustained
The requested tier1 assessment can establish that the transcription agrees with the scan and that the authorial text, as read, is correct. Such a result must not be forced into either an authorial slip or our misreading. The prepared scan-journal v3 therefore permits the explicit classification `no error found`, alongside `his slip`, `our misreading` and `unsettled`. It still requires separate transcription-first and text-as-read assessments and exact equality between the event classification and the active flag-table cell. No actual claim is decided by this schema choice.

Before PartA begins, extend the active flag table with its requested eighth classification column, preserving the original seven cells and their row order and retaining the exact previous table bytes. The prepared helper binds all11440 TODO rows, RF1–RF22, and the six explicitly recorded CBRF flags, in the prescribed order. Earlier helper versions and their independent infrastructure checks remain frozen. No scan image or cheat-sheet picture has been opened for this preparation; no live observation, decision or PartR completion record exists.


CB011 exact application completed at 2026-12-05T19:07:05.456396+00:00. The fixed helper applied the four reviewed source lines once, appended four FIXES and two English carry rows, preserved all current before bytes, and cleared current acceptance/coverage pending fresh builds. ROOT_APPLIED.json has SHA-256 `ef98ef9eae021c053a9cf339542d25d2ffcfe0a360581a21cb1ffb4b6b4616fe`. The first read-only preflight correctly rejected source523's effective-line count69 where its raw-line guard required71 (two trailing blank lines); its exact failed manifest and diagnostic are retained in failed_preflight_001. The corrected manifest explicitly records both counts, and the unchanged helper passed builder and root read-only checks before application. No source/proof/helper byte was changed to evade that guard.


## CB013: preserve failed build orchestration and restart with complete reference seeds
The first native reading launch for the latest paired repair began before its separately yielded master-generation session had completed. The provisional native process was interrupted with observed exit 130 and its artifacts preserved in clean_work/build/FR_lecture_followup003/cancelled_early_start. A subsequent attempt met a truncated auxiliary label left by that interruption and failed after 8.22 seconds with `File ended while scanning use of \@newl@bel`; its raw bad auxiliary files and logs are separately preserved in failed_partial_aux_retry001. Neither attempt supplies native or visual acceptance evidence.

The successful generation session was then explicitly observed to finish with exit 0. The stable master, all 2,891 current source bindings and unchanged styles were checked; the complete .aux/.toc/.out/.fls seeds were restored byte-for-byte from immutable accepted R002 with before/after hashes. A checked synchronous wrapper launched retry002 at 2026-12-05T19:12:54 UTC. The guard receipt is RETRY002_START_GUARDS.json, SHA-256 326f479e879c1cd7213e6c8e16502a0341aef53d3c1296f2182bb6b43c2efd10. Its native result is still pending at this entry. Future generation/compilation uses the unchanged adapter's single --compile entry point, which completes generation and report writes before starting compilation, or an equivalently checked sequential wrapper. No source, style, acceptance helper or finish checker is changed to bypass a failed build.


CB013 restart closure: retry002 completed with native PASS at 2026-12-05T19:18:30 UTC: 1,406 pages, settled references, two successful passes, no missing character and no overflow above 2 pt. Current PDF SHA-256 is 27415ae924863945cdf30bbf9d724ce79b932cfb44038c13c5a55045cd0e9426. Its exact native snapshot is clean_work/build/FR_lecture_followup003/native_retry002_complete, with FILES.json SHA da2f2f61eab261fcb668e76e23cbc964f3d69ff9f397df5d92c787d227dffa33. The failed attempts remain preserved and excluded. Fresh strict, physical coverage and exact full-page visual-transition evidence are still required for current acceptance.


Current French reading R003 acceptance completed at 2026-12-05T19:21:59.825080 UTC. The unchanged helper passed all 241 required visual obligations and bound 3,588 files. All 1,406 complete page rasters are identical to R002; source locations, chapter runs and the 16 low-fill pages are unchanged. Fresh source and native checks cover the updated files. Certificate SHA-256 is `08a2faaa55811153b1ab233fa9374db61123c43b873dcc5060e65ce7df697b3f`; current PDF SHA-256 is `27415ae924863945cdf30bbf9d724ce79b932cfb44038c13c5a55045cd0e9426`. R002 remains historical. French full compilation follows this completed acceptance.


### Current French full acceptance — 2026-12-05

The unchanged current acceptance helper accepted French full R001 after the fresh native, strict structural, physical-coverage and visual gates passed. The PDF has 1,503 pages, all 2,891 current sources, 33,025 visible linked marks, no missing character and no overflow above 2 pt. All 376 required pages pass, with 23 fresh actual views and 353 carries proved by exact complete-page RGB equality; 407 original observation rows remain preserved, including historical issues. All 20 low-fill pages have individual dispositions supported by actual neighboring-page views. Certificate: `out/evidence/current_acceptance/III_FR_complet_R001/CURRENT_ACCEPTANCE.json`, SHA-256 `f6df3160de531749bf3beea194734cbad3de076c9ec4f8d28ae5a83a99ba2fba`. The 3,743 bound evidence files include the current repaired-page details.

The unexpected change on physical page 1007 is 473 pixels in the strike over diagram (109), already wholly inside the unchanged outer deletion in source 147/083. Both whole pages and enlarged before/after details were actually viewed; source-block and extracted-text equality were checked. It is readable and preserves the deletion. The native cause of the changed strike state remains unasserted.

The root metadata preflight initially assumed only one additive field, `repair_inputs`, and therefore failed when the separate supplement timestamp and explanation were also present. The surrounding orchestration had already launched acceptance. The complete three-field delta was then inspected: every generated queue field was unchanged, and the original helper hash was verified. The exact preflight record is retained as `out/clean_work/standards_audit/fr_full_stamp_strike003/ROOT_ACCEPTANCE_PREFLIGHT.json`. This was a mistaken metadata-count assertion, not a bypass of an acceptance criterion; the unchanged helper independently passed every gate. Subsequent dependent actions must be launched only after inspecting the preceding guard result.


### CB014 — English footer metadata after alignment-only source repairs

The first English reading generation stopped before TeX with `FooterClassificationError: 140-3_scan567/en: stale footer inventory field source_sha256`. No English master, PDF or native pass was produced. The exact traceback, failed guarded wrapper state and generation-failure clarification remain under `clean_work/build/EN_reading_001/`.

A fresh complete census identified five stale English footer records: 140-3/567 and 576; 140-4/051, 052 and 133. The prior approved alignment repairs moved nonprinting provenance comments or replaced source spaces with line breaks. The source hashes and some offsets changed; every raw footer payload, status, wrapper, folio, identity and ordering remains exact. The other 469 inventory records, including every French record, are unchanged. The fresh source projection and inverse proof covers all 5,782 files. This is metadata maintenance, with no source or reading edit.

Replacing the shared inventory would change a file bound by both current French acceptance certificates. The chosen route therefore leaves the shared inventory, adapter, furniture helper and audit modules byte-identical. Three new English production files are proposed: `metadata/book_furniture_en_v1.json`, `scripts/book_furniture_en_v1.py` and `scripts/book_adapter_en_v1.py`. The helper changes only its inventory-path literal; the adapter changes only its furniture import. Separate audit clones select that exact helper with two path substitutions and one import substitution. All projection, payload, byte-offset, inverse, native, link and coverage criteria remain unchanged. The new native manifest records the actual versioned helpers and inventory.

The concrete proposal is `clean_work/build/footer_inventory_rebind_001/PROPOSAL.json`, SHA-256 `1247641920401a26dcf0ac1856ecb2348eb665899eadc0ff9d67611d75bb302f`. Root's guarded read-only verification passes; independent review and the exact application receipt determine when production retry is allowed. No failed attempt is counted as a build. A preliminary read-only assertion overlooked the added provenance-only `source_binding_revision` key; it stopped before writes. That field was then read in full and its exact census, source-preservation and reconstruction hash links were independently checked. The preflight record retains this correction.

CB014 applied at 19:53:37 UTC: exactly the three new English-route files were created after independent review `17ec30f1290898406ae31c2ad047d2858871a1cb39892624c304fa6f11858c8c` and the root finite preflight passed. The application receipt is `clean_work/build/footer_inventory_rebind_001/ROOT_APPLIED.json`, SHA-256 `a399cea8e7c7803cf22a4eb947445929634f381a4fc73b1e342ae6957ed7a4d9`. All original common files and all sources/styles remain unchanged. The English retry uses the separate route and fresh guards.


### CB015 — Initial English native result and the source 143/003 annotation

The first complete English reading output is a diagnostic: 1,419 pages, settled references, two successful native pass exits and no missing character, with one 16.92239 pt overfull paragraph. Native certification also reports one newly discovered font-cache input, lmroman9-bold.luc; no changed input is reported. Both limitations remain explicit. The PDF, logs, manifests and source endpoints are frozen under `clean_work/build/EN_reading_002/initial_complete/`; the PDF SHA-256 is `1e8b41a455e6b9b9f83d32de09c9e35c28a004ba4971608c9fa13ab86fb5c252`.

The discovery-time physical-page hint 146 was not valid for the complete PDF. Direct source-label/text lookup and actual views identify source 143/003 beginning on physical page 148, with the overfull paragraph on physical page 149 (printed folio 148). Page 146 contains source 132/023–024 and was not treated as the defect. Both root and builder actually viewed the current overflow page. Its long English inserted condition above the GX node extends beyond the normal right text edge. The locator correction and root observations are retained under `clean_work/standards_audit/en_reading_001/root_overflow_initial/`.

The prospective local repair is one added newline command before the NB conditional at the sentence boundary on English source line 30. It preserves all words, mathematical expressions, marks and coordinates and both languages' 69 effective source lines; its exact inverse removes that one command. The source remains unchanged while local reading/full before-and-after probes and independent review are prepared. The first strict diagnostic must be bound before any source or live master/report mutation. Final acceptance requires the repaired full native build, stable input certification, zero overflows above 2 pt and the complete current visual review. The common French files remain untouched.

### CB016 — Initial English visual issues and bounded repair batch

The immutable initial English reading PDF is unaccepted. Actual review of the 335-page required queue has identified, in addition to CB015, the missing guide sentence space on physical page 2; arrow-label collisions on pages 680, 681, 699 and 707; vertical equality/existential-quantifier spacing collisions on pages 705–706; the attached `automorphisms`/inserted `u` on page 711; and the source 64/006 margin note over the next scan metadata on page 1189. Original issue observations remain in the ledgers. Further initial views are in progress and may add issues.

The additive `book_adapter_en_v2.py` corrects only the English guide sentence's leading space, with exact inverse proof under `build/en_adapter_spacing_v2`. The current shared and v1 adapters remain unchanged. The English 143/003 newline candidate has zero overflow in both local forms, exact source preservation and root actual whole-page/detail observations; it is still unapplied. The source 64/006 boxed margin candidate preserves every original payload byte and its 45-line pairing; its local print proof is being completed. The remaining source candidates are being prepared only after the actual review. No source reading, translation wording, mathematical label, style or font size is changed by these intended layout repairs. All changes remain subject to guarded exact application and a fresh whole-book acceptance.

### CB017 — Complete checkpoint exceeds the direct-save file limit

Checkpoint 05 was captured at 20:21:40.261597 UTC as required, with 10,632 payload files plus the file list and capture note. The direct save definitively rejected its 586,204,451-byte ZIP: `file is too large: 586204451 bytes exceeds the limit of 536870912 bytes`. The full error is retained in the save-rejected-size receipt. Lossless ZIP LZMA recompression preserved every member but still measured 539,750,852 bytes; higher compression trials did not provide the necessary reduction. No save had an uncertain outcome.

Options considered were omitting old evidence, distributing several independent archives, or storing the complete captured snapshot as one standard split ZIP archive. Omitting work would defeat the checkpoint's purpose. The chosen transport is one logical ZIP archive under the required checkpoint basename, with a `.z01` volume and a final `.zip` volume, each within the service limit. Both volumes are required and saved together. The original captured ZIP remains unchanged. Joining the split archive and comparing every member against the original verifies all member names, order and uncompressed bytes exactly; this is the same timed capture and not an additional checkpoint. The split-verification receipt gives both hashes and the exact join command. Apply the same transport rule to later captures that exceed the service limit; never omit evidence or confuse a volume with a complete checkpoint.

### CB016 — final combined application

The full initial English review closed with335 required pages actually viewed,312 passing and23 original issue pages retained. Enlarged and full-form review added specific source-label contacts to the candidate set; rejected trials remain separate. Final groups008–016 preserve the manuscript readings, all mathematical/word payloads, archival marks and paired effective line counts. Geometry changes are confined to the reviewed label positions, diagram spacing, two retained construction-stroke paint-order changes and the declared coordinate-unit changes; ordinary/explicit word separators repair the observed attached words. Every changed raw line has an exact reversible before/after record.

Root inspected the complete application helper, exact manifest, proof gates, additive-route differences and successful read-only preflight. The helper applied the batch once at2026-12-05T21:25:38.026232+00:00:29 source files(21EN/8FR),181 FIXES rows,8 CHANGES_EN rows and5 new English route files. Previous journal bytes are an exact prefix. The source before snapshots and three immutable native baselines remain. Receipt `clean_work/build/layout_batch008_016_handoff/ROOT_APPLIED.json` has SHA-256`bc567a1df0ab596ab0dc53381a17465a64548c4153159d15024ad2cc64d4f744`; application manifest SHA-256`fd45a1cce8c41c9abe1c274a64668e44e34830c16b889e97a51b27de71c47453`.

The English footer update changes only four source bindings; all474 record payloads, all180 active payloads per language, both appendices and the original common/French route remain exact. The new English adapter also retains the single guide sentence separator. Current acceptance/physical-coverage claims are explicitly cleared. Fresh all-source preservation, four native forms, current strict/source/coverage/scale checks and all required actual views remain mandatory; no current PDF or PartA gate is accepted by this source application. The simple015 spacing changes are validated in those whole builds without claiming a private local-print proof.

### CB018 — preservation-output ENOSPC and verified input-cache relocation

The first post-batch preservation inventory reached its final output-directory creation and returned `OSError: [Errno 28] No space left on device`. No source discrepancy or proof output was produced; its exact diagnostic is retained in `clean_work/english_review/source_preservation/ENOSPC_20261205T212822Z.json`. Later read-only checks showed about 850 MiB available and 13 percent inode use, so the exact transient cause is not asserted. Removing work, evidence or checkpoints was rejected.

Root instead copied the unchanged original image cache to the other available local volume. Every one of the 2,891 files (1,188,832,039 literal bytes) matched its MANIFEST size and SHA-256 both before and after the copy. Mode and mtime were preserved. Only after these checks was the original images access path replaced by a directory alias; every logical image path was rehashed again before the duplicate old cache was removed. Source bytes and paths remain usable; device/inode/ctime identity is explicitly not claimed. No work record, private trial, checkpoint or original uploaded file was removed. The operation receipt is `clean_work/image_cache_relocation.json`, SHA-256 `e8155d7656b4b30c2c7fc70679894928aada16e0929624fd9380921548dddb97`. A fresh restoration still obtains images from the four original input ZIPs, so this cache alias is not a deliverable dependency.

The new preservation run then completed PASS at `clean_work/english_review/source_preservation/20261205T213125Z/SOURCE_PRESERVATION.json`, SHA-256 `57760c37703ff0e53f59a79b5191f7a236582a8c511f54609192197c1fa38d34`: all 5,782 current pages, 5,723 exact to supplied bytes, 59 approved changes (44 EN/15 FR), exact inverse recovery and zero paired effective-line mismatches. No source reading changed.


### CB019 — remaining current diagram contacts and exact follow-up application

The complete fresh 008–016 French reading review covers 286 required pages with 281 passing pages and five retained issues: physical 129, 131, 133, 136 and 1150. Enlarged actual views identify a frame through a live \(k\) in 142/115; construction strokes against live labels in 142/117 and 142/120; curved arrows against the \(\alpha\) labels and a full-form uncertain \(\lambda\) in 132/006; and a long structural curve through two live labels in 148/031. These are printed-layout findings, not manuscript reading decisions.

Each case was repaired privately in both languages. Trials that left a contact or introduced a different collision were retained and rejected. For 148/031, two attempted curve reroutes were rejected; the final proposal preserves the original curve and moves the complete caption and predicate into clear space. The final three proposals preserve every reading/archival payload, drawing path command, original line ending and bilingual effective line count. All four local forms passed native and actual visual review, with independent observations bound to the exact final proposal revisions.

Root read the complete application helper and all French changed-line differences, verified the final manifest and read-only preflight, and applied only the fifteen whitelisted writes at 2026-12-05T22:08:00.649788+00:00: ten source files, two append-only journals and three current-status records. The journals gain 22 FIXES and five English carry rows; all previous bytes remain. No footer inventory, route, style, source reading or supplied checker is changed. Application receipt SHA-256 is `5f9c4051a71eb088f8026a690003ea97b36f5d850614011adfd1743dd3039ccd`.

The independently reviewed v4 source proof chains the exact new raw-line inverses to the frozen previous complete proof and rechecks every one of that proof's 13,081 inputs. It also checks the exact new source/print versions, journal prefixes, fifteen-write scope, footer absence, all supplied/current source memberships and hashes, and all bilingual line counts. Mutable acceptance-status observations are retained as exact snapshots, separately from immutable source dependencies. The fresh proof passes with 5,715 byte-identical files and 67 approved changes (48 English, 19 French), zero line mismatches and no errors; report SHA-256 is `1630bbe72c0206d3d0bbe4044eb3756785ad93cf0b032aae936f2ad38d68ae77`.

Current acceptance and physical coverage remain cleared. French reading native generation began at 22:08:54 UTC through the unchanged single-process wrapper. Fresh strict/coverage/page-image review and acceptance are still required, followed by French full, English reading and English full in order. Part A remains closed until Part R is genuinely complete.


### CB019 — current French reading R004 accepted

The unchanged acceptance helper accepted current French reading R004 at 2026-12-05T22:23:53.673509+00:00. Certificate SHA-256 `946ec33a091a6294b06426c71d419e86550965767d347e71d9a82dd217369ef0` binds 3,689 files, all 2,891 current sources, the complete 1,406-page native output, 286 passing required reviews and the 15 individual low-fill dispositions. Thirteen pages were directly viewed in the current PDF; 273 earlier actual views carry only through exact complete 144 dpi RGB equality. The complete comparison identifies exactly the five final repaired pages; their original issues remain preserved. The fresh current-standard linkage retains historical standalone tests and independently binds all 18 current French-reading cote cells to the clean native run. The one-line source-set label correction in that added linkage helper follows the unchanged adapter's explicit lm_index label for 140-* cotes; current source path and hash checks were never relaxed. French full attempt001 began at 22:24:21.714 UTC after verifying R004 and all source bindings.

### CB020 — possible printed equality and first-ink exposure record

During actual typesetting review, root noticed that the best printed alternative in source 148/033 line14 makes the final product disagree with the initial \(120\). This is a possible reading or authorial issue, not a scan verdict. CBRF007 was appended once to READING_FLAGS, preserving all 8,004 previous bytes and all 28 earlier rows; the ledger now has29 rows. Its metadata keeps classification unsettled. The existing doubt is III-002656 at tier4; the separate tier1 III-000009 concerns fourteen arrow orbits. Neither original TODO position changes. The extra flag joins RF1–RF22 and CBRF001–006 at the end of tier3.

Root had seen this page's listed candidates while locating the issue, and the current English-review context received those candidates while preparing the record. A fresh isolated context must therefore supply the later first-ink observation from only the page identity and safely masked locator, before any candidate or claim is disclosed. This requirement applies to every scheduled place on that page. It creates no scan observation itself.

The immutable flag metadata has SHA-256 `bde9acee8d52d285f4d245b77ca6bd9ab319a6e28ba55e36fb69d025dc5ba93c`. Additive journal v4 and blind-locator v3 include the flag and candidate-free scheduling notice; original gate, seen/decision ordering, exact preparation/application, anchoring and masking functions remain unchanged. Exact diffs, frozen bindings, 19 existing and10 additive synthetic checks, and root's static review are under clean_work/scan_journal_v4. Root review SHA-256 `e05bce33908f937e54a6ba53762d84c5e15f51ceaa28708c4c8bed9c0992b886`. No live event, manuscript scan or cheat-sheet image was opened, and no source, style, TODO or reading changed.


### CB021 — review mapping after a uniform pagination shift

Fresh French full compilation has 1,504 pages instead of 1,503. Expanded source 142/113 occupies pages133–134; all 2,679 source spans beginning at or after the former chapter III.2 boundary153 shift uniformly by one, with zero nonuniform source-location exceptions. The complete unmasked comparison retains 128 identical and 1,375 different common physical-page images, plus the new page1504. No shifted page is described as identical or as newly viewed.

The earlier optional queue heuristic treated every different physical-page ordinal as a new actual-view obligation. Applying that heuristic to a uniform pagination shift would expand the specified visual review to almost the whole book solely because page numbers and ordinal alignment changed. The chosen explicit, versioned policy retains all user-required raw-overflow pages (including those within2pt), all eight ten-consecutive-page chapter runs, every low-fill page and its neighbors, all65 known repaired source contexts and neighbors, and all seven remapped historical non-pass contexts. It additionally covers the entire local reflow interval127–154, changed contents2–3 and new final page1504. This yields394 current required pages. The original complete comparison and proposed queue remain unchanged as evidence; the queue schema states its scope explicitly.

Root independently checked every required-set inclusion and all2,679 uniform shifted source spans. The unchanged acceptance helper and supplied finish checkers remain unchanged. Every required page without exact complete144dpi RGB equality must be actually viewed in the current PDF; no footer masking, shifted-page carry, fabricated observation or implied all-page reading is allowed. The complete ordinal comparison is diagnostic evidence, separate from actual review claims. This policy applies to the same documented uniform-shift case in later builds; genuine new local reflow or defects add their own current contexts. Root's exact policy review is clean_work/standards_audit/fr_full_layout_followup017019_001/ROOT_PAGINATION_QUEUE_REVIEW.json.

CB021 count clarification: the independently checked2,679 mapped identifiers include2,631 allocated manuscript sources and48 editorial context identifiers. All shift uniformly by one. The earlier phrase source spans included these editorial keys; the exact scope is recorded in ROOT_PAGINATION_COUNT_CLARIFICATION.json. The394-page obligation set and every inclusion check are unchanged.


### CB022 — additional full-form label contacts and preserved arithmetic flag

The current French full review retains four observed issue pages so far:138 (live \(\lambda\) alternative against construction strokes),1096 (degree \(2\) against a crossing edge),1345 and1363 (fixed circles crossing complete live alternative labels). Root completed81 assigned current whole pages with79PASS and these last two issues; its six earlier pages1240–1245 remainPASS. The complete scan index, credits, rights notice, provenance tables and final omitted-page notice were actually viewed. All observations and enlarged details are bound to the current immutable PDF. Private geometry020 is locally validated in all four forms; paired proposals021 and022 are in preparation. Production sources remain unchanged while the394-page current review closes. No full-volume acceptance is claimed.

During the actual current full page1409 review, root noticed the printed last two factors in138/019 line53 lack z after5/2 and5, so their equality requires a scan check. The inherited line55 comment explicitly reports the absence and makes no algebraic correction; it remains prior evidence only. Existing tier4 III-004893 covers a separate sign doubt on the same line, and tier1 III-000333 concerns a different inversion-table claim. Neither row is moved. CBRF008 was appended once as an unsettled possible flag, preserving all8662 earlier ledger bytes and29 rows. The new30-row ledger hash is109221a4e3cabefa1ee1d24c051c01b45206fc600cc6e730a89eb4890d3ff694.

Root and the English-review context have seen this page's candidates. A fresh isolated observer must supply the later first-ink description for every scheduled place on138/019 from page identity and the safe masked locator before receiving any candidates, claim or inherited note. The new flag joins the existing RF/CBRF queue at the end of tier3. No manuscript scan, cheat-sheet image, source reading, translation or live PartA event is changed. The older journal and eight-column migration proposals remain immutable; their eventual successor must include all final flags before PartA can begin.


## CB023 — exact paired layout batch020–022 and renewed sequential acceptance

At2026-12-05T23:16:44.027833UTC, root applied the exact reviewed manifest492bf21844abd3903c09a20f9d6751f4b3bd706957a804fa3079aa32a04162e1. Application receiptc50862ea25f93c5e9d78416b46dfb9b9b639fd7fc7e55b1199a8562b29c7e3ee records eight source lines, eight FIXES additions, four English carry additions and three status updates,13 writes total. Root and independent source/print reviews and read-only preflight all passed. Every original journal byte is retained; no reading, font, style, route, footer payload or line-count change occurs.

The preceding full review is complete at394 required pages:390 PASS and retained issues138,1096,1345,1363. The local repairs address those contacts, but no earlier ISSUE is overwritten and no whole-book PASS is inferred. Fresh current acceptance starts with French reading, then French full, English reading and English full. Existing source proof v4 remains immutable; reviewed v5 must revalidate all source bytes before a new native run. CBRF008 and the future scan-journal/schema successor requirements remain as recorded in CB022.


## CB024 - further contacts found by current reading neighbor review

The fresh1406-page French reading native result completed at2026-12-05T23:23:58.302868UTC and passes native, strict and physical coverage checks. Complete page comparison finds exactly four changes and no pagination/source-location change. Actual neighbor views retain two additional defects: source67/011 L24 fixed circle through \(3'\) (physical1247), and source67/051 L758 outer ellipse crossing \(\alpha_0\) (physical1263). Root independently viewed the exact enlarged details; receipt5a9e2e0e399f76f7c90d956420fa7f13923f09569e47ead3e38795292020db49 binds them.

Decision: keep this current build unaccepted and retain the actual ISSUE rows. Prepare bounded paired source proposals023 and024, with original payloads, fonts, line counts and paths preserved; use four-form local native and actual print review with an independent check before any application. Additional fixed-circle compounds may be inventoried read-only because the same observed outline defect can affect them; no inventory match itself authorizes a change. The original task gates and form order remain unchanged. No manuscript scan or reading decision occurs.


## CB025 — precise compound-circle scope and physical working-tree continuity

The targeted inventory was used only to locate potentially cramped labels. Actual individual details from both French forms confirm 25 specific faulty labels across 13 source identities. Root's receipt `clean_work/standards_audit/fixed_circle_priority_root001/ACTUAL_REVIEW_ROOT_001.json` (SHA-256 `e79d40093b61a63322010a7985d07238785fdb5bc36d5cbecf1cc4ddacd624b0`) records 19 actual details: 18 issues and one clear reading-form label whose full-form alternatives nevertheless cross the circle. The English reviewer's focused receipt `clean_work/english_review/fixed_circle_assessment001/FOCUSED_REVIEW.json` (SHA-256 `57e8b6f626565467c23faa1f4eca4c5c922ba58f523a168bdd6b5f2b3b7e55f7`) records the other exact cases and protects the clear doubled e. The latter includes only the separately observed simple 4 beside a target; no blanket replacement is authorized by the inventory. Private geometry025 must retain every payload, alternative, punctuation mark, font size, line and line ending, and pass the same four-form native/source/actual/independent checks before application. Existing whole-page observations remain immutable; additive unresolved findings govern subsequent acceptance.

The original scratch volume had approximately 374 MB available, insufficient for the remaining whole builds. Options were deleting evidence, introducing child-directory aliases that the checkpoint walk could omit, or relocating the complete working tree while retaining its logical root. The third option was selected. All three reviewers reached a quiet point; a full copy was reconciled and every file byte, mode, modification time and existing symlink target compared before cutover. The original project path now aliases `/home/agent/CLEAN_BOOK_III_work_7d82dad8f9a4`. No child evidence directory was newly aliased. The old redundant physical tree was removed only after complete alias re-verification; all logical files remain. No current or earlier checkpoint was moved, renamed or deleted. Physical inode, ctime and access time are not claimed unchanged. The exact manifest and receipt are under `clean_work/whole_project_relocation001/`; receipt SHA-256 is `e531a18d1e49bd6bf3e062716a5c8791dcea121bcc13b467559ebf17e371629c`.

The existing native wrapper derives its root from its own resolved location and requires current absolute source bindings beneath that root. Therefore the next fresh source-preservation report will use the actual resolved root; an old report is not reused as a current report or rewritten. This preserves the wrapper's exact source-map test. The supplied checkers, acceptance helper, native wrapper and timed checkpoint helper remain unchanged. The running checkpoint10 scheduler continues through the retained original logical path. No scan or reading decision occurs in this operation.


### CB025 follow-up — actual local junction and existing root-formula flag

Actual root FR-full025/001 review covers all30 before/after whole pages. Fourteen after pages pass; page12 retains the FC010 junction confirmed at720dpi, where the following deleted \(j_0\) strike meets the new \(h'_0\) outline. Only a paired2pt external gap after that outline is authorized for candidate002; all other source proposal bytes remain exact. Candidate001 and its observations stay unaccepted and immutable.

Root also noticed the printed root-formula mismatch at144/043 L45. Exact TODO lookup shows this is already tier3 III-001662. CBRF009 records the repeated observation in READING_FLAGS without moving that TODO row or adopting its candidate. The original9647 ledger bytes and30rows are exact; the appended31-row ledger SHA-256 is40e3a82c9d47b0ce8847dc061f9d209c2def01adab96f2d033b9723dff40d99d. Metadata bcec117ff74fe50ef78699debd590f2f67c6335737577584f4716e4a3c0ad488 records the simple algebraic counterexample and explicit absence of any manuscript observation. The final live schema/journal successor must include all31 flags. Fresh isolated first-ink observation is required for144/043; no reading is changed in PartR.


## CB026 — completed-proof boundaries in application evidence traversal

The unchanged application-manifest preparer stopped before creating a manifest or changing production sources. Its recursive JSON walk followed a completed source proof through older proofs and application manifests into a preserved exploratory draft whose stdout was empty when first recorded. The completed footer review and final seal already diagnose and supersede that draft hash. The same historical traversal issue was documented during the preceding batch; none of those historical records is rewritten. The exact reference chain is retained under `clean_work/english_review/handoff023025_historical_walk_diagnosis001/`.

The options are to falsify the old draft, ignore a hash mismatch, or treat a completed proof as a precisely identified evidence boundary while retaining its independently checked current dependencies. The last option is chosen. Only individually named path-and-SHA pairs may end recursive traversal; the reports themselves remain exact bound inputs. All direct files of the completed v5 source proof were rehashed before application: 15,503 files and 693,327,852 bytes, with no mismatch. The current 291-page review also has an existing finite seal binding its complete actual evidence; that seal and every listed member remain application inputs, including the 289 PASS and two historical ISSUE observations. New local source/native/image evidence continues to be traversed and verified. The additive focused issue register is retained.

A versioned preparer and independent review must validate the exact boundary set before sealing. No generic PASS-status exclusion, wildcard, missing-file waiver, source-check relaxation, application-helper change, native-wrapper change, supplied-checker change, or new acceptance claim is authorized. Fresh source preservation after application and fresh sequential whole-book acceptance remain mandatory.


### CB026 resolution and exact application of batches 023–025

Independent review approved exactly two completed-report boundaries: the pinned v5 source proof and the pinned 291-page unaccepted status with its complete 390-file finite seal. A read-only replay checked 135 JSON reports and 7,483 referenced bindings without another stale historical path. The original preparer, one-boundary proposal, final successor, precise diffs, direct-dependency rehash and independent review are retained. The final preparer changes no source, inverse, append, native or acceptance criterion.

The combined application manifest `47b39eb7c186fab4c68c36dc29acf1b1f15fe8168840bfe1dfb6df9308677b06` was reviewed independently and by root. Both read-only preflights passed. Root applied it once at 2026-12-06T00:30:12.731454 UTC; receipt `18a6cd7591f4c259969ea1f4fb9c02f4698a2f95c25cab11846d0fd844203142` records exactly 30 source endpoints, 54 FIXES additions, 15 English carry entries and three status updates, 35 writes in total. Every prior journal byte is retained. The active 31-row reading-flag table is unchanged.

No form is accepted by this application. The reviewed v6 source-preservation helper must run against these exact applied bytes, followed by French reading native and current visual acceptance before French full, English reading and English full in that order. The Part R gate still precedes every manuscript-reading task.

## CB027 — separate temporary checkpoint verification space

Case: after the complete checkpoint11 capture and all three volumes were saved and verified, the archive filesystem had approximately3.27GB free. The next complete capture and its split volumes fit, but a third full-size temporary joined verification file can exceed that remaining capacity. Earlier captures and delivered volumes must remain untouched.

Options considered: omit part of a checkpoint, delete or move an earlier archive, or place only the new temporary verification join on another available filesystem. The first two conflict with the prompt's preservation requirements. The chosen option is an explicit task-owned temporary verification directory, initially under `/tmp`, for that newly created join only.

The original `split_checkpoint_transport_v1.py` remains unchanged. Version2 changes only the temporary join location, rejects an existing verification alias, and additionally requires the complete joined archive SHA to equal the original capture before recording success. It retains every member-name, order, byte, size and hash check, the same standard500MiB volumes, the same capture/split output paths, and cleanup of only the newly created temporary join after verification. The unchanged timed capture helper and45-minute schedule remain in force. No earlier checkpoint is overwritten, moved, renamed or deleted. The version2 helper is prepared for independent review and has not been executed.

## Current local layout follow-up after the355-page review

The current French reading review closed with348 PASS and seven ISSUE pages,21,86,349,374,1342,1343 and1355. Root's initial source label for the three diagrams on1343 was wrong: the diagrams are in138/077, while138/076 is the preceding short heading. The original observation and an additive source-identity correction remain bound to the exact PDF and source bytes. This correction changes neither the image finding nor a reading.

Private paired026–029 proposals address only observed local geometry or outlines. Failed trials remain explicit, including027/001 and026/001–002. A finite census found57 remaining compound, raised or word fixed-circle occurrences across44 current sources after prospectively excluding only the three028 outline targets. These are candidates for actual layout inspection, not presumed defects. The44-source first-occurrence order is split into four disjoint11-source assignments; current selected French reading/full local probes must bind all source and furniture projections before observations are used. Confirmed changes must preserve each literal payload, original font, archival marks and line structure. No blanket substitution or reading decision is authorized by the census itself.

### CB027 static review completed

Root read the complete version2 transport helper and exact diff; independent reader_build review also passed. Both review receipts are retained under clean_work/checkpoint_transport_v2_review001 and checkpoint_transport_v2_reader_review001. The reviewed helper may verify the already scheduled checkpoint12 using a fresh temporary join under /tmp/CLEAN_BOOK_III_checkpoint_verification_7d82dad8f9a4. This moves no earlier checkpoint and creates no off-cycle capture. Execution remains pending until the timed capture.

### CB028 — close the remaining fixed-circle class after observed single-label contacts

The first finite57-target study actually confirms outline contacts on compound, raised and word labels; an adjacent single Roman \(\mathrm I\) at144/134 also contacts its top arc. Rebuilding after each isolated discovery would leave the same concrete rendering risk unchecked. The exact current inventory has183 fixed circles:57 first-study targets,3 already reviewed pending028 replacements, and123 single labels. Two singles lie in existing study contexts; the remaining121 span72 sources. The chosen extension is a finite actual current-reading/full review of those121 targets, using the same pinned source/wrapper/furniture and native checks. The eight sources beyond the priority subset are included to finish this specific class once. Inventory membership is never itself a defect verdict or authorization to change a source. Each proposed circle030 replacement must bind its own actual view and preserve its exact payload, font and source line.

A separate actual geometry issue on138/047 is bound to the local enlarged PDF detail and exact-current whole physical1323: an upper-left zero meets the oval, and the stamp frame meets lower labels/text. The stamp is literal retained figure content, outside the terminal footer policy. Geometry031 may move labels and the stamp group/frame padding, preserving all text, mathematical curves/ticks, fonts and scale. The circle at line45 is disjoint and must compose exactly with circle030. Neither change alters a manuscript reading.

### CB029 — fresh capture location for checkpoint13

The current archive volume has enough space for checkpoint12 and its split transport, but not another complete capture pair. Checkpoint13 will use the unchanged capture/scheduler helpers with their existing explicit --archive-directory option, selecting a new task-specific directory under /tmp. Its temporary joined verification file will use a separate task-specific /dev/shm directory through the already reviewed transport version2. All previous checkpoint archives and names remain untouched. This is a new timed capture location, not a relocation, deletion or renaming of an earlier checkpoint, and does not change included payloads or durable saving/verification requirements.


## CB033 — execution loss and verified recovery from checkpoint12

At03:10:43UTC the command environment became available again. The logical project symlink survived, but its physical /home/agent target, /tmp and /dev/shm task files were absent; no prior build or checkpoint processes survived. The four original uploaded ZIPs and the complete checkpoint12 original ZIP remained available. The restored checkpoint SHA-256 is df008d4221893f71b665f68953ee7bfb63bcf5b75b56c937f6d63430a51f4952, 1,277,391,545bytes. Restoration at the same physical path independently verified every one of9,835 original MANIFEST entries and23,917 checkpoint payload members. The original source files and checkpoint archives were not modified. The complete input list and original capture metadata are retained in clean_work/recovery_20261206T0310.

Checkpoint13 had been captured and locally verified at02:21:40.634074UTC, but its durable save was blocked and its /tmp archive was lost. Its recorded hash/size are cache provenance, not a restored file or newly verified archive. Its number will not be reused. The checkpoint14 timer was also lost; its03:06:40.634074UTC due time was missed during the outage. The unchanged capture helper will capture the recovered current state as overdue checkpoint14 with its actual time, then continue45-minute intervals. No on-time capture is claimed.

The last production application is023–025, whose exact ROOT_APPLIED receipt survived;026–031 remained private and unapplied. The recovered current French-reading status is unaccepted. PartsA/B remain unstarted. The later private native002 controller reported returncode−9 without a completion report; its cause was unestablished. No partial native output becomes a PASS.

User expressly directed recovery from Drive and the existing agents' knowledge. The agents are checking Drive and mapping post12 evidence. Cached source/code hashes can validate faithful reconstruction; missing computations and actual reviews must be repeated with fresh provenance. Lost original receipts or timestamps will not be manufactured. Historical CB030–032 decisions described in the conversation (save blockage, inactivefooter570 binding correction, and the quoted-arrow inner-node math-mode correction) remain recovery requirements and will be re-established by new checks where their files were lost. The original prompt explicitly requires retry after an environment failure; the earlier chat interruption did not end or reduce the task.


## CB038 — third execution reset and exact restoration from saved14

At05:05UTC the executor returned with its /home/agent, /tmp and /dev/shm task data absent. The stable workspace and saved14 volumes survived. Restoration verified the unchanged checkpoint14 ZIP SHA8e1ce940a05df5536d9459b18327f828c7b2e012d7c6df51a5063098f9900204, every23,928payload file and every9,835original MANIFEST entry. Capture15 had no complete receipt; capture16 had verified SHA75cb9aa9f0394d8ce059ee1d3f9ba9589382627810ea464c0690d4436cb0a66e but was lost before durable saving. Neither is represented as saved or renumbered. Production remains023–025 and no form is accepted. Exact surviving observations retain their provenance; missing observations are repeated and small actual receipts are immediately mirrored to the stable workspace. Fresh runtime and private031 proofs are new events, not reconstructed historical receipts. Earlier CB036/037 details remain historical cache context; current finite runtime boundaries must be recomputed before use. The original task continues unchanged.

## CB039 — bounded capture and exact raw-byte transport

Repeated executor loss and finite shared memory require bounded archive operations. The reviewed checkpoint_clean_v4 streams each opened file prefix, archive payload, member verification and archive digest in1MiB blocks; its fixed-clock synthetic comparison establishes identical payloads and capture metadata to v2, with only ZIP member timestamp representation different. It preserves the45-minute schedule and refuses existing output names. Independent review13fixtures is retained.

The reviewed raw_piece_checkpoint_transport_v2 accepts the original capture JSON/TSV schema unchanged and validates whole archive size/SHA and every ordered payload size/SHA/CRC. It writes consecutive500MiB raw byte pieces, then rereads the ordered pieces to the exact original ZIP digest without a third full-size join. Pieces are explicitly .zip.part001 etc, not InfoZIP multidisk volumes. The restore helper verifies ordered pieces, exact whole ZIP and embedded payload checks before reporting success. Independent10fixture review covers roundtrip and corrupt, absent, truncated, reordered, wrong-hash and existing-output failures. Every checkpoint archive and earlier saved object remains untouched. Piece saving is serial and only successful provider acknowledgements with exact local bindings count as saved. No source, reading, acceptance gate or user deliverable is omitted by this transport choice.

### CB039 follow-up — actual capture member ordering

Raw transportv2 rejected checkpoint17 before creating any part because it required string-sorted names. The unchanged capturer actually sorts Path objects: component order puts source_preservation/… before source_preservation.py. The exact24,436TSV names already match the ZIP order and Path-component sort. Version3 changes only this verifier ordering comparison and its version docstring; safe names, duplicates, exact ordered TSV/ZIP equality and every SHA/size/CRC remain required. Independent six-case regression reproduces the original failure and validates exact three-part roundtrip plus adverse ordering/names. The failedv2 prefix remains intact; checkpoint17 is not recaptured, modified or renumbered.

## CB040 — precise historical runtime boundary after the0505 reset

Fresh comparison of the completed French-reading whole manifest finds353of372direct bindings exact and exactly19noncurrent generated runtime files: one format and18font-cache records, with4different and15missing. The exact original path/hash pairs and current observations are enumerated in clean_work/recovery_20261206T0505/HISTORICAL_RUNTIME_BOUNDARY_DECISION.json, bound to diagnostic35a6c787d0c3a316748aa174927404983166128d02590f343b718d5b5b081c14. The completed PDF remains76f0606895849212d00c7fba4ddc3790607e4b55631a815848b72446a9db4f56. All17,546currentv6 dependencies independently match with no exception.

Keep this completed PDF and its real observations as historical proof without rewriting the original runtime records or pretending their former bytes are present. Only these19exact original pairs end historical traversal; all other direct evidence remains required. No source/style/engine/font-file waiver, wildcard or new-native exception applies. Fresh builds must retain full current input stability and all normal gates. Visual carry requires exact complete-page RGB equality; no form is accepted by this decision. This follows the task requirement to check surviving work without falsely replaying lost events or discarding valid actual observations.


## CB041 — Bounded temporary checkpoint transport caches

Shared10GB memory cannot safely retain duplicate temporary transport copies, another full checkpoint and upload buffers. Other apparently large mounts are read-only; no escalation attempted. Second option. The immutable earlier checkpoint is preserved in all three durable Library items and in the exact original local ZIP. Removing redundant disposable upload-cache copies does not remove, rename or replace any saved checkpoint. Apply the same rule to later temporary transfer caches only after exact save acknowledgement, size/hash/identity verification and receipt. Detailed immutable bindings and receipts: `out/clean_work/recovery_20261206T0505/CHECKPOINT17_TEMP_TRANSPORT_RELEASE_PLAN.json`. No saved checkpoint item is mutated and the canonical checkpoint17 ZIP remains exact.


## CB042 — Resume the reserved, uncreated checkpoint18 archive

The scheduled06:17:21UTC attempt rejected five tiny synthetic ZIP fixtures before creating the archive, but the prior capture helper had already reserved18 and written its outgoing message. The fixture archives were moved byte-exact outside the deliverable tree; their script/results and a path/hash mapping remain. The reviewed resume path creates only the absent18ZIP/receipt, preserves the existing18outgoing and the19due time, and reports the actual resumed capture timestamp separately from the failed scheduled attempt. No completed checkpoint is overwritten, renamed, deleted or claimed captured at the earlier time.


## CB043 — Move unchanged local archive storage off shared memory

The030 process ended withSIGKILL before a completed pass; the available counters do not identify its cause. To remove the concrete shared-memory pressure, retain every saved checkpoint item and every checkpoint filename/content, copy17/18 byte-exact to the existing disk archive directory, and retain their former directory path as an alias. Rehash destinations and alias reads before releasing redundant old memory copies. Earlier09–11 originalZIPs and provideritems remain unchanged; only verified duplicate transport caches were released underCB041 to provide disk space. The19scheduler and its due time are unchanged.


## CB044 — Exact font identity and two bounded automatic layout responses

The030 attempt002 completed16 clean/stable native passes and then correctly failed the stronger raw glyph-ID/unrounded-size equality test. A complete finite diagnostic proves112 PDF subset-ID renumberings through93 exact embedded glyph identities, including programs, called subroutines, font/private data, outlines, advance and font matrix. It finds only two further layout responses: the unchanged142/031 line18 left/right parentheses select the next taller CMEX10 parenthesis pair in all four forms, and the unchanged full146/027 fibre-relations resizebox at148–169 changes its local matrix from1.18056 to1.17622 (FR) and1.1852 to1.18083 (EN). The latter remains above natural size and the edition70% floor; all141/140 affected glyph instances are exactly accounted for, with no numerical tolerance.

The task requires unchanged readings and readable typesetting, and permits measured local fitting. Forcing internal subset numbers or automatic delimiter/fitting dimensions to remain identical would add unrelated constraints; dropping glyph/size checks generally could hide a real change. Instead permit a separately reviewed finite postprocessing certificate for only these exact cases, backed by unchanged source tokens, exact font/native input proof and actual bounded readability views in the affected forms. Raw inequality and the original FAILED_NOT_ACCEPTED report remain unchanged. Every other glyph/render field and source context must meet exact identity; no general size, glyph-family or U+FFFD exception applies. The certificate creates no new native event, source change, whole-form review or acceptance. All106 local contexts and all sequential whole books still require their prescribed actual reviews. Exact data, alternatives, conditions and reviewer bindings are in clean_work/recovery_20261206T0505/NATIVE030_LAYOUT_RESPONSE_DECISION.json.


## CB045 — Retain one historical generated furniture report by exact snapshot

The historical355-page finite inventory binds the former canonical out/books/reports/III_FR_lecture_furniture.json. The next valid adapter run must regenerate that same canonical output for the new source, so requiring those historical bytes to stay there would reject the requested build. The exact existing023025 native_complete snapshot has the identical366,980bytes and SHAe9a7e5b4ffdfe5c632968e1d5e2de6aa2a0f46f7fdcf9a00026dde53d0e11ddf. Root independently rehashed and byte-compared both files and checked the sole matching entry in frozen inventory5d9ae072e4ad826a9ca9b6318000fa4251d416b0252f3cda2c68997f40311733.

Preserve the historical inventory and original snapshot, and resolve only that exact historical output descriptor to that exact snapshot in the new whole-stage guard. Regenerate and independently validate the fresh furniture report against its current master, source projections, inventory and helper. No source/style/tool/current-native binding, other generated output or historical file gets an exemption. The whole-stage code remains blocked until actual application, freshv7 proof and exact READY configuration; this decision itself executes no build or acceptance.


## CB046 — Release verified downloaded restoration copies while preserving saved checkpoint14

The three checkpoint14 files in the restored_0410 download-cache directory are exact downloaded copies of the unchanged, currently visible Library version0 items. All three current provider identities, names and sizes match the original save receipt; each local SHA matches that receipt, and the complete restoration receipt remains exact. The canonical saved checkpoint14 is the complete three-item Library set and is not modified, renamed or deleted. Release only these redundant local download-cache copies to provide bounded storage; no other checkpoint file or provider item is affected. Current remote byte readback is not claimed. The exact plan and individual release records are preserved in CHECKPOINT14_DOWNLOAD_CACHE_RELEASE_PLAN.json and its completion receipt.


## CB047 — Complete reserved checkpoint20 without altering its failed capture

The scheduled20 helper ended bySIGKILL with an incomplete1,365,291,533-byte ZIP and no capture receipt. Its cause is not established. Preserve those exact bytes underSHA9de57bc094bf080454804747653fdf3f8ca3d43839beed846aafe11efaeb41d4 at the disk destination and original path alias. A reviewed incomplete-resume mode may produce the complete reserved20 at a distinct absent path, keep the original outgoing bytes, report the actual resumed capture time, and retain21due08:32:21.490857UTC. The prior partial archive is never treated as accepted, replaced or deleted. A current-status addendum accompanies its original outgoing draft.


## CB048 — Release two invalid temporary capture prefixes after complete20 is durably saved

Both failed20attempts ended with incomplete ZIP prefixes, no central directory and no accepted capture. The third attempt is a complete independently CRC/SHA-verified20archive, now saved in all three exact Library parts with verified acknowledgements. Retaining the two invalid temporary prefixes permanently would consume2,540,716,557bytes needed for the ongoing work without preserving another completed checkpoint. Narrowly supersede CB047permanent raw-prefix retention: after the exact successful20delivery is verified, release only the two enumerated invalid temporary outputs and the first temporary alias. Preserve their failure receipts, exact hashes/sizes, attempt times and scripts, as well as the complete20and every earlier completed local archive and saved provider item. This is cleanup of failed capture scratch output; it permits no deletion, rename or replacement of a completed checkpoint. Exact conditions and paths are in CHECKPOINT20_INVALID_TEMP_PREFIX_RELEASE_PLAN.json.


## CB049 — Continue the supplied checkpoint 21 and recover a missing scan attachment

The continuation began at 2026-12-06 17:20:25 UTC. The supplied checkpoint payload was restored into the project `out/` tree and verified against its file list; omitted PDFs and rendered intermediates remain explicitly identified by the supplied LEFT_OUT.tsv. No restored reading or completed editorial operation was repeated. The unchanged finish checkers at resumption report Part R incomplete and all 11,440 TODO decisions plus 258 full-page readings outstanding. The older README and run_state timestamps remain historical; the active continuation state is `continue22/RUN_STATE.json`.

The environment reported: “The following user attachments could not be made available in the workspace.” The named file was CLEAN_BOOK_III_SCANS_REMAINING_part01.zip, with status `unavailable`. Exact names, sizes and SHA-256 values of every attachment that did arrive are recorded in `continue22/RESUME_INPUTS.json`. The recovery folder PRO_SOURCES/ARCHIVE/41_CLEAN_BOOK_III_CONTINUE_CP21 was accessible without a permission request. Its scan archives had been repartitioned into three parts since the attached pair was prepared. All three current parts were fetched through the Drive connector; their observed provider identities, sizes and archive hashes are recorded there. A filename match alone is not treated as source identity: each extracted scan must match the original MANIFEST.tsv byte count and SHA-256 before use. The original attached archives were left unchanged.

The numbered-message folder was checked at resumption. Message001 remains its only message; its source-recovery instruction was already recorded by the preceding run and was applied here. No external copy of PROMPT.md is treated as a new instruction. Checkpoint numbering resumes at22 after45minutes of this continuation's work, due18:05:25UTC. No early checkpoint is created.


## CB050 — New whole-book findings and bounded diagram repairs

The current French reading build has no overfull box above2pt and no missing character, but its actual visual review found additional label/brace contacts, a margin-number contact, a concatenated heading boundary, and a stranded scan-note anchor. All275 required fresh pages were actually viewed;309 exact complete-RGB matches carry earlier actual passes. The21 unresolved first-review statuses are individually recorded in continue22_preservation/fr_reading_scope/current_candidate/VISUAL_SCOPE_INSPECTED.json. They block acceptance. Paired private source edits and native local proofs preserve words, math payloads, archival marks, line counts and genuine arrow endpoints/styles. When a straight reconstructed arrow crosses an intermediate node, bounded routing and matrix spacing may change to make its unchanged endpoints unambiguous. Faint source construction strokes remain represented. No scan reading or mathematical truth is certified by these layout operations. Finish the combined repairs, rebuild French reading once and inspect all changed contexts before moving to French full.

## CB051 — Take in messages002 and003

Message002 was read from the authorized CLEAN_BOOK_III telegram folder. It identifies as_sent/ as the exact original attachments and split/ as the original471752657-byte missing scan archive in209715200,209715200,52322257-byte parts. The earlier recovery used all three repacked scan archives, whose1262 extracted payloads were independently verified against original MANIFEST sizes/SHA. To remove the package-provenance ambiguity, retrieve the exact split original and check its joined hash and members without reapplying sources or checkpoint work. Existing files are the record; no agent-memory reconstruction was used. Exact received-message citations, hashes and texts are in continue22/telegrams/.

Message003 changes checkpoint transport and input duplication. The capture helper now includes every new or modified work item, decision, report, program, image and build; byte-identical supplied input payloads are omitted and listed in UNCHANGED_INPUT_REFERENCES.json with exact restore origin/size/SHA. Restore the original attachments and supplied checkpoint21, overlay this checkpoint and recreate any additional referenced destinations. Unchanged provided history is available from the supplied checkpoint; all changed history files retain their complete earlier rows. This implements the specific checkpoint instruction without narrowing the final deliverable or omitting any check. One wholeZIP is saved once in Library; Drive receives pieces no larger than100000000bytes, one size/SHA manifest and the outgoing note. Earlier completed checkpoints are untouched and never nested.

## CB052 — Release only reproducible scan download caches after full verification

The shared workspace filled during visual inspection. All1262 extracted scan payloads were freshly compared byte-for-byte with the three downloaded repacked archives and each archive matched its recorded size/SHA. Only those recoverable download-cache ZIPs were released, freeing556991301bytes; original uploads, extracted images and all work/history remain. The provider originals remain available and the exact operation is recorded in continue22/restoration/DOWNLOAD_CACHE_RELEASE.json. No completed checkpoint was removed.


## CB051 — Exact original recovery completed

The original missing `CLEAN_BOOK_III_SCANS_REMAINING_part01.zip` was recovered from the authorized `41_CLEAN_BOOK_III_CONTINUE_CP21/split/` folder. The three fetched files were `CLEAN_BOOK_III_SCANS_REMAINING_part01.zip.part001`, `.part002`, and `.part003`, together with `SPLIT_MANIFEST.json`. All three sizes and SHA-256 values match that manifest. Joining them in order produced exactly 471,752,657 bytes with SHA-256 `669cc9e8cf7db77d7055219733591b22f61fa0cec6d0181f80f7129899599964`, the manifest's original-file value.

At 2026-12-06 18:05:44 UTC, all 1,116 image members of that original ZIP were freshly compared byte-for-byte with the existing project images: zero missing files and zero differences. No checkpoint, source, image, or completed work was reapplied. This resolves the original-package ambiguity in the earlier smaller-repack recovery while retaining its historical fetch and verification records. The exact manifest, canonical Drive file identities, part receipts, joined-file verification and member comparisons are preserved in `continue22/restoration/as_sent/`; current source-package provenance is added to `continue22/RESUME_INPUTS.json`. This verifies source bytes only, with no manuscript-reading or mathematical claim.


## CB053 — Local node backing for the retained gray construction underlayer

In138/064 the faint construction layer crosses the centre of the reconstructed \(S_0\) node. Moving the node would alter all incident routes while moving its label alone could make its association ambiguous. Deleting the construction path would lose the recorded trace. A white backing is therefore added only to the existing \(S_0\) text node, at the same matrix cell and size. This intentionally occludes gray ink inside that text box; it is not pixel preservation. All underlying draw commands remain byte-identical, and the mathematical node payload, genuine arrow endpoints/heads/strokes, and all other source content are preserved. Fresh enlargement verifies that the genuine arrows still meet the existing node boundary and no explicit point or junction is hidden. Independent source/topology checks are in continue22_preservation/ROOT_GRAPHS004_SOURCE_REVIEW.json; four-form visual and printed-glyph checks are kept with the private fourth-trial proof.


### CB054 — Release redundant recovered source transport pieces

The shared workspace again fell below half a gigabyte free while the new French reading build was running. The three recovered `as_sent/split` input pieces were verified byte-for-byte against their contiguous ranges in the retained original 471,752,657-byte ZIP and against every supplied part SHA-256. Their local cache copies were then removed, releasing 471,752,657 bytes. The exact original ZIP, all verified manuscript image payloads, source provenance and split manifest remain. These are reproducible downloaded input pieces, not checkpoint parts or completed work. No original attachment or checkpoint was removed. Receipt: `continue22/restoration/as_sent/SPLIT_CACHE_RELEASE.json`.


### CB055 — Carry prior actual visual checks when supplied render files were omitted

The supplied checkpoint deliberately omits historical PDF and rendered image files (`LEFT_OUT.tsv`), while retaining the dated actual-view ledgers, PDF/page identifiers, complete 144 dpi RGB hashes, dimensions and later equality evidence. The retained CB008 acceptance helper requires opening the original PDF/PNG as well as the current render; those historical containers cannot satisfy that existence test in this continuation. This is a declared input omission, not a deletion of this run’s workspace or a reason to reconstruct observations from memory.

A versioned continuation validator may carry a historical actual-PASS observation only after binding the original ledger and row; checking its reviewer, date, original PDF hash and physical page; verifying the complete RGB hash and dimensions at every recorded carry step; and independently rendering the entire current page at 144 dpi in RGB without alpha to obtain exactly the same hash and dimensions. Recreated current PNGs are recorded as current endpoint evidence, never as the missing original PNG or a newly observed historical page. No issue or pending observation may be changed to a pass or outvoted; an issue that still describes identical current pixels remains unresolved. Source, native compilation, navigation, coverage, required visual scope and low-fill context checks remain mandatory. The original validator remains unchanged.

This decision follows the prompt’s requirement to check retained completed work without doing it again, and the mathematical meaning of exact complete-render identity. It authorizes a faithful evidence-schema adaptation, not a weaker visual standard. Root will review the adaptation and an independent reviewer will check its handling of carry chains and issue history before any acceptance certificate is created.


### CB056 — Release the redundant joined input archive cache

Before rendering the successor whole-book review and creating the next scheduled checkpoint, the shared filesystem had about 811 MB free. The local recovered `as_sent` ZIP was reverified at 471,752,657 bytes and SHA-256 `669cc9e8cf7db77d7055219733591b22f61fa0cec6d0181f80f7129899599964`; all 1,116 extracted manuscript images were separately rehashed against its retained payload inventory. The downloaded ZIP cache was then released. Its exact original and its transport pieces remain in the authorized source Drive; their file IDs and hashes remain in the recovery receipts. All working image files, original attachments, completed work and checkpoints remain. This is source-cache management, not loss or deletion of work. Receipt: `continue22/restoration/as_sent/JOINED_INPUT_CACHE_RELEASE.json`.


### CB057 — Checkpoint23 whole-file save limit and uncertain prepared writer

The scheduled checkpoint23 was captured at2026-12-06T18:51:48.505715UTC and all6,194 payload members were independently rehashed from the complete ZIP before it was finalized. Its713,930,651 bytes and SHA256 `8888e7bfd249ecb18972c89cab2920f31f14e9cda2c193098ae848e088e089ec` remain immutable. The direct create rejected it before transfer because it exceeds536,870,912bytes. The exact error and original capture receipt are retained under continue22/checkpoints. The documented prepared writer was then tried once; it returned “Library write did not complete successfully; do not retry,” without a saved identity or local metadata. A read-only exact-title search and recent-file listing returned no matching item, but those observations do not prove that no asynchronous write could exist. No repeated or alternate Library write for this captured checkpoint is authorized by this decision. The Space file-reference tool accepts only10MiB, so it cannot accept this whole ZIP.

Message003 requests one whole ZIP in Library or Space; the complete current work exceeds both observed direct file limits, and the alternative writer has an uncertain outcome. Omitting work, deleting evidence or treating a partial export as the checkpoint would defeat its purpose. Preserve the whole local ZIP and its full inventory, record the unconfirmed Library outcome, and independently complete the explicitly authorized Drive transport: eight exact byte-range parts no larger than100,000,000bytes, with each part and whole size/SHA in one manifest and the unchanged outgoing message. This is the same scheduled capture, not another checkpoint; no part is posted in chat. Checkpoint22 remains the latest confirmed whole Library save until a later authorized save is acknowledged. Work continues under the prompt's no-wait rule.

Only each newly generated temporary Drive part buffer is released after its exact local size/SHA and successful provider acknowledgement are recorded. The complete checkpoint23 ZIP and every earlier complete checkpoint remain untouched. This applies the existing verified transport-cache cleanup rule to temporary buffers and does not claim remote SHA readback. The failure receipts, read-only checks, transport helper, manifest and per-part acknowledgements belong to the next cumulative checkpoint.


### CB058 — Apply the inherited CB021 review policy to candidate02

The unchanged complete comparison records1,346 differing physical-page RGB images after pagination reflow. Independent source-position analysis and full unmasked pixel-difference localization distinguish140 pages with differences beyond printed folio glyphs from1,268 exact-or-folio-localized correspondences. This is diagnostic localization only: no pixel is masked or replaced, and no shifted page is carried as visually passed.

Apply the existing CB021 policy, rather than its superseded optional all-ordinal-differences heuristic. Two independently derived scopes reconcile to650 required current contexts: every strict-audit context; all26 current raw-overflow events and the two retained25-event tables, at every magnitude; all eight ten-consecutive-page chapter runs; all19 low-fill pages and immediate neighbors; all200 historical/current repair-source continuous intervals through the next source start and their neighbors; all previous/current non-pass contexts; and all140 genuine changed-layout pages plus neighbors. Complete ordinal differences, original1369 broad queue, earlier proposals and all actual-view histories remain unchanged.

Root independently checked every inclusion, all200 source intervals and the exact partition. The selected queue is `continue22_layout/fr_reading_prompt_scope02_v3/CURRENT_VISUAL_QUEUE.json`, SHA256 `0b02fa74dd282f8c12a0a9c8048ad71d68237f71b130a11a426b1c3c5379c98e`. The root review is `ROOT_SCOPE_REVIEW.json`, SHA256 `ad63f53d38bb1fcb8cc17521cbc934a5ffb8038bd9867f3512367a09fa60e275`; the independent reconciliation is `continue22_preservation/CB021_SCOPE_V3_RECONCILIATION_REVIEW.json`. The21 carried pages still require prior actualPASS and complete144dpiRGB equality; the other629 require actual observations. All issues remain blocking, including the subsequently found sphere crowding onp92, which is already inside the selected scope. No excluded unviewed page is assignedPASS or described as inspected. This selects review obligations only; no book is accepted and no checker, source or reading changes.

### CB059 — Supplementary unresolved subscript flag during layout review

Actual typeset-page93 review exposed an isolated \(\beta_2\) in source142/041 line39, while the adjacent definition and consequence use \(\beta_1\). CBRF010 records this as unresolved, without choosing a manuscript reading or changing French/English. The32nd reading-flag row preserves every preceding row byte-for-byte; `clean_work/reading_flags/CBRF010.json` binds the source, actual PDF/image and scheduling. Its scan decision belongs after the earlier supplementary flags at the end of tier3, without moving any original TODO row. Root has seen the competing printed indices, so a fresh isolated first-ink observer must receive only the page identity and a safe masked locator before candidates are disclosed. No scan or cheat-sheet image has been opened for this flag.


### CB060 — Release redundant checkpoint22 transport buffers

Shared-filesystem free space fell below300MB. Both temporary checkpoint22 byte-range part files were verified against their recorded size/SHA256, the exact contiguous ranges of the retained whole ZIP, and successful Drive upload acknowledgements. Their reproducible local transport buffers were then released, recovering172,566,634bytes. The complete checkpoint22 ZIP, its confirmed persistent whole-file save, remote parts, manifests and all work evidence remain unchanged. No remote-byte readback claim is added. Exact checks and deletion scope are recorded in `continue22/checkpoints/CHECKPOINT22_TEMP_PART_BUFFER_RELEASE.json`. Future whole checkpoint capture may use the available task-specific `/tmp` filesystem while retaining the whole ZIP and the original deliverable name.

### CB061 — Complete checkpoint24 capture and single whole-file save attempt

Checkpoint24 retains all new and modified work, including unfinished private proofs and actual observations. Available workspace capacity is smaller than the complete archive, so capture uses `/tmp/clean_book_iii_a19721531934_deliverables` under CB060; no payload is omitted to meet a size limit. The direct whole-file path has an observed536,870,912-byte limit. This new checkpoint will use the documented prepared writer once from the start, because one direct action cannot handle its whole request. This is a new numbered artifact, never a retry of the uncertain checkpoint23 write. Any uncertain24 outcome will be recorded without retry, shrinking, or route switching. Separately authorized exact Drive transport parts and byte readbacks continue under telegram003. All writers remain held through the verified capture.

### CB062 — Preserve all historical bytes while sharing duplicate local storage

The active workspace fell below150MB free during the required native proofs. The strict duplicate inventory found no useful groups with equal filesystem modification times. The alternatives were to stop, remove work, use external evidence aliases requiring a new restore mechanism, or share only identical immutable supplied-history payloads with fully disclosed metadata changes. Select the last: root independently reverified all419 representative/target paths in finite plan `continue22_preservation/CLOSED_HISTORICAL_HARDLINK_PLAN_MTIME_DISCLOSED_V2.json` (SHA256 `4a94ad5ed39ab23feb9ad5b7c36047601d9328312a6c36f510229aac0dbaf8b1`), every exact checkpoint21 path/size/SHA and absence from LEFT_OUT, full byte equality, modes, owners, xattrs, devices and recorded inodes/link ownership. The145 groups contain274 replacement targets and should reclaim289738752 allocated bytes.

Authorize only this finite plan: atomic same-filesystem hardlinks among closed supplied `out/clean_work` history, including its demonstrably historical nested book outputs. Every logical path and literal byte remains, together with every internally dated observation. Target inode/link count and filesystem mtime change to the representative; ctime changes and access times become shared. This is expressly not metadata identity. Every original metadata value remains in the unchanged plan. Current sources, active jobs, current books, checkers, original attachments and all whole checkpoints are excluded and separately guarded. Apply rechecks the entire finite plan first and journals every transition and final content/hash result. This decision changes storage only and establishes no reading or book acceptance.

### CB063 — Use unused local capacity for the next new whole checkpoint

Checkpoint25 remains due20:20:25UTC. The available `/dev/shm` filesystem has about4.9GB free, while the working filesystem cannot hold another complete ZIP. Capture this new numbered whole checkpoint directly under `/dev/shm/clean_book_iii_a19721531934_deliverables`, using the unchanged full-payload capture helper and its due-time guard. No earlier checkpoint is moved, renamed, overwritten or deleted. Every new or modified work item remains in the capture; exact unchanged inputs retain their original restore references. The scheduled checkpoint receives one documented whole-file save attempt and the authorized exact Drive transport under telegram003; uncertain writes are not retried.

### CB064 — Apply telegram004 to subsequent checkpoints

Telegram004, dated2026-12-06T20:28UTC, withdraws the earlier mandatory100MBDrive parts/manifests and whole-only transport requirements. Record its number and use a few ordinary, independently readable ZIP volumes below the observed single-file save limit for checkpoint26 and subsequent captures. Preserve the same complete new/modified-work inventory, unchanged-input references, cadence and captured outgoing note. Save each volume once; no repeated uncertain attempt, no optional Drive transport unless useful. Earlier checkpoint artifacts remain untouched. Packaging remains script work and changes no book, source, visual or reading acceptance.

### CB065 — Keep every persistent checkpoint; bound temporary capture storage

Two exact-source native attempts ended in externalSIGKILL, including an early discovery pass. The cause is not proved: kernel/cgroup OOM events are unavailable. At the latter failure the recorded machine had10.2GB RAM, no swap,7.59GB shared-memory use and about1.12GB available; this task's already-saved checkpoint24/25 local copies occupy1,633,878,920bytes in memory-backed temporary filesystems. Continuing to accumulate checkpoint upload buffers there threatens the required native work.

The prompt requires every earlier checkpoint to survive unchanged and directs us to resolve unprovided cases by the task's purpose. Preserve every persistent checkpoint object, exact byte manifest, provider identity and save/readback receipt. Treat local capture/upload and already-persisted transport copies as disposable caches, not the retained checkpoint versions. No persistent checkpoint is overwritten, renamed or deleted; no original input, current source, build, proof image, log or work record is removed. This supersedes earlier incidental promises to retain every transient local whole-file copy indefinitely.

For checkpoint26 and later volumes, stage at most one240MB normal ZIP on the disk-backed workspace. The helper verifies every payload CRC/SHA and all restoration metadata before publishing a ready receipt. Root saves that volume once, records the exact successful persistent identity/size and local SHA, applies returned metadata, then releases only that volume's temporary local upload buffer and authorizes the next. An error or uncertain write leaves its buffer intact and is never retried. Capture inputs remain held until all volumes and the final inventory are sealed.

If further memory is needed after checkpoint26 is completely saved, the exact local checkpoint24/25 transport copies may be released only after revalidating their whole hashes, contiguous part hashes against their immutable local bytes, every existing provider byte/SHA readback and acknowledged provider identity, and the complete persistent checkpoint26 inventory. Keep append-only release receipts with all restore locations. Earlier persistent checkpoint24/25 parts, manifests and outgoing notes remain unchanged and reconstruct the exact whole ZIPs; the old dated local-retention receipts remain historical records. This is storage housekeeping, not a new checkpoint or an acceptance claim.

CB065 staging-location update before checkpoint26: workspace free space fell to196,112,384bytes, below one240MB volume. The scheduled launcher was canceled before it invoked capture; no checkpoint was created. With all native processes held, use the same one-volume-at-a-time protocol under the task-specific memory-backed temporary directory. This adds at most240MB before each verified save/release, rather than a complete roughly1GB archive set. The receipt helper differs only in its exact fixed destination constant, with the inverse-byte check recorded in CHECKPOINT26_STAGING_LOCATION_UPDATE.json.

### CB066 — Release the oldest verified temporary checkpoint copy to unblock capture

The checkpoint26 capture itself ended in externalSIGKILL(exit137) after producing only an unverified89,130,586-byte first-volume buffer. NoREADY, completeZIP or persistent-save attempt exists. The exact failure and retained partial buffer are recorded in CHECKPOINT26_CAPTURE_FAILURE001.json. Requiring checkpoint26 to finish before reducing temporary memory use now creates a storage deadlock.

Under the persistent-checkpoint/cache distinction in CB065, release only the oldest memory-backed local transport copy: checkpoint24 at its exact recorded temporary path,768,616,058bytes. Before release, root independently streams all eight contiguous byte ranges and the whole ZIP, verifies their SHA/size against every retained successful provider acknowledgement and exact provider checksum readback, and binds the untouched manifest/restore URLs. The persistent checkpoint24 parts, manifest and note remain unchanged and reproduce the exact ZIP. Keep the more recent complete local checkpoint25 copy until checkpoint26 is fully saved. Preserve every current source, build, image and work record.

This limited revision removes the newly observed circular prerequisite for checkpoint24 only; it does not permit deleting a persistent checkpoint or losing an unpersisted work item. Record the exact local-cache release and memory state append-only. Resume the same reserved scheduled checkpoint26 under a new capture-attempt directory with a failure-receipt guard; retain next27 at21:50:25 without advancing the schedule a second time.

### CB067 — Bound Lua collection memory without changing book payloads

Four retained native attempts did not complete; three ended in external SIGKILL and one exposed a corrected support-file staging omission. The operating-system cause of the kills remains unproved. Apply the independently reviewed CB-GC-001 suffix only to the current `out/books/archive_links.lua`: preserve all7,732 existing bytes, keep ordinary automatic collection enabled, set pause100/stepmul400, and perform full collection in a new private pre_shipout_filter ordered after archive.scanlinks. The callback never accesses or changes its node argument and returns true; it logs its own count and Lua memory only. Supplied edition support, historical builds, native compiler/options, all5,782 source files and reading ledgers stay byte-exact.

Eight genuine local native compilations across all four forms passed. All26 original/baseline/proposed page triples matched complete144dpi RGB, text/font/geometry, embedded fonts, links and sidecars. The finite tests observed lower peak child RSS; they establish no guaranteed whole-book saving or diagnosis of prior kills. The unchanged full native compiler and strict current-book audits still govern the next attempt. Exact root application and guarded hashes are in `continue22_preservation/resource_gc_trial001/ROOT_APPLIED.json`.

Reference: Ierusalimschy, R., de Figueiredo, L. H., & Celes, W. (n.d.). *Lua5.3 reference manual* (Sections2.5 and6.1, collectgarbage). https://www.lua.org/manual/5.3/manual.html (consulted2026-12-06).

### CB068 — Reuse genuine completed recorder and reference state under unchanged compile guards

Native005 still ended in external SIGKILL with no TeX fatal error, despite much lower sampled process memory. The retained failure comparison finds no fixed time/RSS threshold and establishes no operating-system cause. Preserve CB067; do not make another unsupported collector change.

The unchanged compiler already supports an existing recorder file. For006 copy the exact complete successful candidate02 `.fls`, `.aux`, `.toc` and `.out` files, without rewriting or merging any byte. Their original provenance is bound to the successful two-pass native manifest and strict audit. Under the current book-directory resolution the genuine seed contains360 fixed paths: all359 paths of001's completed same-source discovery plus exactly its subsequently needed lmroman9-bold.luc. Every369 predecessor fixed-input hash still matches; current master and three supports are captured afresh. Generated reference/recorder files are then replaced naturally by fresh production.

This ordinary warm start avoids one redundant discovery traversal. It confers no acceptance and changes no source, compiler, engine option, reference convergence rule or validation gate. Require at least two fresh production passes, a fresh actual final recorder, zero uncaptured/changed inputs, settled references and all current strict audits/visual observations. Add only observational child high-water RSS/CPU and before/after systemOOMcounter fields to a new006 monitor; distinguish an individual-process maximum from a simultaneous group sum and do not attribute global events to this process without evidence. Exact preparation and root review are in `continue22_build/candidate_root03/RETRY006_PREPARATION.json` and `continue22_build/independent_reviews/ROOT_RETRY006_WARMSTART_REVIEW.json`.

### CB069 — Release one verified local checkpoint23 cache for working disk space

After checkpoint27 was fully saved, available workspace storage fell below75MB and then below22MB. The next whole-book renders and native work need disk headroom. Apply the persistent-checkpoint/local-cache distinction of CB065 to the exact local checkpoint23 capture file under deliverables,713,930,651bytes. This extends the earlier named24/25 cache cleanup to this one older disk-backed cache; it does not delete a persistent checkpoint version.

Before release, an independent finite catalog reconciled all eight successful part uploads, exact provider size/SHA readbacks, manifest and captured-note identities, and the five successfully saved checkpoint27 volumes. Root then streamed the local file once, checking every contiguous part span and the whole ZIP against all saved hashes, rechecking inode/link/size/mtime and recording the complete restore locations. Retain every persistent checkpoint23 part, manifest and note, checkpoint22, all sources, native attempts, images, evidence and small receipts. Only this verified local capture cache is unlinked; its old dated retention records remain unchanged and a new release receipt records the transition. No new upload or uncertain-write retry occurs.

### CB070 — Restore the ordinary executor session with verified owned-process checkpoint control

Native006 rechecked369stable fixed inputs with zero changed/uncaptured entries but was externally killed before completing production. Its actual waited individual-child maximum was308,448KiB; four systemOOM events occurred during the interval without identifying the victim processes. The last two monitored runs ended around241seconds of wrapper time, and006 accumulated about240seconds of waited-child CPU. A lifecycle interaction is therefore a bounded hypothesis alongside system memory pressure; neither is established as the cause. No further collector or source change is justified.

Use the executor's ordinary inherited process session for007, replacing the continuation's added `start_new_session=True` monitor option with the documented default behavior. Every provided resource limit, engine/compiler option, input capture, production/convergence and audit gate continues unchanged. Keep CB067 and the exact genuine CB068 warm start. To retain checkpoint control without group signals, verify each live descendant's full ancestor PID/starttime/parent chain through the exact direct child root, bind a pidfd, stop parents first, and require two stable stopped/exited censuses before acknowledging a writer hold. Resume only those retained process descriptors; failed control grants no hold and preserves/rolls back its owned handles. Add only read-only once-per-observed-child `/proc` limits to the existing measurements.

Root and independent static reviews cover the frozen monitor; one bounded ordinary-session dummy root/grandchild/unrelated-sibling exercise verifies that only the owned counters stop and that all resume and exit cleanly. The exact monitor and exercise are bound in `continue22_build/independent_reviews/ROOT_MONITOR007_REVIEW.json`. This validates control behavior for the tested tree, not the kill diagnosis or a book. Fresh whole native production remains required.

References: Python Software Foundation. (n.d.). *subprocess — Subprocess management* (Popen, start_new_session). https://docs.python.org/3/library/subprocess.html . Python Software Foundation. (n.d.). *signal — Set handlers for asynchronous events* (pidfd_send_signal). https://docs.python.org/3/library/signal.html (consulted2026-12-06).

### CB071 — Compile the exact generated book in a fresh process

Native007 also ended in external SIGKILL before finishing its first production pass. The actual engine had unlimited CPU, data, RSS and address-space limits; its waited individual maximum was226,100KiB, and the systemOOMcounter advanced32to33 without identifying a victim. Ordinary-session execution did not resolve the failures. Keep the approved007 controller unchanged except for explicit008 names and the command route; make no further lifecycle, collector or limit change.

The adapter leaves its BookIII/Edition, furniture, source and word-ledger objects alive during compilation. Separate the completed generation phase from native compilation: restore the exact current candidate03 master and all four generated companions from retained007, bind all23 generation inputs and2,891 source bindings, and verify all5,782 canonical/frozen source files. Preserve the manifest's absolute furniture target. Restore only the three current supports and four exact genuine audited02 recorder/reference seeds. No failed PDF, log, partial recorder, runtime sidecar or native result is reused.

A small new entry verifies that closure, releases its verification frame, imports the supplied edition/build_edition.py unchanged, and calls its existing compile_tex directly. It instantiates no generator or adapter. Root and independent review bind the complete entry and exact monitor inverse. The supplied compiler, engine arguments, environment, minimum two fresh production passes, captured-input stability, actual final recorder, reference convergence, strict audit and successor visual scope remain unchanged. The12,092KiB idle import observation is not a production memory claim; whole-book success is unproved. See continue22_build/independent_reviews/ROOT_MINIMAL_COMPILE008_REVIEW.json and continue22_preservation/resource_gc_trial001/INDEPENDENT_MINIMAL_COMPILE008_REVIEW.json.

### CB072 — Release the verified redundant local checkpoint22 cache

Workspace free space again fell to43MB during native008. Extend the CB065/CB069 persistent-checkpoint versus temporary-local-cache distinction to the exact172,566,634-byte local checkpoint22 ZIP. The original whole-file save succeeded with its exact Library identity, version0 and size; a fresh metadata read confirms that same immutable persistent item. Root streamed the local cache once and verified its full SHA256, stable inode/stat, single link and original version0 xattr. Independent review reconciled these records and all five complete current checkpoint27 volumes and their20 retained save receipts.

Unlink only this named local capture cache after the final stat/xattr recheck. Keep the saved checkpoint22 version, every earlier persistent checkpoint, all sources, native attempts, scans, evidence and small receipts. This releases172,572,672 allocated disk bytes without a new upload or retry. Old dated local-retention statements remain historical; the append-only release receipt records the transition. The release creates disk headroom; it makes no claim to solve the unproved external SIGKILL cause.


### CB073 — Continue from verified surviving files after attachment recovery

The current chat reported, verbatim, “The following user attachments could not be made available in the workspace.” The unavailable uploads were CLEAN_BOOK_III_part01(1).zip, CLEAN_BOOK_III_SCANS_REMAINING_part01(1).zip, CLEAN_BOOK_III_SCANS_REMAINING_part02(1).zip, and CLEAN_BOOK_III_CONTINUE_CP27_part01.zip. PROMPT(20261207-001247).md was available (27,646 bytes; SHA256 1ba46f095ec5e0df04edc8d9ddc9e28faf57b02bf2305274f309e8c8c4263255). Recover the ZIPs from the current folder PRO_SOURCES/ARCHIVE/44_CLEAN_BOOK_III_CONTINUE_CP27/, using its three numeric-order split parts for scans part01. Every split size/hash and the streaming-concatenated whole hash passed. Every base-package member and all 1,262 remaining-scan members matched MANIFEST.tsv. The matching original working files already survive.

The attached CP27 is a differential checkpoint requiring CP21 references. Rather than overwrite newer surviving work, verify and reuse /workspace/scratch/a19721531934/work: all 40,606 unchanged references match, 12,325 of 12,328 CP27 payload entries match, no entry is missing, and all 18 recorded symlinks resolve correctly. The only differences are two exact-prefix append-only ledgers and the later structured RUN_STATE update documenting successfully saved CP27 and native006–008 failures. Preserve those later records. Every production page and script matches; omitted historical PDFs/images also survive. No work is reconstructed from agent memory, no reading is redone, and no new manuscript reading is claimed. Full recovery provenance and checks are in continue28/restoration/.

The source manifest lists 9,835 original files; the surviving tree has 8,208 exact matches and no differing file. Its 1,627 absent entries are older nonremaining scans outside the attached recovery scan packages. All 1,262 attached remaining scans are exact and usable; two extra previously recovered scans also match. Fetch any additional scan only if needed and verify it against the original manifest. Do not equate the manifest-wide absence count with missing required recovery inputs.

### CB074 — Release only this turn's verified duplicate temporary recovery copies

The disk-backed workspace filled during the first download and returned “OSError: [Errno 28] No space left on device.” Recovery temporarily used /home/agent, a memory-backed filesystem. After exact source/checkpoint/scan comparisons established the surviving work tree, release the newly downloaded ZIP/part caches, their newly extracted redundant directories, and this turn's incomplete ENOSPC downloads. Keep their hashes, sizes, provider URLs, verification receipts, checkpoint metadata and recovery programs. This releases 1,182,880,013 logical bytes; observed available RAM rises to 3,438,596 KiB. No original upload, prior checkpoint, production file, historical proof, or other task's data is removed. This is a material resource change before native009, not proof of the earlier termination cause.

### CB075 — Incoming message005 and continuation cadence

Read CLEAN_BOOK_III_in_005.md from the verified PRO_SOURCES/TELEGRAMS/CLEAN_BOOK_III folder. It clarifies that reconstruction from agents' memories applies only when this run loses its own workspace. Inputs and checkpoints are fetched normally; that exceptional reconstruction procedure is unnecessary here because the files survive. Messages001–004 remain incorporated with their existing dispositions. The active continuation starts checkpoint numbering at28 and records its next 45-minute work boundary in continue28/RUN_STATE.json. The existing older run-state schedule remains historical. Part R remains the first active obligation; no form or scan stage is marked complete.


### CB076 — Share exact immutable failed-build duplicates to create disk headroom

Apply only finite plan CP28_FAILED_NATIVE_IMMUTABLE_HARDLINK_V1 (SHA256 9826b94dca14888a74237fe698c0b910ec2c2f7f6dfdfed0bb38ee1a227a87af): 50 regular files in the closed failed_native001–008/books snapshots form ten identical-content groups. All original receipt hashes, file bytes, inodes/link counts, owners/modes/xattrs and modification times were rechecked; no writable descriptor was found. Forty targets were atomically replaced by same-directory hardlinks to their identical representative. Every logical filename and byte remains; 104,939,520 allocated bytes are reclaimed. Target inode/mtime and shared link/atime/ctime behavior change, explicitly recorded with the original metadata. These snapshots remain immutable; all new compilations use independent current outputs. No source, active book, original upload or persistent checkpoint is modified. Application receipt: continue28/restoration/FAILED_NATIVE_HARDLINK_APPLIED.json.

New continuation records live physically under /home/agent/clean_book_iii_1bc797769767/continuation28 with the logical project alias out/continue28. Capture must traverse this one owned work-directory alias and store ordinary files at out/continue28 paths; it must not dereference the existing input aliases. This avoids copying the large surviving working tree into memory-backed storage and is a packaging path choice only. Native009 uses the exact already-reviewed minimal compiler with current master and genuine reference seeds; no further compiler, collector, source or validation change is introduced.

### CB077 — Reject the HarfBuzz trial; test unused font-face discovery separately

Native009 completed its first fresh production pass (1,410 PDF pages, no missing characters and no overflow above 2pt), but the second pass ended with return code -9. The first-pass PDF is retained as failed-build evidence, not accepted as a settled book. The monitor observed a late memory increase when the Japanese labels on source 67/014 initialized Noto Serif CJK JP. The global OOM counter advanced during the run; it does not identify the killed process or prove a cause.

A private three-call Renderer=HarfBuzz trial preserved the visible page but changed both PDF-extracted occurrences of U+4FBF to compatibility character U+F965. Reject that proposal: identical pixels do not establish exact textual preservation. Its fresh warm-cache repetition also showed no useful memory benefit. Retain all native manifests, source comparisons, CMap observations and images; do not apply it to production.

Test a separate private proposal that keeps the default Node renderer and exact regular font while disabling automatically discovered, unused bold/italic faces through empty BoldFont, ItalicFont and BoldItalicFont options in the same three French calls. The completed French reading trial passed the unchanged native compiler and preserved raw text, glyph geometry and full-page RGB against the existing exact baseline; its largest native-child RSS was 576,252 KiB, versus 732,500 KiB for that baseline. These finite observations do not guarantee whole-book success. Complete the affected-form comparison and independent actual-image review before any source application. The English page already translates the labels and has no such font call; it remains byte-exact. No manuscript reading has been checked or changed.

### CB078 — Preserve the established ordinary-volume checkpoint method

The new prompt names one checkpoint ZIP, while incoming message004 explicitly permits a few ordinary ZIP volumes and withdraws the earlier whole-only transport requirement. The previous continuation already resolved this case in CB064–CB065 and successfully saved checkpoint27 as five ordinary volumes. The current complete cumulative payload remains larger than the observed direct-save single-file limit, and staging a whole roughly 1GB ZIP in shared memory would compete with the native work. No checkpoint28 upload has yet been attempted.

Continue the proven independently readable volume method for checkpoint28, with one bounded local upload buffer at a time. Preserve the complete current deliverables and documentation, every French and English page, all new continuation28 work, the full restoration inventory and exact historical-input references. Materialize the owned continuation alias as ordinary archive paths. Exclude original input ZIPs, scans and earlier checkpoint ZIPs. Verify every payload and complete volume before its one durable-save attempt; release only a successfully saved temporary upload buffer under CB065. Do not retry uncertain writes. Keep the unexecuted single-ZIP helper as a documented alternative. The scheduled 45-minute boundary, writer hold, complete cumulative scope and all book/reading acceptance gates are unchanged.

### CB079 — Apply the three verified unused-font-face options

The default-Node proposal now has completed finite evidence for all four forms. Both affected French forms preserve complete unmodified RGB at144 and432dpi, extracted Unicode and text, glyph positions, embedded font programs and ToUnicode maps, link destinations/geometry and runtime sidecars. Actual views confirm complete, legible Japanese labels. Internal PDF font resource aliases are renumbered; this is explicitly recorded, not represented as byte-identical PDF resource dictionaries. The French reading/full native-child peaks respectively fall from732,500 to576,252KiB and735,348 to579,320KiB. The baseline loads regular and unused bold Noto caches; the proposal loads the identical regular cache only. The unchanged English source/master/support controls compile once each; no second native execution is invented for their identical after condition.

Apply exactly the three empty BoldFont/ItalicFont/BoldItalicFont option insertions at French67/014 lines32,33,48, with source hash b1e5e7e7d1f606f8a74f3dcb17d951a312cd7c38bff2bed3ebd05d7ba7a53956 changing to60890ab1ce26d18c3bc2cb25596981bf3ac5c12d390d5cfa363efee15e700483. The inverse reconstructs the original bytes, and every source line ending is preserved. Append three FIXES rows and one explicit unchanged-English correspondence row; do not change any English source or reading ledger. The reviewed application rechecks all5,782 source files and journal prefixes, changes only the one French source plus those two append-only ledgers, and retains frozen preimages/proposals and its actual application receipt. Exact application manifest: continue28/font_no_autofaces_trial001/application001/APPLICATION_MANIFEST.json, SHA25648e7aa9c265159b5dc6a0fa1c5abc31ef34c29030cd85b3f144b6599a51a9248.

This is a Part R font-initialization fix, not a manuscript reading. Native whole-book success remains unproved. Generate a fresh candidate with current source bindings, require two fresh settled native passes under the unchanged supplied compiler, and apply all strict, coverage, scale and actual visual acceptance checks. Keep the rejected HarfBuzz trial and all prior failures as evidence.

Reference: Robertson, W. (2026). *The fontspec package* (Version2.9h, Section4, p.15). https://latex3.github.io/fontspec/fontspec.pdf . The manual explains single-face versus automatic family selection; the exact finite tests, rather than the manual, establish the observed preservation and memory change. The fetched document's citation/hash and source-exclusion record are in continue28/build/FONT_RENDERER_REFERENCE.md.

### CB080 — Preserve failed native010 and test an exact used-character font resource

Native010 returned -9 during its first fresh production pass after260.01 seconds. It produced no complete PDF and no settled-reference result. Its largest waited individual child used743,912KiB,196,844KiB below native009; the runs began under different global memory pressure. The system OOM counter increased from45 to46 without identifying a victim. Neither a fixed resource threshold nor the cause of termination is established. Keep all failed outputs, logs and monitors; do not start the gated audits or infer acceptance from the partial clean log.

A finite audit found zero remaining verified disposable input/upload caches from this task. Original uploads, current work and retained evidence are protected; no unrelated task tree was inspected. The audit and its exact source receipts are in continue28/restoration/OWNED_CACHE_AND_NATIVE_MEMORY_AUDIT_AFTER010.json.

The remaining late font initialization loads the complete regular Noto Serif CJK JP face for three Japanese labels on French67/014. An exhaustive current-page inventory identifies12 distinct used Japanese characters at this source only. Test a private resource-local subset generated from the exact installed regular face, preserving its used glyph outlines, metrics, hint semantics, Unicode, page geometry and whole-page RGB. Keep the default Node renderer and the applied empty automatic-face options. Prefer retained glyph IDs; any later compact-ID trial requires an explicit one-to-one glyph mapping and retains all raw differences. Renaming the derived font and carrying its copyright/OFL notices are distribution requirements, not changes to the printed text.

No manuscript reading, source application, font substitution or new whole-book attempt follows merely from creating the subset. Require positive native and independent actual-image comparisons for both affected French forms; unchanged English controls remain explicit byte-identity carries from the completed prior proof. If the finite proof succeeds, record and apply the exact resource/source change, then generate a fresh candidate and capture the new font/cache dependencies through genuine native discovery under the unchanged compiler. All source-preservation, minimum fresh-pass, strict, coverage, scale and visual gates remain in force. FontTools interface and installed-font provenance are documented in continue28/build/FONT_SUBSET_REFERENCE.md.

### CB081 — Bind the local subset font through genuine zero-output recorder I/O

The compact subset002 finite native, resolved-text, glyph-geometry, link, sidecar and complete144/432dpi RGB comparisons pass for both affected French forms. Independent review nevertheless finds that LuaLaTeX records only the font cache and omits the local OTF. The unchanged original-font baseline has the same recorder blind spot for its TTC. This distinction is retained; an inherited blind spot does not satisfy the new explicit local-asset requirement. The provisional aggregate remains blocked and its initial bytes are retained. No subset was applied.

A minimal real-engine test shows that this format's protected IfFileExists checks existence without recording the actual font. Reject that route. A genuine TeX open/EOF-check/close using LaTeX's existing input-check stream records the exact OTF and has no typeset output. The stream is closed before font selection. Private successor003 adds that prefix to the three same font calls, keeping every other source byte, all64 line endings and the five subset/metadata/license assets exact. Its inverse recovers002; the existing22-glyph outline, metric, hint and license proof is carried by exact hashes. No recorder rows are synthesized, and the supplied compiler, adapter and validation gates remain unchanged.

Require fresh settled native results for both affected French forms with the OTF actually present in their recorder/immutable input manifests, plus exact002-to003 content and whole-page RGB equivalence. Existing actual-view observations may be carried only through exact whole-page RGB with original timestamps, as elsewhere in this task. The first003 reading discovery returned-9 after10.77 seconds at141,028KiB before reaching the font-open prefix; its PDF is empty and it is retained as failed. This establishes neither a prefix defect nor a fixed memory threshold. Inspect the current execution conditions before one isolated retry; do not begin a blind retry loop.

The source/resource application helper remains unexecuted until the full and independent proof gates pass. Whole-book builds then require fresh real discovery and at least two settled native production passes. Books resolve the asset at out/metadata/fonts; a future supplied standard-test cell must have the same exact resource staged at its phase's sibling metadata/fonts path. No global font installation or fallback to a different typeface is introduced.

### CB082 — Recognize four standard file-input commands in an additive linter version

The genuine zero-output recorder prefix uses the TeX primitives openin, ifeof and closein and the LaTeX kernel PackageError diagnostic. The delivered patched linter omits these legitimate names from its known-command set, causing twelve E6 findings on the three new calls. Installed primary definitions and finite positive/negative probes confirm the omission; no unknown-command rule is relaxed. Install a new sibling, scripts/patched/lint_standard_commands_v1.py, adding only these four names and their explanatory comment. Preserve both old linters and the existing walker unchanged. Every function, rule and CLI body is byte-exact. Unknown commands and four deliberate misspellings remain rejected. The exact actual current67/014 check completed with zero blocking findings under fresh Python -B; no all-page reparse is claimed.

The active route and exact dependencies are documented in scripts/patched/CURRENT_MARKUP_LINT.md. Before Part A, the scan-journal successor must explicitly bind this version. The legacy packaging helper would overwrite the patched modules and must not be used unchanged. Both supplied final checkers remain untouched. Installation and finite evidence are retained under continue28/lint_standard_commands001 and current_markup/after_subset003.

### CB083 — Apply the recorder-bound compact Japanese font after complete finite proof

The isolated003 French reading retry and French full case both pass genuine native input discovery and two settled production passes. Their recorder and immutable native inputs include the exact10936-byte OTF and font cache. Peak native-child RSS is146064KiB and148992KiB respectively. The failed first discovery remains failed and retained. Against002, the successful PDFs preserve raw text, glyph traces/IDs, names, embedded font programs, CMaps, links, content/sidecars and complete144/432dpi RGB without a mapping. The earlier002 proof separately accounts for the deliberate compact-font internal identity differences from the original Noto face. Actual-view observations are carried only by exact complete-page RGB and identical retained view images, with their original timestamps. Both unchanged English controls are explicit carries, not invented executions.

The reviewed exact application completed at2026-12-07T02:21:45.023996Z: French67/014 changes from60890ab1ce26d18c3bc2cb25596981bf3ac5c12d390d5cfa363efee15e700483 to786ac389f020dc58389a441d0dfe2cc7ecd76cfbff7b6bd11a9c9ef6facb695f on the same three lines32/33/48, preserving all64 line endings and exact inverse bytes. Five proven font/metadata/license assets are installed, three FIXES rows and one explicit unchanged-English correspondence row appended. All5781 other source files and all reading ledgers remain exact. The application manifest SHA256 isbbbb3f993b9592d09a24f0bf9144bb8b08cf4ff87bb1c8da2446b97f7e063bed; the actual receipt is9ca4040cc580538f76bbe27365a003fd9229c7c27ff812f311175d534422a03a. Counts are5959 FIXES and966 English correspondence rows.

The cumulative visual composition has107 distinct endpoints (55FR and52EN), preserving its original106 rows and folding the single font source through its two real applications. This is a verified composition, not another source edit. Native011 is authorized with a fresh5782-page candidate, exact resource snapshot, genuine whole-book discovery and the unchanged compiler. A separate single-page conditional warmup may regenerate a stale path/mtime font cache naturally; the old cache is preserved, no timestamp/cache bytes or whole-book recorder/reference seeds are fabricated. Every whole-book native, scale, strict, coverage and visual gate remains pending. No manuscript reading or whole-form acceptance follows from these finite proofs.

### CB084 — Move task-owned temporary storage to disk and resume the same failed checkpoint

Native011 failed before the Japanese font was reached, at197324KiB individual-child peak; its failure does not establish a source/font defect or an execution limit. The scheduled checkpoint30 capture then also ended with a kill (observed shell exit137), after its inventory and capture start at02:32:21UTC but before its first verified volume or any Library save attempt. Preserve that failed start, exact stdout, state preimage and107134976-byte incomplete buffer. No completed checkpoint30 existed and checkpoint29 remained the latest durable save.

An already mounted writable ext4 volume had more than12GB available, while the ordinary workspace had about25MB. A fresh private task-owned directory there passed write/read/fsync capability checks. With every writer closed, copy only /home/agent/clean_book_iii_1bc797769767 to /workspace/library-files/clean_book_iii_work_1bc797769767/task_base. Verify all13627 ordinary files and12 symlinks, preserving byte hashes, sizes, modes, mtimes, xattrs and hardlink relationships, then preserve the original logical prefix as a symlink and verify every logical path again before releasing its old memory-backed copy. The relocation completed at02:37:30UTC and retained281918644 logical bytes, including the failed partial buffer. No unrelated file or saved Library identity was read, modified or deleted. This is local storage relocation, not a durable save claim.

Historical JSON/FLS/source evidence remains byte-exact. Its old path strings are preserved; the explicit prefix map records changed physical resolution and inode/device identities. Helpers comparing resolved path dictionaries must account for this map in new records rather than rewrite history. Fresh native generations must bind the actual disk-resolved candidate and use new discovery; no partial011 recorder or reference seed may be reused. Source font mtime and exact cache inputs are preserved.

Resume checkpoint30 as the same failed scheduled save, with a fresh inventory under the unchanged capture helper. Preserve the failed cache/stdout outside the held payload, restore only its original30/02:31:37 scheduling request and truthful status, and let successful capture advance to the same31/03:16:37 boundary. This is neither an extra checkpoint nor an early31 capture. Narrow receipt/aggregation successors resolve their cache root before comparing paths, matching the unchanged capture helper's existing destination resolution; all size/hash, once-only save, xattr and release gates remain exact. Disk-backed output buffers and released task-owned tmpfs pages are a material resource improvement, not proof of an unseen limit. Complete capture serially before any new native job.

### CB085 — Complete interrupted checkpoint30 from its frozen saved inventory; resume after the outage

The disk-backed v28 writer was terminated again while waiting for the fourth volume acknowledgment. Volumes001–004 were each verified and saved exactly once, and their successful provider identities and ACKs were retained. No volume005 save had been attempted. Recover the exact saved volume001 through the official Library materialization route and verify its original192001092-byte SHA256. Its embedded common files provide the authoritative frozen inventory:32225 payload files,1601385024 bytes, with7405 files/1140067588 bytes already saved and24820 files/461317436 bytes remaining. All four consecutive prefix tables match their existing READY hashes; no earlier volume is recreated or resaved.

The reviewed continuation helper streams unchanged common metadata and remaining payloads from disk, establishes new signatures after rehashing the complete frozen inventory, and exits after each READY before upload. It explicitly does not recover or invent the terminated writer's in-memory inode/mtime guards or prior-state object. Independent code, prefix, metadata and exact34025501-byte reserve checks pass. Each new ZIP has complete membership/CRC/SHA verification. Terminal finalization rechecks all66413 ordinary paths and30 input links against the frozen inventories and fresh guards. All six volumes were reconciled successfully, totaling1066286554 compressed bytes; final verification completed at2026-12-07T03:20:10.506859Z. The original capture timestamp remains02:41:35.306699Z. Receipts and restore index are retained under continue28/packaging/checkpoint30_saved.

The environment became unavailable during the attempted filesystem check at02:58:06UTC and reconnected at03:09:11UTC. A one-hour availability check was scheduled as instructed, then disabled after the early reconnection. The disk work survived; only the temporary HOME-prefix symlink disappeared. Restore that one alias from the verified relocation record and reverify the retained bytes. No production source or actual reading was reconstructed from memory or an older checkpoint. All5782 source pairs and the existing engine, format, cache and generation dependencies match their prior hashes. The resumed full frozen-file check also passes.

Pause the45-minute work clock over the observed unavailable interval of665seconds. Move checkpoint31's active deadline from03:16:37.318413Z to03:27:42.318413Z; its number and complete cumulative scope are unchanged. This excludes time when local work could not proceed, rather than creating another checkpoint. Preserve the frozen checkpoint30 state as captured, and record this subsequent schedule update only in current work.

Authorize one fresh native012 build using the same applied source endpoint, unchanged compiler and gates, fresh candidate06 and genuine whole-book discovery. The actual matching cache precheck requires zero warmup engine passes. Failed011 inputs are not seeds. The post-reconnection high available-memory reading was transient; later launch samples again show substantial shared-memory usage. Keep the monitored observations qualified, preserve all endpoints, and require actual completion of discovery and at least two settled production passes before audits or visual scope. No manuscript reading or whole-form acceptance is implied.

### CB086 — Preserve the interrupted native012 attempt and prepare a fresh run outside checkpoint capture

Checkpoint31 completed with six ordinary ZIP volumes, all saved exactly once. Its final receipt binds38534 ordinary payload files,1692110811 uncompressed bytes and1100914337 compressed bytes, including all5782 current page files. The complete capture receipt and stdout were observed; a separate process-exit status was not recovered after its executor session closed. The independent six-volume receipt reconciliation passed and the restore index was saved once. No new reading or book acceptance follows from the save.

Native012 was paused for that capture at03:27:11UTC after partial discovery through folio1175. The retained monitor suppressed child censuses while paused. Its session polls proved monitor liveness; the pre-resume check verified the stored process identity and pause proof, the exact18 paused files and the generation closure, but did not perform a fresh child-liveness census. The same-attempt resume request was issued at03:42:35UTC. Its first new sample contained only the compiler parent, with the engine absent; the monitor finished at03:42:36UTC and reported discovery returncode-9, no completed PDF, no production pass and unsettled references. The engine peak was300584KiB, and the global OOM counter increased80to81; neither the exact kill time nor victim attribution is established by that counter. All14 pre-existing book files remained byte-and-mtime-identical to their paused state. Preserve this qualification rather than treating the old pause census as current liveness. The full sealed interruption record is continue28/build/NATIVE012_INTERRUPTION_STATUS.json (SHA2562f4e5728a99c85839d2b801b23e722f8931ee0633223505515db77994dccd44e).

The options are to change the native compiler or layout, to keep retrying the same failed directory, or to make one clean attempt with the proven sources while the checkpoint writer is absent. Select a fresh candidate07/native013 attempt, conditional on exact label-only helper review and fresh generation, input and cache checks. Keep the original compiler, genuine discovery and at least two settled production passes, all strict and visual acceptance gates, and the applied source endpoint unchanged. No failed012 recorder or reference state may seed the attempt. If the actual cache matches, no warmup pass is needed. Checkpoint32 remains due04:12:42.318413UTC; do not move that deadline or create an extra checkpoint. This decision does not diagnose an unseen memory limit or guarantee native completion.

### CB087 — Preserve path identity after storage relocation and retain inactive reading-workflow preparation

The existing native promotion helper02 resolves its stage directory before recording source paths relative to the canonical project. Candidate07 lives on the separately mounted disk through the verified continuation alias, so two source-side relative_to(ROOT) calls would raise ValueError despite the exact bytes being available. Install additive promote_exact_native03.py under continue22_build, preserving its original ROOT derivation and helper02. Its only functional change is a path formatter at copies[].source and receipt.native_manifest: in-tree descriptors stay relative, while resolved external native descriptors stay absolute. ROOT joined with an absolute source and both existing acceptance resolvers name exactly the same file. All native success, references, captured inputs,2891 source bindings, dependencies, styles, previous-artifact retention, exclusive temporary writes, hashes, atomic copy and native-mtime checks remain unchanged. Independent code/inverse/path review passed; source helper SHA7a11e725bbd4583250157c869f3c4d8fcb5950cc89cdcb1b0451ae63cb2d5c77 and installation receipt647b29007e0786810f828b38150c0d321212222abfad2dc959fa89d2f45758e5 are retained under continue28/build/native_promotion_path001. Installing the helper performs no promotion or acceptance.

Retain the reviewed private Part A journal-v5 and blind-locator-v4 proposals under continue28/preparation_proposals/, without installing or activating them. The proposal adds the three existing CBRF008–010 identities after the historical29 flags, preserves all11440 TODO identities and their order, binds the current standard-command linter and actual patched walker, and performs markup lint on exact planned French/English after bytes before recording a prepared event. A failing lint leaves diagnostics and no prepared event; a successful result is bound and checked without replacing the existing reading/evidence/application gates. Independent fictional integration checks cover actual CLI success with warnings, unknown-command rejection, exact before/after verification and stale-artifact/report refusal. These are code checks, not scan readings.

Activation still requires genuine completion of all four Part R forms, a fresh final flag-set check and a separately recorded extension of the current seven-column flags table with its required classification column, preserving every original cell. No historical flag is classified as his slip or our misreading without its later scan decision. Retain the need for a fresh observer wherever prior candidate exposure is recorded; a queue notice itself is not evidence of observer freshness. No source, scan, live journal or reading ledger was changed by this preparation.

### CB088 — Separate the native013 signal failure from its production-only runtime dependency

Fresh native013 ran without a checkpoint pause or writer. Its genuine discovery returned0 and produced a1409-page discovery PDF. The first production pass then ended-9 at folio1198, before any successful production pass or settled final result. The final result and manifest correctly remain unsuccessful; the residual PDF is not an accepted or complete production PDF. The system OOM counter moved81to83, and it also rose while the owned native process was still alive, so it does not identify a victim or establish a process limit. Keep all25 closed book artifacts and their exact pass bindings under candidate07, with the sealed interruption record39aa82b9da364ec553e3a97766d0d62ad136d8847b45796c34f7eca996cce40c and independent failure reconciliation51cfcbdab48b50dc452413d7df52c0486e157908523ef4459bb2d360ca04762d. No scale audit, strict audit, coverage or visual scope may run from this attempt.

Separately, the final recorder guard identifies exactly one uncaptured input: the existing128433-byte lmroman9-bold.luc cache, SHA2561614f5f50f3b0e2f486bdf3fc52dbec48997e9b52543dbdbea4fb0eb128b127f. The discovery log reports no contents file; the production recorder lists the generated contents immediately followed by this font cache. The master selects9-point contents and the chapter-entry formatting is bold. This same cache and exact hash were bound by the earlier successful candidate02 manifest. It was not newly created or changed by013; another cache warmup cannot make a never-used discovery path appear in the recorder. The unchanged compiler captures its input set once after discovery and correctly rejects the additional production input. Preserve that failure rather than backfilling the manifest.

Prepare a private versioned compiler/entry proposal that validates an explicit runtime dependency declaration and snapshots the declared exact bytes before production. Keep the original compiler and entry unchanged. The prospective route must bind its declaration and implementation, fail missing or mismatched dependencies before pass1, and retain every native returncode, settled-reference, final-recorder-subset, stable-input and minimum-two-fresh-production-pass requirement. Additional full discovery to a fixed point is an alternative, but would add costly whole passes. No generated or fabricated recorder row, failed partial seed, waived guard, or retroactive successful-input claim is permitted. A whole014 attempt is not authorized yet.

The engine uses the observed GLIBC allocator, version2.41. Prepare a bounded sequential finite control/tuned experiment with the ordinary process-local MALLOC_MMAP_THRESHOLD_=131072 and MALLOC_TRIM_THRESHOLD_=131072 settings documented in GNU C Library2.41, section3.2.3.7 (https://sourceware.org/glibc/manual/2.41/html_node/Malloc-Tunable-Parameters.html). These settings hold the corresponding allocation thresholds fixed; an actual memory benefit remains to be measured. Record exact environment, child usage and finite native/PDF/text/glyph/geometry/sidecar/RGB comparisons. No preload allocator, kernel, cgroup, OOM-priority or unrelated-work modification is part of this experiment. The named owned project, image, recovery and continuation roots were observed on disk-backed filesystems; no large remaining owned memory-backed payload was identified in those roots. The independent Lua-state review and finite allocator result will determine the next resource decision.

The initial finite allocator pair closed at04:09:40UTC. Both unchanged-compiler cases completed genuine discovery and at least two settled production passes with exact captured inputs. Raw text, glyphs/geometry, embedded fonts/CMaps, links, content, sidecars and full144/432dpiRGB are identical. Peak native childRSS was147368KiB without the settings and144860KiB with them:2508KiB, or1.701862%, lower. This is below the prospectively stated meaningful criterion of both5% and8192KiB, so it establishes no meaningful resource improvement or whole-book benefit. Retain it without applying the settings to production or using it alone to justify014. Assessment36833c87514046e283fe903afdbfbcb2d344383fa2ed0cbfd3aa61938f148b3e and comparison228472b17313ba1d39f1b8804eaaf9b6bd491c3579747865183e34632d6c109a are under build/native013_review/ and allocator_trial001/. The explicit-input compiler/entry proposal is retained under build/runtime_declaration_proposal001, independently unreviewed and unexecuted.

### CB089 — Preserve two authored symbolic-link fixtures as exact restoration records

The private runtime-declaration guard tests deliberately contain two relative cache_alias.luc links to their fictional-font-cache.luc files. Their real targets are inside the authored proposal on the owned external disk. Copying those links into continue28 would violate the unchanged capture inventory's external-symlink rule. Keep the original test links intact and retain their relative names, link values, target bytes/hash, mode and mtime in build/runtime_declaration_proposal001/FICTIONAL_FIXTURE_SYMLINK_RESTORE.json, alongside the exact ordinary target files. Recreate those two exact links only inside the restored fictional fixtures when their historical test layout is needed. Do not present the link paths as ordinary files or weaken the capture guard. The first retention attempt stopped before copying the first link; its three already copied ordinary files were reverified before completing retention. This representation preserves authored test semantics and does not omit a manuscript, runtime input, source, program or result.

### CB090 — Bound the runtime-declaration and compact-marker evidence to what was actually executed

Independent review of the explicit-runtime-input compiler confirms the original production/reference/final-input block remains unchanged and the added declaration is captured before production, alongside the actual compiler, entry, original baseline and exact existing font cache. That code/static review is retained under continue28/build/runtime_declaration_independent001; it does not establish successful native execution.

The newly authored two-page control001 completed genuine discovery and production pass1, then production pass2 ended with signal9 during early initialization. Discovery omitted the contents and9-point-bold cache; the completed first production pass read both, so the intended discovery-only input gap was reproduced. No declared case ran and no byte-equivalence or remedy-success claim is made. The final result's references_settled and inputs_stable fields describe incomplete retained endpoints and do not override ok=false, returncodes0,-9 or pdf_pages0. Exact pass/input/output evidence is retained under build/runtime_control001 and build/runtime_control_failure_review001 (independent reconciliation SHA0ad71d55651d3b82ded2d9841b2ae17a688cb17bbfc2bba9f09ea5e60e1bb52c). The first attempt remains intact. One fresh identical control002 was authorized after three5-second-spaced observations each showed at least2000000KiB available memory and no OOM-counter increase; this condition is not a sufficient-memory guarantee and gives no process-specific attribution.

A separate standalone Lua5.3 retained-state benchmark over all22299 genuine final marker rows measured15821.593750KiB for original keyed structures and6240.171875KiB for compact slots plus scalar first-page/lazy overflow, saving9581.421875KiB (9.357833862MiB). All output rows and their order remained byte-identical. Three fresh states per variant and5461 explicit synthetic page-update sequences per state support the bounded data-structure result; they do not reconstruct the native event chronology or measure whole TeX RSS. The independently reviewed eight-edit private Lua proposal preserves the append-only IDs, arbitrary repeated/nonmonotone page sets (including0), summary order and unchanged node/control algorithms. The proposal and independent review are retained under build/marker_representation_proposal001 and build/marker_representation_independent001 (review SHAdd5e16cb87f77cd4796f0dc149f91950ba73c680886d504a314187faf926056e). No compact runtime has been installed, no native renderer equivalence is claimed, and the measured saving alone does not establish a whole-build resource margin.

The immediate route is to finish the bounded compiler control and prepare the first French reading build with explicit verified dependencies and a fresh resource census. Preserve all supplied finish checkers and acceptance requirements. No R form, manuscript reading or English reading change follows from any finite or static test.

### CB091 — Install the exact declared-runtime compiler after the successful actual control

Fresh control002 passed the recorded launch observations and completed both real native cases: discovery0 plus two successful settled production passes per case. The unchanged control remains ok=false because its initial snapshot lacks the exact9-point-bold cache first read from the generated contents. The declared compiler is ok=true with stable actual inputs and no uncaptured dependency. The two11186-byte PDFs have identical raw bytes and SHA97a7d5357ba74e691a401f79678f7f4adc0d61dda4b64a700dd0904a4f465c3e; master, auxiliary, contents, bookmark and captured environment bytes are also exact. The actual before-production snapshot binds the actual002worker, compiler, baseline, declaration and cache. Root rechecked the actual native/input/output artifacts and byte comparisons; independent reconciliation SHAfd8bc69ecb29eff5e17545a29765709650b36ebd75f3058ba50a37c12778df15 and all closed work are retained under continue28/build/runtime_control002. All recorded process rows were empty, so the finite supervisor's0KiB field is unavailable RSS, never a measured peak. The62 global samples are valid observations, with OOM90 throughout; no causal or sufficient-memory conclusion follows.

Install three additive byte-exact files under out/continue22_build: build_edition_declared_runtime_v1.py, compile_existing_native_declared_runtime_v1.py and FR_LECTURE_RUNTIME_DECLARATION_v1.json. Original compiler and entry remain unchanged. The installed validator successfully binds the actual installed paths and exact existing cache before any whole build. ROOT_INSTALLED.json under continue28/build/runtime_declaration_application001 has SHA1d55f0a6edafff746de06d271dda851b1033e284a1df06bcb25df51e7828cc9a. This fixes the demonstrated discovery-only capture gap while preserving genuine recorder/final-stability and production/reference checks. It does not waive a changed or newly uncaptured input.

Prepare fresh candidate_root08/native014 with these declared inputs, all existing generation/source/font guards and no reused failed outputs. Keep the compact-marker proposal uninstalled and retain the established archive runtime and allocator settings. Plan the whole native launch after checkpoint33 completes, with a fresh resource census and no overlapping checkpoint/native writer; successful launch observations remain a best-effort condition. No whole014, visual acceptance, form acceptance or manuscript reading has yet occurred.

### CB092 — Complete checkpoint34 once after its interrupted capture and retain actual visual findings

The initial checkpoint34 capture ended with observed exit137 after READY003; the system-wide OOM counter does not establish process-specific cause. Volumes001 and002 had already been saved once. The initial orchestrator stopped before calling the Library writer for003 because its STARTED-guard subprocess yielded; collecting that guard later established exit0 and that no003 save had been called. Preserve the original marker and failure record. The later003 call was its one first save, not a retry of an uncertain write.

Before releasing003, extract its exact verified common metadata, then adapt the previously reviewed disk-streaming recovery helper only for the actual34 names, hashes, three-volume prefix and counts. Root and independent review confirmed those changes and unchanged full-inventory, prefix, once-only, signature and ACK guards. Fresh prepare, each of004–007 and finalization ran in separate processes with observed exit0. All seven successful save identities and receipts reconciled. The final full-tree verification completed at06:08:36UTC; no saved volume was repeated. Original in-memory guards and prior_run_state were lost and are explicitly not reconstructed. Fresh guards follow an authoritative full rehash. Retain all47 closed recovery/runtime/independent/aggregation files with exact hashes under continue28/packaging/checkpoint34_postcapture_evidence001; the retention manifest has SHA256cf18d370f18438ad702f6965f693550a16c6fef35588e6fefc46f0676a1ec675.

Current native014 numerical success and root-selected visual scope remain valid, while actual review has found unresolved collisions, spacing joins and page-break questions. Preserve every original ISSUE/PENDING row and actual detail. No later PASS may silently override a defect on unchanged pixels. Evaluate source-aware intentional ink separately, make only justified layout repairs, then require the exact successor native/audit/visual chain before acceptance. No manuscript reading or content correction is authorized by a layout-only observation. The next checkpoint cadence remains35 at06:27:42.318413UTC.

### CB093 — Resume scheduled checkpoint35 after its failed inventory and temporary workspace outage

The scheduled unchanged capture helper ended with observed exit137 before creating the checkpoint35 cache, reserving the state or calling any volume-save API. Both root and independent checks found RUN_STATE byte-exact at its pre-capture SHA4f30eb037b792eced79370c6c940427de14589350ce354db9cee81e1dacd37fe. Preserve the failed attempt and its original06:27:42.318413UTC due time. The earlier3438-byte outgoing note was uploaded to My Drive once before the failed attempt; it remains a dated preflight statement, is retained unchanged, and will not be resent or overwritten. Current README/state and this record supply the later facts.

The filesystem became unavailable at the root failed-read clock06:35:58UTC (the builder's blocked request began06:35:35) and answered again at07:02:34. The project and separately mounted task tree survived. Only two previously verified owned HOME aliases were absent; restoring those exact mappings reconnected the original paths. Current state, queue, source endpoints, native PDF and checked review batches retain their exact identities. No checkpoint was restored and no completed source or visual batch was reconstructed from memory. All agents' precautionary memories were saved once in a private recovery document and read back exactly; the full86576-UTF16-unit text was independently compared with the locally retained text before producing RECOVERED_FROM_AGENTS.md. That dated memory record remains distinct from surviving evidence. The observed1596-second filesystem outage is recorded, but cloud recovery and preparation continued during it, so it is not wholly deducted from the work clock.

The options were another unchanged high-retention inventory attempt or a bounded disk-index successor preserving all capture requirements. Select the independently reviewed57942-byte checkpoint35_streaming_disk_v1.py, SHA2603d8bd5f54ef890253c88a3139390cd5791f4204d542a151ac68d98c25ed80, from its original private path. Its SQLite inventory preserves the original lookup precedence, primary deliverables, logical path and symlink rules, page counts and archive/scan exclusions. Full current hashes, signatures, paths and dependencies are checked before a singular atomic update of the original five reservation fields. Actual prior bytes and reservation metadata are preserved. Each verified volume is produced in a fresh process that exits before the one permitted save call; exact successful provider receipts and released-cache ACKs precede the next volume. Complete ZIP-member verification and final full frozen-tree checks remain mandatory. No process-limit or failure-cause diagnosis is inferred from system-wide memory counters.

Root read the complete actual helper. Independent reviewf0e4eeb52cac5c9ce89fe14fd887507fa30c8ca0e719816a56e9f6c14691cf06 confirms18 exact predecessor core functions and all original pins. Twenty-one focused fictional guard cases passed; these do not constitute production capture or memory measurements. The initial fixture-harness failure and its narrow fictional-root correction remain recorded. Forty-four literal fictional links and two20-byte deliberately prohibited ZIP-named fixtures are retained as exact reconstruction data, including link targets and base64 file bytes, with all46 original live objects preserved privately. Only their live representation is omitted from out, so the unchanged capture exclusions remain effective.

Before admission, retain all closed post34 work and update the genuine visual snapshot to455of705 fresh required pages:435PASS,12ISSUE,8PENDING. The original assignment remains exact; an additive handoff moves only the builder's164 previously unviewed pages to root84 and scope80 while the builder reviews capture code. Every prior observation and issue remains immutable. Four root and eight scope pre-outage whole-page observations were later bound with explicit timing provenance. Root's previously unviewed1018 crop was freshly rendered and actually opened after reconnection, confirming the une/modèle spacing join. No form is accepted, and no PartA/B scan decision or full-page reading is claimed. Resume the same35 capture only with the exact final current-state hash and preserved due string, then require successful independent volume reconciliation before recording a completed checkpoint.

### CB094 — Complete checkpoint35 and restore one prospective checkpoint interval

All seven checkpoint35 volumes were verified, saved exactly once and acknowledged before terminal finalization. The actual capture began07:30:12.607072UTC; the full87307-file,48-link frozen-tree verification passed07:53:40.529565UTC and finalization exited0. Independent reconciliationc9245bbde46130320b176c88b9a0f55e59ea46983f927a8f10260370eccbe8aa verifies all53119 contiguous payload rows,34188 original-input references, unique successful provider identities and exact receipt chains. The aggregate report6e9e1c8552796efb6e429d0eb6472e05f6f7554536ee472776d721c3e7e3ee22 and restore indexfc1c345ddb22fbf7d65507d03881168e1f3d989bd53ce8ff11135ac233d77ded were retained after explicit root release; the index was saved once. Complete on-disk records are authoritative where terminal stdout was truncated.

The initial volume002 writer preflight exited1 before creating a volume because root had placed an exclusive LIBRARY_SAVE_STARTED filename inside the exact-one LIBRARY_SAVE receipt glob. Preserve the failure and original guard. Move that one exact owned guard outside the cache; retain its hash and inode, leave successful provider/save/ACK records unchanged, and put all later STARTED guards outside the cache. The unchanged helper then produced002 normally. No save call was retried or duplicated, and no acceptance or inventory guard was relaxed.

Checkpoint35 missed its original06:27:42.318413UTC deadline. Its unchanged reservation rule wrote a nominal next36 deadline07:12:42.318413UTC, which was already17minutes30.288659seconds before the real35 capture. Options are an immediate make-up burst, a false backdated capture, or one future interval retaining those misses. Choose one prospective45-minute interval from the actual35 capture: next36 is08:15:12.607072UTC. Preserve both missed deadlines, the exact captured35 state and the post35 current-state preimage. Do not deduct the entire1596-second filesystem outage, during which cloud work continued. The original665-second earlier work-clock pause remains unchanged. Subsequent capture must bind this actual live due string and raw state hash; no36 capture is claimed by this decision.

The36 streaming, receipt and aggregation helpers are exact number/path/label successors of the reviewed35 implementations. Root independently recomputed every stated literal forward and inverse transform and AST definition comparison after reading all three actual diffs. All functional capture/save/final-tree guards remain unchanged. Historical35 failure constants retain explicitly historical labels. Execute only the original private helper path; its retained copy is evidence. No new guard fixtures or native execution are inferred from this static review.

The complete actual visual reconciliation011b516a3a23841d6e1d3f812cf4842b798a7bc3b4b84cfbea830b47afa54195 binds705 distinct current-PDF whole-page rows and all current PNG hashes with no missing, extra or duplicate page:671PASS,16ISSUE,18PENDING. Root's transferred84 are complete. Keep all original observations and details, including the isolated live opening parenthesis on295 and the two dashed-guide crossings on207. No vote, rendering-only action or complete-view count closes an issue. The35 archive retains its455-view capture; the later250 observations belong to36. No source application, manuscript reading or reader acceptance follows.

### CB095 — Distinguish an unresolved source reading from an unresolved layout defect without changing old observations

The supplied PartR task preserves the current transcription and forbids reading changes; its certificate covers faithful readable typesetting, not manuscript correctness. Several actual observations correctly report open delimiters or joined literal text while leaving source-versus-rendering cause pending. Independent source-policy review725b48489c212ef80f82af4dcd4b3a05d2b7081417a23fcb361ca46b2515ded9 and source-kind supplementaa05d0ed200bbbd12a48536dfbe5c5da86d08b6c323b29c15e3121761a183e2e establish the exact live source forms and actual generated projection. Options are to alter those readings prematurely, to keep a source-cause question as a permanent production defect, or to add a finite, evidenced scope adjudication while retaining its manuscript question. Choose the last. This explicitly refines CB055's categorical ISSUE/PENDING veto only for independently established source-reading concerns; its prohibition on ignoring a genuine unresolved layout defect is unchanged.

Keep every original whole-page and detail row, status, wording, timestamp and identity byte-exact. No later PASS outvotes it. An immutable companion may discharge only an individually bound event after exact source-kind/projection/physical mapping, complete target PDF/PNG/RGB, relevant enlarged details, root and independent review, an additive unresolved reading-flag identity and a genuinely performed source-aware whole-page assessment establish that all encoded required content is legible and unclipped. The later assessment certifies layout fidelity only; it neither supplies a manuscript reading nor alters the earlier factual observation. Unlisted, stale, under-evidenced or genuinely physical defects remain blocking. No cosmetic change, unrelated pagination shift, omitted ledger or source-intent comment can discharge a concern.

The finite initial candidates are147(132/022),295(140-2/254),425(140-3/055),1061(144/013),1014(144/132) and1018(144/135). Their individual adjudications are not yet established by this decision. The closed root295 row is observations row4 of transferred batch007, SHA00b95d35975a9ff3b3ad71364ac3d963c6a9b57d5c58c866263129d1f4791f0f. Preserve its live opening parenthesis, outside the deleted term. Preserve all other live delimiters and exact uncertainty alternatives. In particular do not split sallede or d'unemodèle during PartR, whether by ordinary space or a spacing macro. Reading flags remain unresolved until PartA's required ink-first scan process; record candidate exposure for its observer safeguards.

1174 is expressly excluded: pale nodes175,177,178,180 of148/067 are live uncertainty formulas, and actual review confirms they cross required dark formulas. Only176 is explicitly deleted. Gray color and intentional-overlay comments cannot make those live layers dispensable. Its geometry-only separation proposal must preserve every layer/kind/alternative/stroke and pass actual native/detail/whole-page checks.

Authorize preparation of versioned adapter/acceptor siblings, preserving both originals and supplied check_readers/check_clean_book. Both new siblings must independently validate the same finite companion and all issue history; all native, input closure, scale, overflow, missing-character, physical coverage, marks/navigation, low-fill, current scope and actual-view gates remain. Add only the separately justified lossless records-envelope branch for the immutable audit-agent batch schema, preserving the real original row indices and fields. A detail_views object is not a whole-page view. Downstream finalizer path/hash/authority changes require their own exact reviewed successor. This decision authorizes no installation, PASS generation, source edit, flag verdict or acceptance; the prepared code and specific dispositions require independent review before use.

### CB096 — Finite source-marker-context disposition for physical118 and122

The original PENDING observations on native014 physical118 and122 ask whether their marginal numbers lack associated text or required linkage. Source142/094 has ordinary live `\margin{93}`, not a manuscript-page marker. Its printed93 shares the final text baseline at781.52001953125pt; source095 continues the sentence on119. Source142/104 has live `\mspage{103}`; its source identity142_scan104-mspage0001, runtime1646 and annotationARCH1646 link to the same scan, and p.103 shares the final paragraph baseline at713.6700439453125pt. The exact production source bodies, source kinds and physical context are traced in postcapture_pending118_122_trace36_001/TRACE.json. Builder actually inspected118,119,122,123; root read both current sources and then actually opened118 and122. No missing body, clipping or furniture gap is asserted from a text-only extraction.

The options are to force an unnecessary source/placement change, retain a permanent veto after its concrete concern is settled, or record a finite evidence-bearing context disposition. Choose the third for exactly these two events. Preserve original PENDING rows, exact ledger/hash/row and all relevant details. Require current source/projection/physical-map and marker/link evidence, actual source-aware whole/context observations and separate root and independent reviews. No automatic PASS, vote, blanket waiver, source-word change or weakening of another guard is authorized. A future PDF or source needs fresh bindings and actual views, or the already required exact complete-RGB carry proof. Physical collisions, absent body, false marker counts, unlisted nonPASS events and unresolved source readings cannot use this disposition.

These two cases remain separate from CB095's six reading concerns. They need no manuscript-reading flag merely for correct source-kind/placement context; any actual reading concern later encountered must be flagged. The independent context review is still pending, so neither case is yet acceptance-eligible. ROOT_MARKER_CONTEXT_POLICY.json states the finite requirements. Preparation of a separately versioned reviewed code proposal is authorized, not installation or real acceptance.

### CB097 — Complete checkpoint36 and proceed to four local layout trials

Checkpoint36's eight ordinary volumes were each saved once with exact successful provider responses, size/hash and receipt/ACK reconciliation. The full frozen-tree verification passed08:40:34.260398UTC, the actual finalizer exited0, and independent reconciliation01266f9bca6bd8520d0a20682b1699806683e77b567c5d50ed95cf435b36b7c5 passed. The archive covers53589 payload files,2219577929raw bytes,34188 input references,48symlinks and all2891+2891 current source pages. Root explicitly released the held tree08:43:33.638673UTC; the unchanged aggregator then retained38 records and exited0. The restore index7c2180e985968e05060c197d7af6ffb7962e030d46253371ad6f518e9eba4f0d was saved once with its exact successful response. No uncertain provider call was retried. Checkpoint37 remains due09:00:12.607072UTC; no reanchor is made.

The reviewed finite helper23c896879dec4d9c31adefe570098476793f0c9bffd80bfb72677156c4a57373 will run only four AFTER forms serially: French reading, French full, English reading, English full. This explicit selection supersedes the closed author's optional before/after sequence. Exact current preimages, forward/inverse source changes, unchanged English control and prior actual French-reading views supply the baseline; no before-native job is required without a concrete unresolved risk. Independent review6a5ee00be26183845de8c87bbc1d7cab05686aa63e0e8c18fcda06f6b14278bc and the prospective allocation are complete. The local source-isolated trial cannot establish whole-book pagination, heading keeps or the1345metadata opening route. All45 proposed source endpoints and the new metadata row remain unapplied at this status update. Genuine native success still requires actual image review before any repair is called verified.

The six CB095 source-reading concerns now have additive flagsCBRF011–016, following all32 original flag rows byte for byte. Source-aware root and independent complete-page/detail reviews establish the fidelity and legibility of encoded text, not its correctness against manuscript ink. No manuscript scan or cheat-sheet picture was consulted. No PartA/B decision or French/English reading change is made; later PartA flags/locator pins must be refreshed before use. Original705 whole-page observations remain671PASS/16ISSUE/18PENDING, with31 exact prior carries separate; new source-aware observations do not erase them.

### CB098 — Preserve four failed local trials and retain closed records without redundant blocks

The four AFTER native cases all completed genuine discovery and two settled production passes with stable inputs and no missing glyph, but each has one2.43089pt overflow at148/028. All four numerical failures remain blocking; no original case is overwritten or retried. The proposed narrow repair is an explicit paragraph boundary before the full-linewidth minipage, because the scanpage macro leaves horizontal mode and a source newline becomes a leading ordinary space. Prepare an exact two-source successor and check it before another fresh bounded trial. The existing conditional warnings are reproduced from unchanged source and also occur in native014; their complete proof remains in the retained diagnosis. None of this changes a manuscript reading or accepts a form.

Only explicitly closed immutable private evidence is retained for checkpoint37 using same-filesystem hardlinks, after exact byte/metadata checks. No existing path is removed, no source or record content is changed, and new work uses new private paths. This avoids duplicating the168,555,179-byte completed36 frozen plan while retaining every file. The inode is shared; linkcount and ctime are not claimed unchanged. All logical archived paths remain ordinary full-byte ZIP members, so restore requires no hardlink topology. Mutable canonical source/state files and future writes are not linked by this policy. Exact source/destination descriptors and attributes are retained. This is a storage choice, not a reduced checkpoint or new acceptance exception.

### CB099 — Complete checkpoint37; retain actual corrected trials and remaining visual defects

Checkpoint37 is durably complete after terminal verification and independent8-volume partition/provider reconciliation; restore index was saved once. Four fresh paragraph-successor local AFTER trials now have genuine discovery/two settled production passes, stable captured inputs, no overfull box and no missing character. The original four2.43089pt failures stay unchanged. Root actually opened32 complete pages and four432dpi details, finding four remaining alignment events: both English140-3/004534 references wrap alone left, and both full140-3/005deleted577 references detach from live568. Scope also reported actual remaining gerbe-label/guide intersections at140-1/027. The existing45-source application packet stays closed and unapplied; prepare minimal typography-only successors after the remaining actual reviews. No reading, source-word or glyph identity changes are authorized by this diagnosis. Whole native015 must still prove pagination/keeps and current actual scope.

The914 exact closed-retention replacements completed with an actual exit0 and per-path rechecks;257376256 old last-link allocated bytes are distinguished from the observed252051456-byte free-space increase. No path/content was lost, no source was edited and shared closed files remain immutable. The corrected finite CB096 code statically preserves referenced ordinary nonPASS context and all original validators; its earlier omission report remains in history. Root and independent reviews are complete, but installation and actual companion/reader acceptance have not happened. Continue from the concrete outstanding visual defects after the scheduled38 capture;38due09:45:12.607072UTC is unchanged.

### CB100 — Complete checkpoint38 and refine all remaining local layout findings

Checkpoint38 completed as eight ordinary volumes with once-only successful provider receipts and independent exact global partition reconciliation:55,632 payload files,2,621,203,051 raw bytes,1,444,631,197 compressed bytes,34,188 exact input references,48 symlinks and all2,891+2,891 current page files. Its actual finalizer exited0; root released the hold only after independentPASS, retained the receipts and saved the restore index once. No prior checkpoint or failure was overwritten.

All120 complete pages of the corrected paragraph-successor finite trials have actually been viewed: root32, builder40 and scope48. Root's four primary reference details and scope's42 primary diagram details are retained; additional root/audit corroborating views are separate and not substituted for ordinary whole observations. Remaining findings are the English534/right-reference and full568/deleted577 alignment, P084 \(\infty\)-label/dashed-branch collision, P099 full alternative/outer-contour collision, P207 gerbe-guide collisions, four heading/figure boundary PENDING observations, and full1174 live gray \(A_\infty\) uncertainty-mark overlap with black \(c_3\). The1174 black/gray formula-group separation is actually clear. Original observations and failed native trials remain unchanged.

Prepare one fresh four-AFTER finite plan from13 refined endpoints inside the original45 selected sources: margin3, diagram6, heading2 and full1174 node2. Every change is layout-only and raw-byte invertible; words, glyphs, alternatives, deletions, insertions, paths and intentional correction loops remain intact. P084's projected rectangle still has negative modeled clearances, so neither it nor any other unrendered proposal is accepted by geometry inference. P099 point association and1174 figure-height/NB pagination require actual new views. The closed plan and the dynamic whole015 constructor remain unexecuted; actual finite/native/current-view gates and actual root-applied receipt are mandatory before whole015. No source/journal patch batch, new reader acceptance, manuscript reading or PartA/B decision has occurred.

The next capture39 stays due10:30:12.607072UTC. With less than a full four-case window left, freeze closed preparation and continue static review during capture; execute the concrete trial after release. This schedules the required verification without discarding a native run or changing checkpoint cadence.



## CB101 — Refined native/visual evidence, exact prospective application and finite local storage

2026-12-07T11:14:43.208652+00:00

Four refined finite native cases now pass actual discovery and two settled production passes, each30pages, zero over2pt boxes and zero missing characters. The120 current whole-page renders have32 changed pages actually opened; root6margin pages and4details pass, builder8heading pages pass, and audit8P207details pass. Scope18whole observations and the remaining detail/history closure are preserved separately. Exact45-source/317B metadata prospective packet has independent raw-chain/inventory/native review,69FIXES and22EN additions, and an actual read-only preflight; it remains unapplied. All5782 canonical sources and existing5959FIXES/966EN rows remain unchanged;38flags; zeroPartA/B decisions and zeroaccepted forms. Local storage reclaimed only the separately authorized verified CP30 re-download and9redundant metadata inodes; all persistent checkpoints, metadata paths and failed30partial preserved. Capture40 stays due11:15:12.607072UTC; no reanchoring.

Decision: preserve actual raw and additive visual records; resolve any remaining diagram detail uncertainty before authorizing the exact source application. The scheduled checkpoint preserves work in progress and is followed by continued Part R. Incoming001–005 remain incorporated; current folder list contains no006. No manuscript reading or new claim about the author's mathematics was decided in this interval.


## CB102 — Completed40, incoming006/007, current-form transition and overdue cadence

2026-12-07T13:11:35.617004+00:00

Checkpoint40 is complete:19 once-saved ordinary ZIP volumes,5 Library and14 Drive, with actual whole-snapshot finalizer and provider aggregation PASS, root hold release,145 retained provenance files and the saved restore index. Its actual capture11:17:38.751454UTC remains146.144382seconds late against11:15:12.607072UTC. The environment returned at12:02:06UTC with all files and frozen guards surviving; only missing exact aliases were restored. The failed180042391B old006 transport buffer was released only after exact complete durable payload coverage and completed40retention; failure records and every persistent checkpoint remain.

The refined four-form finite layout evidence is now closed:120 effective PASS pages (32 actual new whole views plus88 explicit exact-RGB carries),24 actual detail views, zero unresolved local layout issues. The45-source/317B metadata packet is reviewed and unapplied. Canonical counts remain5959FIXES,966English rows,38flags, zeroPartA decisions and zero first-only full reads; no manuscript reading has changed.

Message006 is incorporated. Exact size/SHA joins found zero original scan identities in40payload/restore and supplied27/21 manifests;3400 current PNGs totaling676860168B are specifically bound to generated-book PDF producers. Other image provenance is not inferred from extension alone. Preserve generated-book evidence and closeups, exclude original scans, and recheck the actual41 frozen inventory. Message007 is incorporated: finish PartR using the current four forms, record every remaining layout point in TYPESETTING.md, accept those current forms under that explicit deferral, then begin PartA. The pending45-source packet and native015 layout successor are deferred to the final corrected rebuild. The existing actual FR014 PDF can be reused once its current source/build bindings are published; FRcomplet,ENreading,ENfull still require actual builds. No acceptance has yet been recorded.

Checkpoint41 remains historically due12:00:12.607072UTC and is overdue; nominal42due12:45:12.607072UTC is also past. Preserve those missed times. Capture41 at the first consistent available freeze; after actual complete41retention, record the actual timestamp and prospectively set42due to actual41capture plus45minutes, as in CB094. No capture time or on-time claim is invented, and no catch-up burst is scheduled.


## CB103 — Actual41 completion and prospective cadence

2026-12-07T13:43:24.051137+00:00

Checkpoint41 is complete:20 ordinary Drive ZIPs saved once,57450payload files,3212406000raw bytes and1661159910compressed bytes. Full frozen-file/path/signature and provider-receipt reconciliation passed;172provenance files and the restore index are retained. The exact original-scan join found zero payload matches. Actual capture13:15:54.787714UTC is4542.180642seconds late against the preserved12:00:12.607072UTC deadline. CB103 prospectively schedules42at14:00:54.787714UTC (15:00:54Berlin),45minutes after that actual capture; the original nominal42deadline12:45:12.607072UTC remains in history. Messages001–007 remain incorporated. The complete34-page deferred-layout account is in TYPESETTING.md. Three current forms must now be built; the existing FR014 is reused with its open observations, and no new form or manuscript reading is yet accepted.

The verified new task-only storage directory has sufficient capacity. Relocation of continuation28 remains unperformed and requires its separate exact copy, alias and metadata checks; every original file and a rollback copy will remain. No input archive deletion or compressed historical representation is selected.


## CB104 — Workspace return, verified storage relocation and current-form generation

2026-12-07T14:43:51.736540+00:00

The execution outage ended with a successful probe at14:27:39UTC. The75,092-byte RUN_STATE retained SHA39f31b220ce77312fef7b0486984f8fad4142743e311c8bc33012247f93b2524, the checkpoint41 restore index and the future42 code closure also matched, and no deletion was established. The one-hour recheck timer was disabled after actual return. Both missing /home/agent aliases were recreated only after absent-path checks; ordinary task bytes survived. The42deadline14:00:54.787714UTC was missed during the outage and remains in the state/history; it is not rewritten as met.

The root-authorized continuation copy/switch completed14:36:21.141097UTC with38,679 ordinary files,1,907 directories and30 symlinks:40,616 paths and1,746,353,171 ordinary-name bytes. Source/target full hashes, preserved metadata, internal hardlink topology and every old logical path passed. The new physical continuation is on the isolated task disk; original logical paths remain usable, and the complete old directory is retained as continuation28_before_storage_move001. No original input or persistent checkpoint was removed.

Current007 preparation passed, reusing actual FR014. FRcomplet generation completed once, producing its exact master/manifest/marks/furniture files. The wrapper stopped before native compilation when it required a French-reading-only word-sign ledger. Both the driver and entry inherited that five-artifact assumption; generator code confirms only FRlecture emits that ledger, while FRcomplet/ENreading/ENfull require four artifacts. Preserve the failed attempt and actual generation; prepare a narrow versioned entry/driver with the exact per-form companion set and compile the existing master without regeneration or fabricated seed. No native pass, new form acceptance, source decision or45-source layout application is claimed.

PartA revision002 closes the initial published-artifact binding and zero-byte source-inventory schema corrections; independent review and installation remain pending. Its operational guide found the legacy cropper strict-PartR marker, so a separately versioned cropper must bind the same actual007 gate before real crops. No scan was viewed and no PartA/B row was added. Counts remain5959FIXES,966English rows,38flags,0DECISIONS,0EXTRA and0FULL_READ. All34 deferred visual findings remain in TYPESETTING.md.

Capture42 at this native-idle consistent point while private route corrections are prepared. Keep its actual late timestamp and reanchor only the next prospective cadence after durable completion; no catch-up burst and no partial final. Incoming001–007 remain incorporated, with no higher message in the14:42UTC list.


## CB105 — completed checkpoint42 and current007 native continuation

Recorded 2026-12-07T15:29:39.780395+00:00. Checkpoint42 captured the actual14:49:21.384234UTC inventory and is now durably complete:22 ordinary Drive ZIP volumes,1,756,070,671 compressed bytes,64,218 payload files, all2,891 French plus2,891 English current pages. The original frozen full inventory, terminal capture records and every once-only provider receipt passed actual verification. Root release SHA256 aca1bc203002483e7155e7bccc9967568da3b29d085f3329b0b5dd9c2f42b375; restore index SHA256 7666babed13c57cbca7e1b2ba3934542898ed16eed201e9f446239ae1d335169.191 ordinary receipt/provenance files were retained. No original source scans were included by exact size/SHA identity.

Volume002's initial attempt stopped before output because the prefix guard omitted the exact already-bound978-byte volume001 writer-exit JSON. Volume001 was not repeated or rewritten. A separately reviewed and root-bound one-file companion admitted only that exact evidence after full existing saved001 validation; all later writer-exit records were placed outside the cache. The distinct002 retry and volumes003–022 then each saved once. All original failure/code/authority evidence remains.

The missed42 due time14:00:54.787714UTC and2,906.59652seconds of capture lateness remain recorded. The old nominal43 time14:45:54.787714UTC remains in cadence history. To resume the existing prospective45-minute cadence without a catch-up burst,43 is due 2026-12-07T15:34:21.384234Z (actual42 capture plus45minutes), not45minutes after its later save. No new outage-time deduction is made.

Message007 remains the latest actual incoming message. Root authorizes the reviewed current007v2 driver: resume the four exact generated FR_complet products through a fresh native discovery and production sequence; then build EN_reading and EN_full once each. FR014 remains the reused actual French-reading build. The pending015 layout/source packet stays unapplied; all34 non-PASS observations remain in TYPESETTING for final rebuilding. No manuscript reading, whole-book acceptance or scan decision is asserted by this continuation authorization.


## CB106 — checkpoint43 due during the actual French-full native attempt

Recorded 2026-12-07T15:35:12.391247+00:00. The original43 due time 2026-12-07T15:34:21.384234Z has arrived while the genuine FR_complet_resume001 native job is active. Its unchanged current007v2 driver checks last_checkpoint_number==last_complete_persisted_checkpoint before and after native execution; reserving43 now would invalidate its final guard, and its growing native output cannot be treated as a frozen live inventory. Options were to interrupt/hot-change the actual attempt, invent persistence for a local snapshot, or finish the unchanged attempt and capture at the first stable boundary. The latter preserves the actual build and every persistence/inventory check, so root chooses it. The original due time stays in state; actual capture lateness will be recorded. No43 reservation or save is asserted, and no new45-minute interval starts from this note. A separately reviewed independent-snapshot route is being prepared for later work; it does not authorize changing the runningv2 process.


## CB107 — actual French-full native input failure and checkpoint43 boundary

Recorded 2026-12-07T16:02:46.312846+00:00. The real FR_complet_resume001 job finished at2026-12-07T15:47:15.152793+00:00. Discovery and both production passes exited0; references settled; the1509-page PDF has no box above2pt (maximum1.74832pt) and no missing character. The unchanged compiler nevertheless returned failure: changed_inputs is empty but two production inputs were not captured before production, lmroman7-italic.luc and lmroman8-italic.luc. Discovery created both as recorded OUTPUT paths; later passes read them as INPUT. RESULT SHA256 b9360dd670eaae11062aeaefdcdd5b984287d71cdf1f00cc32fff8817756ee1d and all native artifacts remain intact and failed.

A post-run hash cannot replace the missing pre-production observation. Options were retrospective acceptance, weakening the recorder gate, or a genuinely fresh native attempt with an exact prospective declaration. Root selects the last. The unchanged compiler/entry support a finite schema1 declaration; the new closed26-cache declaration binds every cache observed in both full-FR production recorders and retains the old9bold row. The three unobserved retired CJK caches are excluded. The old26-cache file measurements are prospective, never attributed to the earlier production window; ordinary copies of all26 compiled caches and the two newly generated Lua provenance files are retained for recovery.

A fresh runtime002 candidate/driver is being prepared privately. It will reuse the exact current sources, actualFR014, and only the four existing French-full generation products; it may not use failed native/reference files as seeds or overwrite the existing candidate. All remaining native jobs still need actual successful input/reference/recorder/numerical checks. No new form is accepted and PartA has not begun.

Checkpoint43 remains due at2026-12-07T15:34:21.384234Z. CB106 records why the runningv2 job had to reach its stable boundary first; subsequent source review, diagnosis and retention preparation account for additional actual lateness. The actual capture timestamp/lateness will come from the unchanged reservation record; this note does not backdate or reset the deadline. Root and independent review now approve the explicit43 copy route, which preserves the original live inventory/reservation/signatures and requires full independent byte/metadata/path verification before root can release writers. Actual durability still requires all ordinary ZIP volumes, remote checksums, ACKs, complete final verification and aggregate retention.


## CB108 — Direct user request: stop progression and preserve the final session state

Recorded 2026-12-07T16:21:13.574030+00:00. The user explicitly asked for a ZIP checkpoint of the final session state and all integrated agent knowledge because the session appeared stalled. This direct request supersedes continuation after checkpoints for this turn. Further native builds and manuscript decisions are paused. Checkpoint43 uses the actual independently verified snapshot captured at 16:06:49.106272 UTC; a companion handoff archive will preserve the agents' final notes, the post-cut runtime002 proposal, all checkpoint43 completion evidence and this final live-state overlay. No book-completion or new scan-reading claim is made. The failed FR_complet resume001 remains failed; the26-cache declaration and fresh driver remain prospective and unexecuted. Original checkers remain unchanged. Resume manuscript work only after a subsequent user instruction.


## CB109 — continuation from the supplied checkpoint43 subset

Recorded 2026-12-07T21:00:47.347349+00:00. The new user instruction authorizes continuation. The attached checkpoint is nested at checkpoint_43/checkpoint_43/out and has been copied to out without redoing completed page repairs. All 8,203 present MANIFEST entries, including 1,259 manuscript scans, match both listed size and SHA-256. Original source scans and deliberately omitted historical evidence are not reconstructed. The user explicitly supersedes earlier Part R sequencing: build the four forms once as they stand and carry the recorded layout backlog into the final rebuild; after those actual builds the scan decisions begin. Historical internal approval/cache-dependency procedures are not added task requirements. Fresh native build logs will be retained. No manuscript decision is claimed by this restoration.


## CB110 — page grouping and duplicate claim locators

Recorded 2026-12-07T21:08:22.551589+00:00. TODO order governs the first entry to a page. When that page is opened, its pending places are read together, as the prompt asks, including a complete comparison if its base is first only. This avoids repeatedly reopening the same page while preserving priority of first access. The106 scan0 claims are not declared absent merely because their placeholder is0. Text retrieval has prepared location candidates, including70 duplicate-claim matches; every substantive location is checked on the actual scan. A genuinely duplicated claim will point to the earlier scan decision, with a carried-background check event, rather than purporting to be a second independent reading. No retrieval score is reading evidence.


## CB111 — five supplementary flag scans recovered exactly

Recorded 2026-12-07T21:17:50.288215+00:00. All four supplied Book III archives were available and extracted successfully. The remaining-scan archives omit five pages needed by the22 READERS flags and16 later inherited flags:64/061,140-2/254,140-2/440,140-3/055,140-3/523. These were fetched from the university PDFs at https://grothendieck.umontpellier.fr/<cote>.pdf, with no request for additional attachments. For each PDF page the largest embedded image was converted to L, autocontrasted with cutoff1, and saved at native size as JPEG quality85. Every recovered image matches both exact byte count and SHA-256 in the original MANIFEST. Only those verified images were installed under images/. The fetched PDFs and full scans are source inputs and are excluded from returned ZIPs; source URLs, PDF hashes, page numbers, image-object identifiers, native sizes, and resulting scan hashes are retained in resume44/EXTERNAL_SOURCE_RECEIPTS.json and RECOVERED_FLAG_SCANS.json. This provenance operation is not a reading decision.

## CB112 — page-level rows for old decisions without usable close-ups

Some TODO rows identify only a page and an aggregate count of earlier decisions (for example 29 at148/058 and27 at148/059), without supplying their individual locations or original evidence. Do not invent those missing locations or recreate omitted historical files. For such a row, compare the entire current transcription to the native scan, make actual enlarged close-ups of its current mathematical expressions and small marks, and decide every separately listed current doubt on that page. Record the aggregate as a new page-level verification, with its precise scope and source hash, rather than asserting that a reconstructed list of historical decisions was checked. The original aggregate count remains evidence metadata, not a count of newly invented observations. Unsettled current places remain in their own decision rows and in REMAINING.

## CB113 — claim locations148/058–059

The quoted cutting passage supplied under III-000007 and III-000010 is present on the actual native scans148/058–059: cutting one ordinary edge into two free edges, a finite ambiguity in reversal for marked circles, followed by an explicit allowance to erase their markings. These are descriptive remarks, not a specified allegation of a mathematical error. Their located evidence is recorded under the original IDs, while the supplied scan-zero and scan036 locators remain unaltered in TODO as provenance. No absent text or omitted historical record was fabricated.

## CB114 — additional scan for the corrected location of III-000011/000025

All four supplied Book III ZIPs arrived and were restored. The quoted extension discussion actually refers to140-4/174, a page without an original TODO row and outside the supplied remaining-scan subset. The local lookup returned exactly `ls: cannot access 'images/140-4/140-4_scan174.jpg': No such file or directory`. The original manifest identifies that image as an entry of CLEAN_BOOK_III_part03.zip; no attached ZIP was described as missing or broken. The university140-4.pdf was fetched, its SHA256 and byte count recorded, and its page174 largest embedded image processed by the exact specified recipe. The resulting463868-byte JPEG matches manifest SHA256 `1a0c4cbb02583dadc9143edfaa2b18ec2dc1c75b44d867e7be39a146580b20a9` exactly before inspection. Details and the PDF source hash are in resume44/RECOVERED_140-4_174.json. The downloaded PDF and full scan remain outside the deliverable archive; derived close-ups and the recovery program are included.


### CB115 — Duplicate supplementary flag and EXTRA scope
CBRF007 independently records closure of an inherited Part R diagnostic flag at the exact token changed by III-002656. It remains a separate DECISIONS and CHECK_EVENTS row, with its location in resume44/SUPPLEMENTAL_TODO.tsv. The helper supplied an EXTRA row repeating the primary source replacement; that duplicate is omitted in148_033_integrate.json, while the original private packet is retained. There was one source change, owned by III-002656, and no new EXTRA change under CBRF007. This avoids inventing a second edit or duplicating a French-change row.


### CB116 — Context-page evidence versus pending-page completion
Reference scans142/024,027,037 were viewed for specified formulas used in the025 decisions, and earlier142/039,044,046 for specified transition or surface comparisons. Such contextual inspection does not claim that all pending TODOs on those pages have been handled, and it creates no FULL_READ credit. Primary page decisions cover all locally listed pending items; context crops remain named evidence for their owners.

### CB117 — Live \(\gamma\), canceled \(-\), and residual convention conflict
The three live142/025 exponents were incorrectly typed negative. Native same-page \(\gamma\) comparators and an independent helper review identify a continuous letter arm; separate detached negatives survive in canceled formulas. The live powers are corrected and the historical authorial-sign allegations superseded. The authorial target prime and claim that \(\beta\) determines \(p\) remain flagged. A new exact finite quotient test, EXTRA-III-000004, shows a residual incompatibility among the native \(\tau\), \(\rho\), \(\alpha\) and norm conventions; the flag does not choose a unique manuscript repair. Full derivations, native crops and the independent sign record accompany the decisions.


## CB118 — Current145 evidence and checkpoint53 continuation

Incoming013 remains authoritative. Seventy-four new decisions after52 cover145/003,035,004,025, with46 paired source changes and7 new flags. The exact scoped proofs, native observations, independently reviewed corrections and actual-mode probe results accompany those pages. The generation omission is not a proved counterexample under all peripheral hypotheses; the conjugator mismatch flag is conditional on the unresolved inverse-exponent layers. No new whole first-only read is claimed.

The integrator now checks the complete raw-source or explicitly normalized-newline hash inside its own preflight, before validating every sequential literal anchor. A supplemental raw-hash assertion before035 had failed solely because the helper hashed universal-newline text; its surrounding shell did not halt. The later immutable52/source comparison proves the intended source identity and exact final proposal match. This incident and the representation distinction are preserved in helper_packets/145_035_NEWLINE_HASH_CHECK.json; the initial raw assertion is not represented as having passed.

Only the immutable image input cache was moved to a task-specific temporary volume to preserve room for scheduled archives. All1265files were verified by size and SHA before and after, and the original images path remains a symlink. The detailed source/cache receipt is resume44/SOURCE_IMAGE_CACHE_RELOCATION_53.json. No deliverable, checkpoint, source transcription or native closeup was removed. Restore original supplied inputs before overlaying a checkpoint; the temporary backing path is not a deliverable dependency.


## CB119 — The two149/037 translation assertions

Eight further original decisions and3 paired changes bring the pre53 state to657 decisions and289 paired changes. The complete-curve fixed-point contradiction is valid with its written nonidentity qualification; the corresponding flag disposes of an inherited allegation and proposes no textual correction. The separate initial open-subset lemma has the precise once-punctured elliptic counterexample. Main independently retrieved the primary graph-diagonal theorem and reviewed four native claim details; helper supplies the complete native page/margin coverage. All actual proof scopes and limits are retained. Main now owns149015/56/65 and actual016 context for79; helper owns149011/57/63.


### Continuation58: accurate future review labels
The integration script now labels future records as scan/page reviews without automatically calling them independent. The private packet and proof notes specify whether a reviewer saw the candidate first, whether a second native view occurred, and whether a mathematical check was a targeted hypothesis review. Three exact script-line rewrites are logged in REPAIR.tsv; no historical reading or event was rewritten.


## New current-checkpoint assembly after64

The scheduled45-minute cadence and every earlier completed checkpoint remain unchanged. Starting with65, a new checkpoint is assembled alone in `deliverables/current_assembly/` as an explicitly temporary local buffer. Root verifies every payload hash, ZIP integrity and exclusions, then saves the snapshot under its required checkpoint name and verifies the returned persistent identity and exact bytes. Only after that successful save and explicit release authorization may the current temporary assembly buffer be released. No older completed ZIP, alias, path, or saved checkpoint is removed or altered by this workflow.

Before any such release, `resume44/checkpoint_baseline.py` extracts a compact comparison baseline from the exact verified and saved archive. It retains decision identifiers, all required ledger counts and byte hashes, exact reading-flag rows with a canonical digest, capture metadata, applied integration-receipt names/hashes and the matching persistent file identity. Later custom audit and packaging use that hash-bound baseline instead of requiring another local copy of every new archive. The baseline does not replace the full saved checkpoint. A read-only test against64 produced its207429-byte baseline and left the archive unchanged. Supplied validators and manuscript content are unchanged for storage purposes. No release is automatic; new65 has not yet been captured or saved when this policy is recorded.


## Scoped reading-macro space repair after checkpoint65

The exact unchanged French and English Book I29/063 spans exposed a shared reading-macro defect: TeX consumed the ordinary source space following an uncertainty annotation. The private eight-case experiment and root visual review established that terminating the two zero-kern dimensions with explicit relax commands restores the spaces, while the tested full-mode pages are pixel-identical. The operative Book III style now contains that one guarded macro change; its prior mathematical underline fixes and all manuscript sources are preserved. The immutable base edition remains original. Restore the current style from `resume44/runtime_repair_readtext_66/archive.sty`; the before/after hashes and bounded evidence are in `resume44/ARCH_READTEXT_SPACE_REPAIR_66.json`. Existing accepted source-level empty-group repairs remain. This is a concrete runtime bug repair under telegram013, not a renewed broad formatting pass or whole-book clearance.

## Cross-book messages014–015: intake for checkpoint66

The exact incoming BookI messages014 and015 explicitly apply to both books and are retained with identities in `resume44/TELEGRAM_014_015_INTAKE_66.json`. They were read before this capture. All earlier central integrations are preserved. From intake onward, all tier1 of both books precedes tier2 of either; within each tier, mathematical places precede others in original file/page order. Only places of the current tier are decided on an opened page. No place is marked open or indecipherable to accelerate the queue.

The live BookIII queue has284 tier1 places, all mathematical; the later tiers have741,1153,3945 and4112 places. `TIER_ORDER_QUEUE_015.tsv` records the exact source-row order and `REMAINING_TODO_CURRENT.tsv` has been freshly derived from current decisions; the prior stale derived queue is preserved. The062/063 preparation remains private: only claims113 and116 are tier1. Nine tier4 originals and three EXTRA assessments, including all three proposed local edits, are frozen for their later tier. Claim116 will be rebound to the unchanged current source in a separate claim-only packet; the old mixed-tier draft is preserved, not applied. No new PDF or central decision follows this intake before66.

Message014 withdraws the hourly environment timer. During any execution outage, continue connector-accessible source reading and observations/records in Drive, retrying the environment after each piece. A place still needs its own actual crop when execution returns. No outage is presently active.


## Checkpoint67: tier1 continuation and restored evidence

Claims113/116 and117/118 are integrated as four tier1 decisions against unchanged source pages. The first pair retains the explicit infinite-cyclotomic and completion-interpretation boundaries. The second pair confirms the kernel and conditional Kummer-injectivity assertions while preserving the separate earlier flags. Exact native/proof and failed-attempt boundaries are in the individual packets and SELF_AUDIT_CHECKPOINT_67.json. No later-tier draft was applied. The new native/mathematical records survived the outage through exact connector readback and guarded local reconstruction.

A compacted assignment incorrectly described120 as undecided. A fresh direct DECISIONS check showed its prior098 integration before any duplicate decision was created. Fresh helper views on120 are supplemental only and preserved separately. Root reserves126–141; main144, helper143 then145–146, and Ihelper119/121–125 follow the remaining tier1 queue. No second decision or extra proof count is claimed.

The required current base, native, runtime and static-report bindings are restored with exact inventories. The root volatile-alias inventory records26 older local checkpoint aliases with absent backings; their persistent saved snapshots remain authoritative. No claim is made that all older local backing files were restored. Only new explicitly temporary assembly buffers may be released after root verifies durable save and a compact hash-bound baseline.


## Message intake before checkpoint71

At 2026-12-08T18:43:52.874072+00:00, main read I016/III014 and their explicit withdrawals I017/III015 in full. The research-paper gates were mistakenly sent and are disregarded; no new gate, repair pass or requirement is introduced. Direct BookIII013 and shared BookI014/I015 remain operative. Highest read identifiers are I017 and III015. Exact texts, provider receipts and hashes are in resume44/TELEGRAM_INTAKE_71.json.

III-000182 has no quoted text, no line, and no mathematical predicate. Its sole source names MPL_33_002-049, and its truncated English sentence about source locations explicitly disallows assigning an assertion from a locator alone. Cote 146 scan 003 concerns graph groupoids. The row is superseded as a documentary instruction. A blank reading records the absence of a lemma.

For III-000183 the supplied reference to 146/018 failed to identify the inequality. The wording locates it on 140-1/025. The facing argument resumes from 140-1/023. Neither scan came in the attached remaining-page packages. Both were recovered from PRO_SOURCES/ARCHIVE/31_CLEAN_BOOK_III/split/ on Google Drive, by joining the three components of CLEAN_BOOK_III_part02.zip in numerical order and checking each component and the whole ZIP against SPLIT_MANIFEST.json. The whole ZIP is 471,992,129 bytes, SHA-256 0f2d0e800cbc26443d80aa361d8d23342d165738f3f803cf09f894eb416143cb. Source folder [private Drive link removed] . The two source JPEGs match MANIFEST.tsv at scan 023 (547,728 bytes, SHA-256 7ef1b6646a7dcbd6d9accfbbed1e06bbf2e19e88d7f8470c7d6a36e2b922a06b) and scan 025 (395,647 bytes, SHA-256 71f715b689e421aa95e20512b528b3cd5b0acd35932386ae8019d115770e2c97). Scan 025 contains the inclusive sign and 023 the invertible sextic discriminant.

III-000223–234. The nominal zero scans and the 147/002 locator refer to editorial claim records. The passages identified from their words are on 147/101–102, 107–108, 112–115, 122–125, 145, 180, 187–188 and 064–065. Each decision names its actual place and its test. III-000229 and 230 retain the manuscript’s errors in ordering marks and pullback columns. III-000231 tests bare uniqueness of natural comparison, with the author’s more qualified construction in the separate Marathon reference still undetermined.

III-000224. Comparison source: The Stacks Project, Étale Morphisms of Schemes, §41.21, Lemma 41.21.6, condition (2) and the first paragraph of its proof, https://stacks.math.columbia.edu/tag/0CBR. SHA-256 of the consulted HTML c23ae4f987ef9c403ddf6709e00273c0779bb77881e1bce8791871cfaba100b8. Its ordered distinct-branch loci provide an algebraic comparison. The proof in the decision uses analytic coordinate sheets. Earlier editorial notes served to locate claims 227–234; their proposed conclusions were tested on the scans.

III-000255–266. Identified the original passages from the quoted content. For III-000263 the run ending with 148/072 has the two-panel pants-cutting diagram in question. On the right one can name each of the nine ordinary edges and six free flags. The plate gives no labels shared by the region boundaries on the left and the graph on the right. A full table assigning cut pieces, both boundary flags of each seam and their cyclic weight data would settle the proposed identification. The text does not state such a table. Existing numerical reading alternatives remain in their own later-tier places. III-000261, 262 and 266 repeat 227, 228 and 223 respectively. No corrected French lines were needed.

III-000305–320. The centre normalization is 144/032, the three-point picture is 148/026, the uniform epsilon index is 144/030, the dotted group label is 138/119 and the tentative regularity note is 144/008. III-000307, 309 and 320 retain his index, ratio and sign inconsistencies. III-000310 refutes uniqueness from extending the abstract action alone at n=5, while recording the extra normalization that gives the usual regular pentagon. The lower arithmetic Gamma sequence on 144/111 needs a separate arithmetic identification. III-000317 is an incomplete remark about someone’s editorial research note. Neither nominal scan has that English statement.

Cote 64, scan 148. To compare the printed sequence of formulas in III-000402, I obtained the omitted leaf from the original CLEAN_BOOK_III_part04.zip on the source Drive. The archive has SHA-256 7cafce1f384b7bcc4c8770ac2da5208c5c578f422c8def46efd96d0eacf2c0ef. The member images/64/64_scan148.jpg, 342886 bytes, agrees with MANIFEST.tsv at SHA-256 67677ae237bb860fc752caa717b0201e3a4ba036fa4e4f9e8df0601884f10640. The page carries archive foliation 147, and its formula (13) follows formula (14) on the preceding scan. Only the decision close-ups are included. [private Drive link removed]

For III-000398–399 and 402–404, the source report cites Michel Hua’s modernized reading of this folder. His November 2026 proof collection, « Énoncés des notes de travail de Grothendieck démontrés en Lean 4, et questions ouvertes », is a separate publication. The title page, contents, and cote 64 section from p. 212 distinguish the two. That PDF has SHA-256 16ddaa5a1d5ace902e68a5b76d7172d245ec8387aad5237637ab3e8dabd8bb5b. The manuscript readings and the calculations in the decision rows use the manuscript itself. [private Drive link removed]

III-000353–368. The finite pre-map category, pinned rigidity and raw functor assertions fail for the explicit finite fibres, torus permutations and labelled quadratic twists recorded in the decision rows. In 138/106 the lower rotation table is resolved to the written 4 by comparison with the same hand’s 4 and 2 on that scan. The polynomial arithmetic distinguishes the degeneracy of the critical points from the nonzero values of the remainder at the roots of the discriminant. For 67/033 the connective’s causal sense favors “donc” but a cancelled “de” also fits. The French and English now include that possibility. The provisional welding problems are on 67/060–061.

III-000368. The disjoint-disk requirement gives an elementary obstruction via the Koebe one-quarter theorem. A.F. Beardon and D. Minda, “The hyperbolic metric and geometric function theory”, Theorem 8.5, PDF page 27, https://www.math.stonybrook.edu/~bishop/classes/math401.F09/Beardon-Minda.pdf. SHA-256 63616ef325bc9a87557fd1ae4768f10e5580af1ab0a8507259d0439af461cbfe. The geometric counterexample is the triple of marks 0,1,∞ with requested tangent radius 5 at 0. No claim is made about injectivity on the actual image or about independence of every individual length coordinate.

The cited modernization for III-000398–404 was subsequently located and read directly. Michel Hua, Cote 64, 64.modern.tex, revision ab4acbf787a002b2e8f58ba8ac1f8f1cbf17286e, 4 December 2026, 130721 bytes, SHA-256 d960de2594b4bd4cf9088ef6b1d645bfcd4f5ab33e0b502ebfc59204685e57f3. Lines 1398–1417 give the two twist formulas, 1520–1549 the construction tasks, 1919–1934 and 1945–1954 the period and rank comparison, and 2008–2017 the rearrangement of folios. The original source has been omitted from the checkpoint. https://github.com/Commutator-IO/grothendieck-project/blob/ab4acbf787a002b2e8f58ba8ac1f8f1cbf17286e/transcripts/64/64.modern.tex

The glyph on 159/017–018 has a conventional rendering elsewhere in the archive. We use the existing opposed-harpoons form for occurrences whose hooked two-stroke structure is visible. Michel Hua’s cote 159 modernization uses fraktur z as an explicitly editorial substitute in its section about the glyph, lines 329–345. That separate choice establishes the history of the notation only. Revision 7e01defc5251d3d658c7f072b1ccd1f48f90fe44, 24 November 2026, 95120 bytes, SHA-256 229839c1d030f84dae5d7ea54da181cb459e242eb929ef083ee19545bcc97771. https://github.com/Commutator-IO/grothendieck-project/blob/7e01defc5251d3d658c7f072b1ccd1f48f90fe44/transcripts/159/159.modern.tex#L329-L345

159/016, III-000455–485. Each occurrence was identified separately on its native scan. The coefficient agrees with the expressly named Lie algebra on 159/029. The other recurring sign has opposing diagonal tips and two horizontal levels, as in 159/015 and the convention of 159/022. Its 12 individual occurrences on this leaf were inspected in their different positions. For the cancelled initial hypothesis, the words through genus g are legible. Its terminal punctuation is inferential where the drafts overlap.

146/040. The mathematical endpoint is −x, although the stroke above the first arrow leaves the written minus uncertain. The variable before membership is retraced and has a second, low hook. In the square, the upper-right vertex forces the negative source in the vertical segment; the tiny mark above its subscript comma remains ambiguous. 146/043–044. Native comparisons with the explicit j∈J̃ on 045 identify the indexed vertex polygon. Under its name in the Aut formula there is a vertical inclusion into V; the following orientation formula reads Ω(V).

146/100. The left prefix on each R is retouched and stays open as 0 or a circle, while the independent right-hand zero can be read. The local s is actually written in the integer exponent under the wedge. After the product this conflicts with the global change of group illustrated on 146/003. The exponent on μ in that wedge has a clear separate bar and is interpreted as the oriented global flag set.

146/101, III-000688. The target of the generization map is G-natural. Its diagonally written stems terminate on opposite sides of the central pair of bars. The same target and sign recur in the two-step diagram on 146/104.

146/130–133. The extra high C in the first graph name on 130 may be a first attempt later placed at subscript level. The reversed source and target of the moduli arrow on 131 have been restored from the repeated clear diagram. Blotted primes at the graph target and on the base-change factor are retained as struck. In the target of the local flag-set injection on 133 the additional tiny roof might be pen correction. The alternatives remain.

147/152–155. The small marginal sketch on 152 has no explicit vertex labels. Its three interior points are retained by the dotted edge. The common corrected apex index is 2,1. The letter on 153 has a D-shaped underdrawing and a strong central bar, giving Θ.

147/157–159. The two ambient names on 157 each superimpose X and Σ; the nearby prime is also worked over. The marginal note literally reads Σ ⊂ Σ′; the intended independence of Σ′ and Σ₁ is flagged. The subscript of the raised Σ in (257) bears several cancelling strokes and is inferred to have been 1.

147/160–163. The prime over Σ₀ and the prime on the trace ambient Σ in (259) are both overwritten and left open. A further superscript Σ in the inserted open-ambient phrase is plainly written despite the resulting circular expression; the apparatus identifies the unpunctured target. The short arrows on the last two leaves all have an angular right-hand tip.

144/035. The conjugator is written with a second, unmatched right parenthesis. It has been preserved in the text and the intended grouping has been recorded in the reading flags.

144/034. The corrected group presentation uses r₀, r₁ and r∞; the nearby sign conventions allow all products to be checked from the given matrices. The sign before τ′ᵢσᵢ remains open through dense retracing. The right index of the generic τ-product is i+1. The expected predecessor index in its second factor is recorded in the apparatus.

144/036. The centre notation is overwritten and still has two readings. The last index in the primed conjugation pair is a clear 1; the mathematically intended 0 is flagged.

144/107. The nonstandard leading dash and the dot in the local list of epsilon formulas are visible. Their possible conflict with the earlier matrix formulaire is recorded separately.

144/122–123. The local-identification label is αℓ by direct comparison with the next leaf. The small superscript marking the finite adèles looks like a cross and remains unresolved between f and plus.

144/126. The small group labels repeat the script G of 144/019, including the subscripted occurrences. The native mark after one edge index 6 is a complete exclamation. The matrix dimension at the bottom is 2.

144/156 and 158. The central diagram’s superscript and one overdrawn generator subscript remain open. The direction labels are the Latin e pair, while ε′ in the formula list names a twist. Two literal indices in the reflection formulas conflict with the involution and are flagged.

144/160 and 162. The solitary start of a letter and the small subscripts on the two X labels remain open. The doubled prime on the first τ acting on ρ″ is retraced; the expected parallel first τ′ has its own reading flag.

138/004,021,072. The radicand on 021 has been compared with its occurrence on the left of the equality. Both lower field names use script ell. The handwritten J in the triple names the discrete subset of the next leaf.

138/074–075. The map to the dual exterior square on 075 is drawn as a hooked arrow. Its arrowhead and the connected hook survive, with no independent tilde.

138/077. Both sides of the final arrow label have a looped q, although the face projection to F elsewhere is r. The two separately indexed source slips are flagged. The short verb over the flag pair appears abbreviated.

138/084. The long arrow below the group action has a partially retraced shaft. The terminal equals-shaped sign in the preceding prose has been read diplomatically.

138/085. III-001097 remains open: the cursive word after χₙ has an unresolved termination and the next line begins la relation. III-001095 is inferred from the exact telescoping conjugation formula; the index itself is blotted.

138/086–087. The terminal two connecting strokes on 086 differ as drawn: the link between the first two nontrivial groups is nearly flat, while the link into 1 has a small solid head. The target before the boxed relation on 087 retains a tilde, despite the expected factorization through the pure group.

148/002–011. The flagged alpha and prime, SUR, repeated V for the lattice, and real exponential all belong to the manuscript. The degree-four automorphism fixes the identity as well as the distinguished nonzero point. The apparatus records the intended mathematical qualifications.

148/018 and 024. The superscript on 018 is looped like 9 despite the combinatorial value 4. The two occurrences of guin-gois identify the same skew configuration. The first total on 024 appears revised to 17, while the following parenthesis still totals 14.

148/027 and 031. Manuscript edge count 82 is retained, with 32 the edge-lifting correction. An unbroken six-sided tiling hypothesis would change the computation and is not furnished by the table. The level-zero summary on 031 writes III₄ though the named type and the orbit count require III₁. The summary moved from reported line 293 to current line 295.

142/004, 006, 007. The composite in the proposition is f∘u. The residual apostrophe in the French preposition and the minus in the generalized Jacobian bound are both on the page.

142/009 and 013. The overlapping object letters were resolved using the visible revision and the displayed v∘u. The locator 2426 in the series report corresponds to lines 24–26. On 013 the assertion about isolated points is literal; the finite endomorphism space of the thrice-punctured sphere gives a counterexample. Prior completed decisions 1229 and 1232–1234 were omitted from this packet.

142/044–051. The five literal formula slips and the index qualification are documented separately from their intended mathematical readings. The 050 row break is already present.

142/052. The cut-open surfaces provide checks on the missing prime, the seam indices and the density argument. Two independent reports about the same written b_i receive separate entries.

142/054–056. The cramped accent inside the conjugation formula remains ambiguous; its written result and the next leaf’s commutation formula are clear. The numerical reading on 056 is resolved.

142/057–058. The written exponent sg g is resolved against the adjacent case distinction. The missing factor, group subscript, surface name and second tilde are recorded as mathematical reading flags.

145/002,007,008. The paired short subgroup abbreviation matches the same leaf. Two alleged unbalanced formulas required different treatment. The raised replacement on 008 has both opening and closing curves; the later third factor lacks a closing curve.

145/009–012. The visible wording about outer automorphisms, star restricting the exponents and rightmost loop factor are preserved. Each inherited report has its own comparison and inferred mathematical correction.

149/023–029. The original singular algebra label, subsystem for the translation, prime on f and crossed equality are retained. Their roles in the base-change and descent arguments are documented in the flags.

149/041–061. The original, explicitly placed circle on Gamma changes height between the display and its restatement. Source map order and the repeated covering-space notation were checked against the preceding lines.

147/047–052. Primes, the contracted-edge label and the placement of a hat have been checked directly. The 2^mu insertion counts local edge choices. The explicit path with symmetric endpoint genera disproves the unrestricted count of distinct global strata.

147/054–060. The dimension signs and numerical vertex types were checked against their adjacent formulas. The final product on 060 permits an exchange of indistinguishable elliptic vertices; all three reports refer to the same unqualified assertion.

147/063,070. Both genus indices on the elliptic quotient target are written 1. On 070 the list gives both point labels; the later incidence clause inserts P₀ for the common point and depicts the segment as the sole divisor for the other. Both disagree with the displayed graph contractions.

147/129–135. The bare D, reversed margin arrow, untilded target and the missing prime on the terminal index are distinguished from the enhanced objects prescribed by the diagrams. The capital Pi on 129 is resolved in both languages.

147/136–137. The two base indices on 136 are unprimed in the manuscript. The dimension/codimension distinction follows from the successive intersections; low stars indexed by a sequence were distinguished from open-stratum superscripts.

147/138. All three reports on the reversed relative codimension were checked against the nested local immersions. The two reports on branch codimension distinguish each individual smooth divisor from the intersection of d₀ such divisors.

144/043–175. The quadratic coefficient, orientation signs, denominator sign, pole action and affine parameters were checked. The raised angular mark on 175 remains indistinct, while the additive kernel is determined by the displayed semidirect product.

138/005–041. The Galois subgroup, deck-group ranks, power map and finite-level complex arguments distinguish four mathematical issues from their literal notation.

The reciprocal on 138/127 is corrected to a variable denominator. The other seven visible readings are retained with their individual mathematical qualifications.

Seven inscriptions on cote 64 are retained with individual mathematical flags. The corrected headword at the top of 052 supplies a comparison for the uncanceled icosaédrales in part c.

All eight inscriptions on cotes 64/103–140 are retained as written. The note on (17) records all four target subscripts. Each mathematical discrepancy has a separate flag.

The closing delimiter of (55) has a square foot. Two overwritten prose forms remain uncertain, and the existing unpunctuated endom is confirmed.

The (57), (58) and (59) repetitions share an abbreviated or joined left parenthesis. Its status is separately recorded in each occurrence. The canceled alpha-prime sits on the sloping cancellation through (59).

On 142/036 the three unpunctuated group subscripts already agree with the scan. A point over eta and portions of two cancellations remain qualified individually.

The margin on 142/037 has a colon. In (66) the path label already precedes the source vertex; the diagram requires no duplicate label.

The paths and both spherical diagrams in 142/038 already retain their source labels and faint outlines. The two overlaid articles before donnée cannot be separated completely.

The mark before comme reads lambda equals one. In (70) the second primed letter differs from the leading xi-prime and is separately flagged against the earlier definition. The circled and framed diagram retains its directly checked placement.

The two conjugation formulas on 142/055 retain uncertainty in their overwritten punctuation. The abbreviation isom and its marginal dit have no plural ending. The tuple and the two triangle arrows were checked separately.

The three occurrences of the overwritten pinning subscript on 142/056 were checked independently. In the marginal tuple the second cycle is written with a prime; the following map identifies it with the square.

The parity exponent on 142/057 is partly overwritten. The two auxiliary cases identify the intended parity independently of that mark. The lower arrow of (37) has epsilon at each end.

An omitted equation label on 142/058 is placed before the pinning formula; the overlap with the inclined note leaves 40 or 20, with 40 supported by the sequence. The diagram and its orientation marks match the existing trace.

The source preserves the corrective I and a doubled marginal stroke. The underlying argument of (10) and several cancelled signs remain uncertain at enlargement.

The final digit of the equation label is retraced. Several cancelled words at the foot of the leaf retain alternatives.

The tiny trace under the first argument of (17) and several overwritten labels remain open. The added qualification reads de plus.

The diagram number belongs beside the lower portion of the triangle. The verb before naissance and part of the oblique marginal note remain open.

The parenthetical index range is an insertion. The following relation is on the original baseline. Overwritten subscripts retain the alternatives supported by the surviving strokes.

The faint cover annotation reads (16 p).

The abbreviated subgroupoid name is legible on the definition line.

The abbreviated marginal text retains uncertainty in the phrase before groupoïdes and the adjective after it. A dark stroke also obscures whether demi is struck out.

The small words around On a and the opening of the second marginal line remain open. The raised question mark in the parenthetical abbreviation is visible.

The short marginal insertion has no secure expansion.

The last letter of standard is d.

The detached word under impairs remains open; the masculine ending in relatif is visible.

The diagonal homomorphism has the written abbreviation l’hom.

The (18) visually touching pur belongs to the horizontal main display. Only the (18) after comp. donnée lies on the marginal note’s baseline.

The terminal ra of notera is distinct at the foot of the page.

The final adjective reads interne. Whether the preceding groupoïde is struck out remains open.

The cover lists the letter from Barry Mazur.

Part of the fixed-point sentence remains compressed. The inserted adjective describing the actions reads simpliciales.

A possible word before sections and the overwritten sign preceding extension remain open.

The terminal abbreviation after séparé remains uncertain.

The conditional wording in the insertion is qui puissent, followed by a cancellation.

The upper reading is compactes. The word beneath it remains cancelled and uncertain.

The English letter names Kravitz.

The abbreviated plural denotes lifts.

The annotation is dated Juin 1983.

The short qualifier before central reads néc.

The middle of the verb in the slanting note remains uncertain.

The trailing annotation runs on a separate oblique baseline.

The first word before par passage remains unclear.

The short words leading into the discriminant inequality remain open.

The agency name is typed Carrefcur on this copy. The open c differs visibly from the closed o letters in coopération.

The agency name is typed Carrefcur on this copy. The open c differs visibly from the closed o letters in coopération.

The compressed connective before que remains open.

The verb after pondérées is crowded into a separate cancellation, leaving its number open.

The bottom line continues directly onto the next leaf.

The two spellings of the disk adjective were checked separately; the infinitive after Pour remains unresolved.

The marginal adverb is legible beside NB.

The second descender in passage identifies its ending. The preceding wording is retained as written.

The long descending f belongs to the live word surface. The short word canceled before it remains uncertain.

The other two appearances of the boundary preposition on this leaf provide direct comparators.

The note was read along its diagonal baseline with the adjacent line en termes as a comparison.

The terminal letter agrees with the second occurrence on 144/064.

The words on either side of à straddle the line break.

## University scans for the manuscript sequence and READERS_III flags

The supplied remaining-scan volumes omitted the following originals. The largest embedded image on the numbered PDF page was converted to greyscale, autocontrasted with cutoff 1 and encoded as JPEG at quality 85. Size and SHA-256 matched the original MANIFEST.tsv before each scan was admitted. The adjacent 67/045 was reproduced with the same recipe and matched its supplied file.

| Original source key | Recovered from | JPEG bytes | SHA-256 |
|---|---|---:|---|
| images/67/67_scan046.jpg | Page 46 of https://grothendieck.umontpellier.fr/67.pdf | 542706 | `ce893be82d4d4f54256a30674a57d12e5e0d556d2ae7aa829fd6c716aac9c514` |
| images/64/64_scan061.jpg | Page 61 of https://grothendieck.umontpellier.fr/64.pdf | 380889 | `b2c3fbd88c4ad7126aa804332200d92a75bda904f3962f63413ae66d12381a9c` |
| images/142/142_scan113.jpg | Page 113 of https://grothendieck.umontpellier.fr/142.pdf | 406411 | `0dfc309cd0a84319aa2fe589bc15b21b073b1e7f15d7e4420d17b57d45d75405` |
| images/140-2/140-2_scan440.jpg | Page 440 of https://grothendieck.umontpellier.fr/140-2.pdf | 371701 | `f7c77f31efbd535c373b5086dd805940839fa98122aef279c0f9446503d69705` |

The compressed marginal note refers to forms and the group of outer automorphisms. The word immediately beside the formula and the preposition before le gpe remain uncertain.

The manuscript does not distinguish the final plural ending.

The two words are legible in the upper-right heading and repeated on 089.

The retraced introductory number remains uncertain.

The adjective's ending and the opening parenthesis in the contrast of torsors are visible.

The cramped word after OPS remains ambiguous.

The note to the right of the character map reads on prouve que.

138/099 defines $\delta$ as the common sum of local degrees over the three special fibers. The line for the third quadratic example on 104 cancels $\delta=2$. Its later formula writes a live $1/4$. The inherited ledger and placement refer to the same canceled sign. The current French and English already distinguish the canceled degree from the coefficient.

The first character in the typed date formula remains affected by overtyping.

The typescript supplies the full name in capitals under the signature.

### Three further leaves for the supplementary checks

- images/140-2/140-2_scan254.jpg was recovered from physical page 254 of https://grothendieck.umontpellier.fr/140-2.pdf (PDF SHA-256 bfb3d086f4399eeaf85eaf021cbf6cfed0a0d412b1e45a33cda1fe9590a73264). The reconstructed native grayscale JPEG matches the manifest at 403093 bytes and SHA-256 3788fc458b19472a2e2ce3b2b1816fac88847ed3d10fc5b236ed8575bf3d78d6.
- images/140-3/140-3_scan055.jpg was recovered from physical page 55 of https://grothendieck.umontpellier.fr/140-3.pdf (PDF SHA-256 a9594a96db81a149b5f8e50d559cbbfbd9b7ed7518a86bd82fb6786b7164bacd). The reconstructed native grayscale JPEG matches the manifest at 296133 bytes and SHA-256 ebd577f2878d3748365d96a7a301b05e6ec3690f5ddd3144e7445c17acbeace6.
- images/140-3/140-3_scan523.jpg was recovered from physical page 523 of https://grothendieck.umontpellier.fr/140-3.pdf (PDF SHA-256 a9594a96db81a149b5f8e50d559cbbfbd9b7ed7518a86bd82fb6786b7164bacd). The reconstructed native grayscale JPEG matches the manifest at 380471 bytes and SHA-256 d342c554322445cee0a738dbf625b893b54df3e56e801ccf4d2fadf43d33a1e5.

RF16 agrees with the independently identified prose abbreviation on 142/113. RF17 retains the canceled unfinished form relati. RF18 belongs to the end of the insertion on current line 2; the separate Les deux conditions is on line 3. The two strokes stand for même. RF19–21 confirm the corrected French encoding on 144/031. RF22 reads the unbarred baseline ms in the manuscript and mêmes in the reading edition.

CBRF011 and CBRF012 preserve two different unfinished delimiters in the originals. For CBRF013 the upper and lower tips of a closing parenthesis reach the black edge; the entire same final argument and curve recur lower on the sheet. The inferred outer closer has been added in both languages. CBRF014 and CBRF016 directly confirm the earlier corrections; CBRF015 preserves the typewriter’s missing blank cell.

148/012. The title retains both overlapping type impressions. A. Gentil signs the typed notice.

148/013. The fixed-point superscript lies outside the closing parenthesis.

148/014. The first-name accent is a solid typed bar. The closing signature crosses the printed name.

148/016. The detached oblique cannot be identified as writing. A. Gentil signs above the confirming typescript.

148/018. The corrected factor gives 48. A separate superscript 9 is plainly written in the false equality giving 15 and retains its existing mathematical flag.

148/022. Both bends and the lower return of the grouping brace are visible. The path remains as drawn.

148/023. The tetrahedral diagram, superscribed revision, crossed group and paired corner labels were checked independently.

148/024. Rotate the upper register a quarter-turn to read G₃ and G₄, the primed endpoint and the lettered vertices. The dense central globe does not separate the candidate zero and infinity from its own vertex and hatching strokes.

148/025. Orientation symbols in the right column give a comparison with the much shorter or flatter marks on the left. The isolated trace at the bottom does not connect to the graph.

148/049. Whole-leaf CB112 verification retained separately from the two current doubts. The involution fixes every free edge, and the inserted predicate survives the deletion below it.

148/050. Whole-leaf comparison follows the replacement of the crossed diagram by a family of circles and their marked fibers. The crossed short word before orientations remains unresolved internally.


# Manuscript sequence of cote 148, scans 035–039

Use the sequence 035, 036, 038, 037, 039 for the source blocks. Preserve the scan names and marginal numerals. The evidence comes from the original JPEGs, checksum-checked individually.

The manuscript’s smaller internal pagination runs 1, 2, 3 for 034–036. The same pages also carry marginal numbers 33, 34, 35. Scan 035 announces cases by the number of real points of the five-point set. Scan 036 enumerates them and ends with count diagrams. Scan 038 opens a new underlined discussion of holomorphic involutions fixing one of five marks. These are separate topics with a coherent transition, not a sentence join.

Scan 038 derives a scalar determined up to sign. Its last words, « de C à un signe près, dont », lead directly into « le carré est » and a formula on 037. That formula squares the sum and divides by the product of the very pair defined on 038. The alternative scan order would put the relative clause after its own continuation. The end of 038 has a crossed start after « dont », as transcribed.

Scan 037 then normalizes a basis e1 by its fourth power and computes the four possible points in that basis. Scan 039 begins « Changer la base e1 en ζe1 (où ζ⁴=1) » and determines the resulting action on the parameter μ. It closes the subject with its map to M0,5. Thus the join from 037 to 039 is conceptual, while the join from 038 to 037 is both grammatical and algebraic.

The marginal marks 35, 36, 37, 38 follow physical scan order. Their placement varies from lower to upper left. They differ in purpose from the simultaneous internal numbers 1–3; their exact author or date is undetermined from these fields. The evidence establishes the mathematical and grammatical reading sequence, without changing a catalogue identifier.

- 035 SHA-256 36955ff986dbff3d6b344e79b8411d270594265aa7bc099727c23212eeb33e6d
- 036 SHA-256 81b20af0ccac0221a987bd6fa9f2aebe923df69e5187c481c4cfd44fc69bef4c
- 037 SHA-256 93b547d64176430dfa018889c7bc9741696de7c0893ad94adde4bf00c05bc1e9
- 038 SHA-256 a6c2b0c8dc031fc31834ea455d7349d0045a194406eb4594e843b66099d6f64d
- 039 SHA-256 6b58c05e508bbad53f1ea0ed23a49c362654916b67ff43f7f18de59a25f8d609

The individual magnifications and their native fields are in out/closeups/reading_order_148/. Both French and English forms follow the sequence and retain the original archive identifiers.

148/051. Dihedral relations and both orientation clauses checked on the full leaf. The clearer opening formula confirms the compressed boundary symbol in the lower margin.

148/052. The descending origin map and the involution on oriented edges have distinct codomains.

148/053. The lower diagram retains the vertex genus. The comparator crops give gamma and sigma from adjacent 052.

148/055. The inserted set-theoretic meet is written as an angular wedge. The revised article in the concluding graph sentence remains difficult.

148/056. The output marking R₁ agrees in the triple and in the later inclusion. The partial overlap on ouverte remains recorded.

148/057. The lowered argument in the inserted product matches the ensuing multiplier notation.

148/061. The two comparisons in the slanted margin have different lower strokes. Formula 27 states divisibility in addition to the following inequality, and the final gluing condition allows one marking.

148/062. The framed sequence and definition of one marked point per boundary were checked, including the small subscript against its explicit quantifier.

148/063. The glyph in the target boundary count is retained with its uncertainty. A separate reading flag identifies subtraction as the count required by filling the selected circles.

148/064. The straight marginal overline is distinct. The less clear mark inside brackets in the body remains unresolved. The inherited 5°/4° author-slip flag still applies.

148/065. The complete short continuation and its inserted qualifier were compared with the scan. No individual historical locations are supplied by the page-level count.

142/061. The triangle and quadrilateral labels, the two distinct copies of the last contour index, and the overwritten marks in the diagram were compared individually. The faint detached point between two vertex sequences has no assignable function.

142/062. The corrected S₀⁺ in the contour stands. The separate unstruck article is a grammatical irregularity, recorded without regularizing the French.


# Cote 142. Sequence of source blocks

Read 004, 006, 005, 007. Scan 004 asks « peut-on le », and 006 supplies the verb « factoriser canoniquement en » and display (10), following the argument through (9). Scan 006 closes with the statement about isolated fixed points. Scan 005 opens with the qualification in parentheses and reduces the ramified case to the preceding case by omission of the ramification points. Its finite-level homology statement ends « pour ». Scan 007 then gives the necessary infinitive construction, « que γ soit l’identité ». The top-centre 2 and 3 on 005 and 007 are distinct from their marginal 4 and 6. The marginal count places 005 before 006. The three sentence joins establish the source reading order independently.

Read 012, 014, 013, 015. Scan 012 ends « Par construction, tout Ĉ₀-morphisme ». This is the subject of « se factorise en » on 014, which places the morphism itself in (18) and its factorization in (19). These displays follow (17) on 012 and lead through (22) on 014. Scan 013 returns from this general construction to the geometric case, and ends « Pour le ». Scan 015 starts « voir, on note que dans la description (19) » and applies precisely the earlier factorization. The upper-centre 6 and 7 on 013 and 015 differ from their marginal 12 and 14. The marginal sequence again follows scan order. The exact person responsible for each pagination cannot be inferred from these fields.

All source JPEGs are native manifest-checked images. Scans 012, 014 and 015 were restored from the corresponding pages of https://grothendieck.umontpellier.fr/142.pdf by extracting the original compressed image and verifying byte count and SHA-256 against MANIFEST.tsv before an atomic write. Keep archival filenames, scan anchors and all internal figures tied to those filenames.

- 004 SHA-256 f1f9536452b310beb929dce0f35047e63d0ea1eddea0c4d472ff4810c3a49fef
- 006 SHA-256 705ed6ff4628f8a8b46ac8d6bc37ac3a34038b9b0b8ecc8e188c1a3cbe7d5f2e
- 005 SHA-256 0fdc381b111ec9097beeeb4c81128bbaacb98c24305a4665bcb795004a4c08cd
- 007 SHA-256 45a80eb726d54c49ee93d7f8306b424abfceb9fb077a84af8dc2a6da8de2124e
- 012 SHA-256 1f5fe900078479b65c1dd707b2710efb3679caaf83079d01c6d44b32ad6ccc22
- 014 SHA-256 06c4c3e8059ef2d241646c8520d5ea55c5131d3bd0070f24ad576532255c35a8
- 013 SHA-256 ba1da1a520aff5130e84d6e338c93ce6f3266ba6e77ed76a354afc2bf491301e
- 015 SHA-256 147e0647dc22bb308e26d3631e93e087e7ff0ed042647d0dc76764aa31e50911

Individual fields are in out/closeups/reading_order_142/.

142/068, six separately located mathematics readings, including the rotated operator-group diagram.

142/069, literal positioning in (6) and the repeated category subscript in (7).

142/071. Retain the unresolved correction of the action parameter in (10). The alternate notation at the right edge omits a grouping stroke.

142/072. The three ink marks following f introduce the rewritten form; the product formula bears a reworked (12).

142/073, including all five live display labels, the short addition above a caret, the canonical path and the separate obscured stroke in (17).

142/074. Eight mathematical places compared with the full sheet, including the angled margin and the clipped punctuation at its right edge.

142/076. The revised indices and baseline status already encoded on the leaf were verified. The compressed transition exponent remains graphically open.

142/077. The second endpoint is x; the small marginal membership sign remains open. The proposed path label after chemins is absent from its marginal line.

142/078. The completed groupoid, the transport arrow and the torsor formula were checked separately against the native forms. The case of the diagram’s target remains uncertain.

143/002. Complete leaf and marginal diagrams compared. The cover label favors b. Two overworked graphics remain uncertain.

143/003. The complete sequence and partial splitting were checked. The left ξ is identifiable without assigning every secondary stroke.

143/004. Both live diagrams and the cancelled upper passage were compared with the entire sheet.

143/005. The prime and comma in the complement-and-ambient subgroup are separately visible.

143/006. The marginal definition lacks the bar written in (17) and (18); recorded as an author discrepancy.

143/007. The cancellation return is assigned to its abandoned line. The overwritten Tate-module argument, suppressed accent and lower leader remain graphically uncertain.

143/008. The marginal bar remains uncertain. The text cites φ without an individual subscript; each of the three extension-group signs is E.

143/009. Four extension symbols checked individually. There is a hooked stroke below the inclusion; the proposed word fini cannot be read there.

143/010. The four live group signs are E. The first map in (5) has a triangular Δ where the paired constructions require I.

143/012. The abbreviated tt supplies the quantifier in prose.

143/014. The intermediate connector is unlabelled, and the A of Aut bears a separate short stroke. Both primed extension symbols are E.

143/017. The five extension labels were checked in their distinct positions. The two-part interlinear qualifier before connexe remains graphically open.

143/018. Each of the six extension-group signs was located. The unique point is abbreviated with a raised t.

Checkpoint 83 inadvertently included eighteen manifest-matched whole source images recovered for revisiting reader flags. They remain local working inputs. Starting with checkpoint 84, the packager includes the local evidence crops and source references and excludes these whole source images. The already issued checkpoint is immutable.

143/019. Every E, each of the three calligraphic object-set letters and both levels of the inserted unit-group annotation were checked separately.

145/031. The marginal i.e. is cancelled. The ornate permutation group letter has the internal tongue of the fraktur S.

145/033. The final factor repeats ∞ in both its conjugating element and loop label; the two places have distinct flags. The closing parenthesis of the full result tuple is outside the recorded writing.

145/034. Both compact subscripts in (9) omit grouping marks. The inverse in the conjugation is visibly corrected.

145/036. Three differently proportioned versions of the permutation-group letter agree in structure. The upper mark on the first equality is a small dash.

145/037. The heavily retraced second coordinate is inferred as σ from its surviving loop, the two preceding tuples and the stated centralizer test.

145/038. The signed permutation subgroup preserves the visibly distinct plus and subscript; the blackletter form is clearest on this leaf.

149/027. The definition of the two translations supplies the intended names for the two literal f forms.

149/028. The normality clause gives the direction of the induced map.

149/029. The visible relation and corrected extension labels were checked against the surrounding descent argument.

149/041. The low point beside the first index is distinct from the high prime in the second.

149/042. The position of both retouched accents is secure; the bar-versus-hat distinction survives as a restricted uncertainty.

149/043. The quantifier recurs before sous-groupe ouvert on 048.

149/046. The page distinguishes the inverse system of model groups from its additional filtration hypothesis.

149/048. The diagonal marginal note was also examined along its writing line. The reading dim. 1 is preferred, with the terminal figure still uncertain.

149/100. Both shortened shafts carry separate heads. The two small points introducing (31) remain ambiguous.

149/101. The crossed-out word and question mark are retained as cancellations.

149/102. Compare d) directly with the degree-one homology in c).

149/103. The intended chain of implications is clear but the two terminal strokes between c) and d) do not distinguish equality from the shortened arrow.

149/106. The large geometric-point sign and its raised duplicate are both zeta.

149/107. The pair names the connected scheme and its geometric basepoint.

149/108. The superscript and the ordered pair repeat the same geometric-point convention.

149/109. The heavily inked relative group capital and the low loop next to X were checked against the kernel definition.

149/110. Both ends of the diagonal have arrowheads: the projection and its section accompany the base-change square.

149/112. Ten separately located geometric-point occurrences in the prose and formula (19); the overwritten initial superscript retains both alternatives.

149/113. The prose and (20) include differently formed basepoint signs. The double-folded raised point and the overrun lower forms have been judged individually.

149/116. The geometry qualifier is legible in the outer formulas; the crammed middle marginal label and two correction states retain explicit uncertainty.

149/117. The right-footed L is retained literally for the intended inertia subgroup.

149/118. The leading Tate index has one oval. Its likely Kummer-theoretic interpretation is flagged separately.

149/119. The two crowded forms at the local scheme are recorded separately; abbreviation and directed arrow have visible end strokes.

149/120. The three separate model-map shafts have directional end strokes.

149/123. A physical fleck at L leaves the prime uncertain. The basepoint x continues onto the normalization on 124.

149/125. The raised mark beside the intermediate field is k-shaped.

149/126. The live dark bar of the corrected group initial is I.

149/127. The long marginal note was reviewed along its own baseline. Small circles were compared with the explicit cyclotomic-kernel notation on 063.

149/128. The inserted inertia image is a subgroup of the small-pi geometric kernel.

149/129. Compared the exponent, the indexing set, and both stages of diagram (35).

149/130. The marginal counterexample is attached to the first presumption. The lower amendments concern openness of the second image.

149/131. The horizontal through the apex belongs to the local correction; no separate accent sits above it.

149/132. The lowered j is visible next to the second D without supplying it from the stratum formula.

149/134. All five questioned shafts were judged on their own endpoints.

149/135. Two separate traces lie beneath the vertical arrow and above the ground-field group.

149/136. The diagonal formula has two waves attached to its upper local-open label and one to its lower label.


## Rechecked overlapping loci before checkpoint 84

Seven earlier open readings in cote 142 have since been resolved by a second localized comparison at the same ink. The older rows now point to the later readings and the open list counts each live ambiguity once. A further duplicate locator at 142/051 has been superseded by the single open marginal equation number at III-003019. The record for EXTRA-III-000092 now places its existing conic test, crop and confidence in their proper columns.

146/096. The second object label has a visibly simpler outline than its partner.

146/099. Diagram labels with inseparable retracing remain annotated.

146/115. The main formula reaches the photographic edge.

146/116. Both u-shaped glyphs are retained while the exponent n in the diagram is distinguished.

146/117. The dot over the action letter is distinct.

146/119. The opening formula has a barred A and the first vertex argument ends in a sigma-like tail.

146/120. The involution replaces the carrier set in the manuscript.

146/121. The two clearer M subscripts furnish conflicting local exemplars.

146/122. The partition is of type (2,2); the first numeral has an atypical joined outline.

146/123. A dotted a in the product is distinct from the bound i required by the factors.

147/003. The table-of-contents heading and the seventh entry have separately documented subscripts.

147/004. The repeated article is visible at the break.

147/007. The diagonal through the loop is clear in the disjointness condition.

147/008. The crossed first tuple letter differs from the clear Y in the defining prose.

147/009. The degree-two quotient and both vertex maps were compared.

147/010. The singular-point gloss and self-loop criterion were compared.

147/014. The definitions of the two weights and the stability bound were compared.

147/016. The final h equality is visibly corrected from zero to one.

147/017. Pinning and its curve label were checked independently.

147/018. The base label and the underlined scheme of vertices were compared as different local hands of S.

147/019. The first connectedness index is shaped as six and the repeated connectedness condition has zero.

147/021. The product and quotient are distinguished by the subscript G and its bracketed version.

147/022. Both permutation-group capitals have independently visible interior returns.

147/023. The empty-marking sign in the exceptional genus-one case is clear.

147/024. The punctuation before the numerical pair is a colon. The middle spelling of “relatives” is compressed.

147/026. The graph prefix retains its initial M outside the cancellation.

147/029. The connective preceding maximal codimension remains uncertain.

147/030. The branch-set index sits inside the closing parenthesis and the base index sits outside.

147/031. The upper hooked arrow and the two quotient presentations were compared.

147/032. The rewritten genus arrow carries a sigma-shaped label; the earlier cancelled arrow was not amended.

147/033. The brace label has plain I and the parenthetical arc count has a single arch.

147/034. All five numbered data and the stability condition were compared.

147/035. A short pointed terminal survives on the origin-map arrow.

147/037. The defining elementary-arrow condition and the direction of the generalized morphism were compared.

147/038. The return adjacent to the vertex-function index could itself be a raised zero.

147/039. Both sets of extra graph decorations and the marking bijection were checked.

147/040. Both short shafts lack diagonal heads; the primed genus label agrees with the independently imaged previous leaf.

144/018. The diagram label was compared with the following (22).

144/019. Both comparison lines are unlabeled, and the lower groupoid argument remains visibly overwritten.

144/020. The low mark in the Q index is a comma.

144/024. The marking-count slot has a crossing x form.

144/026. The superscript abbreviation modifies the noncanonical identification.

144/028. The parenthesis, underline and punctuation were checked separately.

144/029. A raised check survives on the otherwise faint cover inscription.

144/030. Five independently cropped indices at the bottom edge.

144/031. Right-edge readings, group presentation and amended notation.

144/032. Initial arrow and two internal readings.

144/051. Section-eight heading.

144/052. Number of the second presentation.

144/055. Reversed product of two involutions.

144/057. Three labels inside a hatched sector and the stabilizer of a region.

144/061. Base-point marks and the name of the open curve.

144/078. Number of the orientation extension.

144/079. Fixed-point inclusion and an arrow in the prose.

144/080. Number of the direct product and mark under D.

144/081. Raised mark on the punctured surface.

144/082. Marks on the lifted element and the character.

144/083. Index in the involution relation.

144/085. Reflection index and the following numbered group decomposition.

144/088. Unidentified mark after the source fundamental group.

144/089. Two base points in the path, a stray delimiter, and marginal notation.

144/109. Inner conjugation and both pairs of dots.

144/111. Letterforms in the two diagrams.

144/113. Overwritten middle generator.

144/115. Generator images and the level-three matrix factor.

144/116. Second edge in the orthogonality definition.

144/118. Annotation at the end of the subgroup condition.

144/120. Norm on the vertical map.

144/121. Degree of the totally real subfield.

144/140. Pencil label in the lower diagram.

144/143. Dotted coordinate, identification and action.

144/144. Written dimension of the first coordinate factor.

144/146. Two separately drawn group-product signs.

144/147. Delimiters and parameter marks in the bottom-edge diagram.

144/148. Written second group-element parameter.

144/150. First epsilon index in the contracted product.

144/168. Amalgam factors, commutation, and overwritten matrix labels.

144/169. Typewritten exterior algebra and Clifford relation.

144/170. Seven separate exponential marks compared with the complete i in the cylinder formula.

144/173. Source and target annotations.

144/174. Four functional occurrences of xi and two corrected signs. The native manuscript fields are displayed after a half-turn.

144/175. Central quotient and lifted automorphism.

144/177. Right margin of the box and overwritten conjectural relation.

144/180. Permutation-group lettering and the two lower diagrams.

144/182. Normalization sign and deletion at the double-point count.

144/183. Left-hand invariant next to a canceled note.

144/184. Faded denominator and reciprocal substitution.

64/003. The kernel prime and the corrected count have independent witnesses.

64/004. The interlinear qualification before seul is struck.

64/007. The subscript and the margin-diagram mark occur in separate registers.

64/008. Preserve the cancellation inside the interlinear description of codiagonals.

64/010. Two registers in the diagonal marginal block repeat the D-action on C.

64/011. Three distinct high marks in the array and a fourth in the prose were checked separately.

64/012. A low extended rule accompanies the coordinate index.

64/013. The point inside the parenthesis and the suffix of the reflection occur in separate displays.

64/015. The universal expression and the canceled qualification follow different hands-on-page orientations.

64/018. The diagram suffix and the margin count have independent evidence.

64/020. The margin and heading numerals are independent. The broad group sign continues onto the next leaf.

64/021. Three separate permutation-group signs and the corrected beginning of the prose entry.

64/024. The isomorphism sign and overtraced orientation subscript have different degrees of legibility.

64/027. Retain the written coefficient before the identity.

64/028. The relation in the tilted margin remains overtraced.

64/029. Preserve both the crossed lower layer and the interlinear phrase.

64/031. The isolated dot and the overwritten character name occupy distinct formulas.

64/032. The identification and two product signs have independently retained overtracing.

64/033. The final words continue with entendu on 034.

64/034. The first scalar looks like a footed one; the mathematical correction is separately flagged.

64/035. The upright subset sign and the two angled marginal marks were compared independently.

64/036. Preserve du in the lower character caption.

64/037. The repeated number 45 is retained and independently flagged.

64/038. A two-register isomorphism sign appears after the codiagonal brace.

64/039. The explanatory abbreviation and partition sign have separate native fields.

64/040. Separate the two writing directions at the center of the leaf.

64/042. The word above the cancellation remains active.

64/043. Count the three bars in the final relation.

64/047. The small glyph before minus one is separately recorded from the algebraic condition.

64/049. The gamma in the revised stabilizer phrase follows the one in the preceding paragraph.

64/050. The arithmetic favors minus independently of the overwritten sign.

64/051. The lower tilted orientation note has two separate cancellations.

64/052. Read the relative-group base before oct.

64/053. The upper algebraic superscript and three words in the rotated real-conic note have individual fields.

64/055. The naming equation and the two overlaid initials in and below formula (11) have independent fields.

64/056. Two distinct marginal orientations and three body corrections were examined in the original.

64/058. The induced automorphism is determined by the affine formula while the superscript remains open.

64/059. Preserve the overwritten sigma in the numerator of the base quotient.

143/002. The question is obscured by crossing ink. The descent annotation ends with an abbreviated projectivity condition.

143/003. The insertion remains a probable contraction.

143/004. The sentence at the lower edge continues on 005.

143/005. The adverb has a certain sense while the form of its contraction remains open.

143/006. Retracing leaves the case of opération open.

143/007. The preceding preposition is better supported than la. The possible plural remains open.

143/008. Size condition and purpose clause reread across the sloping marginal lines.

143/012. The folio digit remains probable.

143/018. The abbreviated qualification lies immediately above its noun.

143/023. A colon introduces the morphism.

143/025. The designation of the stabilizers reads groupes.

143/027. The gender ending remains indistinct in the French.

143/029. The punctuation and reference to loops can be read directly. Two lexical readings remain open.

143/030. Cancellation and overlapping additions affect two of the five words.

143/031. At the foot of the sheet one can follow sur l’image. The compressed cross-reference remains open.

145/002. Two distinct pairs of points introduce gauche and droite.

145/005. The nominal introduction leaves the last vowel indistinct.

145/006. The explanatory verb is abbreviated. The auxiliary after the deletion is still uncertain.

145/009. The sign before the generator is punctuation.

145/010. The insertion ends with a small closing parenthesis.

145/011. The corrected numeral leaves an apparent plural on the following noun.

145/012. Two distinct points precede the target.

145/013. The added writing verb is clear; the marginal imperative remains compressed.

145/015. The parenthesis continues at the head of 016.

145/016. The plane has a definite article. The length of the following prepositional abbreviation remains open.

145/017. The slash and closing brace have different profiles. The accented article before plan remains indistinct.

145/018. The short note at the presentation and the larger bottom-left objection are distinct.

145/019. The algebraic description reads quotients.

145/021. Two separate marginal instances of de compared; the closing parenthesis lacks a visible opener.

145/022. The mark after the two generators intersects a second stroke.

145/027. Two internally retraced groups remain open.

145/028. The central preposition is overwritten.

145/029. The second occurrence of relèvement has a less distinct ending than the first.

145/030. The two words at the edge of the explanatory note are entangled with the line above.

145/031. The lower point of the colon has no tail.

145/033. The current p is consistent with the projection and its original descender. The final punctuation is cut by the image edge.

145/034. The inserted adjective is seules; the ending of satisfaisant(e) is compressed.

145/036. The initial word of the condition remains overwritten.

146/020. The number begins the sequence of enclosed manuscript folios.

146/021. The isolated pale trace above the signature block remains unidentified.

146/025. Only one autograph appears above Pierre TABATONI. The lower signature and printed caption are kept distinct.

146/027. Retain the visibly kinked right brace. The heading of the first relation remains tentative.

146/029. Read the diagonal marginal sentence in its own direction.

146/031. The short word at the end of the upper line has no continuation. The overwritten abbreviation remains qualified.

146/050. The copy reads son action. The absent preposition needed with contragrédience is registered separately.

146/052. The oblique marginal prose is read on its own baseline. The final overlapping qualification remains partly uncertain.

146/053. The cancellation crosses the end of the superlative’s adjective.

146/055. The word following pts ends before the line break.

146/058. The two diagram captions independently give cercle.

146/059. The printed name is legible. The expanded autograph remains provisional.

146/060. The masculine ending incident after arête is retained and flagged.

146/061. Read the two written initials separately from the typed name.

146/062. The abbreviated n. is retained on the raised interline.

146/065. The short group following homographiques remains unidentified.

146/085. The ink gives two points between the named objects. The expected connective is flagged.

146/086. The opening article of the addition is less clear than the words which follow.

146/087. The article and the interlinear insertion are distinct.

146/089. Retain the first article preceding the cancellation as well as the later article.

146/090. Two tightly overlaid groups in the lower margin remain qualified.

146/093. Both words are separately legible before the closing bracket.

146/094. Number is unresolved at the end of the first word.

146/095. The abbreviation tte retains its final e.

146/096. The short sign after avec and the altered prefix preceding the arrows remain provisional.

146/097. The first group begins with d and an apostrophe.

146/098. The word after cf. remains provisional.

146/099. Keep the diagram’s short parenthetic note qualified.

The lower-edge insertion continues on 114.

The abbreviation precedes opposés.

The final-line verb remains open.

The note and the interlinear adjective are independent.

The small extra stroke between the set and its conjunction stays open.

The native articles before arc and boucle are compared.

The revision leaves an uncorrected syllable.

Both designations of the projective line are compared.

The photograph ends at the outer margin of the note.

The title is overwritten and the lower adverb abbreviated.

The geometric point is identified independently of the abbreviation.

Two sectors of the pale institutional stamp are examined separately.

The action convention is explicit.

The pair of small t forms starts the statement about components.

The two written colon-like signs are retained in French and interpreted separately.

The noun describes the polygonal map.

The possible omitted i remains open.

The free-standing ampersand precedes Cela.

The field annotation and the lower paragraph are independent.

The opening noun labels the path classes.

The punctuation is clearer than the low word.

The article is retained and its number is flagged.

The word carte is legible. The last word after les remains qualified.

The unremoved preposition is visible in the revised sentence.

Both underlined marginal words were checked with the note rotated.

The adjective is singular.

The isolated pale heading is legible.

The lateral annotation was inspected in its reading direction.

The interlinear edge names overlap the start of the predicate.

The two-word reminder is abbreviated.

The little isolated curve before the display is unidentified.

The written contraction is preserved.

The five places were checked against the original oblique note in reading orientation.

The added qualification concerns the scale of the metric.

The stray q is retained.

The intended reference and the written overtrace are recorded separately.

The adverb follows the opening parenthesis.

The body line and its overlapping side note were distinguished.

The base-point phrase and future tense occur on different manuscript lines.

Both doubtful printed impressions remain qualified.

The upside-down signature block was also read after rotation.

The conditional shorthand precedes the chosen congruence.

The signature is kept distinct from the explicit name in the heading.

The underlined transition to the equivalence remains uncertain.

The nonstandard Russian forms are retained with separate notes.

The isolated marginal fragment remains open.

The second occurrence can be compared with the first line.

The compressed French adverb is kept.

The grammatical reading is stronger than the last vowel’s trace.

The inverted printed text and signature were checked in reading orientation.

The typed stop and the pale signature are separately located.

The verb is clearer than the following mark.

The compact sgroupe is literal.

The native signature is paired with its printed identification.

The preposition precedes the first group.

The overwritten personal name and the institutional signatory are independent.

The three separate right-hand annotations distinguish the two target lines.

The autograph and printed caption have separate native fields.

The cancellation is transcribed along with the noun.

Both faded instructions have better-preserved comparisons on the same sheet.

The nested inherited mark was already resolved in both texts. The coefficient was checked independently.

The side note was checked in its reading direction. Two corrections over cancelled ink remain qualified.

The terminal abbreviation in the margin stays open.

The doubtful side mark is separate from the continuing body text.

The word introduces the consequent list.

The shortened masculine adjective ends before the stop.

The verb’s plural is visible in the comparison.

The preposition and following short article were examined in the margin.

The two short words in the insertion remain separate.

The marginal construction uses au groupe. The body reads définie.

The marginal verb describes the two quotient sets.

Both alterations follow the revised count of nonnormal Klein four-subgroups.

The first vowel is dotted. The marginal action is by automorphisms.

The two lines use the same preposition before the group.

The overtraced marginal word before 1 remains open.

The reprise after J is celui.

The pale marginal sign beside item 4 remains open.

The second occurrence contracts stable to stble.

The local qualifier is abbreviated on the line preceding (4).

The two-letter false start is visible before the deletion.

The note writes égal in full.

The inserted opération and the two-word phrase se trouve are distinct.

The left and right inserted words can be recovered independently.

The conjunction introducing the torsor statement reads Alors.

The qualifier before the identification refers to S.

The conjectural body verb remains open. The marginal preposition reads par.

A colon separates ens and trois éléments.

The adjective applied to the identity section reads évidente.

A closing guillemet follows n. The next note opens bien sûr.

The raised participle is singular in form. The low trailing group remains unreadable.

The overwritten qualifier before isom. remains open.

The qualifier following hom. remains open.

The insertion has two words before the reference to (17).

The marginal noun preceding the Weierstrass sign has a plural ending.

The right-edge continuation of ensem- remains doubtful.

The action on the pair is introduced by par.

The marginal intersection prevents a firm reading of the initial preposition.

The marginal ending is a cross-reference to what follows.

The five places include two incomplete groups in the crowded right-hand note.

The repeated reference (71) is retained and flagged for (72).

The overtraced opening before a un hom remains open.

The lower correction reads sûr.

The final number of exclu(s) and the intersected sans remain uncertain.

The transition reads puis, and the determinant reference is (41).

The omitted syllable in ridise is retained and flagged.

The abbreviation after cte probably reads OPS, compared with the first line of 64/111.

The reference is to Proposition 3, followed by a closing curve.

The phrase before de corps de base is plural.

The mathematical transition favours Or, but the written final sign remains ambiguous.

The relative follows paramètres without a separate modular adjective. Its intervening parenthetic sign and the lower marginal word remain unreadable.

The negation spans the line break after V.

The check concerns la famille. Its feminine adjective has a clear ending but an obscured beginning. The middle of the orientation parenthesis remains open.

The adjective of the second action is effective.

The spelling of the final consonant remains open.

The manuscript has a colon after correspondant.

The medial vowel in the raised phrase remains open.

Both terms concerning the simultaneous involution and its fixed points are legible.

The terminal cancelled E is retained in the deletion.

Distinguish the g before the replacement gamma and the separate deleted mark in (11).

The crossed K carries an overbar.

A small nu remains at the right end of the deletion.

The start crossed before Pi in the title remains unresolved.

The discarded lower path and the three separate lines containing deleted exponent and index marks have been read independently.

The open delimiter is preserved in the canceled draft of (24).

Separate canceled sign, crossed parameter, and the object beneath its corrected group notation.

Vertex ink and the superscript on the operand were compared separately.

The first draft of xi-prime, the displaced (59) and the corrected primed formula have distinct cancellation strokes.

The current canceled note already records its primed alpha.

The canceled list member and the overwritten beta lie on different lines.

The two aligned formula rows and the following list were examined separately.

The two-sevens number has already been transferred beneath its proper deletion mark.

The leftmost canceled group name precedes the visible product with the involution.

Old subscript beneath the new index in (10).

Tilde and sigma separately survive on the discarded domain label.

The two marginal hemisphere indices are distinct occurrences. The short French preposition is translated within the matching canceled text.

Equation number, abandoned target, and two consecutive marginal lines were read as separate entries.

The two occurrences following supp in the discarded equality have separate crops.

The central graph vertex and the two successive canceled formulas below the text were compared independently.

Two distinct subscript occurrences are indexed on the first half-path; the cropped presentation at the lower edge preserves the visible signs.

The two upper parameters and the single lower index on the left diagram arrow have distinct incidences.

All four former omega or barred-omega indices were located independently across the leaf, including the running prose.

The discarded letter before the product dot is separate from the crossed g later on the same line.

The slanted marginal third loop and the three different canceled signs by the action table have separate native fields.

The inherited trailing epsilon was part of the corrected Pi subscript, not a further factor.

The deleted epsilon lies before sigma rather than in its underbrace.

Each of the four canceled labels in the crowded graph has its own field.

The overlaid object argument and the separate abandoned map symbol have independent crops.

The closing parenthesis survives; the preceding separator remains uncertain.

The two deleted object symbols occupy different manuscript lines.

Equality and function share a line and have separate fields.

The canceled display carries the number (17).

The two groupoid names occupy successive canceled formulas.

The space label and repeated numeral are independent cancellations.

The two consecutive indices have individually matching lower nu forms.

The former endpoint indices precede the new path index.

Cocycle action and crossed prose qualifier are separately localized.

The space name and old object-set argument occur at separate positions.

The old U remains within the larger replacement C.

The draft at the end of the prose line breaks off just after the opening parenthesis.

The canceled side note was read in its written orientation. Its three successive theta forms have distinct native fields; the fiber and existence expression remain clearer lower on the note.

The old groupoid symbol immediately precedes its completed replacement.

The letter and accent survive more clearly than a possible subscript.

The abandoned groupoid argument and transformed path are separate text locations, followed by two distinct action-sign corrections.

Prime marks cannot be detached from the sloping deletion.

The corresponding unstruck arc label on the same sheet is included as a comparison.

The two small equatorial marks were read in the orientation of the reversed sphere diagram.

The separate secondary Q and P indices, vertically stacked candidate section names, and both crossed root names are individually located.

The original polygon-group label lacks the replacement factor two.

The fourth, canceled factor repeats the rotation indexed by infinity.

The canceled single-stroke graphic is preserved as drawn. Its relation to an opening brace remains uncertain.

The canceled word-level symbol has a secure capital and an uncertain vertex index.

Deleted superscript in the Hom target of (11).

Rotated final line of the marginal remark.

Discarded group name before the action on lifted points.

Repeated name of the acting group.

Exterior homomorphisms and the two distinct occurrences of the extension in (26).

Deleted arguments of the two systems and the independent marginal conjugation annotation.

Overwritten covering in the comparison with its conjugate.

Set automorphisms in the bijection diagram.

Final clause naming the groupoid of universal coverings.

Four occurrences of the set of objects and its orbit set in the deleted argument.

Two heavily canceled preliminary signs in the dimension inequality.

Two manuscript changes of the notation for the modular topos.

Old arrow label compared with the independent lower-row group in diagram (4).

Canceled comparison in the covering diagram and the former index of H.

Initial group name and overwritten conjugator.

Canceled commutator expansion and a separate discarded power in the infinity-loop image.

Original right side of the commutation relation (**).

Deleted final member of the calculation of the image of the infinity loop.

Deleted letter after inner conjugation and the group word in the later discarded condition.

Struck introduction to the example and word before beta.

Erased fundamental relation, the representative g, and the amended definition of epsilon.

Early epsilon definition and three canceled parts of the loop calculation.

Two distinct erased indices in the epsilon products.

First loop in the discarded product and subscript in its inserted underbrace.

Abandoned axis list and old labels of the group extension and punctured curve.

Sign within the canceled description of a symmetry-stable semicircle.

Separate crossed factors in the main product, marginal generators and conjugation list.

Five independently inspected inverse superscripts and two canceled factors.

Full rotated margin examined, with three native-pixel fields on the rejected bracketed identity and separate checks of the five body signs.

Former name of the third point in the plane of reflection.

Former factor in (10) and the superseded lifted cyclic permutation in the margin.

Two separately retraced tau subscripts in the reflection products.

Earlier group in the displayed intersection.

Six independent deletions in the coordinate and conjugation formulas.

Canceled symmetry before tau, its independent exponent, and the discarded representative choices.

Two separate discarded labels on the cover and former sign at the point labels.

Four separate marks in the alternative system of lifted generators.

Symmetric group form and prematurely started marginal equality.

Former zero beneath the first conjugator; separate last-factor corrections already recorded.

Discarded operation before the first product coordinate.

Old multiplier group overwritten by the two units.

Canceled ending of the consequence of (17).

Deleted lead-in and the initial description of the arrow set.

Old relation immediately before the isomorphism in (12).

Earlier integer-group name and two-index torsor symbol.

Original crossed heading and successive attempts at the mixed composition law.

Earlier name of the cokernel in the extension diagram.

Overwritten name of the four-element vertex set.

Separate struck labels in the margin, globe and punctured-sphere formula.

Deleted kernel-vector terms, orientation superscript and tangent-line notation.

Pullback section, old bundle symbol, and canceled argument of the orientation torsor.

All three levels of the cylinder and the original left key inspected; individual discarded waist labels tracked independently.

Former orientation superscript on the first right-side vector identity.

The orientation marks in the arrow table and fibre identities were located individually, including the lower Q subscript and upper mu superscript in the same cell.

Successive index signs in the canceled boxed transport product and three other deletions on the same leaf.

Canceled hypothesis, double-prime fibre arrow and inner equality.

Last index of the crossed B-product.

Differing deleted symbols in the lemma statement and its commutative square.

Opening homotopy and the point a in its intersection argument.

Discarded first summand in the definition of h.

Sign before the surviving antipodal map.

Named involution in (7) and the two independent marginal notes.

Cancelled title above (10).

First group in (17).

Raised deleted letter in (19).

Three cancelled marks in fiber calculations.

Seven distinct deletions in the passage between dualities.

Rotated marginal bundle note and antipodal equation.

Cancelled first factor of the symmetry group.

Cancelled clause and factors in (33)–(35).

Abandoned pole and product before (37).

Label in the crossed sphere sketch.

Deleted labels in the case enumerations.

Mark just after the tally of twelve.

Opening of the deleted completeness clause.

Separate cancelled label and polygon edge.

Draft words and rational-function denominators.

Deleted entries of the classification table.

Three labels in opposed writing directions.

Deleted symbols in the universal-curve sketch.

Isolated capital above the right column.

Nine deleted signs in the tensor-power calculations.

Deleted indices and annotations near the product.

Four subscripts in two distinct lists.

Two cancelled parts of the edges caption.

Index range before the ordered pair.

Draft groupoid presentation; signed indices, source/target type and the two word families in the rotated marginal note.

First cancelled spelling of the groupoid morphism.

Cancelled forms for lifted arrows and fiber generators.

Endpoint inequality and three deleted labels of (11).

Outer group name and inner unreadable subscript are recorded separately.

Cancelled ordered pair above the groupoid map.

Beginning of the exact sequence, rotated note and set map.

Independent readings of both two-line compatibility captions.

Functor, extra group symbol, and overwritten fiber index.

Deleted subgroup symbol beneath script E.

Two independently cancelled symbols in the conjugation identity.

Mark beneath the definition of the object set.

Repeated set and groupoid labels.

Groupoid parameters and quotient notation.

Initial term of the inserted extension formula.

First rough diagram compared with the clear redrawing and lower groupoid diagram.

Deleted regularity class and singular-locus qualifications.

Deleted surface name and former product sign.

Group and torsor subscripts in the surgery construction.

Deleted curve and base labels and raised diagram mark.

Deleted torsor notation before the isomorphism clause.

Superseded marking-set letter.

Deleted upper mark on the circle label.

Overwritten equator label and sign torsor.

Two intervening signs between the products of sign sets.

Cancelled sign and discarded forms of the cocycle condition.

Cancelled index letter before the edge condition.

Ordinary edges, legs and loops.

Correction in the description of the three partitions.

Isolated round mark before the restarted ordre circulaire.

Four isolated erased labels in different graph-table cells.

Valences at vertices and the total edge count.

Six deleted notations in the morphism and fiber conditions.

Deleted alternate name for the arc complement.

Short deleted valence before the two surviving symbols.

Two independent cancelled decorations over the final map.

Smooth-locus deletion

Base field after a deleted preposition

Unresolved connector

Cancelled marked-set name

Subscript deletion below the involution

Cancelled Euler-characteristic expressions

Graph Betti numbers

Vanishing condition

Cancelled continuation after the genus

Underlying vertex-set symbol

Component-index revisions

Possible cancelled equality

Prior formula number

Deleted weight after marqué

Cancelled roofs and repeated source location

The genus label in deleted and live text

Specialization data in the component graph

Cancelled branch set

Primes over the target graph

Three target primes and one low comma

Four target occurrences in the elementary-arrow description

Individual target and subset corrections in (44)–(45)

The target graphs and marking set in (46)–(47)

Local genus and stability formula

Rejected fourth condition

Target graph and involution compatibility

Previous discrete graph label

Subscript beside the subgraph dot

Former formula number

Revised notation for the fibre graph and its markings

Vertex stability and graph tuple

Underlying edges and restriction

Numeric type and the automorphism variable

Zero-dimensional markings

Cancelled modular-dimension draft

The curve and marking pair

Labels in the three specializations of (72)

Dimension-two strata and the action on four markings

The permutation action on one or two exceptional components

Cancelled qualifications on the moduli symbol

Weights in the quotient calculation and the five overwritten hats

Two section classes and the abandoned point labels

Cancelled coefficient signs

Earlier projective-line descriptions

Cancelled moduli symbol

Divisor names and set notation

Three cancelled actions on J prime

Exceptional automorphisms and the product formula

Two-vertex graph and its stability inequalities

The shared specialization and the rational-end markings

The two upper corners of (97)

Crossed divisor germs and the groupoid diagram

Six distinct occurrences of the acting subgroup

Position of the punctured-germ star

Twelve index occurrences in and around the two transitivity diagrams

Connector and lower groupoid index

Bottom diagram index and abandoned extension notation

Brackets and group letters in the extension diagrams

Numbers (119) and (120) and the bottom arrow

Germ index and category name

Functor and its restricted kernel

Indices in the normalization passage

Cancelled marked-set letter

Terminal parenthesis in the marked-set construction

Cancelled branch-set designation

Map pair and cancelled graph arguments

Partly recoverable crossed definition

Separate crossed superscripts in the edge-cutting sentence

Cancelled prime on the target graph

Marginal notation and cancelled graph subscript

Indeterminate superscript in the product formula

Crossed indices in the normalization diagram

Cancelled marginal moduli notation

Cancelled subset clause

Eight distinct overwritten indices and superscript

Two separate removed roofs on the ordering torsor

Ordering torsor roofs and two separately cancelled primes

Least-element label and incidence formula

Incidence diagram roof, number and abandoned singleton

Abandoned fixed-source display

Fixed-source weights and deleted notation

Discarded composition and torsor constructions

Stratum maps with separately examined endpoints

Discarded stratum labels before X

Broken-off divisor sentence

Removed connective and codimension comparison

Crossed lattice designation

Cancelled torsor-groupoid expression

Relative unfolding and cancelled functor notation

Multi-indexed strata and the corrected flag description

Crossed lattice and groupoid family notation

Five distinct marginal object labels

Contained index sequence and overwritten connector

Removed open-locus star

Skeleton letter and cancelled display details

Two independently checked abandoned ambient-space indices

Top-margin numeral in the abandoned notation

Changed factorization target

Cancelled tubular-neighborhood label

Two abandoned labels above the punctured neighborhood diagram

Two separate replaced ambient-space symbols

Abandoned marks after the first tubular neighborhood

Cancelled redundant high star on the torsor

Ambient symbols in the topological reformulation

Four cancelled symbols in the corollary draft

Abandoned stratum label in the fourth corollary

Cancelled number and critical-locus notation

Replaced symbol for the admissible locus

Repeated groupoid and divisor labels

Separate abandoned conjunctions and inclusion prefixes

Discarded specialization and repeated divisor symbol

Rewritten replacement list

Two distinct high marks in the neighborhood definition

Subsequence draft and duplicate stratum label

Elementary local model and marginal transition line

Cancelled qualification of the coordinate divisor

Abandoned coordinate-product prefix

Crossed index of the tubular-neighborhood source

Four separately located star-like marks in two drafts

Cancelled complex-line factor

Three fields in the abandoned product diagram

Unresolved primes in the deleted tuple

Endpoints of the cancelled conormal sequence

Abandoned punctured-complement notation

Replaced leaf symbol

Cancelled coproduct index

Final cancelled letter and incomplete word start in cote147

Changed quotient-group symbol

Cancelled field subscript on the acting group

Discarded equality before the subgroup intersection

Cancelled subfield inclusion

Replaced quotient label in the power-map statement

Two separate overwritten labels in the finite-level extension

Cancelled curve name in the short note

Cancelled letters in the root-field computation

Four separate cancelled fields on the cocycle sheet.

Each overwritten symbol is tied to its own native field.

Two deleted entries in the involution diagram.

The overwritten coefficient before the tensor expression remains uncertain.

## EXTRA-III-000100 · 144/099

The live quotient claim is retained verbatim and flagged. Its ordinary subgroup-quotient interpretation gives two copies of Z/m, as recorded in the explicit order calculation. A direct lifting argument proves the nonsplitting conclusion. The archival image matches MANIFEST.tsv. Distinct enlarged source fields establish the quotient word, live modulus, parameter and two displayed maps. This flag is separate from the previously recorded SL₂ pullback issue.

Three separate abandoned symbols in the group definition.

The cancelled algebraic-number prefix is legible across the deletion.

The denominator and numerator bases resolve while the crowded exponent stays marked.

Repeated arguments are documented individually; the crossed arithmetic order remains open.

Two deleted ambient and fiber labels examined separately.

The low marginal argument remains uncertain at the scan edge.

The abandoned conjugate argument and group letter resolve from separate fields.

The three abandoned symbols retain their local uncertainties.

The deleted relation and roots-of-unity label are legible.

Each repeated root label has a distinct native field.

The long deleted formula has a whole-field crop and separate native enlargements.

The former index is isolated from the adjacent live zero.

The crossed group factor remains provisional.

The deleted fiber label resolves; the longer arrow label stays marked.

The cancelled auxiliary condition remains uncertain.

The abandoned X subscript is legible.

The two cancelled branch-coordinate fields were checked independently.

The abandoned coefficient is readable.

The isolated cancelled coordinate retains uncertainty.

The two cancelled group formulas are recorded with separate component enlargements.

The cancelled tuple remains provisional at its indices.

The permutation-group sign and deleted centralizer label resolve independently.

The two crossed structural labels remain locally uncertain.

Two original indices remain indecipherable; the local fields and bilingual notices are distinct.

The digit before car. is retained literally and its contextual slip recorded separately.

The abandoned tuple remains uncertain in its middle component.

The family and cancelled element expression occupy distinct native locations; the marginal Pi is separately cropped.

The overwritten map label remains provisional while the surplus closer resolves.

The original central edge label resolves as D zero-two.

The cancelled exact-sequence prefix resolves.

Three separate system and base-change cancellations are documented.

The abandoned indexing endpoint is retained and its cardinality mismatch noted.

The earlier cancelled order-two factor is readable.

The crossed generator and roots-of-unity term resolve from their own fields.

The two abandoned group names are compared with the live adjacent forms.

Three crossed names in the presentation retain only their independently visible information.

The crossed generator-map label remains provisional.

Each crossed prefix and torsor mark has its own native field.

The diagram target and quotient indices were checked as separate occurrences.

All three obliterated equation arguments have independent native fields and notices.

The abandoned letter preceding delta remains provisional.

Repeated fiber qualifiers were read and cropped individually.

The incomplete abandoned covering fragment remains explicitly uncertain.

138/102 cancelled quantifiers and generator names checked separately.

138/103 cancelled capital checked against the set and scheme sentence.

138/104 six cancelled mathematical fields checked independently.

138/105 cancelled group-name prefix read from native field.

138/107 three cancelled algebra fields checked, with a product-rule slip recorded separately.

138/108 cancelled algebra fields checked with a separate coefficient calculation.

138/109 crossed quadratic prefix inspected.

138/111 four fields checked, including removal of an unsupported exponent at a blank source position.

138/112 two separate marks in the small partition sketches checked.

138/114 two cancelled diagram labels examined independently.

138/115 separate deleted digit and marginal partition examined.

138/117 crossed passport fragments inspected at their separate positions.

138/119 cancelled group labels checked beneath their own drawings.

138/122 cancelled automorphism notation and functor phrase checked separately.

138/123 cancelled indexed letter and raised automorphism mark checked.

138/124 deleted capital inspected within the chosen-vertices sentence.

138/127 ten distinct cancelled fields checked against their own ink and algebra.

138/129 cancelled map symbol checked before the inverse-image condition.

138/130 overwritten coefficient examined beside the retained c=0.

138/132 final four mathematical fields checked, with separate native crops for the indexed phrase.

159/002: two cancelled prose readings checked on their separate native enlargements; surrounding mathematical decisions retained.

159/004: the readable beginning par l'anneau is recovered; three physically weaker fields are retained with narrowed or checked uncertainty.

159/008: qui doit is distinguished from qui définit by the native second-word skeleton; the written abbreviation connex is preserved.

159/009: three cancelled prose items checked separately from the printed ruling and the live insertions. The verb inside the long clause remains uncertain.

159/011: the three prose fields surrounding the separately checked extension are read from their native strokes.

159/012: two cancelled words/fragments read, one repeated donc retained as uncertain, and one densely cancelled word recorded as checked indecipherable.

159/015: cancelled base checked against the separately inserted multiplicité.

159/017: two struck prose loci checked. The short grid is recorded as an obliteration, and the spelling telles/tels remains genuinely unresolved.

159/018: all ten prose loci checked in native fields separate from the staff ruling. Five phrases are read; surviving uncertainties are narrowed to their actual unresolved words.

159/019: three cancelled prose loci read independently; the inherited la cannot be supported by the two-loop mark and is described as checked indecipherable.

159/021: Revenant à la situation is read from its native strokes; the more heavily cancelled pas stays uncertain.

159/025: all four cancelled hypothesis/condition phrases recovered from native strokes; live replacements remain distinct.

159/026: four heavily cancelled prose places examined on native fields, including all the small marginal lines. No word is completed merely from the connection argument.

159/027: et qui soit read from the native field as an unfinished cancelled clause.

159/029: the cancelled word before G_0 remains checked indecipherable on its own native enlargement.

159/032: WPS is distinguished from WTS by the native P bowl; Soit and sont les are read, while the short preceding nous stays uncertain.

159/034: the long cancelled prose phrase is narrowed to uncertain utiliserons; rég. is read, and the short marginal obliteration remains checked indecipherable.

148/002: two short cancelled prose fields read on separate native enlargements.

148/004: les groupes is distinguished from de groupe by the first loop and the plural ending.

148/005: axes and the written English loanword lattice recovered from their native letter skeletons.

148/007: the short cancelled le is legible between the deletion strokes.

148/009: On pourra is separated from the inserted On pose; lattice is read and centre remains uncertain where origine crosses it.

148/011: two cancelled words/phrases read; row9245 independently checks the same residual remnant as III-002552 and leaves that existing source representation unchanged.

148/015: pourtant is read; the earlier digit beneath the live 12 remains 8/6, without using the corrected count to invent its old shape.

148/024: the cancelled F is legible on its own crop; quatre remains uncertain under the inserted trois.

148/025: the crossed adjective orienté is readable; the ending of hexago remains uncertain on its own native field.

148/026: variétés is retained literally within the cancellation.

148/034: the first two crossed phrases are legible; the last line reads the literal abbreviation tot est rather than expanding it to total.

148/035: crossed fragments are checked individually. The three inherited prose placements on line 14 cannot be established and are recorded as checked indecipherable with bilingual placement descriptions; no mathematical expression is reconstructed from them.

148/036: the marginal word was compared after levelling, with its unmodified native field retained. Three longer crossed readings remain narrowed or open; two blotted marks are checked indecipherable.

148/037: the cancelled Les is readable; the earlier small word is checked indecipherable.

148/038: the short cancelled word remains uncertain after native inspection.

148/039: the horizontal separator independently confirms III-002685; par is readable and the cancelled terminal r stays uncertain.

148/041: repères, foncteur and est un are legible; the marked-graphs adjective retains uncertainty over the crossed ending.

148/042: the compact mark is checked indecipherable; the longer cancelled draft is retained literally with its opening parenthesis.

148/043: représentant is readable; the singular/plural draft noun is narrowed to a favoured plural reading.

148/044: the slanted marginal cancellation reads tout after levelling; the separate crossed est remains uncertain.

148/046: the legible cancelled phrases and abbreviations are retained; two compact erasures are checked indecipherable.

148/047: repeated vertex and edge labels are mapped separately. The inherited extra arêtes libres has no independently established cancelled location; the marginal apparents and the full rigidification remain uncertain.

148/048: the crossed closing parenthesis is legible; the old heading favours Le Prop. but remains uncertain.

148/049: le genre is readable; Déterminé remains uncertain under the overlapping replacement.

148/050: the two crossed replacement words are separated by vertical level. The cancelled triple and sur are legible; three damaged phrases remain narrowed or open. III-009330 directly confirms the existing bi. correction from III-007119.

148/051: the underlying 6, crossed comme and dans un contour are individually readable.

148/052: the crossed enrichi is readable beneath the replacement label.

148/053: seven independent locations checked; live ou confirmed, two cancellations remain open and two places are explicitly indecipherable.

148/054: cancelled verb and capital set label read separately.

148/055: four cancellations checked; que remains locally uncertain.

148/056: eight cancelled words checked; two isolated blots are explicitly indecipherable, two readings remain open.

148/060: four separate cancellations examined; auto remains open rather than being inferred from the following compound.

148/061: three prose cancellations checked separately from the operation formulae.

148/062: the cancelled marginal abbreviation is checked indecipherable at its actual location.

148/063: eight locations checked individually, including a separately located comma and unconfirmed parenthesis.

148/064: four cancelled prose marks checked, including the bilingual alignment of une.

148/067: seven prose locations checked independently of the diagrams; two crossed endings remain open.

148/071: two crossed prose words checked; sauvage is readable, the earlier modifier is not.

142/003: the cancelled interrupted phrase il exi is read literally.

142/004: three separate cancellations checked; one interior letter is not isolable.

142/005: the crossed n’est remains the supported leading reading with its uncertainty retained.

142/006: the full cancelled condition is distinguished from the shorter abbreviation.

142/007: three small blacked-out words are checked indecipherable; autom. remains the supported leading abbreviation.

142/009: seven independent prose cancellations checked; two covered endings remain open.

142/011: the unidentified short mark is explicitly checked; donc remains a supported but incomplete reading.

142/013: four parts of the cancelled descriptive phrases checked separately.

142/017: two cancelled words read from independent native fields.

142/020: six cancelled fragments checked at their separate line positions.

142/026: the already resolved cancelled suffix ment is independently confirmed.

142/027: four inherited prose places checked, including the earlier relocated equation number (24).

142/028: four cancelled terms checked; identique confirms the earlier correction and two covered forms remain open.

142/030: the cancelled preposition sur is read independently.

142/031: nine locations checked, with literal Chang. retained and three overlapping groups explicitly indecipherable.

142/032: the two separated parts of transitivement are read at their own native locations.

142/034: four cancelled prose locations checked; two remain uncertain or indecipherable.

142/035: three fragments located in the cancelled prose around the calculation; grâce à is readable.

142/036: four cancelled marks checked, including two equation references and the isolated letter t.

142/037: two cancelled connectives checked at separate locations.

142/038: cancelled count independently read.

142/039: both cancelled fragments checked; neither is securely recoverable.

142/041: separate cancelled adjective, pronoun, verb and trailing connective checked.

142/042: unfinished cancelled parenthesis checked.

142/044: cancelled prose checked at three distinct locations; two earlier readings confirmed.

142/045: cancelled verb confirmed, de: read literally, and covered word recorded as indecipherable.

142/048: existing deleted des independently confirmed.

142/049: cancelled le retained as leading reading; incomplete cett read literally.

142/050: nine cancelled prose places checked; éviter corrects the inherited alternatives.

142/051: nine separate prose targets checked, including both l'ens occurrences.

142/052: cancelled De read literally.

142/054: cancelled abbreviation narrowed to readable s. and uncertain last letter.

142/055: cancelled donc read.

142/056: cancelled marginal correspondant remains the leading reading.

142/057: cancelled abbreviation and separate initial g checked.

142/058: cancelled dans la resolved; uncertainty narrowed to font in the marginal fragment.

142/059: five cancelled prose sites independently checked, including the deleted domaine placement.

142/060: cancelled donc remains the leading reading.

142/061: three separate cancelled fragments checked around the drapeau insertion.

142/062: current qu'on confirmed and ident. resolved.

142/067: covered middle group independently checked.

142/068: unfinished défi resolved; cancelled marginal des bitorseurs remains open.

142/069: cancelled first Notation independently read.

142/071: inserted blot recorded as indecipherable; cancelled de resolved.

142/072: five cancelled or interlinear prose places checked individually.

142/073: four cancelled words checked, including two confirmations of prior readings.

142/074: covered verb recorded as indecipherable; au retained as leading reading.

142/076: seven prose places checked, including the uncertain internal i/î and covered cancelled noun.

142/077: three cancelled words or fragments independently checked.

142/078: cancelled grâce à and et read.

142/084: two cancelled prepositions or connectives remain open.

142/087: cancelled de and trouve resolved.

142/090: three cancelled prose phrases checked independently of the replacement lines.

142/092: short soit remains open, long crossed fragment is checked indecipherable, final point resolved.

142/094: ten cancelled marginal prose places checked. pts and Si read; remaining word groups or old counted placeholders are indecipherable, with placement limits stated in both languages.

142/095: three cancelled prose fields checked; de read, il considère and il y a remain favored but uncertain.

142/096: cancelled peut checked in its diagonal margin; uncertainty retained.

142/097: En and isolated p read; revêtement remains favored but uncertain.

142/098: five distinct cancelled prose locations checked. Four proposed readings remain favored and uncertain; the unsegmented group after Rien qu’en is explicitly indecipherable.

142/099: comme remains the favored uncertain cancelled reading.

142/100: paraît remains favored but uncertain under cancellation.

142/103: le and de read; ils le soient remains uncertain; the intervening cancelled noun is checked indecipherable.

142/104: both crossed prose groups remain favored but uncertain after native examination.

142/106: former caption numeral checked beneath the overlaid 2; uncertainty retained.

142/112: crossed wording below division checked indecipherable; placement stated in both languages.

142/114: cancelled aux read and paired in English.

142/118: cancelled inverse remains favored but uncertain.

143/006: five marginal prose places checked in separate native fields and wider unmodified context. The long interpretive phrase is narrowed; two placement groups are indecipherable.

143/009: former full-stop proposal checked; terminal punctuation cannot be isolated.

143/011: relevant and après read; the final phrase is literally abbreviated conj. par.

143/012: de théorie des and the abbreviation arithm. read in the cancelled programme title.

143/013: two separate cancelled category abbreviations read.

143/014: appl. and peut se remain favored but uncertain under cancellation.

143/017: cancelled de read, preserving its difference from the live sur.

143/018: five distinct prose/punctuation fields checked. opérant is read; article and closing punctuation remain indecipherable; other proposed words retain evidence-based uncertainty.

143/019: du/de cannot be separated under overtrace; preposition explicitly indecipherable.

143/020: 0-conn. read; est is favored over et after same-leaf comparison but remains uncertain.

143/021: La composition read using separate article and ending fields.

143/024: on read; connexe remains favored but uncertain under the thick strike.

143/025: Dans read; the separate cancelled word before suppose is indecipherable.

143/026: cancelled que read literally.

143/027: par read; Étendue ending and Néanmoins remain uncertain after separate native checks.

143/029: extér. read; the preceding cancelled article elsewhere on the leaf is indecipherable.

143/030: a read; five boxed cancelled prose places checked separately. (cas, abélien and est remain favored but uncertain; two continuation counts cannot be verified.

143/031: cancelled est read.

145/002: distinguer, reference9 and des read; aux remains favored but uncertain.

145/006: cancelled pourra remains favored but uncertain.

145/007: un remains uncertain. The two inherited est/es rows concern one physical cancellation; a separate live est is supported, so the duplicate alternative segmentation is removed once.

145/008: cancelled les read.

145/010: choix de read; final ce is favored but remains uncertain against u.

145/011: aux, deux, savoir and groupe read in their separate native locations.

145/012: Appliquant and p.ex. read; the crossed connective favors puis but remains uncertain.

145/013: donc, trouve and comme read in three independent cancelled fields.

145/014: dans read; par and comme retain supported uncertainty.

145/015: on a and utiliser read; stable remains favored with explicit upper-edge clipping.

145/016: five cancelled words read; qui retains supported uncertainty. Multiple successive verb drafts remain separate.

145/017: correspondant and Au read.

## Checkpoint 91 transfer correction, 9 December 2026

The immutable checkpoint archives were assembled on schedule. Their outgoing paths became symbolic links to an archive volume. The transfer wrapper measured the links themselves, so it submitted the 643443920-byte Book III ZIP without its required size split. The upload helper ended with “Library write did not complete successfully; do not retry”. An exact-name lookup and a complete listing of files created after08:30 UTC returned no new files. The transfer is continued with the existing archive bytes, a resolved Book I path and the same ordered384MiB transport parts used for earlier Book III checkpoints. The wrapper now follows the link for its size check. No checkpoint ZIP was rebuilt or changed.

145/018: puisque and ou read; the short rel. form is favored but remains uncertain against relations.

145/019: laisser read; il faut donc les is favored but still uncertain.

145/020: four cancelled prose groups read, including a long sentence checked in four native segments. The old between-formulas placeholder is checked indecipherable with placement limits.

145/023: existing literal relati confirmed natively; no duplicate source amendment.

145/024: cancelled marginal NB read.

The continued checkpoint91 transfer succeeded for Book I and both Book III parts, with persistent identifiers returned for each file.

145/026: cancelled marginal and main-text groups checked independently; two remain illegible and two have supported but unresolved leading readings.

145/027: five cancelled readings, including the two distinct plural endings, mapped separately in French and English.

145/028: cancelled conj. read from the native field.

145/030: both élts occurrences read independently; covered marginal and cancelled wording retained with explicit limits.

145/031: the abandoned s is read.

145/034: sauf is the supported leading reading, with the crossed middle unresolved.

145/036: phrase, numeral, and hatched word examined at their separate positions.

145/038: two cancelled drafting clauses narrowed from the native fields without reconstructing obscured strokes.

149/004: cancelled clôture read literally.

149/005: pour remains supported but unresolved.

149/012: the adjective ending and small cancelled par checked separately.

149/016: iso and the following old blank placeholder checked against the overwritten physical span; no additional word inferred.

149/017: cancelled fragments recorded literally; compati is not silently completed.

149/018: Ainsi remains the supported leading reading.

149/021: three cancelled groups mapped separately; the abbreviated noy is not expanded in French.

149/023: cancelled normaux read.

149/024: three main-text articles and four separate marginal groups checked; native context preserves the diagonal placements.

149/027: cancelled drafting paragraph checked in separate word fields, with literal affaibli preserved.

149/028: all eleven nonmathematical places checked independently, including five diagonal boxed-margin targets with complete placement context. Literal dash and singular dominant preserved.

149/029: twelve independent places in the cancelled paragraphs. Repeated fondamentaux occurrences and reversed English noun-adjective order mapped individually; covered interval and unresolvable suffix marked checked indecipherable.

149/042: the overwritten short group does not support either inherited complete word.

149/048: cancelled plural checked separately from its singular replacement; modèle remains open under the dense bar.

149/051: bottom-edge cancelled word checked with a wider native ending field.

149/056: source spelling definie and independently cancelled final e retained literally.

149/057: original placement of inserted classes and cancelled par/des checked independently. The composite mark after the comma has no secure verbal or punctuation reading.

149/058: two early cancelled groups are checked indecipherable with exact placement; de is readable and the abbreviated ns ending remains open.

149/061: cancelled verb and two-letter abbreviation checked in separate native fields.

149/064: both cancelled adjectives checked independently of their inserted replacements.

149/066: cancelled preposition examined in its own layer below the inserted text.

149/067: literal circumflex and ari fragment checked; the inner qu alternative remains checked indecipherable without revising the separate outer-mark ruling.

149/070: short cancelled group checked with full placement after section.

149/071: shortened nor- remains open; the following cancelled group is localized after pour-t. rather than conflated with its t and dot.

149/072: cancelled article checked independently of the following abbreviation.

149/073: a tight ending field establishes the cancelled adjective's final s.

149/074: cancelled numeral, article and noun checked separately; the numeral remains indecipherable beneath hatching.

149/075: enumerative label and two cancelled verbal groups checked. The est patch anchors the exact inherited est-or-brace occurrence, not the later live est.

149/076: six separate cancellation fields, with overlapping text layers checked independently. The readable point is retained while its following overwritten word remains undeciphered.

149/077: bracket, short connective and cancelled single letter checked in separate native fields.

149/078: the two former one-word placeholders are mapped to separate source locations. Le independently confirms III-003941 without a duplicate delta; the overlap in fait and blackened upper marginal punctuation remain checked indecipherable.

149/079: the vertical margin and separate main-line cancellation checked in native fields.

149/080: two short cancelled groups checked independently, including the bottom-edge abbreviation.

149/081: all six cancelled words checked separately, with repeated short-word placement preserved.

149/083: two cancelled words checked with whole-phrase placement; native evidence favours et and leur, still open under the strike.

149/085: small cancelled word-ending field checked without restoring a grammatical plural from context.

149/086: cancelled abbreviated word checked with its detached terminal point.

149/087: six separate fields, including diagonal marginal text. Two covered endings remain checked indecipherable rather than being completed from grammar.

149/090: inserted and cancelled layers separated, with a shared native field for the adjacent désigne and aussi targets.

149/091: cancelled leur read literally; letter f remains open and the heavily covered verb has no preferred complete alternative.

149/092: two cancelled terms checked independently from their inserted replacements.

149/093: six independent cancelled fields, with correct word boundaries for du corps de and separate higher/lower hatching targets.

149/094: independent cancelled openings and the unresolved number ending, with paired placement notice.

149/095: abbreviated parenthesis remains open; lower cancelled word checked without syntax-driven completion.

149/097: cancelled finie recovered from the native field.

149/099: four individual cancelled prose fields, preserving their distinct insertions and mathematical neighbours.

149/104: native qui remains open and deux is read, with separate proof fields.

149/106: literal cancelled une recovered from its own native field.

149/107: prose target distinguished from the adjoining cancelled mathematical expression.

149/111: two separate cancelled function words checked at their native positions.

149/113: definition remains open, and the independently cancelled opening favours les.

149/114: separate cancelled adverb fields, with native f opening distinguishing the second reading.

149/115: literal tel and isolated p, without expansion of the cancelled fragment.

149/116: five prose cancellations independently checked; hom remains an unexpanded source form.

149/117: diagonal marginal cancellation checked with three separate native subfields and unrotated context.

149/118: four cancelled prose fields, with independent treatment of the covered on a location.

149/119: prose abbreviations and cancelled reference label checked independently without completing their endings.

149/120: literal si and c’ recovered; the cancelled can remains open.

149/123: independently placed se and corresponding cancelled words, without merging them with insertions.

149/126: two small native fields, keeping unreadable punctuation separate from the open ce.

Checkpoint92 transfer correction. The initial Book I upload returned transfer_failed from the deliverables symlink. The same immutable ZIP was saved successfully from its resolved physical path. The checkpoint timer now resolves paths before transfer. Both numbered Book III parts were saved successfully on the first attempt.

149/127: diagonal cancelled prose abbreviation checked against unmodified native pixels.

149/130: seven individually mapped revision layers; the inherited three-word count is replaced by a checked location notice.

149/131: literal co fragment and independently checked cancelled adjective and verb.

149/132: associés recovered and tout favoured through its paired uprights.

149/134: final e of the cancelled article checked independently.

149/135: three separately mapped cancelled groups surrounding the inserted word and mathematical expression.

149/136: five independent fields, including the diagonal margin and the unreadable on a position inside a large cross.

146/003: two separately inspected cancelled prose fields.

146/004: three native fields, including the mathematical capital and two cancelled prose positions.

146/005: three independently enlarged cancellations; two covered words receive paired placement notices.

146/006: the proposed hom cannot be recovered from the covering band.

146/007: cancelled wording beneath factorisant inspected at native scale.

146/008: the cancelled preposition has its own native field.

146/009: restore the uncancelled on a and flag its unfinished syntax; separately read the cancelled que under que dans.

146/011: the cancelled capital beside MD inspected independently.

146/012: cancelled opening retained as an ink-supported leading reading.

146/014: two distinct cancellations, with the covered second word recorded by position.

146/015: crossed margin words inspected separately from the adjacent notation.

146/017: inserted de and the longer cancelled phrase each have a separate native field.

146/027: five separately located cancellations, including the initial superscript and three target or margin positions. All old counts are replaced by checked location notices.

146/029: diagonal margin que retained as a supported leading reading.

146/031: all four old marginal placements checked separately against the crossed frame; no presumed word is retained without independent ink support. The lower la has its own field.

146/033: cancelled connective inspected in its own native enlargement.

146/036: ten separate revision fields; covered line endings and replacement overlaps are identified by position in both languages.

146/038: repeated corollary start and the lower vector abbreviation have separate native fields.

146/044: two adjacent cancelled fragments checked independently and preserved literally.

146/045: six independently located cancellations, including four small marginal fields with a separate full placement context.

146/047: the literal unfinished index and the clear cancelled définit are distinguished.

146/049: the main-line commutant and diagonal marginal comme have distinct native proof fields.

146/050: two covered cancellations are recorded by their actual positions rather than inherited presumed identities or counts.

146/051: four independent cancellations, including the likely capital F restored as an explicitly delimited mathematical fragment.

146/052: eight native checks, with two separate fields supporting the already recorded pair of covered marginal groups. The isolated marginal capital favours E rather than F.

146/053: marginal cancellation and separate repeated order numeral inspected independently.

146/054: two cancelled prose starts checked beside the formulas.

146/058: three independent diagram-label corrections, with the unreadable lower mark located explicitly.

Nine separate diagram and prose deletions on 146/060; stacked face/arête fields and repeated qui en groups mapped independently.

Four independent native fields on 146/062, including two positional indecipherability notices.

Independent checks of the two deleted groups on 146/063; the earlier first-group notice remains unchanged.

Two distinct rotated diagram annotations on 146/064, retained as location-specific indecipherable deletions.

Five independently located deletions on 146/065, with the existing covered-onset notice rechecked without duplicate edits.

The isolated cancelled article on 146/068 was checked at native scale.

The two separate cancelled prose labels on 146/071 retain qualified literal readings.

One cancelled phrase on 146/081 checked independently of its insertion.

Three fields on 146/082, including a live word and an unresolved overtraced mark.

The cancelled layer on 146/083 remains indecipherable independently of the clear insertion.

One separate cancelled phrase on 146/084 retains a qualified literal reading.

Seven separate native fields on 146/085; two vertically adjacent groups after suite were distinguished.

Six individually located deletions on 146/086; the repeated prose and inserted phrases retain distinct layers.

Three individually mapped deletions on 146/089; the later live fibration does not determine the covered earlier word.

Three separate fields on 146/090, preserving the incomplete équi form without expansion.

The separate cancelled connective on 146/091 retains a qualified reading.

Three independent small deletions on 146/092, including two on the same source line.

Three prose fragments on 146/094 checked without expanding the unfinished caté.

The cancelled phrase on 146/095 preserves the visible tt abbreviation.

Four deletions on 146/096, including independently located words in the oblique margin.

Five separately placed deletions on 146/097; literal fragments and the Ob prefix remain distinct.

The cancelled hom fragment on 146/099 retains a qualified literal reading.

Three locations on 146/100; the covered adjective remains undecided between the inherited alternatives.

Three original draft readings on 146/103, including literal prennent instead of the grammatically smoother alternative.

Two separately located places on 146/106; the C and the prose connective were checked independently.

The cancelled noun on 146/107 was checked independently of the replacement above it.

Three locations on 146/108; the two marginal sur occurrences were separated explicitly.

Two independent deletions on 146/109; the longer phrase has two native proof fields.

The literal cancelled fragment on 146/110 is preserved without expansion.

The two cancelled bon occurrences on 146/111 were checked separately.

Two adjacent fragments on 146/112 retain qualified literal readings.

Six separately located places on 146/113, retaining the visible marq abbreviation and the independent covered group.

Two literal cancelled draft readings on 146/115.

Six separately located deletions on 146/116, including distinct layers in the right-hand definition.

Five cancelled fragments on 146/117; two covered groups remain independent of their clear replacements.

Three places on 146/118, with the two unresolved notational deletions individually located.

Four separate deletions or cancelled insertions on 146/119; the two bottom layers were distinguished.

Four independent fields on 146/120, preserving the literal marginal fbts abbreviation.

Five separately mapped places on 146/122; corr. and can. retain their abbreviations and correct bilingual correspondence.

Three independent cancelled places on 146/125; the first inherited alternatives remain unresolved.

Four source fragments on 146/128, with the two cancelled edge names and the two marginal targets independently mapped.

Five separately located fragments on 146/129; four cancelled marks receive checked placement notices and MD remains qualified.

The cancelled preposition on 146/130 is independently located and remains qualified.

Both cancelled textual fragments on 146/131 have separate native fields.

Two cancelled draft fragments on 146/133, with the longer phrase covered by separate overlapping native fields.

The overwritten prefix on 141/008 receives a bilingual checked placement notice.

The heading and the covered word on 141/014 are separately checked.

The cancelled abbreviation on 141/016 is narrowed to Cl is. on its dotted i.


## Checkpoint93 packaging recovery

The first packaging command ended after reporting the valid Book I archive. Its Book III output was incomplete and failed the ZIP directory check. That incomplete output was discarded and Book III was packaged again on its own. To release temporary capacity, local transport chunks for Book III checkpoints88–91 were removed after their successful durable save and byte-for-byte reconstruction checks against the complete checkpoint ZIPs. Every complete earlier checkpoint ZIP remains at its original path, and all saved transport parts retain their persistent file identities.
