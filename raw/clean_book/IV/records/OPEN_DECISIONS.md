# Decisions — READERS_IV

## IV-001 — Source-record authority
The 1,818 rows of `records/PAGES.tsv` define this run. Their current French pages are the record; no scan rereading or mathematical proof is authorized or claimed. All 3,836 manifest entries passed size and SHA-256 verification. Markup normalization and layout repairs must preserve the readings, alternatives, indices, cancellations and insertions.

## IV-002 — Subset adapter
The edition 2 builder expects the full archive records and prior work reports, which are absent from this Book IV package. Reuse its rendering, book organization, macro projections and audits through a small local adapter. Derive omitted identity/viewer fields from supplied MAP and cote metadata. Preserve the supplied tools and checker; do not fabricate whole-archive certificates.

## IV-003 — Requested deliverables and source-copy restriction
The prompt requires all final page transcriptions/translations and the style files. Include those deliverables even where unchanged, as the explicit requested-deliverable exception; exclude the input archive, original prompt, unchanged documentary/source files, unrelated books, and external runtime distributions. Rebuild uses the attached package plus this output overlay.

## IV-004 — Provenance limits
Use the supplied page-level French bases and credit roster. Attribute English only when a supplied page-level record identifies its author/run. The package lacks the earlier full per-page English attribution table: label unknown inherited translators as unspecified in the supplied Book IV record; never infer a translator from whole-archive aggregate counts. Record current maintenance separately from original translation.

## IV-005 — Telegram location
At startup Google Drive was reachable without approval. The existing PRO_SOURCES/TELEGRAMS folder was listed; it contained no READERS_IV subfolder, and an exact READERS_IV folder search returned no matches. No incoming telegram has been consumed. Recheck at each timed checkpoint and before delivery.

## IV-006 — Check-event scope
This run sets and maintains translations; it proves no mathematical assertions. CHECK_EVENTS.tsv consequently records `none`, as required. Compilation, inclusion checks and visual inspection are production evidence only.

## IV-007 — English alignment and undecided abbreviation
Part A synchronizes the seven TODO pages and retains the two missing English notices verbatim. It additionally repairs inherited line wrapping on 13 pages and terminal newlines on 30 pages, preserving all non-whitespace tokens and prose paragraph boundaries. All 1,818 French/English pairs have equal physical line counts at the Part A gate. On 45/068, the undecided `fond`/`fond.` alternatives remain verbatim under the translation rule for uncertain unlisted abbreviations; no expansion is guessed. Exact spans and reasons appear in CHANGES_EN.tsv and PART_A_ALIGNMENT_FIXES.tsv.

## IV-008 — Recurring rendering constructs
The original resizebox audit wrapper evaluated graphicx contextual dimensions before binding them to the measured object. The standard now supplies width/height/depth/totalheight and preserves empty canceled boxes without division by zero. The recurring TikZ-CD leftright key is accepted as its conventional leftrightarrow alias. These repairs retain page payloads and genuine scale measurements; neither warnings nor character diagnostics are suppressed. SUPPORT_FIXES.tsv records all changes.

## IV-009 — Words represented by signs
A finite review of 555 candidates accepts 471 lexical signs on 345 French pages for the reading expansion même/mêmes. Every accepted occurrence retains its exact diplomatic span as the first argument of ArchiveWordSign; a reconstruction check proves this wrapper alone does not change the full-form text. Eighty-three mathematical or undetermined equal signs and the complete word lui-\=même remain literal. Source hashes, exact spans, contexts and dispositions are in WORD_SIGNS.tsv. The possible redundant accent and the H^+=A_5 inconsistency are flags only; no reading is changed.

## IV-010 — Defective transport/TeX notation
Some compacted diagrams have obsolete percent comments, duplicated transport quotes or an extra environment terminator. Local repairs restore the existing encoded drawing/label bytes, remove only invalid syntax and preserve mark payloads. Missing math delimiters are supplied around existing expressions; an adjacent braced node after a TikZ arrow is separated with relax to prevent accidental legacy-syntax parsing. Each exact operation is journaled.

## IV-011 — Unit-dependent baseline coordinate
The large overflow at 81/011 comes from a baseline coordinate evaluated after its local drawing units end. Replacing the coordinate by its equivalent physical ordinate removes the overflow without changing any glyph, stroke, scale or source mark. The isolated before/after PDF render is retained as production evidence.

## IV-012 — Publication layout and measured low-fill exceptions

The first complete, reference-settled French reading build is frozen with its exact compile inputs and outputs. The layout repairs are local: individually bounded formulas and drawings may use the existing ArchiveFit/ArchiveFitMath contract, whose runtime rejects a reduction below 70%; other cases are reflowed at natural size. Editorial credit identifiers may wrap at underscores. All manuscript tokens, mark payloads and physical source-line correspondence remain unchanged.

The fill denominator includes every physical page. A flag is not an instruction to compress the text: an actual chapter ending, short contents tail, closing notice, or remainder before an indivisible object can be retained after its neighboring pages are viewed. The before PDF flags 3, 46, 88, 118, 681, 749, 968. All seven have been inspected with their neighbors; 118 precedes a table that exceeds its remaining space, and the others are contents/chapter/book endings. Final measurements and final visual observations will state the exact retained cases.

## IV-013 — Back-matter overflow location

The supplied audit mapped a credit overflow to the unresolved gap after the last source scan and conservatively requested every page. The Book IV adapter now recognizes generated back headings only when each has a unique matching PDF outline and an actual bold printed heading at that destination; the interval extends through the next back heading or end of PDF. This locates credit defects without guessing their pages. It preserves the conservative all-page fallback for unresolved locations. Source-bound overflow mapping remains unchanged. The adapter additionally reviews every logged overflow, including values at or below 2 pt, and every undersized-object location. The initial unlocated diagnostic is retained under evidence/audit_issues.

## IV-014 — Inkless uncertainty choices

The full-book link audit found two visible predictions for selected one-token cancellations and two spurious links on selected empty groups. The supplied annotation walker does not recognize unbraced `\deleted m`; its TeX reader correctly cancels that token. An explicit finite wrapper now recognizes only provably inkless selected token lists, sets their reading payload empty and retains the complete full payload and IDs. A complete census found 14 occurrences across 10 language/page pairs; three per language already lie within canceled material. Four combined-page fixtures verify exact links in both languages/forms, and full projection is byte-for-byte identical to the inherited full output. No French or English reading was changed.

## IV-015 — Visual defects beyond the overflow threshold

Actual baseline image review found an orphaned authorial heading at69/018 and colliding diagram labels at83/136; the lower adjacent labels at79/257 were also crowded. The source changes reserve three lines for the heading and adjust only the finite diagram spacing, label sides/positions and a multiline label. All nodes, arrows, mathematical tokens and alternatives are retained. The final-page remainder of chapterIV.5 is being tested for a natural-size two-column arrangement of independent small diagrams. The measured final outcome determines its disposition.


## IV-016 — Ink beyond the physical paper

Candidate003 has no TeX boxes above 2 pt, but a separate PDF ink audit detects a smashed margin brace above the sheet and a remembered zero-height drawing that ships on the following page and crosses its left edge. Such objects can evade TeX box diagnostics. Repair their local anchor and layout geometry while retaining all glyphs and paths; test the four local modes, then rebuild the complete current form. The review plan now includes every physical page with detected off-sheet ink, in addition to the prompt’s overflow, ten-page chapter runs, low-fill and repaired-source pages. The original complete baseline remains frozen; rejected complete candidates and their diagnostics are retained separately.


## IV-017 — Full-mode and English preflight before source freeze

The raw standard overflow census identifies 37 source pages across the language/form streams. Local publication probes of every flagged source precede the remaining complete-book builds; they use the actual prepared pages, standard, projection and publication geometry. Repairs fit only measured objects, reflow long notes or equations at natural size, or change label positioning. Reverse-hunk, visible-token, mark, arrow and physical-line invariants are recorded for the finite batches. Five raw-standard warnings remain because the raw article layout differs from the publication layout; `RAW_STANDARD_OVERFLOW_DISPOSITIONS.tsv` binds each to a clean publication probe of the exact current source. These probes do not replace the complete-book acceptance gates.

## IV-018 — Remembered TikZ anchors require settled local probes

A one-pass local probe of75/010 was insufficient for remembered cross-picture anchors. Local publication probes now run three passes when a source contains `remember picture`; every pass and return code is retained. The complete-book builder already requires reference-settled passes. Actual inspection of candidate004 physical35 confirms that the long returning arrow stays in the margin and reaches its intended sentence without crossing prose.

## IV-019 — Interior diagram collisions found by actual review

Candidate004 passes all mechanical gates but is rejected after 253 actual page inspections reveal collisions in74/090,83/136,45/064,84/070 and84/140. Repair label positions or direct-edge routing without altering arrow endpoints, labels, directions, mark payloads or mathematical text. Inspect all four local modes before rebuilding the complete French reading form. The full candidate, its images and authored defect findings are retained under `candidates/IV_FR_lecture_004`. The literal brace and comma outside cancellation at79/177 remain printed; hiding them would change the supplied reading. At85/073, canceled-only row height may be suppressed in the reading projection only if the entire payload is proved canceled and the full-mode raster remains identical.

## IV-020 — Exact-image reuse after a rebuild

An actual visual inspection concerns the rendered page. If a rebuilt page produces exactly the same complete PNG bytes as an already inspected page, retain that original authored finding only after verifying the old PNG, new PNG, recorded canonical digest and original inspected-image digest. Keep the actual original reviewer, inspection timestamp and archived image, and write an explicit old-PDF/new-PDF binding. This avoids claiming a second viewing of unchanged bytes. Changed images and previously defective pages are never accepted through this rule; they receive a new actual inspection. The unchanged strict verifier continues to require one valid observation and both image digests for every final planned page.


## IV-021 — French reading acceptance after the finite visual repair batch

The candidate004 findings led to 23 exact hunks across 12 page files: five diagram sources in both languages plus the canceled-only spacing repair at 85/073. Independent reverse-hunk and token/mark/arrow checks pass. The final local74/090 scales are 0.7152758241 in reading mode and 0.7032095470 in full mode; restoring three missing English empty-cell separators makes its 34-node position map agree with French. The85/073 full projected masters and rendered full-page pixels remain identical in both languages.

Candidate005 French reading is accepted under PDF SHA-256 `b3938eb217b027d9ebf813f1007d588e16562622d35fa6c57d5326e8aa01f05a`: 968 printed pages, all 1,818 source pages, exact 6,521 visible mark links, zero boxes above 2 pt, zero missing glyphs and zero off-sheet ink. All 255 planned final pages have image evidence: 237 whole PNGs are exactly identical to previously inspected candidate004 images, and 18 changed/new pages were actually inspected again. The original reviewer timestamps and both image digests remain bound. The four retained low-fill pages are the contents continuation, the two short early chapter endings and the closing notice. The ordered acceptance report is in `records/IV_FR_lecture_ACCEPTANCE.json`; subsequent complete forms use the same frozen source tree.


## IV-022 — Full-mode scale and routing repairs after reading acceptance

The first complete French full volume has1,055physical pages, exact14,276visible mark links, no missing glyph and no box above2pt, but its runtime scale ledger identifies74/121 at0.695800770 and78/110 at0.660868267. English-full local preflight also finds74/121 at0.600767112. Preserve this first complete baseline. Repair only full-mode spacing/reflow:74/121 uses4pt array-column separation and a two-line English label;78/110 groups reduced medium/thick math glue around the one expansion. The two reading fixtures remain pixel-identical in each language. Two native TeX glue-register names are added to the run-owned lint extension; the supplied linter and every diagnostic rule remain unchanged.

Actual full-volume image review additionally finds two horizontal arrows passing through intervening canceled node labels at74/044; finite endpoint-preserving routing is required. The apparently stale chapter-opening header on physical277 was a contact-sheet panel misidentification: the individual image has the intended blank header, and a saved check confirms all twelve French chapter openings and their following-page headers. No compositor change is made.

Because the prepared source bytes change, retain candidate005 as a **superseded accepted** reading edition, with its successful acceptance report and digest archived. Bind the next source freeze, refresh the affected complete-cote certificates, rebuild and reaccept French reading, then rebuild French full. Prior acceptance is never silently relabeled as rejection. No manuscript reading or mathematical statement is corrected by these layout operations.

The four-mode close view of74/044 also exposes two reading-form label collisions and an upper arrow crossing the literal parentheses that remain outside a deleted span. Preserve those parentheses and all source glyphs. Apply the required bypass and label positions in the reading forms as well; exact pixel identity is not a reason to preserve a concrete readability defect. The full-only lower bypass may remain conditional when the corresponding reading path has no intervening ink.


## IV-023 — Reacceptance on source freeze006

French reading candidate006 is accepted under PDF SHA-256 `d9c22a1b88a1071d96e7b92229b38cbf84b72114bf16fb14218622d2251ecd89` and source tree `60173a6550f2e7cced286e193580c44e193ece5baaabc9bb6e79a3dfe6bf8e9a`. It has968printed pages, all1,818sourcepages, exact6,521visible mark links, zero boxes above2pt, zero missing glyphs, no off-sheet ink, minimum local scale0.71527582413682, and four retained structural low-fill pages. Of257planned final review pages,254whole PNGs match already inspected images exactly; physical185,220and736 were actually inspected again or newly inspected and accepted. All92current after-standard certificates bind the final prepared pages; before/after totals remain184. The next complete build is French full, in the required order.


## IV-024 — Vertex labels crossed by polyhedron edges

French full candidate002 passes all numerical gates and has209planned review pages. During the80new actual inspections, an enlarged actual-PDF view of physical396 exposes several label/edge collisions in the lower drawing of70/075. The edge paths, their endpoints and all vertex names remain source data; repair only their presentation through finite label placement or tightly bounded label backgrounds, without redrawing the polyhedron or inferring a different geometry. Inspect both drawings and all four local modes. Add70/075 to every form’s complete-book review focus. Preserve candidate002 as rejected and candidate006 French reading as superseded accepted; after the repair, refresh cote70and rebuild/reaccept the French forms in order.

The local repair is now completed and bound to source freeze007, tree `0a5d22c8dc122b8a95b0a0bff9b54c046f598341f976409bee0e18c3c2cafc00`. Six reversible node-line hunks add 0.5 pt white backplates to five upper and seven lower labels in each language. Both drawings were actually inspected in all four local modes. Every original glyph identity, font, size, color, origin and bounding box, and every original nonwhite PDF path, remains exactly identical. All six vertex-dot neighborhoods and each second local page are pixel-identical; the intended raster changes are confined to the twelve small label backgrounds. The four after probes pass actual mark-link coverage and URLs, physical ink bounds, zero overflows above 2 pt, zero missing glyphs and a minimum scale of 1.0. The exact hunks, snapshots, PDFs, geometry checks and authored image records are under `evidence/labels_70_075/`, with the publication ledger `FIXES_PUBLICATION_LABELS_70_075.tsv`. Renewed whole-book acceptance remains pending the sequential French rebuilds and their required final review.

Source 70/075 is outside the 59-source English-full scale census derived from the baseline French full volume's 104 runtime fitting events. A read-only freeze007 recheck confirms that all 59 existing source/projection/support/proof bindings remain current and passing, with no additional compilation and no change to the prior census reports. The evidence is `evidence/english_full_scale_census/RECHECK_FREEZE007.json`; its smallest local scale remains 0.70012190558373. This coverage is local production preflight, while complete English acceptance remains pending.


## IV-025 — French reading acceptance on source freeze007

The complete French reading candidate007 is accepted at 2026-12-04T22:40:51Z under PDF SHA-256 `8ac9d0b52d7b10f62036f67db0ea92090cb1a4496aae43463432ee6c360d826a` and source-tree SHA-256 `0a5d22c8dc122b8a95b0a0bff9b54c046f598341f976409bee0e18c3c2cafc00`. Its 968 physical pages contain all 1,818 sources and 6,521 intended visible mark links. Every mechanical gate passes, including the 70% scale floor and physical ink bounds. Of 257 final planned pages, 256 complete PNGs exactly match earlier actual inspections; physical page365 was actually opened again and accepted after the 70/075 label repair. The immutable original baseline still has its 131 actual observations. The bound acceptance evidence is `records/IV_FR_lecture_ACCEPTANCE.json`; the next complete form is French full.


## IV-026 — French full acceptance on source freeze007

French full candidate003 is accepted at 2026-12-04T22:47:12Z under PDF SHA-256 `61ae04feae52c00d4f1900022446a874d7f5d94dfbcbe09b301d4a84636f84f3`. The 1,055 physical pages include every one of the 1,818 sources and all 14,276 intended visible mark links. No box exceeds 2 pt, no character is missing, no local reduction falls below 70%, and no ink crosses the physical sheet. All 210 final planned pages have actual inspection evidence: 208 unchanged whole PNGs retain verified earlier findings, and physical pages395 and396 were directly opened for this PDF. The enlarged lower drawing on396 confirms readable alternatives and overbars and six unobscured vertex dots. The rejected candidate002 and the first complete baseline remain intact with their original findings. English reading is the next complete form.


## IV-027 — English reading visual findings after its clean numerical audit

The first settled English reading PDF has 976 physical pages and all 1,818 sources, 6,521 intended mark links, no box above 2 pt, no missing glyph, no scale below 70%, and no physical-ink clipping. Actual review nevertheless identifies five source drawings requiring a finite further batch: 73/019 (polygon labels crossed by edges, physical696), 74/090 (diagonal arrow through a literal u label, physical208), 74/091 (vertical arrow through an intervening central node label, physical209), 45/066 (curved arrow and π label colliding with Module, physical768), and 86/007 (five outward rays crossing their primed vertex labels, physical259). These are visual presentation findings, not corrections of the supplied geometry or readings. Complete the entire 166-page planned review, preserve the candidate with its actual findings, compare both languages and all four local forms, and prepare one finite repair batch. All currently accepted French forms whose prepared source bytes change must be archived as superseded accepted and rebuilt/reaccepted in order. No source mutation is authorized before that preservation step.


## IV-028 — Exact-byte transport after the checkpoint save failure

Checkpoint04 is one cumulative ZIP of 561,701,494 bytes, SHA-256 `549961df6e0abfafc9815617e20eecd4fc7c7ddecd11273e8872e8db99eda401`. The official writer ended with a nonzero result and no receipt or local identity metadata. A complete read-only listing after the attempt found no checkpoint04 item; the original write was not repeated. The archive exceeds OpenAI's documented 512 MB per-file upload limit (OpenAI, n.d., *File Uploads FAQ*, https://help.openai.com/en/articles/8555545-file-uploads-faq; retrieved during this run). The writer did not expose its underlying stderr, so the size limit is a supported explanation, not a separately observed server error code.

The prompt requests one cumulative checkpoint ZIP and durable preservation, while its explicit transport allowance names final archives above one gigabyte. The available per-file upload bound is lower. Preserve the original ZIP unchanged and transport its exact bytes in two ordered pieces, each below the bound, with a complete-archive digest, individual digests, sizes and reassembly instructions. These are two pieces of the same one ZIP, not two checkpoints or incremental exports. Create distinct transport files rather than repeating the uncertain original whole-file upload; retain every earlier checkpoint and the original checkpoint04 ZIP. Verify the ordered rejoin before saving the pieces. Apply this transport treatment to later archives when required by the same platform bound, without omitting any deliverable or evidence.

The checkpoint04 transport pieces and reassembly record were saved successfully, with exact ordered rejoin verification; see `records/CHECKPOINT_04_SAVE.json` and `records/READERS_IV_checkpoint_04_TRANSPORT.json`. The original whole ZIP remains unchanged. The current official page redirects to *Uploading files and audio to ChatGPT*; its citation, resolved address, used section and SHA-256 of the exact retrieved text representation are recorded in `records/FETCHED_SOURCE_OPENAI_UPLOAD_LIMITS.json`. No source copy is included.

## IV-029 — Closed English reading visual batch and preservation

The complete planned review of English reading candidate001 has166 actual page observations:149 accepted,4 observed retained structural or supplied-literal cases, and13 pages with presentation defects. The closed source set is161-6/018,45/066,69/007,69/014,69/082,69/085,73/019,74/078,74/090,74/091,83/201,86/007 and86/016. Candidate001 is preserved as rejected; accepted French reading007 and full003 are preserved as superseded accepted, with their successful reports and hash-bound provenance. All three use source freeze007.

Apply only the independently reviewed finite annotation positions/backgrounds and endpoint-preserving arrow routes after their four local forms pass. Intentional pen strokes through the76/006 grids and the canceled sketches of69/007 and69/014 remain untouched. Every supplied literal glyph, uncertainty alternative, mathematical assertion and source line remains represented. Small label backgrounds are permitted only when proof shows the intended vertex dots and original drawing geometry remain intact. Rebind one source freeze008, refresh every affected complete-cote certificate, and rebuild/reaccept the four complete forms in the original order.

Nested TikZ `path picture` options cause the supplied raw source walker to omit its heuristic `TikZ label` context tag for two unsure groups in73/019 in each language. The independent audit records these four metadata-only deltas explicitly: arguments, mode, physical source line, other ancestry, projected inventories and actual runtime links remain exact, and finite option elision restores the prior classification. No manuscript reading or support parser is changed to conceal this distinction.


## IV-030 — Thirteen-source batch applied on freeze008

The closed English-reading visual batch passes local and independent review in all four forms. It contains112 exact reversible markup hunks across26 language files. The coordinated application verifies the complete freeze007 before state, the preserved rejected/superseded-accepted books, all eight independent audit receipts, the final proof/actual-image evidence and the exact staged after sources. Its postcondition confirms exactly26 intended file changes and byte-identical preservation of the other3,610 prepared files. No reading, mathematical claim, uncertainty alternative or source line was changed. The source tree is now frozen at `66b648a923c1e03bfb8b912879bccf545f15c1d64ef28e157e5e585c96cedc9d` in freeze008. The complete receipt is `records/EN_READING001_APPLIED_BATCH.json`.

The final69/082 review includes full-only alternatives and the lower-left literal1 whose foot was crossed by a sloping edge. Root independently opened all20 enlarged final numerals and found them clear; its original defect image matches the immutable before-PDF crop exactly. A provisional74/078 label position cleared reading mode but collided in full mode; the independent comparison rejected that draft. Its final position adjustment is conditional on reading mode, with full-mode glyphs, paths and pixels unchanged and the English-full minimum scale retained at0.70012190558373. Both rejected local drafts and the final independent evidence remain preserved.

All manuscript source writes are paused. Refresh the seven affected cotes161-6,45,69,73,74,83 and86, then accept the renewed complete French reading, French full, English reading and English full volumes in that order. The next acceptance is based on the final rebuilt PDF and its planned actual-page observations, not solely on these local proofs.


## CLEAN-IV-001 — continuation inputs, 5 December 2026

Part01 and part03 were extracted and all 5,063 available manifest entries passed exact length and SHA-256 verification. Part02 failed attachment delivery; its 1,095 entries are all manuscript scans. They remain unavailable, with exact inventory in records/CLEAN_MISSING_INPUTS.tsv. Part R can continue from the supplied text and checkpoint records. No absent scan will receive an observation or a decision. A replacement attachment was requested in chat as required by the attachment-delivery notice. The Drive telegram parent was listed; no CLEAN_BOOK_IV folder was present, and a Drive search for CLEAN_BOOK_IV returned no results. No telegram was consumed.

Checkpoint 05 records were copied into out without redoing completed transcription/English work. All final page trees are supplied under pages and copied to out/pages; the three supplied masters were copied from edition/books. Current numerical audit figures are historical until this environment rebuilds and checks the corresponding PDFs. Old acceptance records retain their historical identities.


## CLEAN-IV-R-002 — 78/079 arrow-label collision

The current French reading PDF was examined on all 217 pages selected by the continuation plan. Physical725 shows the right curved pr₂ label crossing the horizontal φ_s arrowhead and shaft. The complete candidate and its original observations are preserved under continuation/candidates/IV_FR_lecture_001. In both language pages, the exact repair appends `{pos=.25}` to that label on its existing dd/bend-right40 arrow. Reversing this option restores each whole source byte for byte and each reading/full projection. Eight local before/after probes pass; extracted text and every vector path agree exactly, and only the p/r/2 glyph origins move. The root also opened the French reading and English full candidate images. Both hunks are applied and appended to FIXES.tsv, with the hash-bound receipt in continuation/repairs/78_079/APPLIED.json. Cote78 requires fresh standard certificates and the whole French reading volume requires rebuild/review before acceptance.

## CLEAN-IV-R-003 — 86/009 table outline

Physical261 has an enclosing path crossing the third row of the table, including π subscripts and the right-hand2. Both reading and full local views show the overlap. Moving the path above or below the row would choose whether its contents are inside the enclosure; this choice is not established by the current source path. The current candidate remains rejected for this defect. A private repair is testing white underlays behind only the affected printed content while retaining the path coordinates, all glyph positions, mark inventories and source tokens. No border movement or manuscript-reading decision has been made. The independent evidence and final disposition will be appended when verified.

Final disposition, 2026-12-05T11:34:56.177592+00:00: the root opened the final French reading and English full table details. All four before/after mode probes preserve every original glyph identity, font, size, color, origin and box, every original nonwhite vector path and style, all source links and all fourteen mark records. Only two white rectangles in reading mode and three in full mode are added beneath the unchanged table node. The exact original ring and leader are placed on a local underlay; the original table node bytes occur once and remain unchanged. The earlier colorbox draft shifted eight uncertainty dashes and was rejected. Two whole-line-233 hunks have now been applied with exact inverse and physical-line-count checks; see continuation/repairs/86_009/APPLIED.json, OCCLUSION_VALIDATION.json and ROOT_REVIEW.json. Together with the paired 78/079 label hunks, these four language-file changes require refreshed cote78/86 certificates and sequential whole-book rebuilds.


## CLEAN-IV-R-004 — Source freeze009 and current standard certificates

The paired 78/079 arrow-label and 86/009 table-underlay repairs are frozen in `records/SOURCE_FREEZE_009.json`, source-tree SHA-256 `108f3000b673806711bbc1e1e3debe90fcb3abe1b89feabbd449117c0d70a1fb`. Independent finite verification finds exactly four changed prepared page files relative to freeze008: the French and English files for each of those two sources. The other 3,632 page files are byte-identical. Reversing each recorded hunk in memory restores the exact original attachment page bytes and its freeze008 SHA-256. All 3,636 prepared page files still matched freeze009 after the standard run. The proof and applied-receipt hashes are in `continuation/standard/FOUR_FILE_DELTA_VERIFICATION.json`.

The eight fresh whole-cote standard jobs completed at 2026-12-05T11:37:11.049232+00:00 with exit code 0. Both languages and both forms passed for cote78, reaching 128/128 source pages, and cote86, reaching 32/32. Every fresh job reports zero errors and zero missing characters and binds the current source/style bytes. The one article-layout overflow above 2 pt in 78/EN/full equals its inherited after-certificate count; the other seven fresh jobs report zero. Complete publication layout remains subject to each rebuilt PDF's strict audit and actual-image review.

`STANDARD_TESTS.tsv` retains exactly 184 unique keys: 92 unchanged carried before records, 84 unchanged after certificates whose exact current source/style bundle hashes have been reverified, and eight refreshed after certificates. The 176 untouched row values remain exact. The original 184-row ledger is preserved byte-for-byte in `continuation/standard/INHERITED_STANDARD_TESTS.tsv`; no omitted historical raw evidence is asserted to have been recovered. `SEED_PROVENANCE.json`, `UNCHANGED_AFTER_BINDINGS.tsv`, `RUN.json` and `REFRESH_VERIFICATION.json` in that directory bind the inheritance, current hashes, fresh execution and raw evidence. The final refresh verifier reports success with no failures. This continuation remains in Part R, with sequential complete French reading, French full, English reading and English full acceptance still required on the current source freeze. No scan-reading or CHECK_EVENTS entry was made by the refresh.


## CLEAN-IV-R-005 — French reading accepted on freeze009

At 2026-12-05T11:43:02.384837+00:00, the complete French reading volume is accepted under PDF SHA-256 `d84ed39687391434646f192831b0516ee35e087f8e755b9b4672916c92c256e1`. It has968printed pages, all1818source pages, all6521expected visible mark links, zero boxes above2pt and zero missing characters. The minimum local scale is0.71527582413682. All218planned pages are bound to inspection evidence:214whole page images are exactly identical to previously inspected images with independently validated original review lineage, and261,692,725,726were directly opened again. Enlarged current-PDF views confirm both repaired drawings and the73/019polygon labels. Four retained low-fill pages are the short contents continuation, chapter endings and terminal notice already described in their image findings. The complete check is continuation/quality_audit/IV_FR_lecture_CONTINUATION_ACCEPTANCE.json. The next complete build is French full from the same frozen sources.


## CLEAN-IV-R-006 — Closed French full review on freeze009 and preserved acceptance history

The complete French full candidate on source freeze009 has 256 direct required-page observations: 246 accepted, five observed retained cases and five pages with presentation defects. The rejected PDF has SHA-256 `4699ef1ccfbbed4a16d951a1269acf25b7915bdd14960800b58667875532cf09`. The closed defect set is physical 16 / source 161-6/019, physical 143 / source 69/081, physical 214 / source 74/073, physical 329 / source 72/059, and physical 746 / source 73/018. The complete candidate, exact actual images, authored findings, source/support bindings and failed acceptance report were preserved before source application under `continuation/candidates/IV_FR_complet_001/`; its status remains rejected for those five visual defects.

The previously accepted French reading volume on the same freeze, PDF SHA-256 `d84ed39687391434646f192831b0516ee35e087f8e755b9b4672916c92c256e1`, was preserved as superseded accepted under `continuation/candidates/IV_FR_lecture_002/`. Its successful 218-page review remains part of that history: 214 explicitly bound prior direct inspections and four direct current views. Its acceptance is retained with its original PDF and freeze009 identity. The two candidate preservation receipts record exact copied files and confirm that all 3,636 prepared pages still matched freeze009 before and after preservation.

## CLEAN-IV-R-007 — Five finite repairs applied and source freeze010

The independently reviewed batch was applied at 2026-12-05T12:18:47.457386+00:00. It consists of ten paired language-file edits, one combined reversible hunk per file, for 161-6/019, 69/081, 74/073, 72/059 and 73/018. `continuation/quality_audit/BATCH010_PROPOSAL_AUDIT.json`, `continuation/repairs/batch010/APPLICATION_INPUTS.json` and `continuation/repairs/batch010/APPLIED.json` bind the reviewed proposals, exact before sources, application and fixes ledger. The individual packages retain their rejected private trials, final probe PDFs, actual-image findings, exact comparison reports and per-repair application receipts.

The finite comparison records identify the actual geometry changes explicitly. At 69/081, the full forms move twelve glyphs in two uncertainty labels and relocate their two source-link rectangles; the reading rasters are identical, every other glyph and original nonwhite path is exact, and cancellation strips and protected literal regions remain pixel-identical. At 72/059, four standalone diagonal digit-1 labels move in each mode; all other glyph records, original nonwhite paths and source-link rectangles remain exact. The 161-6/019 inequality, 74/073 frame and 73/018 live-u repairs retain every original glyph position and original nonwhite path, adding only the documented white backgrounds or masks. Every repair retains its original source mark inventory and exact source inverse. The five appended CHECK_EVENTS records identify these finite production computations and their evidence; they certify no mathematical assertion or manuscript reading.

`continuation/repairs/batch010/TEN_FILE_DELTA_VERIFICATION.json` proves exactly ten prepared page-file changes relative to freeze009 and byte-identical preservation of the other 3,626 files. Reversing all ten applied hunks restores the exact freeze009 source bytes, and all physical line counts remain unchanged. `records/SOURCE_FREEZE_010.json` records the resulting 3,636 page hashes. The current page/support binding is `61f431fce8e4c655d9a9e83b2401b964d7795484146fb22df126d3e54cd23d3f`, with its exact manifest in `evidence/standard_after/CURRENT_SOURCE_INPUTS_61f431fce8e4c655.tsv`.

At this entry, the twenty affected whole-cote standard jobs for cotes 161-6, 69, 72, 73 and 74 are running under the checkpoint agent; their completed result has not yet been claimed here. The other 72 after certificates are being retained through exact current source/style bindings. Source writes remain paused. Part R continues with French reading, French full, English reading and English full rebuild and acceptance in that order. Each rebuilt form requires its current PDF audit and required-page image evidence. Reuse may draw separately from the original direct-observation archives through complete raster identity; previous reused rows and the five defective full-form observations are ineligible as original direct inspections. No absent scan was inspected or adjudicated.

Standard010 completion, verified 2026-12-05T12:21:35.166809+00:00: all twenty fresh whole-cote jobs passed, with all source pages reached, zero errors and zero missing characters. `continuation/standard_batch010/REFRESH_VERIFICATION.json` records no verification failures. The 184-key ledger now comprises 92 byte-exact historical before records, 72 byte-exact unaffected after records and twenty fresh after records; all 92 after records bind current source/style bytes. All eight fresh freeze009 records and their raw evidence remain intact, and all 69 protected prior evidence-file hashes match. The fresh raw records are preserved under `continuation/standard_batch010/fresh_evidence/`. The current ledger SHA-256 is `b934c9dbf5e137d4d9c2b723d5d49090a6f8552b828dd7f9523bbf3273c97267`. These standard trials authorize the next complete publication build; they add no whole-book acceptance or scan-reading claim.


## CLEAN-IV-INPUT-RECOVERY-001 — Complete scan inventory recovered

At 2026-12-05T12:53:45.978581+00:00, the final independent input check found all 1,818 expected manuscript JPEGs present with their MANIFEST byte lengths and SHA256 values, with zero missing or mismatching images. The 1,095 files unavailable at intake have been independently recovered from the official Montpellier PDFs. No existing image was overwritten. The initial missing-input and preflight records remain as dated history.

The finite calibration reproduced four supplied cote81 JPEGs byte for byte: same-page raw PDF JPEG stream, Pillow conversion to L, ImageOps.autocontrast with cutoff1, and JPEG quality85 with the recorded defaults and library versions. Each recovered file then had to match its own expected length and SHA256 before installation. Fifteen official PDFs, totaling706,731,345bytes, were reread and hash-checked. Per-PDF URLs, retrieval times, source page/object identities and per-file outcomes are retained in continuation/input_recovery; the source PDFs and manuscript images remain outside outgoing ZIPs. The unsuccessful raw extraction and finite earlier recipe trials are preserved too.

This computation establishes the recorded source-file correspondence. It makes no manuscript reading or mathematical assertion. No manuscript image was displayed, no DECISIONS row was created, and Part A still awaits the supplied reader checker's literal complete output. Final evidence: FINAL_RECOVERY_VERIFICATION.json, FINAL_IMAGE_INVENTORY.json, PDF_PROVENANCE.json and RECOVERY_COMPLETE.md in continuation/input_recovery.

## CLEAN-IV-R-008 — Freeze010 French reading rejection and finite supplemental review

The freeze010 French reading candidate, PDF SHA-256 `20fdbc233de67a8bd0359d8502af53141292a3b0a80941b214f172a756946552`, was rejected after actual review of physical pages 14–16. Page 14, source 161-6/019, retained a live numeral 3 crossed by the thick baseline. Pages 15–16, source 161-6/020, retained three triangle-label crossings and two circle-label crossings. Its complete 222-page review record contains 215 explicitly bound earlier direct inspections and seven current direct inspections; the candidate and rejected acceptance report remain preserved under `continuation/candidates/IV_FR_lecture_003/`. The prior freeze009 reading acceptance remains preserved as superseded accepted, and the freeze009 French full candidate remains rejected for its recorded five visual defects.

The first numeral-background trial left a small terminal stroke resembling an additional prime. That trial was retained, and the existing numeral was instead moved upward by 9 TeX pt. During the complete local four-mode 161-6/019 label review, the rotated length label on source line 54 was also found to cross its sloping segment. The final combined proposal retains the existing 17-degree rotation and moves that label left 6 and up 5 TeX pt. The final 161-6/019 package preserves the numeral-only intermediate, all rejected/development evidence, exact glyph/rule/link maps and actual views. The 161-6/020 package preserves both earlier background trials; its final proposal moves cos and the two circle label boxes and keeps only the two documented triangle backgrounds. No proposed label repair changes a mathematical payload or adjudicates a manuscript reading.

Two finite supplemental sweeps sought further presentation defects before application. The freeze010 reading PDF was actually inspected on physical pages 17–22, with six individual findings and no new defect in that range; the candidate remained rejected for 14–16. Evidence: `continuation/quality_audit/1616_sweep010/ACTUAL_REVIEW.json`. The preserved freeze009 full PDF was actually inspected on physical pages 18–25, with eight whole pages and nine enlarged details, and no new concrete typography defect in that range. The full sweep also bound the explicit deleted alternatives at source 161-6/022 line 29 and the enclosing deleted block at 161-6/023 lines 3–42 to the archived prepared-source hashes. It retained those source cancellation strokes. Evidence: `continuation/quality_audit/full1616_sweep009/OBSERVATIONS.json`, `README.md` and the detail-render receipts. These historical/supplemental findings supply no acceptance on a later freeze; no manuscript scan was displayed or read.

## CLEAN-IV-R-009 — Four-file batch011, exact source correspondence and freeze011

The final paired repairs for sources 161-6/019 and 161-6/020 were applied at 2026-12-05T13:05:59.955651+00:00. There is one combined reversible hunk per language file: lines 42–54 for 019 and lines 18–69 for 020. `continuation/quality_audit/BATCH011_PROPOSAL_AUDIT.json` binds the finite pre-application audit, both proposal packages, their before sources and final staged candidates. `continuation/repairs/batch011/APPLIED.json` and the two per-repair `APPLIED.json` receipts bind the actual application. The 019 files retain 66 physical lines and the 020 files 78. All four inverse hunks restore the exact freeze010 bytes; `FOUR_FILE_DELTA_VERIFICATION.json` proves that exactly these four prepared files changed and the other 3,632 remain byte-identical.

The literal existing-walker metadata has two `inside` differences, one in each language's 161-6/020 alpha mark on line 18. Before, that field is `["\\figure", "tikz picture", "TikZ label"]`; afterward it is `["\\figure", "tikz picture"]`. The inherited node scan stops at the semicolon inside the new path-picture option. The independent audit retains those unequal raw fields rather than calling every metadata field identical. Balanced option/group parsing proves that both records remain in node ordinal 5 and in the identical payload `$1\unsure{\alpha}$`, payload SHA-256 `91f0c4f0dc24ad0629f5ef5bce4a763e6d9e4c1cb10891aedeee983ae62a31c0`. The complete payload spans move from characters `[906,924)` to `[1124,1142)`; the marked token spans move from `[908,923)` to `[1126,1141)`, a literal translation of 218 characters. The mark token SHA-256 is `b446b4064c2f2e7b870b329bf9c6609dae7e64925506a176ae1d77b446a4e1b3`. Token, argument, physical line and mode fields remain equal; all balanced node payloads and all reading/full projected mark inventories are exact. The audit contains the explicit before/after nodes, options, character-span map and both raw `inside` arrays. No source walker was altered to conceal this difference.

The final 019 comparisons explicitly map 10 reading or 11 full glyphs, its fraction rule, seven reading underline segments and one link rectangle. The final 020 comparisons explicitly map 21 reading or 24 full glyphs, its fraction rule, eight reading underline segments and two link rectangles, adding two bounded backgrounds. All other glyph/path/link records remain exact as specified in the package proofs. The six changed reading dot-endpoint neighborhoods under 1-alpha are retained as a qualification: clearing the diagonal changes their surrounding pixels, while the original dot geometry, mask-before-dot paint order and opaque stroke-interior pixels are proved exact. The two appended CHECK_EVENTS records identify these finite production computations and their applied receipts; they certify no mathematical result or manuscript reading.

Source freeze011 was recorded at 2026-12-05T13:06:00.304535+00:00 in `records/SOURCE_FREEZE_011.json`, file SHA-256 `cf2ca6d6588f92d6caaeb6a900474ed5157b21bc4b16e53faf7697e9bb4cad45`, binding all 3,636 prepared pages. The current prepared-page/support tree is `5037ab7f87236d52cb8bcae0cf562c55fa36be17c1ffd980702fe0fc5f86269f`, with manifest `evidence/standard_after/CURRENT_SOURCE_INPUTS_5037ab7f87236d52.tsv`. Source writes remain paused. Whole-book acceptance remains zero on this freeze until each rebuilt PDF, current-source audit and required image review pass. Root has started French reading, followed by French full, English reading and English full in the required Part R order.

Standard011 completion was independently verified at 2026-12-05T13:06:41.822542+00:00. All four fresh cote161-6 jobs passed and reached all 28 pages, with zero missing characters and no error. The raw article overflow counts are unchanged: French full retains its prior count of one and the other three modes retain zero. `continuation/standard_batch011/REFRESH_VERIFICATION.json` records no verification failures; `RESULT_SUMMARY.json` records runner exit 0. The ledger retains all 184 keys: 92 byte-exact historical before records, 88 byte-exact unaffected after records and four fresh after records. All 92 current after records bind the current source/style bundles, and all 352 protected prior evidence files remain exact. The eight fresh freeze009 records and their raw evidence remain intact; all twenty fresh freeze010 records and their raw evidence remain in the immediate-before preservation. Thirty-one fresh evidence files are retained. The current ledger SHA-256 is `be3545976a6368bbcb3dd6e73c431a066482a86e0a2aca2743676e0d318e822d`. These complete-cote certificates support the fresh publication builds; they supply no complete-book acceptance or scan-reading decision.


## CLEAN-IV-R-010 — Complete label review, four-file batch012 and freeze012

The freeze011 French reading PDF, SHA-256 `deee2a1ce0271e579812e56aa464576d94ecf7ccb358061a75cf3ba006af4ff7`, remains preserved as rejected candidate004. All223 required review pages had observations:219 exact-raster carries and4 current direct views. Direct views found remaining collisions on physical14 and15: the two central s labels of source161-6/019, theta in the small triangle of020, and alpha/prime beside its lower fan. The prior011 repairs were clear in the new views. The entire candidate, review, observations and failed acceptance report remain immutable under `continuation/candidates/IV_FR_lecture_004`; the duplicate live review was removed only after all431 archived files were checked byte-for-byte, as recorded in `REVIEW_RETIREMENT_BATCH012.json`.

The finite follow-up covered every explicit figure and node on both sources in all four local modes:019 has19 nodes and its marginal array;020 has15 nodes in6 figures and5 table/matrix regions. The owner records identify every actual baseline/candidate view and every exact-raster reuse. Root separately viewed8 final details. The completed audits found precisely the four remaining label collisions and no further unresolved candidate collision within this named coverage. The019 proposal adds two tight label backgrounds while preserving all original glyph/path/link records and vertex neighborhoods. The020 proposal moves theta and alpha/prime within fixed node metrics, explicitly translating their glyphs, one reading dot and one link rectangle; every diagram path, arrowhead and the other original records remain exact. The two final packages preserve full finite maps, actual image observations and all earlier011 changes.

`continuation/quality_audit/BATCH012_PROPOSAL_AUDIT.json` independently binds all4 targets to prepared freeze011 sources, both package manifests,16 probe PDFs and100 owner view/reuse bindings. It records all160 raw walker occurrences with their literal position/argument changes and zero new inside-field differences; all balanced node payloads, tracked token payloads,16/27 projected marks and projected inverses pass. The first audit attempt stopped on an ambiguous substring-count assertion in its own inverse checker; that attempt is preserved. The completed inverse uses the exact position/node-option correspondence and retains the previously existing identical white-mask option. No production source walker was changed.

Four combined hunks were applied with exact inverse and physical-line preservation. `continuation/repairs/batch012/FOUR_FILE_DELTA_VERIFICATION.json` proves exactly4 prepared-file changes and3,632 unchanged files. The new source/support tree is `46010023952ad493cf6fa7dfed87b04b5fe6f8dd1b01f4ea57649b26ae200b98`, recorded in `records/SOURCE_FREEZE_012.json`. The publication-focus journal now has22 rows. Two appended check events bind the finite local computations and actual application. These records establish no manuscript reading or whole-book acceptance.

When this entry was recorded, root had not yet received the final result of the four fresh whole-cote161-6 standard jobs from the preserved immediate freeze011 ledger. Canonical source writes are paused. The next complete publication sequence remains French reading, French full, English reading and English full, with current-source audits and actual required-page evidence for each.


Standard012 completion is now reported and verified. `continuation/standard_batch012/REFRESH_VERIFICATION.json` has SHA-256 `82391efcb46ba28cd07457b1ddca91b6b0a9f971d195f80143210654aeb8d7ed`. All four fresh cote161-6 jobs passed and reached all28 pages, with no error or missing character; the article overflow counts retain1 for French full and0 for the other three modes. The ledger retains184 keys with92 exact historical before rows,88 exact unaffected after rows and4 fresh after rows. All92 after bindings are current, all423 protected prior evidence files remain exact, and the previous4 fresh011,20 fresh010 and8 fresh009 records and proofs are preserved. The current ledger SHA-256 is `825b397d99f53d01cd05fa86ff7c2da044fddae0bdf495c1662ccad8b8d20b27`. The earlier paragraph now states the root reporting state precisely; its original wording is preserved under `continuation/repairs/batch012/OPEN_DECISIONS_BEFORE_STANDARD_COMPLETION.md`. French reading012 is now building from the frozen sources.


## CLEAN-IV-R-011 — French reading accepted on freeze012

The current French reading PDF has SHA-256 `7e2ecfb4526118204ead09b3fbf367d0266507fe9f27a52308e1eb24c8912e72`. Its two-pass reference-settled build contains968 physical pages and all1,818 ordered sources, with zero boxes above2pt, maximum overfull0.04054pt and zero missing characters. The complete current source, style, master, runtime and mark-link audit passes. The finite required review has223 pages:221 independently validated exact-raster carries from original actual observations in the four preserved candidate archives, and fresh actual root views of physical14/15. Root also opened3 new enlarged details; the central s labels, theta and alpha/prime are visibly clear in this complete publication. All223 required observations are current and no failure remains in `continuation/quality_audit/IV_FR_lecture_CONTINUATION_ACCEPTANCE.json`. Its SHA-256 at acceptance is `25bf01931a164b25f66e2cee1f37d574912f453c2091fcf0f89ca7790502eb4b`.

No manuscript scan or reading was inspected by this acceptance. Source freeze012 remains fixed. French full is now building in the required Part R sequence, followed by English reading and English full. The supplied Part R completion gate has not yet been reached.


## CLEAN-IV-R-012 — Full012 rejection and complete local follow-up

The full012 French PDF has SHA-256 `467a862653c9d82dd1b74d6c7717b25e7060c3e37df92192d58db16e15a61bc0`. Its numerical/source/link audit passed. The entire 262-page required review is complete:245 independently proven carries and17 actual current-page observations. The final verifier rejects the five observed defect pages140,141,142,143,283. Pages140–143 contain label/edge crossings in sources69/080 and69/081: the live box labels at lines83–85 and98 of080, and w, u-double-prime, v-double-prime and the x/xi and q/xi alternatives at lines17,101,120,164,200 of081. The outer and nested deleted wrappers are recorded explicitly; the identified diagram-edge crossings remain separate rendered paths from their retained source cancellation strokes. Page283, source86/009, has the outer circle crossing the four exterior C2 pi equalities. Root directly opened the whole page and enlarged C2/table images; the prior ring-table repair remains clear. The seven fresh pages15–18,214,218,226 and the five runtime-reviewed pages328,329,746,821,831 have no newly observed defect in their recorded views.

`continuation/candidates/IV_FR_complet_002` preserves the rejected PDF, current failed acceptance, all observations, complete review images, proofs and exact source bindings:595 copied files,89,547,698 bytes. All531 review files were checked byte-for-byte, and all3,636 prepared files matched freeze012 before and after the snapshot. The current live review remains present. `continuation/candidates/IV_FR_lecture_005` preserves the successful historical reading012 acceptance before the next paired source batch:512 files,77,339,883 bytes, including425 byte-exact review files. Its acceptance remains the recorded result of that finite prior review; no future source or PDF inherits it without a fresh bound audit.

The follow-up is confined to three source pages:69/080,69/081,86/009. Each will receive a complete all-figure/all-node review in all four local modes before its paired proposal is closed. The 86/009 local audit has already identified additional crossings in its first polygon, boxed T/T-prime correspondence and C1 central labels; these local observations extend the finite repair set on that page. Existing source readings, alternatives, cancellations, arrow endpoints, vertex marks and prior applied repairs must retain explicit source/PDF correspondences. No proposal has yet been applied.

`continuation/standard_batch013/READINESS.json` prepares exactly eight fresh jobs, two cotes69/86 in both languages and both modes, against immediate freeze012. It preserves the184-row ledger, all92 historical before rows and84 unaffected after rows, all92 current after bindings and563 prior evidence files. Fifty-six current69/86 proof files have byte-exact preserved copies with explicit relocations. The pending six-target application coordinator is under `continuation/repairs/batch013`; it has not executed. The current canonical source freeze is still012. Part R remains in progress; English reading and English full are pending, and no manuscript scan has been viewed or reading decided.


Baseline audit closure before checkpoint04: the three-source set remains exactly69/080,69/081,86/009. The two owners completed155 actual images and680 explicit-node/mode observations, with the additional quoted arrow labels, two tikzcd diagrams and margin arrays. Quality recorded affected080 node lines65/66,83,84,85,98, and081 lines17,65,101,119,120,122,160,164,173,174,200,232/234; the original010 repairs remain clear. Runtime recorded15 label locations on86/009: first-polygon w (full only), v,u; the lower boxed t1 map label; B3 w1-prime/u1-prime; C1 t,s,t-prime,u-prime; C2 s and its four exterior pi equalities. Exact findings and actual view bindings are preserved in immutable checkpoint04 progress snapshots. The proposals, candidate selection and finite before/after proofs remain unfinished; all canonical files still match freeze012.


## CLEAN-IV-CP04-TRANSPORT — Exact transport of the cumulative ZIP

Checkpoint04 was created at14:08:42.829379UTC, after the45-minute deadline, and verified at14:09:14.496562UTC. It has13,362 members,827,025,391 uncompressed bytes and573,487,915 ZIP bytes; SHA-256 `d7cb58541bec22a790d4e4a4b31c62ad6b48425eeb1da403810f40bd4f570e1d`. Every member SHA-256 and CRC32 passed. The1260 unchanged supplied-source copies omitted from transport have exact source references; required deliverables remain included.

The archive exceeds the prepared conservative512,000,000-byte transport threshold derived from the documented inherited upload precedent. Its unchanged bytes were divided into consecutive300,000,000 and273,487,915-byte parts. A separate reassembler process independently reread both parts and reproduced the complete original SHA-256; original bytes/stat were retained. This transports the one cumulative ZIP without changing its members or omitting work. The exact manifest and verification are preserved under `continuation/checkpoint/transport/runs/checkpoint04`. No current upload failure or newly measured server limit is asserted. Both parts, the manifest and reassembler will be saved; durable-save completion remains pending until all four have successful receipts.


## CLEAN-IV-R-013 — six final presentation sources applied

Recorded 2026-12-05T14:44:54.206239+00:00. The closed local audits of 69/080, 69/081 and 86/009 cover the complete node, figure, arrow-label and marginal-array inventories in both languages and both modes. Their six independently audited hunks were applied with exact inverses and unchanged physical line counts; 3,630 other prepared page files remain exact. SOURCE_FREEZE_013 records the resulting page/support tree, SHA-256 `33670da2559cbded62f4faa4f8a9c3ea008a38cd5558d0437a1fbb756a2411b4`.

The full-font-metric containment criterion retains its 14 recorded failures. The separate 120 embedded-outline checks establish the ink-to-link relations using their explicit affine maps. The 86 raw context differences and the six full-mode nested deletion-rule translations on 69/081 remain explicit in the independent receipts. The close 69/081 parentheses remain at their original positions after the actual enlarged view and pixel certificate established the white channel.

The first application attempt stopped before any write because the combined audit lacked its required explicit completion-rehash boolean. Its stdout and unchanged-source verification are retained. The audit owner preserved the original receipt and combiner, repeated the final input rehash, and emitted the required field; the unchanged applier then succeeded. No application requirement was removed.

The eight affected standard jobs have been started. Complete-reader rebuilds and actual review of newly changed pages remain pending at this event; the prior accepted reading and rejected full candidates retain their dated evidence. No Part A or Part B reading has begun.


## CLEAN-IV-TG-001 — supplied archive backup and recovery source

Consumed message001 from the exact CLEAN_BOOK_IV Telegram folder on 2026-12-05T14:53:15.096252+00:00. The environment reported: “The following user attachments could not be made available in the workspace.” Its file entry was `{"uploaded_name":"CLEAN_BOOK_IV_part02.zip","status":"unavailable"}`. The supplied-path inventory is:

- CLEAN_BOOK_IV_part01.zip: 31264801 bytes at the supplied workspace path.
- CLEAN_BOOK_IV_part02.zip: unavailable at the supplied workspace path.
- CLEAN_BOOK_IV_part03.zip: 334356759 bytes at the supplied workspace path.
- PROMPT(20261205-105810).md: 21655 bytes at the supplied workspace path.

The message supplies `PRO_SOURCES/ARCHIVE/32_CLEAN_BOOK_IV/` as the original archive backup. Its exact recovery recipe matches the independently completed reconstruction from the university PDFs: grey L conversion, autocontrast cutoff1, JPEG quality85 at original dimensions, followed by each expected size/SHA-256 check. The original missing transport will be taken from this new location without opening manuscript scans. All1,095 previously missing image files already match their individual supplied manifest entries; the complete1,818-image inventory also passes. Exact source PDF URL/hash, page and xref mappings are retained under `continuation/input_recovery/`, with verification SHA-256 `1bae72dae2e62b2754b2c296706525b0b7cec21f6e6e3d70fd2ff127098427a8`. The original unavailable-attachment report and recovered-image provenance remain retained.


## CLEAN-IV-R-014 — newly exposed neighboring numeral collision

Recorded 2026-12-05T14:54:15.289686+00:00. Reading013 completed its 224-page required review and is rejected solely for physical page128. Its source is 69/079, node line135 at (52,60), whose plain numeral2 is crossed by the ultra-thick path on line132. The containing figure has no enclosing deletion wrapper. The complete candidate006, source binding, owner observations and root enlarged-detail confirmation are preserved. The next finite repair must cover the complete 69/079 local label inventory in both languages and both modes, retaining exact payloads, topology, source-mark identities and inverse source hunks. No canonical edit for this new defect has yet been made.


## Reconstruction after workspace loss — 2026-12-05

The latest user instruction directs reconstruction from checkpoint05 and surviving agent knowledge because checkpoint09 cannot be downloaded. The alternative of waiting for that archive is ended. The current branch explicitly records unavailable post05 historical bytes, preserves the recovered05 deliverables, and repeats later layout proofs and actual PDF reviews. Each completed package is saved on Drive immediately; cumulative checkpoints continue from10. This decision changes recovery logistics and makes no reading change or whole-book acceptance. See continuation/reconstruction/capture001/COPY_MAP.json and the preserved branch plan.


## CLEAN-IV-RECON016 — Completed reconstruction and applied source freeze

All31 reconstructed paired repair packages have independent source correspondences, local four-mode evidence and verified Drive saves. The selected62 source files were applied at2026-12-05T23:26:22.968787+00:00. The combined hunk journal reverses each file exactly to its restored freeze013 preimage, and an independent post-application audit rechecked every selected afterbyte and inverse. The other3574 source files remain byte-exact. The previous3905 FIXES rows remain an exact raw prefix;62 precisely serialized rows were appended. SOURCE_FREEZE_016.json binds all3636 prepared pages, with SHA256 `d9135dcb65553a2dea6a766f6d43bca24eb48615f2db14dc48e783e473f9a95d`.

The branch follows the user's instruction to reconstruct from surviving agent work and save completed work immediately on Drive. Historical checkpoint09 has no recoverable binary in this session. Its surviving metadata remains preserved, and no byte-identity claim for09 is added. Reconstruction started from the verified05 transport and its sourcefreeze013. The source-pair events now in CHECK_EVENTS.tsv bind each selected package and both exact source hashes. The combined application archive is `CLEAN_BOOK_IV_reconstructed_combined016_001.zip`, SHA256 `56711f205704c8196d0859610aca4d7a72eaea7eb6305dfef90289367b8aeb86`, at [private Drive link removed] . Its actual Drive download and all120members passed size/SHA256/CRC checks. Timed cumulative checkpoints continue every45minutes.

Completed pre-application code review caught a journal-path mismatch before the coordinator wrote any canonical file; the first coordinator is preserved and v2 binds the original approved journal path. Executedv3 additionally pins the independent pre-application audit and standard-preparation bindings. The first post-application audit stopped on a comparison between JSON integer line numbers and TSV strings. Its preserved successor compares the exact CSV serialization, verifies the prior byte-prefix and the appended62row suffix, and passes. These records retain both stopped attempts and their finite corrections.

Current source writes are paused. French reading016 is building, followed in order by French full, English reading and English full after each current form passes its complete required image review. The36fresh standard jobs and56retained after certificates retain their raw measurements and source/style bindings; their closure is recorded separately. No manuscript image was viewed during this reconstruction, and no PartA/B decision or first-only page completion was recorded. The PartR boundary remains the four current accepted forms and the supplied tools/check_readers.py literal complete output.


## CLEAN-IV-RECON017 — Four publication repairs applied

French reading016 received all246 required page observations and retains four recorded layout-defect pages:201,266,672,676. Candidate007 preserves its exact PDF, all673 copied files, actual observations and independent reuse evidence. Four new paired presentation repairs were closed, independently audited, saved on Drive and downloaded back with member SHA256/CRC verification. Their application manifests and exact Drive identities are retained in the combined preparation.

At 2026-12-06T00:40:54.102620+00:00 the eight selected source files were applied. All8 forward/inverse source correspondences pass, all3628 other page files remain byte-exact, and SOURCE_FREEZE_017.json binds all3636 current prepared pages with SHA256 `ce8e1e8ca1bf44b6867a4a0e454d27a9273433aa53627d59d86d9e5ce09cdcbd`. The raw FIXES prefix and original publication-focus ledgers remain intact; eight current focus rows are in FIXES_PUBLICATION_RECON017.tsv.

The74/080 package maps five label translations and explicitly accounts for its containing-diagram collector metadata. The83/195 package moves the single A glyph left3TeXpt. The83/203 package moves the original b and underline up5TeXpt. The selected86/023 trial maps five zero-padding label backings and translates sigma2 right3/up3TeXpt; the independent clipping calculation retains all14 visible hatch terminations and all22 reading/28full visible endpoints. Nine raw hatch endpoint positions under a backing were already outside the original visible triangle; this raw-coordinate exception remains explicit. The first86/023 trial and every stopped schema/path assertion remain preserved with exact successor derivations.

The combined independent postapplication audit is `/workspace/scratch/4d9f5424a3f9/recovery_batch017/independent/combined017_data_quality/post001/POST_APPLICATION_AUDIT.json`, SHA256 `346cc657c3b664518eef851ee45721d988edee47015fe785d1dbab94bfded3f3`. Its source, ledger and support checks establish the application boundary. Twelve fresh standard jobs and a complete current French reading build are the next publication checks; their results are recorded separately. No source reading or translation wording changed in this repair batch. Zero manuscript images have been newly viewed; zero PartA/B decisions were recorded. PartR continues until four current books are accepted and the supplied readers checker literally prints complete.


## CLEAN-IV-RECON018 — Four publication repairs applied

French reading017 passed its unchanged acceptance gates with249 required page observations:7 fresh direct and242 independently verified exact-raster carries. Candidate009 preserves611 copied files. The preceding candidate008 disk-full attempt is retained with its zero-byte artifact and exact failure receipt. French full017 received all295 required observations:69 fresh direct and226 carries. It retains four recorded layout-defect pages:149,450,453,732. Candidate003 preserves its exact PDF,748 copy-map files and rejected acceptance.

At 2026-12-06T02:31:23.171122+00:00 the eight selected source files were applied. All8 forward/inverse source correspondences pass, all3628 other page files remain byte-exact, and SOURCE_FREEZE_018.json binds all3636 current prepared pages with SHA256 `160f4473eaa1dc851622e5269f7f26f0fb442064ecad88938319678f0be69012`. The raw FIXES prefix and original publication-focus ledgers remain intact; eight current focus rows are in FIXES_PUBLICATION_RECON018.tsv.

The69/087 repair translates the selected full-mode unsure4-prime/question-mark group and its one link rectangle right3TeXpt; reading-mode objects remain fixed. The83/209 repair maps four fixed-metric label translations, affecting17 glyphs per mode while preserving every original path, other glyph, font and link. The85/062 selected003 repair maps the ellipse vertical radius from0.50cm to0.72cm with its original bounding box restored, and inserts eight empty ordinary atoms before unchanged deletion wrappers; eight full-mode cancellation extents are explicitly contracted. Its PDF decimal serialization and exposed old-ink endpoint composites remain recorded in the finite maps. The85/065 repair inserts one empty ordinary atom before the unchanged deletion wrapper; the selected cancellation-rule extent contracts and the following live C0 is clear. All original payloads and source language differences are retained. Earlier failed trials, missed-spill findings, storage stops and exact successors remain in the closed packets.

One retained intermediate trial001 EN-full PDF descriptor is unresolved: the87fa1395923f4a8f350dfe7f270baf58dba88e5eac89ffcae768eebf4675af12 bytes were not recovered. That rejection record was written while compilation was running. The finalb532c1ead983eefad9361ccb614f60d828f7c0f39c20552e4f7df593e1ac99b0 PDF is independently bound in the local packet, actual downloaded packet and checkpoint16. Its recorded changed geometry was freshly reproduced; this does not establish the missing intermediate byte identity. The current003 source, original/002/003 PDF comparisons, actual review and independent audit have separate exact bindings in `/workspace/scratch/4d9f5424a3f9/recovery_batch018/independent/combined018_data_checkpoint/historical002_provenance/HISTORICAL_VERSION_PROVENANCE.json`, SHA256 `6c915afd2263f909993529af1e13c9d14e71e50ab787411c03a1c703961b4eeb`.

The combined independent postapplication audit is `/workspace/scratch/4d9f5424a3f9/recovery_batch018/independent/combined018_data_quality/post001/POST_APPLICATION_AUDIT.json`, SHA256 `046831de0e611944d0bd59cd90ac17cc0218a031112ac060d4d9e33206ea5d1a`. Its source, ledger and support checks establish the application boundary. Twelve fresh standard jobs and current complete French reading/full builds are the next publication checks; their results are recorded separately. No source reading or translation wording changed in this repair batch. Zero manuscript images have been newly viewed; zero PartA/B decisions were recorded. PartR continues until four current books are accepted and the supplied readers checker literally prints complete.


## CLEAN-IV-RESUME22-INPUTS — continuation intake, 6 December 2026

The environment reported for each of CLEAN_BOOK_IV_CONTINUE_CP21_part01.zip, CLEAN_BOOK_IV_SCANS_REMAINING_part01.zip and CLEAN_BOOK_IV_SCANS_REMAINING_part02.zip: “The following user attachments could not be made available in the workspace.” Each file metadata entry had status “unavailable”. The prompt and CLEAN_BOOK_IV_part01.zip were available; their exact sizes/hashes are in continuation/resume22/INPUT_INVENTORY.json. No missing file was reconstructed from agent memory.

The missing continuation archive was recovered by the authenticated Google Drive connector from PRO_SOURCES/ARCHIVE/42_CLEAN_BOOK_IV_CONTINUE_CP21/, file ID 1spdctlHRaeOOKo97N6hz84SXT1aiMujW. Its size is 226873907 bytes and SHA-256 b5d748df8b069fe0dbfc86ac5752753191acfd3c878554075e545ef8ca15268d. All ZIP members extracted successfully. The source-reference table restored 1793 omitted unchanged inputs by their recorded size/hash; all 3636 prepared sources match SOURCE_FREEZE_018. Historical stale prose is retained as history; the checkpoint 21 outgoing message and exact frozen sources control continuation.

The two remaining-scan archives were recovered from the same folder's split/ directory using its SPLIT_MANIFEST.json. Each streamed part and joined archive was checked; every image was checked against original MANIFEST.tsv before installation. Safe retrieval metadata and per-member evidence are in SCAN_RECOVERY.json; no scan-reading assertion follows from transfer verification. Original source ZIP/image copies are excluded from returned checkpoint artifacts.

Messages 001–005 were read in the exact CLEAN_BOOK_IV telegram folder. Message 001 was already consumed by checkpoint 21;002–005 are now incorporated.002/003's agent-memory restoration applies only to deletion of this run's own workspace, which has not happened.004/005 require economical Drive writes only at checkpoint times, with binary pieces at most 100000000 bytes and a whole ZIP retained durably. No page proof, working note, or separate candidate will be uploaded to Drive.

The workspace had approximately 149 MB free at intake. An isolated task working tree is on /dev/shm; original inputs are referenced from scratch, and an existing TeX package tree is used read-only with a private task cache. No unrelated files are deleted. Only actual runtime differences and new source/layout work are checked; prior substantive checks remain attributed to their original records. First checkpoint in this continuation is 22, due 45 minutes from the earliest explicit extraction timestamp 20:00:50.766929 UTC; checkpoints do not terminate work.


## CLEAN-IV-RESUME22-MEMORY — lossless compressed historical evidence

The full freeze018 English reconstruction was terminated by signal9 during its discovery pass. The program output contained no compiler error before that point; the observed low available memory makes memory pressure plausible, but no kernel OOM record was available. All stopped-build evidence remains isolated and unaccepted.

To permit the exact full-master rebuild, 11258 unchanged files (1166761180 bytes) under the earlier reconstruction capture001–capture013 directories were verified against their recorded SHA-256 values and the immutable recovered checkpoint21 transport, then retained in that compressed archive instead of duplicated in RAM. The active restart_capture017, all current sources/masters, all current ledgers, all scans and all newly produced work remain materialized. `continuation/resume22/manage_history.py restore <relative prefix>` restores the exact historical bytes when needed. `COMPRESSED_HISTORY.json` records every file and its source. Checkpoint packaging merges all original checkpoint members with the current overlay, so this is not a reduction of cumulative evidence. Available memory rose to approximately3GB before retry.


## CLEAN-IV-RESUME22-STORAGE-2 — exact input relocation and further history compression

A second full-book process was terminated by signal9 without a preceding TeX source error. Fresh physical-disk capacity then became available. All1794 verified scans and the immutable recovered continuation ZIP (1022847719 bytes altogether) were moved to physical scratch storage; every scan size/SHA-256 and the ZIP SHA-256 were checked after the move. The existing working paths are symlinks to the exact relocated bytes. INPUT_STORAGE_MOVE.json records the paths and verification.

A further4565 unchanged historical candidate/repair evidence files (308392925 bytes) were verified and retained compressed in the same source archive. COMPRESSED_LAYOUT_HISTORY.json lists them, and manage_history.py restore --dataset layout-history <relative prefix> restores exact materialization. The active current review records, current prepared sources and new repairs remain in place. Approximately3.2GB memory was available afterward. No unrelated task files were removed.


## Continuation22: paired layout019 applied

All34 selected French/English files on17 source pages were applied after each local reading/full proof had been inspected. The57 changed physical lines alter geometry only. The source019 freeze has SHA-256 `3a114d2cb31034d23b5f53e19dba2580e4de5e21e74d1441add291b706c28f5c`. The prior3,636-file source018 freeze was checked immediately before applying;3,602 unaffected files remained byte-identical. Reading/full mark inventories and paired physical line counts are unchanged. FIXES.tsv and CHECK_EVENTS.tsv preserve their exact inherited byte prefixes. Manuscript-reading ledgers were not changed. The application and inverse/source proofs are under `continuation/resume22/`.

The full-mode uncertainty expansion required different local offsets on74/044 and74/090 from their reading-mode counterparts; both branches were actually rendered and inspected. For86/023 a small downward extension of the white backing was needed after the inherited rise still left a contact at v. For75/010, the Needspace guard is retained because the full publication018 placed the remembered connector endpoints on different physical pages. Moving that block is necessary for legibility; any resulting pagination changes must receive fresh complete-book review. These decisions certify layout preservation and observed typeset contacts, not manuscript readings or mathematical truth.

The restored FR lecture018 and EN reading018 PDFs have new binary hashes because the current production metadata differs, but all255 and257 preserved required-page PNG hashes respectively match exactly. Historical accepted views may therefore be carried only through those exact-image bindings. FR complet018 has compiled successfully; its300-image comparison was still running when this note was written. Source019 publication builds and acceptance remain pending.


## Checkpoint22 telegrams006 and007

At the checkpoint22 message check, new authorized messages006 and007 were read and their exact bytes saved under `continuation/resume22/telegrams`. Message006 withdraws the special Drive restrictions in004/005. We choose a single cumulative ZIP in ChatGPT Library; no Drive splitting is needed. The prompt's source-copy exclusions, checkpoint interval and completion requirements continue unchanged.

Message007 assigns this checkpoint21 continuation Part R followed by Part A tiers1–4, IDs IV-000001 through IV-006706. The other checkpoint05 continuation handles tier5, IDs IV-006707 through IV-014309, for later merging. This is a division of work, not permission to omit tier5 from the final14309-decision result. Our first-only full reads, English alignment, final four-book builds and unchanged completion checks still stand. Exact externally produced tier5 artifacts must be received and checked when supplied; none is claimed received or accepted now. The message's reference to checkpoint24 does not change this continuation's next checkpoint number22.


## Source020: publication spacing and lint recognition

The full French reading019 review selected257 pages. Fifty-nine pages were actually inspected in this continuation:31 by continuation_audit and28 by root, including22 enlarged PDF details. Fifty-eight are accepted; physical46 retains the observed missing gap between alterné and A5. The other198 pages have a separately verified exact-image inheritance bridge. The inherited complete verification reports only the explicit page46 defect, so019 is not accepted.

The paired75/031 correction adds one explicit ordinary TeX space at the existing physical line33, preserving49 lines and every reading/mark payload. All four before/after language-mode pairs compiled cleanly and were actually viewed. After independent source review, the two files were applied as source freeze020 (SHA-25663d6f7f747cce1ee4c4ef8c958d572ce3c6f3a74977d9262c1fe8013bb9ff25c). Complete020 publication verification remains pending.

The supplied linter does not know the native TeX primitive mathsurround, used by an inherited, already reviewed124-cell padding repair on69/062 in each language. A bare INITEX probe verifies the native primitive meaning. The derived lint adapter now recognizes that one name; the original supplied linter and every other diagnostic rule remain unchanged. A whole-tree comparison removes exactly248 E6 diagnostics and adds two PASS rows, with every other finding preserved and zero E findings remaining. This is a new explicit diagnostic correction; no earlier lint waiver is invented.

A small English-full spacing probe was once terminated by signal9; its unchanged retry succeeded and both attempts remain recorded. Available host memory fluctuates substantially and most shared-memory use lies outside this task. No other workspace is altered, and no certified kernel cause is claimed.

## Telegram008 — full Drive copies required

Consumed 2026-12-06T21:24:16.157022+00:00. The authorized telegram008 supersedes telegram006 on saving: every complete checkpoint and final archive must also be on Drive, split only where necessary. Existing checkpoint22 will be copied intact; checkpoint23 and later will follow this rule. The original task checks and 45-minute checkpoint cadence continue. The byte-exact telegram and application receipt are retained under continuation/resume22/telegrams/.

## Complete-pass visual preview while final compilation remains pending

2026-12-06T22:06:42.572158+00:00: repeated signal9 terminations have interrupted the remaining French full020 production pass; no kernel cause is established. The complete event2 PDF and its master, fixed source identity, auxiliary state, links, scales, log and recorder remain hash-verified. A separate fr_complet_pass2_preview will allow actual visual inspection of that fully completed pass while preserving the original failed final compilation reports. Its overall publication status stays unaccepted and compilation-pending. No success report or final identity will be invented. Each provisional page observation can be reused only after the actual final candidate has been built and that page image is verified identical; changed images require new views. The final compiler and publication gates still apply in full. The six-cote standard refresh proceeds independently from the whole-book publication build.

Inactive history compaction removed only verified local copies:1644 files/245017656 logical bytes remain exact members of checkpoint23. Post-compaction cumulative-base proof accounts for17616 absent declared compacted paths and all transported CP21 members/references, with zero missing. All later checkpoints use package_resume_v2.py so these bytes are streamed back into the cumulative deliverable. The old packager is preserved as historical code only.


## Actual workspace loss and checked recovery, 2026-12-06T23:35:47.654347+00:00

The active RAM working tree and the whole local checkpoint 24 archive were lost in the outage. Complete checkpoint 23 was verified and restored: 27,070 saved members and 5,609 original-source references. All 3,636 source files in freeze 020 match, and all 1,818 French/English page pairs retain equal physical line counts.

The five saved parts of checkpoint 24 contain 19,704 complete local ZIP entries. Each was decompressed and checked against its declared size and CRC, and its SHA-256 was calculated. Of these, 19,081 match checkpoint 23 exactly; the remaining 623 changed or new files were restored byte for byte. The final 246,743,190 archive bytes and the central directory were not recovered. Checkpoint 24 is not fully saved. Its number remains reserved; checkpoint 25 is next. No manuscript-reading decision was made or recovered.

RECOVERED_FROM_AGENTS.md preserves the agents' accounts. Recovered observations do not become current acceptance rows until they are checked against the exact recovered PDF or corresponding sources. The French reading PDF, the French full event2 PDF, all eight event2 snapshot outputs, its master and the promotion transaction files were recovered exactly. Review mirrors and later raw-standard evidence beyond the recovered prefix remain unavailable unless reconstructed and verified. Unavailable evidence is never claimed present.

The old private font-database file was lost, while all 341 classified immutable external runtime inputs match. Future compilations use a new cache with explicit provenance. The source of every restored support file is recorded with its size and SHA-256.

Options considered were to treat partial checkpoint 24 as complete, to discard all work after checkpoint 23, or to continue from verified checkpoint 23 plus the verified surviving entries and source-checked recovery. The third option was chosen. The first would assert absent bytes; the second would discard authentic surviving work. Earlier complete saved checkpoints remain unchanged. The full recovery maps and state binding are in continuation/recovery_20261207/.

Telegram 009 was retrieved again, hashed and reapplied: this run owns all 14,309 TODO places after Part R. The source 70/014 matrix-and-underbrace defect remains open. Its paired full-only samepage candidate changes no reading and is undergoing actual four-mode proof and visual inspection.


### Telegram010 — deletion recovery clarification (2026-12-06T23:47:39.060846+00:00)

Clarified actual working-tree deletion recovery: agent recollections preserved promptly, exact checkpoints and saved fragments fetched, every recovered item source/hash checked before reliance, missing tail and unbound observations disclosed. No change of task scope or evidence standards. The RAM working tree and unsaved post-checkpoint files were actually lost; surviving input and checkpoint files do not negate that loss. This correction was checked against the already completed recovery record. No reply was requested.


## Continuation after checkpoint25: source022 and completed full021 review

The full021 French review is complete:307 required pages are covered by290 actual current whole-page views and17 strict original018 carries.306 are clear; physical612 has an arrow-label/tilde contact. Lost020 views receive no credit. The paired79/256 full-label repair passed eight actual local compiles, exact reading-raster identity and independent source/transaction/detail checks. Root applied source022 with exact freeze SHA2562babb2a37e0a4c825de413c2e6d4d0d5e6d0f26ed82321020280002b2efdce86. Only two source lines changed; no manuscript reading changed. The accepted968-page French reading021 publication remains preserved as historical; its complete independent promotion check is recorded. Fresh current022 full and reading publication gates remain pending. The exact histories, handoffs, current images, ledgers and proofs are under continuation/recovery_20261207. Work remains in Part R, with zero new Part A/B decisions.


## Final source 022 visual check: remaining bar/tilde contact

The full 022 PDF passed the actual stable compile and geometric gates, but its final page 612 does not pass visual review. Root viewed the whole current page and a 12x detail; independent 12x and 96x views confirm that the first vertical bar after the deleted delta still meets the rising right endpoint of the tilde above the left node. The delta itself is now clear. This narrows and refutes the previous local claim of complete label/node separation; the earlier source-conservation, zero-warning compile and reading-raster identity results remain valid. The full book is not sealed or promoted. The next local candidate raises the full-mode label by 4pt total while retaining reading mode at 0pt, with all probes and a new final-PDF check required. No manuscript reading is changed.


## Checkpoint27 capacity and brief writer-quiescence delay

The separate /tmp volume has capacity for the next cumulative ZIP. A narrow independently reviewed v4 packager adds an absolute destination outside out while preserving all previous gates; no existing checkpoint was moved, overwritten, renamed or deleted. Lossless history compaction plans were verified but not applied. The due01:19:58.848931UTC snapshot waits for already-started01:19:34 serial standard jobs and their evidence seals to become quiescent; the delayed message delivery does not justify killing a valid build or snapshotting changing evidence. The later control reset left all working files intact, so file records remained authoritative and agent-memory reconstruction was not invoked.


## Confirmed RAM working-tree loss and restoration from checkpoint27 — 2026-12-07T03:23:41.769246+00:00

At03:08:43UTC the reconnected executor showed the active /dev/shm working tree, unpublished checkpoint28 session and local RAM checkpoint27 cache absent; persistent original inputs and disk checkpoints21/23 survived. The preceding attempts returned SIGKILL and then gateway/transport errors; their cause is unestablished. Checkpoint28 never reached publication or counter credit. Actual retained tool objects and explicitly labelled agent-memory notes are preserved in continuation/recovery_20261207_0308. Older agent names returned an agent-thread-limit error; all three agents responsible for the post27 interval supplied detailed notes.

Checkpoint27 was retrieved from its12 ordered native saved parts. Every part and the actual closed whole archive were hashed; whole SHA256 fd8e49c22e91631c307388ee7269e561142a5605b2a6161e678b815de6655285,1,106,065,547 bytes. Actual restoration checked all33,049 member bodies and CRCs, all33,048 listed per-file hashes (the inventory itself is authenticated by the whole ZIP),16,417 explicit references to3,884 supplied files, and five directory aliases. No supplied input was changed. Independent surviving-input verification hashed all4,197 non-image manifest bodies and confirmed the original checkers/runtime pins. The24 omitted scan JPEGs belong to the intentionally supplied remaining-scan subset and are not claimed to be newly lost. No scans were viewed.

The restored source freeze023 has its authentic hash. The restored index contains French reading021 only. The exact French full023 compiled candidate survives; both pre-loss French023 acceptance/promotions occurred after the checkpoint snapshot and are absent. Current full review/technical evidence will therefore be recreated with new provenance and real views; French reading023 and English023 compiled/review bodies absent from27 are not declared restored from memory. The238-page English018 bridge was rejected on a schema predicate before the outage; page44 English label collision remains a remembered defect requiring an actual source/layout recheck. No source024, manuscript reading change, PartA ledger decision or PartR completion gate had been made.

Decision: restore exact saved bytes first; append memory notes without changing their provenance; revalidate every recovered item against actual source/compiled evidence; reconstruct only necessary lost helpers under new names; keep original checker and archive identities. Do not fabricate old raw receipts, view timestamps, successful builds, or provider create responses. Checkpoint27 durability bookkeeping will be newly established from actual downloaded bodies, provider metadata and the authenticated manifest, preserving restored state preimages. All remaining manuscript work remains in scope, and recovery does not end the task.


## Recovery0308: current publication and checkpoint28 continuation

2026-12-07T03:44:54.942497+00:00 — The French full023 promotion is actually committed after the mandatory corrected equation118 supplement. The original enlarged images remain valid observations of equation117; the repaired118 inference was explicitly withdrawn and replaced by new actual independent views. No supplemental duplicate612 row increases307-page coverage. The restored French reading021 remains identified as021 until a fresh023 rebuild/review. Recovered27 durability was activated only by a separately reviewed present-time authentication route; original absent upload/packaging receipts are not recreated. Both original checker literal completion gates remain false, and PartA/B have not started. The isolated English76/036 candidate remains unapplied pending independent review and combined source024 transaction. The overdue checkpoint28 is the next action; its timer and counter were not reset by the outage.


## Current blocking layout finding: PART_R_TIKZ_TEXT_SCALE_75_027

2026-12-07T03:51:00.548021+00:00 — Rereading the original minimum70% requirement and inspecting generated source revealed scale=.34,transform shape on FR/EN75_scan027 physical source line9. These are the only explicit below0.7 uniform TikZ scales combined with transform shape found in the3636 current sources. The actual promoted Frenchfull023 physical49 has3.04857pt note/formula text and2.03238pt arrow label; root actually viewed the whole page and10xdetail. Existing wrapper-scale reporting did not establish the minimum for this embedded text transform. Historical023 promotion and original307-page review remain real records; current whole-form acceptance is withdrawn pending this blocking repair. The future024 transaction must now include paired French/English75 layout changes, so the earlier English-only024/French023-continuity plan no longer applies. Rebuild affected French forms after the repair; do not spend a fresh French023 build on the now-known defect. Preserve every word and mathematical reading, test local markup candidates in both languages/forms, and carry current defect closure only on actual technical and visual evidence. The syntactic inventory is explicitly bounded and does not assert all possible transforms were analyzed.


## Failed unpublished checkpoint28 writer: bounded replacement required

2026-12-07T03:58:57.959848+00:00 — The reviewed v4-derived recovered27 whole writer was actually terminated with exit137 and no stderr before publication. Its actual cause is not established. No final28ZIP or packagingreceipt was created; next_checkpoint remains28 and the original due remains02:07:29.313136UTC. The incomplete temporary ZIP had1079894016bytes, SHAa59d5d0071016c6ceeaecee1b4d12fc1626b3d8b2df42fcb6c062632d3935906. Root read every complete local entry through decompression, CRC and SHA checks:25860members/3040930391uncompressedbytes are bound to current live bytes, authenticated27 inventory, or the separately recovered projected RUN_STATE bytes (never applied). The704518-byte incomplete local-member tail was preserved exactly. After accounting, only this invalid unpublished temporary encoding was released; complete27 remains unchanged and was rehashed. This is not loss of the working tree, so no agent-memory reconstruction was requested. Build a new bounded resumable writer from actual surviving code; do not label it recoveredv8 or fabricate its lost bytes. Preserve originalcumulative/exclusion/durability/timer/lock/wholeverification/publication gates.


## Newly implemented staged checkpoint writer activated

2026-12-07T04:20:17.336116+00:00 — Root activated the final reviewed staged_checkpoint.py (b7dac3cdda07f6b487d88663711fbb15cf4084be1c909c99817c1e39d7d1ec97) and batch_archive.py (90bc85391032f29d433c4d7696eb63e6514b8066932a4dcfde36325eafa55bee). Exact recovered27/v4 planning AST28bc9710515e0013be811e2fe1b81e7b48cd4029b3d4e92fb2a5d0301eac71df preserves original selection/exclusion/source/durability/45minute gates. The actual tiny fixture exercised four abruptos._exit137 windows without Python cleanup and passed; both independent reviews are sealed. Complete final verification remains one streamed all-member pass; an interruption of that read-only pass may be retried without losing committed append bytes. New32MiB/500member batches retain an explicit single oversized streamed-member exception. Every actual command and later save receipt will be preserved outside the frozen tree and separately saved as a supporting closure after the complete28ZIP is saved. This is not a new checkpoint counter or a claim of recovered old writer bytes. All book sources remain023, and the scale defect remains open.


## Additional current scale finding: PART_R_TIKZ_NODE_SCALE_83_012

2026-12-07T05:06:34.452718+00:00 — A bounded literal node-option search found two alpha labels on line50 of both83_scan012 sources at scale.65 and.6. Root actually viewed Frenchfull023 physical642 and its10x detail; measured CMMI10 sizes7.090908/6.545455pt against10.909090pt confirm65%/60%. The labels are legible enlarged but fall below the original70% formula/drawing requirement. Probe only a change of these node-scale literals to.75, retaining every glyph, center, drawing path, source mark and all66 physical lines; apply only after actual local evidence. Coordinate-only TikZ factors and ordinary mathematical script sizes are not automatically classified as this defect. The earlier75 finding and all historical acceptance evidence remain unchanged. Current prospective024 scope is five files if the candidates pass: paired75, paired83, andEN76/036. No source or reading changed in this qualification. Exact original external evidence is retained in continuation/recovery_20261207_0308/layout_scale_audit002/.


## Checkpoint29 evidence inclusion and actual delay — 2026-12-07T05:30:13.910456+00:00

Checkpoint28 is now actually saved in14ordered native/Drive parts with the manifest and outgoing message; both live durability states were closed at05:22:37UTC. Its original04:20:38.626838UTC snapshot and checkpoint29 due05:05:38.626838UTC remain unchanged. Checkpoint29 is late because the prior publication, two-provider saves and receipt closure were still in progress. No timer was silently reset. The next actual snapshot will follow the final current-work quiescence.

The inherited checkpoint inventory excludes compressed archives, including our separately saved supporting metadata tar.gz. Referencing that bundle alone would leave authored evidence out of the cumulative ZIP. We therefore extracted all1,437 authenticated ordinary members (448,421,154bytes) to ext4 and exposed them under ordinary OUT directories through individual file symlinks, which the unchanged planner explicitly dereferences as regular ZIP byte sources. A directory symlink alone would not have been traversed and was rejected. Each extracted body and each file alias was hashed against the embedded inventory; all1,437 pass the unchanged normal exclusions. No archive suffix was disguised, no exclusion was weakened, no prior checkpoint ZIP is nested, and no completed checkpoint was removed. Exact proof: continuation/recovery_20261207_0308/checkpoint28_receipt_closure001/EXACT_METADATA_MATERIALIZATION.json.

All ten paired75/83 and corrected-English local probes are now technically sealed and independently reviewed. The initial native-size-only English75 candidate remains a recorded visual failure; the exact4pt label-position candidate clears the source formula in both actual forms. Root separately displayed19 named whole/detail images, including the EN76 clipped control and repaired page, in ROOT_ACTUAL_PRE024_VISUAL_REVIEW_001.json. These local proofs do not close either publication scale blocker or accept a whole form. Canonical023 remains unchanged;024 readiness/plan/application and all four whole-book rebuilds remain next.


## Continuation from CP29, resumed 7 December 2026

The supplied current prompt and incoming message011 change the Part R ordering: build the English full form once, accept the four forms as they stand for progression, record every known layout issue, and begin Part A. Final release still requires the unchanged reader and clean-book checks to print complete; transitional Part R acceptance is not a claim that those final checks pass. The older source024 readiness/repair plan is therefore deferred with all other layout repairs until Part D. No manuscript reading is changed during this transition.

### Input retrieval and actual environment boundary

The environment reported for each failed attachment: “The following user attachments could not be made available in the workspace.” The unavailable Book IV attachments were `CLEAN_BOOK_IV_CONTINUE_CP29_part01.zip`, `CLEAN_BOOK_IV_part01(1).zip`, `CLEAN_BOOK_IV_SCANS_REMAINING_part01.zip`, and `CLEAN_BOOK_IV_SCANS_REMAINING_part02.zip`. The original part01 is named `CLEAN_BOOK_IV_part01.zip` on Drive.

Every required Book IV archive was recovered from `PRO_SOURCES/ARCHIVE/83_CLEAN_BOOK_IV_CONTINUE_CP29/` (Drive folder1yyokcyW5VZXm__97OxQH0icHqtkX5mqj), using the five200MiB-or-smaller transport parts in its split folder1FigqgZuwfvYxDNTAL6y1ZQKWlfzddLpj for the two scan ZIPs. All part and joined ZIP sizes/SHA256s matched SPLIT_MANIFEST.json. All4340 files in original part01 matched MANIFEST.tsv. All1794 remaining scans matched their MANIFEST.tsv sizes and SHA256s. The CP29 ZIP was read with ZIP CRC checks and mapped into the expected working layout: checkpoint_29/out to out, with LEFT_OUT.tsv and REMAINING_TODO.tsv retained. Exact input sizes/hashes are in records/RESUME_CP29_INTAKE.json. No omitted historical source, PDF, image, or decision evidence has been recreated.

The first execution environment went offline during initial materialization. At resumption /home/agent had lost the intake cache, so the task reacquired the unchanged inputs from Drive. No manuscript decision, build, or manuscript change had occurred before that failure. RECOVERED_FROM_AGENTS_CP30.md records the exact boundary; none of the resumed text is reconstructed from remembered readings.

### Telegrams

Messages001–010 are carried from the CP29 ledger and were reread here; message011 is newly consumed and applied as above. The resumed folder listing still has exactly001–011. Message009 cancels007's work division, so all14309 places remain in this run. Message010 supplies the workspace-loss procedure. Prior packaging messages do not override the current prompt's no-review rule or its durable Library/Space checkpoint requirement.

The two supplied files actually available at first intake were `80_CLEAN_BOOKS_IV_V_PROMPT.md` (54877bytes) and `CLEAN_BOOK_V_CONTINUE_CP36_part01.zip` (14092766bytes); the latter belongs to Book V and was not read or used for Book IV.

## Part A: corrected source pointers and bounded attribution checks

The first inherited claim rows include source-run misassignments. Every assigned scan is viewed first. An explicit alternate page pointer is followed when it identifies a supplied Book IV scan; the immutable TODO assignment is retained and a corrected-location record accompanies the decision. Missing pointers are logged without asserting that the underlying mathematical claim was tested. IV-000002's explicit 049–051 references lie outside the supplied 81/002–012 range and outside any supplied cote 154/61 set; see records/reading_batches/IV-000002_SOURCE_RECOVERY.md. IV-000003's secondary 69/010 and bounded locator false positive 69/067 were genuinely viewed but do not contain the quoted embedding passage. IV-000004's 119/012 is outside the supplied 119/155–161 range.

## Scan decisions through IV-000023

Explicit recovered sources: IV-000007 → 69/062; IV-000009/013 → 69/026; IV-000011/012 → 69/024; IV-000016/017 → 69/046; IV-000019 → 69/074. TODO inputs remain immutable. The only text edit so far resolves a visibly written \(2\) at 69/062; it does not repair the table sum. Other inspected authorial slips are retained in the manuscript and explained in READING_FLAGS.tsv: the arithmetic at 69/024; the unbound summand index at 69/046; the conflicting stabilizer indices at 69/072; the cardinality \(3\) before a \((3,3)\) partition at 69/074; and the terminal-\(u\) uniqueness assertion at 69/003 (EXTRA). The old claim’s alternatives \(5\) and \(6\) at 69/074 are superseded by the actual \(3\)-shaped ink, matching the local d’ordre-\(3\) comparator. None of these targeted inspections grants full-page reading credit.

## Source-less philosophical claim rows (CP31)

IV-000040, IV-000042 and IV-000043 have scan 0 and no authenticated Book IV source located. Their philosophical quotes concern childhood attitudes, approval and yin/yang. Bounded filename-only searches first covered all included cote84 text, then all1818 current French pages. The precise phrases have no match. Generic childhood/affirmation matches were actually checked against scans77/071 (printed charity sales notice) and77/120 (quadratic-module mathematics), with no corresponding passage. The yin substring is not a word match. Supplied metadata numbers169/163/193 do not identify included84 scans. The full attempts and exact truncated evidence are in records/ATTRIBUTION_BLOCKERS_CP31.json.

These rows remain in TODO without DECISIONS or invented ink descriptions. This differs from an item whose assigned scan was actually inspected and found not to contain its claim. The available options were to invent a source, treat an absent exact-text match as an ink verdict, or retain an attribution blocker. The last is required by the task’s purpose of source fidelity. It is applied consistently to all three rows; no mathematical truth or falsehood is asserted. Work proceeds to the next located claims after the documented attempt. An exact cote/scan and full original claim would allow these three to resume.

## Checkpoint 31 reading policy applications

The working transcription preserves clear authorial errors. This includes restoring the two source \(1\)s on 84/004 that prior text had silently changed to mathematically correct \(2\)s, resolving the 84/079 inner index to the written \(1\), and resolving the 84/103 first-factor sign to the written plus. Mathematical alternatives and explicit counterexamples belong in READING_FLAGS.tsv; they do not justify substituting a nicer formula for legible ink.

Two ink loci remain open: IV-000025 at 73/017 (connected minus/plus sign) and IV-000055 at 84/065 (overwritten first boxed coefficient subscript). Local enlarged comparisons and the relevant actual cheat-sheet pictures were consulted. Algebra establishes the expected formulas but does not choose between unresolved source strokes. The existing first-coefficient doubt is retained, and the unresolved sign is represented explicitly in both languages.

IV-000050/051 is qualified because a heavy cancellation prevents a confident live-sign reading. IV-EXTRA-000005 is qualified because the trace-sign mismatch disappears when \(2b=0\). Both qualifications are carried into the outgoing message. Targeted proof checks and source comparisons do not certify uninspected parts of any page and add no FULL_READ rows.

The source-less 040/042/043 rows remain pending as described above. Located source claims continue in the prescribed order, with disjoint same-tier worker reservations. Source-first chronology is preserved where performed; 065's heading-only evidence was accidentally exposed by a metadata query before its source was viewed, and its individual record states that limitation rather than claiming a blind reading.


## CP32 missing original claim content

IV-000071/072 and IV-000074/076 remain pending. Actual source pages were inspected, but the omitted old matrices/hypothesis and the external RESULTS_STATE criterion/restriction comparison were not recovered. Bounded local/Drive searches and exact dependencies are recorded in records/CLAIM_CONTENT_BLOCKERS_CP32.json. New independent mathematics is kept separate and cannot discharge the old fragments. No DECISIONS or fabricated seen fields were added for these four rows. Continue other located claims.


## Correction004 formatting audit scope

Formatting-only repairs restore mathematical mode around existing uncertainty candidates without choosing an alternative, reinterpreting an image, or claiming a reading. They are journaled under REPAIR004 identifiers in both standard change ledgers and in FORMATTING_CHANGES.tsv. Their exact source preimages are documentary evidence; current after fields remain literal current-source fragments. This retains the full original scan-reading and close-up requirements for every substantive changed or open reading. No new scan-reading credit follows from these repairs. Existing unchanged reading crops remain authenticated. The repair gate stays unpassed while source-wide candidate review continues.


## Second outage: restored state at 2026-12-08T03:20:09.916233+00:00

The execution environment returned with the Book IV temporary target absent. Checkpoint 35 had failed during packaging and was not a saved source. The verified checkpoint 34 was restored: 91,030,525 bytes, SHA-256 ed5af8f7a13c05dd976f34cecaffd0bcf7ab304d14fe5c474ba8026433a849fd; ZIP CRC passed and all 6,240 manifest payload hashes matched. The original part01 input was reacquired from its recorded Drive folder and all 4,340 members matched MANIFEST.tsv. Inputs did not overwrite current out/ sources.

The current restored boundary is 123 original decisions, 14,186 TODO rows remaining, 11 paired reading edits, nine EXTRA entries, eight open ink loci, zero FULL_READ rows, 1,255 source-formatting patches and 3101 REPAIR records. The later memory report of 2,171 formatting patches, 4,019 REPAIR rows and a completed semantic gate describes lost post-checkpoint work; it is not asserted about this restored tree. No original decision, EXTRA or FULL_READ row was made after checkpoint34, so those reading results were not lost. The 916 later formatting patches are not replayed: authenticated message016 ends that pass, keeps ordinary numerals/words/labels/names as they are and resumes Part A without a repair hold. Actual formulas or symbols are corrected locally when their page is open.

The 59 complete literal-reading restorations and current-run crop audit are already present in checkpoint34. The later IV-000104 synchronization depended only on a lost formatting change and is unnecessary against the restored earlier source. No lost view/proof receipt is fabricated. The old pre-outage working files remain described only as memory in the recovery report.

University84.pdf was reacquired with the exact previous SHA-256. Its three supplemental typed leaves125/163/193 match the exact prior embedded-image hashes; these pages are outside the supplied Book IV manifest and canonical source set. Canonical math scans144/172/192 were regenerated by the prescribed operation and match MANIFEST.tsv. Only these currently needed images were restored; the prior1794-scan count is historical, not a current-directory count. All raw scans/PDFs/input archives remain excluded from delivered ZIPs.

Resume040,042,043,071,072,074,076, then131. IV-000040 had only an uncommitted informed full-source view and a 2x crop before the outage; its lost crop is recreated from authenticated bytes and checked again before adjudication. This records no new or duplicate credit.


## Recovered external claims committed at 2026-12-08T03:23:20.106030+00:00

IV-000040,042,043 are now decided after actual source/crop checks and comparison with their complete recovered notes. The university84.pdf leaves125,163,193 contain the literal quotations, but none is a canonical BookIV page. The status “not on the page” refers expressly to that outside-book scope, not to an absent quotation on the supplementary leaf. Their reading cells preserve the actual external words. The original notes classify them as an unproved philosophical generalization, a self-check/generalization, and an unidentified bibliographic report, respectively; the generated mathematical-error labels are unsupported. No empirical conclusion, mathematical error, author identity, canonical-page insertion or FR/EN edit is invented. Exact source hashes, note sections and actual crop provenance are in records/reading_shards/iv_recovered_040_042_043/.

Current boundary:126 original decisions;14,183 remaining TODO rows;11 paired reading edits;nine EXTRA;eight open ink loci;zero FULL_READ;1,255 restored source-formatting records;3,101 REPAIR rows. Current source pages remain byte-identical to checkpoint34. The next original claims are071/072, then074/076, before131. Incoming016 remains controlling; there is no repair hold.


## Current PartA update — 2026-12-08T03:26:49.914752+00:00

Recovered071/072 are integrated: the complete B24 shear example is verified by exact matrices, and the actual144 compatibility equality is already preserved in FR/EN. The source is exploratory and no unrestricted authorial theorem is invented. NoteB23's unqualified necessity language is refined: individual retraction commutation is sufficient; the exact condition is vanishing of weighted tensor defects in the quotient. A zero second endomorphism disproves unrestricted necessity. No source edit or duplicate EXTRA was made; the restriction-mark correction is already IV-EXTRA-000007.

Current totals are128 original decisions,14,181 remaining,11 paired reading edits,nine EXTRA,eight open loci,zero FULL_READ. Next074/076, then131. Checkpoint35 is saved; next scheduled checkpoint04:08:36UTC. Incoming016 controls; formatting remains page-local and no repair gate holds new decisions.

## Current recovered-prefix disposition

All seven formerly blocked early original rows have now received source-grounded dispositions. The three typed external leaves are outside the canonical BookIV corpus, explicitly recorded as such; they were not inserted into the edition. The four recovered mathematical/context references were checked against actual sources and complete original notes. No missing hypothesis or whole register theorem was invented. The next ordered original item is131 at70/118; eight previously recorded ink loci remain open.


## Checkpoint36 source-work boundary

Current authoritative counts are154 original decisions,14,155 remaining,12 EXTRA,13 paired reading changes,8 open loci,1 checked indecipherable locus, and0 FULL_READ. The earlier historical sections retain their original dated counts. All seven recovered early source/context references are adjudicated with explicit scope. Incoming016 controls; no broad-format repair gate holds decisions.

70/118's torsor index is now honestly indecipherable, independently of the valid normality proof. The actual low oblique mark is not identified from the mathematically desired frame set. The adjoining parenthesis is excluded from the index's stroke description.

155 is a composite ledger note with actual known loci77/008,011,016 and a missing tail after v ... . Source checks are staged without new decision credit. A narrow016 trial was rejected because it omitted the second lower bowl of the source3; the expanded actual view preserves current3. The full original ledger row133 would resolve the omitted scope, without suspending located work.

University70.pdf and77.pdf were fetched once and retained outside delivered trees. Each used canonical scan was regenerated by the prescribed operation and matched MANIFEST bytes/SHA. Receipts are in run_support; no download or regeneration counts as a reading.

## Continuation after checkpoint36: IV-000162

The source77/020 is authenticated and actually viewed; the missing dependency is the original ledger133 claim tail, truncated after v. Independent source checks are EXTRA16/17 and do not claim recovery. IV-000162 remains uncredited; continue the next located row163. Exact search/scope record: records/reading_shards/iv_parent_161_162/PENDING_162.md.


## Continuation from checkpoint41 — 8 December 2026

The active tree is restored from checkpoint_41/checkpoint_41 (the archive has two directory levels). The 308 earlier original decisions stand; this run starts at IV-000210 and obeys the replacement tier/math/file order. Previously pending lower-tier places on 83/178 are not taken with the tier-1 group. Earlier Part R acceptance for progression stands; final rebuilt PDFs and final acceptance remain due. No completed close-up omitted by LEFT_OUT.tsv is requested or recreated.

CLEAN_BOOK_IV_SCANS_REMAINING_part01.zip did not arrive. The exact platform report and the available attachment sizes/SHA256 are in records/continuation42/RUN_START.json. The initial chat reported the missing attachment; the attached prompt subsequently supplied a Drive recovery route, now being used without waiting for a re-upload.

Messages 017–020 were read in the authenticated Telegrams folder. 017 and 018 agree with prompt88; 019 is explicitly addressed to the previous run and does not apply; 020 corrects two passages about saving and environment-failure work. Its correction is accepted as clarification of the user instructions, without reducing deliverables or checks.

Input recovery succeeded: the exact missing archive was joined from three Drive split parts, 471749733 bytes, SHA256 fbd93eab10314f146a9c123a5ffa3dd6efc8bfbaa40547922954a3dcaf3b0325. All 1093 extracted scans match MANIFEST.tsv. Stable source addresses and individual part hashes are in records/continuation42/INPUT_RECOVERY.md. No raw source archive or full scan is included in delivered checkpoints.

Current-tier overlap policy: a tier1 source claim may require inspecting a passage also named by a later-tier carrier. Only the tier1 row receives a decision now; the later carrier remains in the queue, where the actual evidence may be reused. No broad same-page later-tier integration is allowed. IV-000210–218 are committed with no source edits; lower-tier185 and191 carriers remain pending. A Slips heading without a proposition is classified not on the page with explicit scope, never as proof that the entire source page is correct.

## 72/080–081: missing note scope and independent checks

Only truncated references to MPL_72_035-081 and IS01–IS12 are supplied in the TODO carriers. A bounded local and Drive lookup did not recover the full notes; the search and limits are recorded in records/continuation42/MPL_72_035_081_SOURCE_LOOKUP.md. The usable source assertions are nevertheless located on the actual native scans. We therefore decide those assertions using newly written independent proofs and an exact finite counterexample, without claiming to have recovered or verified the absent notes themselves. The named historical sweep is not credited as a current reading.

The endpoint convention is copied faithfully, even though its labels differ from the displayed two flags. The live four-space criterion is distinguished from the later deleted d) paragraph. Its counterexample satisfies both alternatives of a pending tier-4 inequality mark, so that later mark remains untouched. A further unconditional vertical inclusion is recorded separately as an unchanged-source EXTRA finding; the supported horizontal flag chains are not conflated with that vertical claim.

## New incidental struck passage and strict tier order

During the tier1 inspection on72/094, a crossed tail after the live brace was noticed but is not encoded in the current text. Because it is struck material, the replacement tier rule takes precedence over immediate incidental integration. It is registered as INC-000001 in PENDING_INCIDENTAL.tsv, tier5/math=yes, positioned before the existing94/line44 carrier IV-009883. Its4.4x and2x source crops are retained, but no characters, final uncertainty status, EXTRA credit, or source change is assigned before that tier. The decision commit script prevents passing this queue position while it remains pending. The separate82 nonincidence question already belongs to tier3 IV-002265 and is likewise untouched.

## Continuation from CP41: incidental live insertion punctuation on79/143
While checking the current tier1 arithmetic carriers296–297, the source's order12-for15-or30 insertion showed a continuous lower leader, whereas the current FR/EN place literal parentheses inside the insertion. The leader does not cancel the arithmetic text. Its precise punctuation is a distinct live-transcription question, so the strict tier rule keeps it for tier3: INC-000002 is inserted beforeIV-002434, beside the existing whole-line arithmetic flags. The commit guard already enforces that position. No punctuation edit, open/indecipherable decision or EXTRA credit is taken now. Evidence and actual-view notes are in group296_297.

## Continuation from CP41: bounded173 reconstruction finding
While verifying current-tier300–301, the live173 sentence on recovering(26) from(50) required a distinct mathematical check. EXTRA27 records that the abbreviated standalone list needs the normality and action compatibility retained in(42). The explicitC2xS3 example loses normality; theD8 example (suggested byroot, independently verified) has centralepsilon and naturalU/quotient conditions yet failspsi-equivariance. Page166 explicitly declines faithful-action assumptions, so those do not dismiss the examples. The original complete42 setting and the valid174multiplicativity/descent proof are not refuted. Source and paired English are unchanged. Marginal prime/Theta, orbit-basepoint and domain issues retain their later-tier positions.

## Checkpoint45 telegrams021–022

Both newly listed messages were read from the authenticated folder.021 supplied research-paper gates, but022 expressly withdraws it as sent to this edition session by mistake.022 is applied:021 changes none of this work, and the original prompt and other consumed messages continue unchanged. Latest consumed message is022. The complete received texts and listing/read receipt are retained with this checkpoint.

## Potential live-variable mismatch noticed during320 (2026-12-08T19:09:20.359112+00:00)

INC-000003 records the current017 xi-prime/eta-prime mixture at physical25 for tier3, before IV-002716. The strict tier order controls: no glyph is settled now, and the formal320 proof uses one consistently named acting variable without certifying the mixed literal transcription. The existing incidental guard prevents this issue from being skipped. No original, EXTRA, source-change or proof-event credit attaches to the pending notice.

## Historical journal context normalization applied (2026-12-08T19:16:57.867511+00:00)

Sixteen paired inherited change-journal entries used whole-line/block contexts that later edits had changed at other positions. Keeping those contexts in the active after cells caused the literal final-page membership check to report sixteen false missing changes. The source pages already contain all sixteen original local edits. The options were to alter correct source pages, alter the supplied checker, discard historical rows, or narrow each journal event to its exact original local replacement while preserving the original row losslessly. The last option is adopted: no source page, translation, decision, metadata, ordering or reading count changes. The supplied checker is unchanged.

The approved32-language-row/64-text-cell mapping was independently checked, then applied in a paused-writer window after root read the implementation and reviews. The complete original field values and exact TSV record bytes remain in records/journal_context_normalization/MAPPING.json. APPLY_RECEIPT.json records the completed transaction. Active journal cells now differ literally from CP41/CP45; the documented helper reconstructs both historical prefixes and bytes exactly. Future preservation audits must compare after reversal and must not claim literal equality. Historical audits remain unchanged as dated snapshots. The bounded sixteen-after-fragment check is now zero absent; no full checker gate has been run or claimed complete. Paired reading changes remain61.

## Potential earlier inverse-image subscript on82/077 (2026-12-08T19:23:49.645148+00:00)

INC-000004 queues the current repeatedL1 in the earlier inverse-image sentence, separately from current326’s later intersection and formula57. The source subscript is not adjudicated now. At tier3 it is due before IV-002741, and the existing incidental guard prevents it from being skipped. The related trace-form/Lie-bracket issue on071 already has IV-002737 and is not duplicated. Neither notice adds reading or EXTRA credit.

## Continuation42:333 frozen hypothesis, conditional proof, and INC-000005

The received333 note speaks of a doubtmarked anneaujauge, but supplied/CP41/current paired155 pages are byteidentical and alreadyplain; the metadata audit finds no inherited308 adjudication. Options were to invent a lost version/doubtmarker, silently replace the French term withDVR, or retain the observed word and state the proof hypothesis. The third preserves source and history: currentjauge/ENremain, the complete algebra proof is explicitly conditional onDVR, and the supplied note’s truncatedtail staysincomplete. No explicit termrule was found; this is not evidence that the existing translation is false. Exact lineage and scope are in run_support/continuation42_bookkeeping/METADATA_333_JAUGE_LINEAGE.md and records/continuation42/group333_334/.

A possible extra initialSi/If atphysical8 has no existingdedicatedcarrier. It is INC-000005 at tier3/math before2745; current333 settles the explicit criterion and conditionalproof only, with no word-presence/error/correction credit. The four earlierpendingnotices retain their exactbyteprefix.

## Exact recovery of native78/044 and the provisional polygon claim

Native78/044 was absent locally and from the available remaining-scan archives. The authorized original36 source package supplied it: verified split parts002 and003 of CLEAN_BOOK_IV_part02.zip yielded the exact stored member, without assembling or claiming to verify the whole ZIP. The recovered377,198-byte JPEG matches MANIFEST SHA256 a54b11f87f04008b1f0205f45d160c6da99b7169f6d10ebdb5ce268e03f2dd43. Source addresses, part verification, ZIP metadata/CRC and reproducible extraction are in run_support/continuation42_source_recovery_78_044/. Root fully read REPORT.md and actually viewed the native after recovery; the failed and truncated prior displays are uncredited. The full native and downloaded split parts remain excluded from delivered ZIPs.

For current337, the options were to treat provisional language as an error by itself, silently replace the manuscript's claim by a corrected theorem, or preserve the tentative words and test the proposed universal conclusions under their actual definitions. The last option is adopted. The F2 affine square has set stabilizer24 versus candidate8 and three different regular cyclic structures; root's separate F3 six-point construction has stabilizer36 versus candidate12 and two explicitly different structures. Both obey the regularity and unimodularity requirements. Thus the literal universal stabilizer and uniqueness proposals fail, while their qualifications stay in the transcription. No global exceptional-case classification or alpha/trace identification is asserted.

## K78-05 confidence/table metadata at341

The received sentence identifies an unspecified doubts table but states no precise error. A bounded lookup of supplied manifests, ZIP member names, named notes/knowledge and inherited evidence found no K78-05 table. The choice is to record the missing allegation, rather than invent table contents or promote nearby later-tier formula flags. LOOKUP_341.md states the exact negative-search limits; it does not say the table never existed. Existing later74 carriers keep their own positions and cannot be certified as rows of the unavailable table. Source and English are retained.

## Current346: two tiny positive exponents and the primed relation

The options were to keep plain1, substitute the mathematically necessary2, or retain an explicit1|2 doubt at each of the two source loci. Both root and independent visual review favour1 but leave a compressed2 possible after enlarged views and same-page comparisons. The third option records the remaining ink uncertainty honestly:1is first in each doubt, with two matching English formula changes. This is a completed open decision after inspection, not a deferral to move through the queue. The algebraic requirement2 is separate and does not settle author-versus-transcription attribution. The clear equals sign in(iii-prime) is retained because its equality is valid underbeta0; a parallelism would restore a presentation pattern but is not forced. The neighboring reworked(iii) sign is context, not a newly resolved later-tier mark. CP47 preceded this decision and retains its exact pending boundary.


## IV-000347 — omitted square at78/086

Both source left sides of(25) are bareu; three enlarged crops include the visibly raised2 in the immediate prose. The transcription and English remain faithful. Direct composition gives u²(x,y)=(x+1,y-1), so the second displayed u is an authorial omission, recorded as a sure flag. This decision certifies formula25 only, not the subsequent order/faithfulness programme. Coarse assigned88 is corrected to actual86. Full algebra report and receipt were read.


## IV-000348 — repeated claim at the same two open loci

Fresh083 native/crop inspection keeps the two positive exponents1|2 with1favoured; the primed relation remains a clear, mathematically valid equality. The notes entry repeats346 and adds no source or English edit. Its decision is open, so the existing uncertainty is not hidden under already-in-the-text. The same two REMAINING locus rows are reused exactly rather than duplicated. The committer now accepts only exact unique pre-existing rows with matching status, resolved location and unique current physical-line anchors for unchanged uncertain readings. Its small patch is recorded in run_support/continuation42_bookkeeping/REMAINING_REUSE348.patch. All prior decisions and locus rows remain intact.


## IV-000350 — certain coefficient, conditional source attribution

The isolated numerical fragment on78/093 plainly has3+3x−3y,1+2x−y; both language pages retain it. The preceding symbolic expression expands correctly and specializes atalpha2to3+3x−2y,1+2x−y. Their discrepancy is(−y,0), nonzero over every field. No parameter produces the numerical pair as a member of that family. Nevertheless the isolated line supplies no live parameter or equality connection, so the received low-confidence attribution remains a possible source slip. No missing punctuation/connection is invented; later nilpotent calculations are not certified. Four own crops and the complete bounded algebra report/receipt support this distinction.


## IV-000353 — endpoint of a leading-term shorthand

The source78/110writesSigma_i(U)=T^i+T^-i=U^i+ellipsisfori>=0. Definition givesSigma0=2, while a direct Laurent recurrence proves monicity of degreei forpositivei. Thus the usual strictly-lower-degree leading-term interpretation needsi>=1 and the endpoint separately. Unrestricted dots could add a constant1at0, so no unqualified false equality is asserted. The text staysunchanged in both languages and the flagstates this precisequalification. The neighboring ringnotation and Fncentralconstant already have tier3carriers2900/2901 and remainqueued; no duplicateincidentalnotice.


## Exact context-scan recovery78/108 for current355

Native78/108 was absent locally and the initial view failed with a missing-file error; it receives no image credit. The exact372100-byte image, SHA25605dd0616aa5dcb841e6beef0dfe56a8f85c0455a0c14d718888fa852027cbc83, was extracted from the cached original36splitparts002/003 after their hashes and memberCRC/header were checked. It matchesMANIFEST, with no recompression or newdownload. Sourceprovenance and method are in run_support/continuation42_source_recovery_78_108/REPORT.md. Root then successfully viewed108before its current pairedtext; its shortcontinuation is used only for355, withoutFULL_READcredit.


## IV-000355 — compressednoun in an explicitexpositiongap

The remark runs from107to108: Maisilmanque … nouspermettantdeparlerduquotient. Its source noun is nowexplicitly\unsure{sorte|sorite}, withsortefavoured; the English carriesthesameone-worddoubt. Root and aninitialindependentvisualreviewbothfavouredsorte. A same-notebook075comparison strengthened ther/eidentification, but aninformedfollowup stillcouldnot distinguish therexit/downwardnubfromcompressedri. No separatei-dot/stem is asserted as seen, and meaning is notusedtoinsertit. Afterallviews, this is a decidedopenlocus, not a postponedreading. The weakerinitialsort/soute possibilities are notretained: the75comparison supports the finaleandrpattern, whereas the r/ri allocation remains unresolved.

The initialindependent4files remainunchanged after the informedfollowup; all6werefullyread beforecommit. Rootviewed8ownfinalcrops and actual08_4/20_2; the independentreviewerown7imagesare notrootviews. The remark identifiesmissingexposition, withouta specificfalsemathematicalassertion; surroundingtheorems remainunproved bythisitem.


## IV-000356 — duplicate107–108 remark

Seven primary crops and paired fragments freshly reviewed. Retain `sorte|sorite`, sorte first, using the existing355uncertainty row. No additional paired edit or mathematical proof. Native context, same-word comparator and independent355reviews reused explicitly; truncated note tail not completed. See records/continuation42/group355_356/REUSE356.json.


## IV-000358 — five-entry compositions at86/032–033

The actual source resolves the disputed received120/60locator. First two products agree with the explicit maps. The third written sigma0sigma1 does not give its displayed tuple under either convention; sigma0sigma2 andsigma2sigma0 both do. Source index1 is clear and retained in both languages. The calculation does not choose a unique intended repair. Thirteen final enlarged crops, exact compositions and bounded locator review are indexed in records/continuation42/group358_359. The truncated note is not completed; no further diagram or group classification is certified.


## IV-000361 — relation versus full fiber product

Source86/003physical14is faithful. The ordinary product retains an edge and has two-element fibers over its relation image undercondition2; the inline composition annotation and laterEon012qualify attribution as a notation issue. Both language pages remain unchanged. The unrelated brace waits at2985; outer012degree labels have no carrier and are separately pending current-tier review. See group361_362 receipts.


## IV-EXTRA-000028–000031 — four outer incidence labels on86/012

Two clear left labels remain2. Both rightlabels now carry explicit paired doubts: upper2|1(lowconfidence), lower2favored butuncertain(medium). The lower alternative is merely an unidentifiedwavyshape; no isomorphismmark or othermathematicalsymbol is invented. Dense upperink does not reveal layerorder, so no deletion/insertion sequence is supplied. Eight final owncrops, twofreshcheatpictures and a fully read informed independentvisualreport support these open decisions.

The outer projections count vertexvalencies andfaceedges. A tetrahedron satisfies the reviewedconditions1/2butbothouterdegreesare3; the other two maps toAandthreeRep-to-flagmapsstillhavedegree2. A restricteddegree2case is possible, so authorialattribution isqualified; source uncertainty isseparate. FournewEXTRAplaces, twopairedlocaluncertaintyedits andtwoopenREMAININGloci are recorded. No originalTODOorFULL_READcredit is added. The earliercurrent-tierpendingnotice isresolvedbythese records; five laterincidentalnoticesremain unchanged. See records/continuation42/extra86_012_degrees/.

## IV-000362 — 2026-12-08T21:42:29.592558+00:00

The notes duplicate the main003relation/product formula. Three fresh crops confirm the faithful text. The previously fully reviewed361proof is reused with its nonempty and finite qualifications; ordinary product versus relational image remains a qualified notation flag. The truncated `forge` tail is preserved. No change or later-tier credit; separate degree-labelEXTRA28–31 already resolved the notice. `records/continuation42/group361_362/REUSE362.json`.

## IV-000363–365 — 2026-12-08T21:43:49.828882+00:00

Three documentary carriers at86/018 were considered separately in queue order, using the native title sheet and one shared enlarged Cours locator. The empty Slips heading and two generic packet descriptions specify no manuscript error. All are classified `not on the page` in that limited sense; no global absence of conjectures or course theorem has been verified. No source or translation changes. See `records/continuation42/group363_365/`.

## IV-000366–367 — 2026-12-08T21:44:35.590154+00:00

The two remarks about verification language and unspecified editorial question marks quote no particular manuscript error. A fresh native033 view and shared first-row crop locate the carrier. They are classified `not on the page` only in that documentary sense; the entire K86-02 packet has not been certified free of such phrases or marks. The previous358 algebraic findings remain intact. No edits or new mathematical proof. See `records/continuation42/group366_367/`.

## Reason wording clarification for365/367 — 2026-12-08T21:48:19.609757+00:00

After commit, the reasons for the notes carriers365 and367 were distinguished from364/366 to remove duplicated documentary wording. This is an editorial clarification, not a new source reading or changed disposition. All unchanged substantive fields and original event timestamps stand. Full before/after values and hashes are in `records/continuation42/reason_clarifications365_367/RECEIPT.json`.

# Administrative locator exception:368–369

Recorded 2026-12-08T21:54:45.758301+00:00. Prompt88 explicitly directs the run to decide an uncovered case by the edition's purpose, record the options and reason, and continue without asking. This case has no authenticated BookIV manuscript locus: received86/085 does not occur in the supplied BookIV page inventory or manifest. The received evidence is a generic absence remark, not an identified mathematical-error proposition. The exact originalJ156-7-10report was not recovered by the documented local/Drive lookups.

The recovered BookVbase independently inventories156-7/081–085 inV.5. Its manifest-verified transcription082has the exact phrase“Tout marche !”atphysical9. This is positive transcription-only locator evidence; it does not prove the original report's identity or any manuscript glyph. Native manifest identities are expected values only, and no native was obtained or viewed.

Options considered: invent a replacement scan/reading (rejected: unverified); mark open or indecipherable (rejected: these require actual ink/crop inspection and would misuse a reading status); stop the ordered queue indefinitely (rejected by the explicit continuation instruction); record a bounded administrative disposition with the conflict and missing source retained. The last option is chosen.

Both original rows are `not on the page` solely as misassigned/non-locatable BookIV documentary carriers. Their `reading` cells stay empty, `seen` explicitly says no ink was viewed, and `closeup` is `none`. They receive no glyph, source-reading, mathematical-proof, global-absence or FULL_READ credit. No flags, page edits, EXTRA rows or language changes are added. No corrected_location is asserted. The notes tail is left incomplete. This exception applies consistently to both rows and to any later identical class of missing-locus documentary carrier.

The exact originalJ156-7-10report, with its cote/scan references, would resolve the remaining provenance ambiguity; the outgoing checkpoint message requests it without suspending the work. A later genuine source correction must be handled in the prescribed tier/recheck order.


## Native87/003 operator notice — 2026-12-08T22:04:44.745521+00:00

The possible three-operator concern noticed while locating371 is already explicitly carried by IV-003015 and IV-003016 (tier3/mathyes, receivedline27). The two metadata files were fully reviewed. Those operators remain queued; no EXTRA, PENDING_INCIDENTAL, sourceglyph or mathematicalcredit is created. The initial pending notice remains historical; its resolution is separate at `records/continuation42/group371/NOTICE_RESOLUTION_003.json`.

## IV-000372 — source relation and interval semantics (2026-12-08T22:15:26.843428+00:00)

The source at87/013(b), physical10, has a compact less-than form with no separate lower bar. The long stroke below belongs to the crossing, while two nearby comparison signs have their own short bars. Read<and replace only the live lower comparison in both languages. The cancellation layer is unchanged. Confidence is high for absence of the bar and medium for choosing<against every possible handwritten prec variant; the004 comparator has a conspicuously longer left shank. This is a graphical reading, not an assertion of strict semantics.

The local proof takes an upper principal interval inside Phi_{0,y} and yields[x,y], retainingx. A genuinely strict interpretation would fail the recorded least-element tests. But004physical33 explicitly uses prec reflexively withx=y; this source convention prevents promoting the original low-confidence error claim to a certain slip. Keep one possible flag explaining the distinction. No standalone strict-polyhedron definition or full cited duality theorem is certified.

The received scan014tail lacks an assertion. Bounded metadata recovery did not supply it; native014 was viewed for context, but no invented second allegation or current014text reading is credited. Initial source observations and the independent report are preserved; the informed004supplement discloses parent preference exposure. Root reviewed the listed complete reports beforecommit. One paired change; no new remaining/EXTRA/FULL_READ or later-tier decision.

## IV-000374–375 — interval dimension (2026-12-08T22:23:13.257825+00:00)

Native87/033, currentphysical25–28, confirms the differing interval subscripts and both occurrences ofdelta−1. The live sphereletter/exponent stands separately from the canceled material. Keep the source text in bothlanguages. The canceled character, its layerorder and the earlier physical25 uncertainty receive no new decision.

For ordinary graded order-complex realization, a rankgapd gives open dimensiond−2, one-endpoint dimensiond−1(cone), and closed dimensiond(contractible). The admissible tetrahedron vertex/face interval(i,j)=(0,2)has exactly two intermediate edges, so its open realization isS0, notS1. Thus the receiveddelta−2 suggestion is verified if the open interval defined immediately before is meant. It is not a unique repair for the differing inclusive subscript: a closedinterval is contractible and changing the exponent alone does not fix a sphere assertion. On033delta is a gap, while on039delta is an absolute rank; compare endpoint differences only.

Both source-faithful dimensions are readhigh; each received carrier gets a qualified likely author notation/dimension flag. Five complete visual/mathematical artifacts were root-reviewed beforecommit. The12owncrops and associated source/guidance views are shared once across this same-page batch. No omitted noteending, canceledletter, general(R)sphere theorem, later039lemma, newsourceedit, EXTRA orFULL_READ is claimed.

## IV-000377 — groupoid equivalence (2026-12-08T22:37:45.324985+00:00)

The firstArow on119/155physical40 faithfully writes Ens5, the inserted Ens(1,5), and an equivalence sign beforeBiicos. It is retained in bothlanguages. The former five-versus-six cardinality objection is not a refutation of an equivalence of categories of structures.

A precise bounded interpretation is now proved: objects are six-vertex gauche unordered complementary simple2-(6,3,2)incidence structures, with structure-preserving bijections. The manuscript's construction at86/027,029,030 uses the six compatible pentagons on a five-set, facesΩ∈P2(T), and anti-edgeincidence. It yields exactly the complementary triple model. An elementary five-cycle-link argument gives12single designs and6pairs; the naturalS5 action is exactly the120-element fullpair automorphismgroup. This gives fullfaithfulness and essentialsurjectivity. Equivalently, a chosenstructure singlesout oneelementof the dualsixsetBic(S), leavingfive; it does not mark a vertex ofthe originalS (whose stabilizer hasorder20).

The independentconditionaldesign/pentad certificate and the separatelyimplemented source-model certificate were both fullycode-reviewed byroot and rerun to byte-identicaloutputs. Rootread8completeproof/code/receiptartifacts beforecommit; the largerconditionalJSON was parsed and bytecompared, not claimedfullymanuallyread. Four natives,15owncrops and2guidancepictures were actuallydisplayed. OneclippedOmega crop was refined, withthefailedscope retainedexplicitly.83terminology context was readastextonly; itsauthenticatednatives were notviewed.

The outline doesnotdefineallmorphisms, so the result is explicitly for bijectiongroupoids. Oriented andtwelve-vertexdroit variants are notcertified. The bibliographicH,Le premierplan,p154 wasnotidentifiedandwasnotused; it isnotmappedto119/154or authenticatedfromthefolio154number. The originalcitation remains a documentaryrequest. One source-validationflag andone boundedcomputationevent accompanythedecision. No pageedit,newdoubt,EXTRA,FULL_READ orlateritemcredit.


## Continuation from checkpoint 50

All ten ZIPs were present. The 1,782 supplied scan files match the byte lengths and SHA-256 digests in MANIFEST.tsv. The detached original queue at the root of the continuation archive supersedes the older queue inside its out directory. The incoming telegram folder contained messages through 023. Message 023 addresses the session handing over checkpoint 50. Its stop instruction was addressed to that session, and this continuation proceeds under the attached prompt.

### Places to revisit during the scheduled full readings

On 85/093, line 49, the six initials in the two conjugates presently printed h₀h₁h₀⁻¹ and h₀h₂h₀⁻¹ resemble the long-looped generators on 85/092 and 85/094. Recheck each when reading that sheet in full. IV-000590 covers the separate, initial letter. On 69/099 the other script S labels in the comparison should be tested against the form at IV-000480 and IV-000485 and against the definition on 69/098. Both sheets are in the first-only list. The neighbouring labels on 69/085 and 69/088 also have distinct entries in the incidental queue.

On 77/010, line 18, the words before the signed zero need their own check. The initial stroke may be the compressed article in « la valeur constante », where the present text reads « 2 valeurs constantes ». The distinction matters because the form vanishes at all four vertices. INC-000012 enters with the live mathematical places, before IV-001857. IV-000700 concerns only the sign immediately before zero.

On 77/015, line 4, both variables on the left of (7) have the additional curl found in the slope ξ at IV-000710. The two zetas on the right descend in one curve. The proposed left side is ξ²−αξ+1=0. INC-000013 records the three native comparisons and schedules the independent review before IV-001863.

On 77/121, line 19, « forme de degré 2ν−1 » needs checking against the rank of the bundle V on line 17. The form q₀ is quadratic. INC-000014 schedules the independent review after IV-001951 and before IV-001952. IV-000863 concerns the preceding connective.

On 83/049, line 27, the displayed map has x as its argument and R(a) as its reported value. IV-002032 is a tier-3 flag on that very display. When reaching it, verify both handwritten arguments beside the definition of R and its next occurrence R(x). On 83/054 the cardinality of the sets in the following face construction is already under IV-002041.

The separate discrepancy in the expression for y′₂ on 83/126, line 17, belongs to IV-002114. Its native comparison arose while checking the unit sign on line 15 (IV-000992). The given product y₂y′₂=1−t provides the denominator test. The opposite signs for the divided discriminant on 83/119 and 83/121 already have IV-002111. At IV-000983–985 the individual pen strokes on 83/117 were checked separately against the determinant of the trace matrix, which expands to −2Q.

The checkpoint 62 incoming-folder check at 05:21:04 UTC on 9 December found the same 23 telegrams (001–023), with no new attachment or message. The earlier-session handover remains recorded under 023.

On 74/085 the earlier series identified an editorial percent sign hiding substantive manuscript words in the composed book. Its source reading is scheduled at IV-001675. Of the 23 aligned French/English midline comments following live TeX, three other comments contained omitted manuscript text. Independent native inspection and comparison with all four working proofs confirmed omissions on 70/099 line 5, 83/092 line 13 and 85/015 line 46. These are Part R markup repairs. Removing each editorial location phrase exposes the previously transcribed words verbatim and keeps their original strike and doubt markup. The six aligned fixes are in FIXES.tsv and the checks are recorded under IV-TYPESET-70-099-05, IV-TYPESET-83-092-13 and IV-TYPESET-85-015-46. The next four proofs must display the restored live text and, in full mode, the cancelled words. A reported occurrence in Corollary 2 of 85/015 is insufficient to verify the distinct restoration in Corollary 1.

## Checkpoint 63 incoming messages

The designated incoming folder was listed at 06:06:04 UTC on 9 December 2026. Its 23 files remain messages 001–023. No higher-numbered message or closing package was announced. Message 023 addresses the earlier session, as the continuation prompt explains. Its prior disposition is retained and this continuation proceeds.

### Right-edge subscript on 77/016, IV-000712 and IV-001863

2026-12-09T06:13:17.269030+00:00. IV-001863 preserves the literal terminal subscript as \unsure{2|3} on 77/016 line 10. Its right outline meets the photographic edge. Substitution of e₁ in ζ⁻¹(f₁−e₁) puts the last coefficient on f₃ but cannot identify the lost outline. The original IV-000712 inference and its paired edit remain in the dated history. See closeups/IV-001863.jpg.

### Further labels on 77/144

INC-000021 is queued immediately before IV-001975, following the first label at IV-001974. Eight further underlined capitals on lines 7,13,17,29,31 are being inspected in distinct native windows, in the original order of the page. Their differences from the paired transcription will receive individual EXTRA entries.

## Successor readings in the active change records

The after fields of IV-001092 and IV-001308 now carry the checked inner annotations decided by IV-001093 and IV-001309. IV-000712 and IV-EXTRA-000011 had subsequently been reversed by IV-001863 and IV-001570. Their active after fields now name the surviving readings. The exact former French, English and EXTRA records are preserved in the corresponding check-event outcomes, alongside the reasons for each refinement or reversal. The page text and the decision count follow the already committed readings. The supplied finish checkers retain their original code.

## Adjacent corrections in the INC021 records

The source factors of IV-EXTRA-000079 and IV-EXTRA-000081 were correctly changed from G to Delta. Their saved arrow contexts also included the target factors, which the following individual entries then corrected. The two paired change records and EXTRA entries now use their exact own-factor replacements. Their complete original contextual records are preserved in the check events. The native readings, page text and decision totals follow the already applied individual corrections.

## IV-002326 compound-line targeting

The initial source-only crop of the compound line showed its existential assertion. The historical flag then identified the lower inserted operator as the actual concern. The new native target windows show its raised2 and lowered dotted lambda. This target-specific magnification followed exposure to the historical claim. The decision will state that limitation explicitly. The initial observation and the additional native evidence are retained in the staged source note.

## Ordered decisions and parallel source preparation

The coordinator applies each decision and its paired source changes in the prescribed tier, mathematical priority and file order. Native inspection and provisional recommendations for disjoint ranges of the current tier can be prepared concurrently. These prepared files enter the coordinator’s ordered queue, receive their final mathematical review at that point and acquire decision credit only when the exact remaining prefix is committed. This permits the source preparation already used in this continuation to progress across the available readers while retaining a single ordered authoritative ledger.

## IV-002119 margin targeting

The initial source-only window localized the adjacent main trace-product formula. The exact NB margin designated by the compound source context was individually inspected after the locator-only historical record and current transcription had been opened. The source-comparison note records that timing. The two u/U bodies have compatible shallow forms, and their physical case difference is unresolved. The mathematical identity uses the same variable in both positions. The detailed note is in records/reading_batches/IV-002109_002115_002126_SOURCE_COMPARISONS.md.


## IV-002167 containment statement

On 9 December 2026, the initial individual source-only inspection of 83/157 covered the quotient described as monogène, the tensor translation module and the inserted product of the t_i. Page navigation was also viewed. The historical report was then opened. The individual window on the exact verb contient was located and read during that later comparison. Blinding at that precise verb is therefore limited. The genuine original seen note is preserved as “Quotient is monogène; tensor Aᵢ⁰ and inserted t₁…tₙ appear above.”

All rectangles below refer to the verified original 83/83_scan157.jpg and use x0,y0,x1,y1 at native scale. The displayed windows were enlarged by the recorded factors.

| Observation timing | Saved window | Native rectangle | Display scale |
| --- | --- | --- | --- |
| Before historical report, quotient | records/reading_in_progress/IV-002167.jpg, also closeups/IV-002167_quotient.jpg | 934,1026,1536,1135 | 1.1595 |
| Before historical report, tensor module | records/reading_in_progress/IV-002167-b.jpg, also closeups/IV-002167_b.jpg | 1050,894,1345,1019 | 2.3661 |
| Before historical report, inserted t-product | records/reading_in_progress/IV-002167-c.jpg, also closeups/IV-002167_c.jpg | 1277,826,1612,927 | 2.0836 |
| Before historical report, quotient tensor | records/reading_in_progress/IV-002167-d.jpg | 731,1036,1083,1137 | 1.9830 |
| After historical report, contient | closeups/IV-002167.jpg | 708,913,1064,1026 | 1.9607 |

The later crop clearly supports the literal containment verb. The characteristic-two counterexample tests that source assertion. It supplies mathematical evidence independently of the earlier image observation and cannot restore a blinded individual reading of the verb.

The fourth pre-comparison window is also preserved permanently as closeups/IV-002167_original_quotient_tensor.jpg with the same rectangle and scale.

## Native localization refinements at IV-002197, IV-002203 and IV-002206

Recorded 9 December 2026 at 07:36 UTC. The original source-only observations are preserved. For IV-002197 the initial short observation transposed the words pushout and pullback. The native prose says image inverse with lambda id-F, followed by image directe with lambda id-E. The decision states that refinement explicitly.

For IV-002203 the first source-only windows selected the adjacent flatness paragraph. The exact diagonal margin was first individually inspected after the historical claim and current transcription had been opened. Later native windows and a second ink-only reader establish the physical target. The written larger codomain tensor E is legitimate after composing the kernel maps with the inclusions. The likely mathematical flag identifies the kernel-component interpretation of the passage and its natural tensor E-zero codomain.

For IV-002206 the initial source-only window isolated the later boxed coefficient. The exact first epsilon equation at source line18 was individually localized after the historical reader flag and current transcription had been opened. Both coefficient occurrences had also been compared in neighbouring source preparation. Their internal overdraw remains unresolved. The first occurrence is preserved by paired checked unreadable markers, with intended value1 confined to the mathematical flag. IV-002207 handles the separate boxed occurrence. The timing and evidence are retained in records/reading_batches/IV-002195_002197_002203_002206_SOURCE_COMPARISONS.md.

## Exact-locus refinements during IV-002267–002286

The original source-only observations are preserved. For2267 the first windows selected the neighbouring power formula, with the exact underbrace first captured after historical comparison began. For2271 the intersection was source-first, while the later codimension sentence was individually captured during comparison. For2275,2280 and2283 the exact inserted equivalence, functor evaluation and final relation were individually captured during comparison after the initial windows had shown adjacent material. The2267–2286 decisions and records/reading_batches/IV-002267_002286_SOURCE_COMPARISONS.md state these limits explicitly. The source-only observations were not rewritten to imply earlier inspection of those exact spans.

Future neutral preparation uses the TODO mark and current transcription to locate the entire compound source span, including all formula rows and margins, before opening historical evidence and proposed readings. This coordinator-approved localization change is intended to keep each actual claim's physical locus within its individual source-first evidence.


INC-000024 is queued before IV-002306, tier3math. Native79/013line11has equality in the special-face definition, independently recorded before the historical claim was opened. A separate exact sign window confirms two parallel bars joined on the left. The paired replacement and its source comparison are staged in extra_INC_000024_prepared.json. No original TODO credit is assigned to this additional locus.

## IV-002484 opening direction in the initial observation

The initial source-only note called the containment sign left-open. The native image has its rounded turn at left and opens at right, giving G_s contained in G_s₀. The provisional decision corrects that directional word and retains the original note. Its mathematical flag reverses the written inclusion, with the explicit homogeneous affine-group counterexample.

## Existing uncertainty records aligned with their source markup

IV-001172 retains the native bij opening and now describes its unread abbreviated ending with a checked annotation in both languages and indecipherable status. IV-001344 now quotes its actual uncertainty-wrapped drawing in the reading field, preserving the existing overlay question. IV-002207 now classifies its checked unreadable coefficient as indecipherable. The exact preceding records and reasons are preserved in their check events. The authoring commit tool now requires an actual unsure annotation for an open decision. The supplied finish checkers retain their original code.
