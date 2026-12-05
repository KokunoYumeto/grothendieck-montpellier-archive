# Decisions — READERS_VI

## VI-001 — Source and task scope

The manifest was read before extracted archive content and all 8,968 listed byte sizes and SHA-256 values were checked successfully. The 3,565 identities in records/PAGES.tsv govern inclusion. All supplied French readings, mathematical tokens and alternatives are retained. The source files remain immutable; all edits are made in out/pages and journaled. No mathematical statement is being proved or checked; CHECK_EVENTS.tsv records none.

## VI-002 — A smaller metadata package

The supplied edition tools expect the earlier archive-wide PAGES schema and evidence files, while this package supplies a Book VI page inventory. A field-level adapter derives page identities, reading status, page-level credit links and current source hashes from this package. The original book builder, style, macro walker, mark annotator, normalizer and lint remain the production basis. Historical successful tests are not imported as current evidence.

The records contain 1,115 first-only pages, 2,265 pages with listed places checked, 162 full reread pages and 23 draft-led reread pages. The precise base remains in the per-page records; listed-place checking is not described as an entire-page rereading.

## VI-003 — Missing English bibliographic leaves

135_scan059 and 162-5_scan020 lack English files. Both supplied leaves have English bibliographic content. Their existing English is retained verbatim; original-language publication titles remain as transcribed bibliographic titles. The output English copies are recorded in CHANGES_EN.tsv and the Part A audit. The older HELD table lists both leaves as absent, but the current task expressly includes them in its page inventory. The current inventory controls, so these two supplied pages are included and removed from the derived absent-page list.

## VI-004 — Map omission for 162-5_scan020

The current page inventory assigns 162-5_scan020 to VI.2, but the older MAP has no executable range covering it. The page is the separately titled list PUBLICATIONS OF DANIEL QUILLEN. Add a single metadata row at position 2.5 in VI.2, between the first carpet witness (2–18) and the manuscript notes (22–31), titled Bibliographie de Daniel Quillen / Bibliography of Daniel Quillen. This assigns the supplied leaf exactly once without moving any existing map row. The explicit current inclusion requirement controls over the historical omission.

## VI-005 — Page-level English credit limits

The value original_english in the earlier EN_COVERAGE table identifies an input file selection and appears on translated French pages such as 19_scan023. It does not establish that Grothendieck wrote that page in English. Use the supplied per-page translator record where available; retain direct own-English attribution only where records/PAGES.tsv states it. Otherwise state that the earlier English is supplied and the individual translator is not recoverable from the attached page-level records. Keep the aggregate prior credit table as input evidence, without inventing assignments. Current changes are credited to GPT-6 Astra Pro (ChatGPT), with reasoning effort not exposed.

## VI-006 — Telegram check at start

The read-only Drive search and listing found PRO_SOURCES/TELEGRAMS but no READERS_VI child folder. No incoming telegram was available. No review or approval was requested. Recheck at each timed checkpoint and before final packaging.

## VI-007 — Source locators

The official Montpellier inventory was fetched solely to verify viewer URL metadata. All 37 cote viewer patterns match https://grothendieck.umontpellier.fr/web/viewer.html?file=../<cote>.pdf; scan identities use #page=<scan>. The fetched HTML hash and use are recorded in work/archive_locator_source.json. No scan was fetched and no reading was rechecked. The fetched source is excluded from returned ZIPs.

## VI-008 — Line alignment outside the English TODO list

Twelve additional supplied pairs differed only in physical line boundaries or terminal blank lines. Exact non-whitespace identity was checked before restoring one English line per French line. The precise split/join and blank-line edits are in CHANGES_EN.tsv and work/english_alignment. No passage was translated again.

## VI-009 — Normalizer fixed point and current command vocabulary

The supplied normalizer stopped after an outer macro rename exposed a nested rule, so a second invocation still changed a file. The driver now repeats the same rules until no change is logged; it raises after 256 unsettled passes. All 7,130 pages passed the immediate second-call identity check. The walker and N10 also recognize the existing two-argument overtyped spelling; both arguments keep their payload while redundant nested math delimiters are removed. The linter recognizes because and dashleftarrow, whose definitions were verified in the loaded AMS packages. Exact program diffs and tests are retained.

## VI-010 — Recovering continuations hidden by comment characters

On 134-2 scans045–049 the supplied text contains a hyphen, percent sign and continuation on one physical line. A percent sign there comments out the rest of the line. The repair removes only that percent sign and the joining whitespace, retaining the typed hyphen and every following word, symbol and mark. This reproduces the token concatenation of the original hyphen-percent-suppressed line boundary. Exposed legacy marks then pass through the same normalizer. Exact inverses are journaled.

## VI-011 — Diagram targets without a written object

134-6_scan058 contains an arrow whose supplied direction reaches an absent cell. The English 19_scan060 contains a downward arrow absent from its French counterpart. Retain the supplied directions and introduce empty target cells, without choosing a different written endpoint. Both questions are recorded in READING_FLAGS.tsv for scan review.

## VI-012 — Contextual word-sign projection

The finite review of 1,048 occurrences classifies 966 lexical expansions and 82 retained signs. Full-form source tokens remain exact. The reading expansion is confined to each reviewed span and keeps its existing uncertainty and alternative boundaries. Eight ambiguous retained occurrences remain flagged. The signed occurrence records, exact contexts, source hashes and application ledger govern this operation; no global equals-sign replacement is authorized.

## VI-013 — Reproducible form order

Each finished form receives its own named copies of the archive and book styles and Lua link code. A later form's local typesetting repair therefore leaves the earlier finished master's style dependencies intact. Each book must independently pass its compiled-source, PDF, log, scale, fill and actual-image review gates before the next form begins.

## VI-014 — First timed checkpoint and telegrams

The first checkpoint falls 45 minutes after the recorded start at 19:57:09 UTC. A read-only listing of PRO_SOURCES/TELEGRAMS again found no READERS_VI folder; no incoming number was consumed. The checkpoint includes the current deliverables and complete work records, with pending work clearly identified, and production continues immediately. No Drive write or approval window is opened.

## VI-015 — Part B completion and literal word signs

The independent Part B gate at work/PART_B_COMPLETE.json is complete. It replayed 3,096 exact edit records forward and backward, 3,567 line-ending operations, all 7,130 normalizer fixed points, and the complete 148-case before/after matrix. The 148 current after cases reached every expected page and have no missing characters; zero lint errors and exact bilingual physical-line counts remain. The 966 lexical sign wrappers occur on 700 French pages; a separate parser restored their complete full-form source bytes and verified the 82 retained signs outside those wrappers. Standard-test overflows remain Part C work, explicitly recorded rather than waived.

## VI-016 — Finite presentation changes in generated book sources

Part B's page files are the frozen bilingual transcription/translation deliverables. Part C fixes layout in the generated LaTeX source at each affected occurrence, through work/layout/<form>.json. Each entry binds its underlying source SHA-256, one exact unique before/after span, purpose, preservation evidence and verified inverse. Its complete edit event is retained in the book manifest and companion layout journal. Pure wrappers retain the exact complete payload. Spacing, line-break and geometry edits retain words, mathematical tokens, doubt alternatives, deletions, insertions and drawn incidences. This makes form-specific presentation repairs reproducible without disturbing the independently checked page files. Additional finite style instrumentation is journaled separately and frozen in each form's named style. No whole-book scaling is introduced.

## VI-017 — First full-book compile and input provenance

The first French reading attempt produced 1,811 physical pages with both production return codes zero and settled references, 37 overfull boxes above 2pt, and zero missing characters. The strict input gate rejected the attempt because two LuaTeX font-cache files first appeared in the production recorder after the input-discovery capture. No input changed. That attempt remains in work/book_attempts/VI_FR_lecture/baseline01 and is not an accepted baseline. The unchanged rebuild baseline02 captures the warmed font inputs and must pass the same strict gate before baseline review. No visual observation is inferred from successful compilation.

## VI-018 — Explicit local scale floor

The finite scale census retains every literal resizing directive, TikZ transform and explicit ordinary font selection on all 7,130 source files. A compounded scale is evaluated through all containing transforms; a safe outer factor alone does not establish a safe drawing. Ordinary printer text and diagram labels explicitly reduced below 70 percent are enlarged with their coordinate geometry or placed on a larger local sheet. Automatic mathematical superscript/subscript sizing is preserved. Unknown runtime factors remain open until tied to the exact final scale ledger; the generated master and style are also scanned for added transforms. Full payload and all drawing incidences remain, with exact finite repairs and actual rendered review.

## VI-019 — Interrupted builds and bounded compilation process

Attempts baseline02 through baseline05 of the French reading form ended with signal9 in a production pass and no reported TeX error at the interruption point. Baseline03 had stable complete recorded inputs and one complete production pass, followed by an interrupted second pass; it remains unaccepted. Its partial second output is not presented as a completed PDF. Baseline01's complete original PDF remains unchanged. All attempts and their actual pass logs, return codes and input manifests are retained.

The observed host had limited available memory. To reduce this task's footprint, only this task's completed standard matrices and static work directories were moved from RAM storage to disk; exact file hashes were checked before replacement of each old path by a preserved alias. Earlier checkpoint ZIPs were untouched. A no-ink style insertion schedules standard Lua garbage collection and logs the final Lua memory count, without accessing the page box or changing source tokens, glyphs, paths, dimensions or link attributes. A complete raw page-geometry/glyph/path/link comparison against the original complete PDF is required for the resulting baseline.

A process sampler records actual resident sizes and available memory. Baseline05's sampled combined resident peak was317,943,808bytes and minimum sampled available memory1,071,529,984bytes; these observations do not establish the cause of signal9. The next builder replaces its generation process with a fresh compilation worker, releasing the complete generation inventory before starting TeX. The unchanged strict compiler, actual input capture, production-pass checks and reference-convergence checks remain in force.

## VI-020 — Accepted first baseline and exact backmatter locators

Baseline08 finished two actual zero-return production passes with settled references and stable complete recorded inputs. Its immutable first-success receipt binds the1811-page PDF and every associated compiler/style/mark artifact. The memory-only style insertion has zero differences in an all-page raw-presentation comparison against the earlier complete diagnostic baseline01. The first-form baseline therefore uses08.

One47.55733pt overflow belongs to the generated credits rather than a manuscript scan. The audit adapter now locates every canonical back-heading interval using the complete real level-one outline suffix, exact printed bold headings at their destination coordinates, and the next such heading; the final block ends at the actual PDF end. No ambiguous heading is accepted, and an unmapped overflow retains the original all-page fallback. The credits interval is physically1810–1811. The unchanged inherited audit remains the measurement engine.

## VI-021 — Empty chosen uncertainty and long credit filename

Two original uncertainty arguments select the empty group:157-5_scan088 line19 and157-5_scan332 line5. The baseline prints no chosen glyph but creates a zero-content uncertainty link, contrary to the exact expected-mark ledger. A finite generated-page wrapper leaves the complete original macro byte-for-byte in the full branch and an empty reading branch; the inverse removes only the form switch. All source pages stay unchanged.

The generated edition2_written credit line contains an unbreakable filename. Add discretionary break opportunities after its slash and underscores, preserving every printed character and attribution. The inherited backmatter is generated first, the unique line is transformed with exact full-region input/output hashes and an inverse journal, and the final gate will independently regenerate the original region and replay that journal.

## VI-022 — finite visual repairs and compact width-required leaves

The255baseline image observations identify54pages with layout defects. Candidate02 improves the complete reader from37to10overfullboxes, but its rotated minipages, title spacer, crowded labels and short wide-page contents leave avoidable blank regions. The purpose is a flowing readable edition while retaining every source token. The selected changes release exact interiors from quarter-turn minipages into upright flow; move labels and route arrows around existing prose; retain arrow incidences and all text; replace only the observed title spacer; reduce local lattice row gaps; and use compact physical leaves for drawings/tables that exceed ordinary page width. These leaves retain object widths, glyph sizes and scales.

The84-source combined probe for136finite page policies completed116pages with zerooverfullboxes above2pt and zero missing characters. Actual root image views confirm the297×80mm printer leaf,297×70mm and297×60mm chain leaves,297×130mm printer artwork, and the two118/005 lattices. Their strict full-book flow, final scales and final image observations remain required. A one-pass remembered-picture rule in109/027 has an off-sheet coordinate and is tracked for the settled full build; no one-pass coordinate acceptance is claimed. All exact spans, source hashes and inverse maps are in the policy and generated-master journals. No normalized source page or reading changed.

## VI-023 — ordinary prose inside small mathematical stack containers

The corrected font-scope inventory selected35standalone text-bearing stack containers across11sources. Actual PDF measurements confirmed31ordinary-prose containers requiring enlargement, two already at8TeXpoints, and two cancelled in the reading form. Exact grouped gathered containers replace only the31active prose-layout containers. Mathematical indices and the notation-only epsilon/bullet stacks remain exact. Two measured8point labels in157-1/137 remain unchanged, as do the two reading-inactive containers. Every payload, source mark and arrow incidence is retained, with complete inverse journals. The12-page combined actual-view ledger, superseding135/245 clearance probes, and source-font measurements are under work/layout_preflight/late_157_3_4 and work/reader_diagnostics.

## VI-024 — reading-only empty tail and contents packing

The completed151-policy path follows an actual blank wide leaf after157-1/242 and two residual contents entries on a separate page. The exact cancelled letterhead/pen-trial tail is wrapped in ArchiveFullBlock; its complete bytes remain in the full branch, while its empty reading paragraphs disappear. A two-source actual probe shows242followed directly by243, with no intervening blank leaf. Contents leading is88percent within the inherited contents group, at the unchanged9point font size. The complete actual contents seed produces three front pages including the title, zerooverflows and zero missing characters; both contents pages were actually viewed. An initial diagnostic without the inherited auxiliary final-page count used the short-book folio box; its failed output is retained, and the corrected probe binds the actual complete auxiliary seed.

## VI-025 — exact evidence preservation under workspace capacity limits

Completed standard-test artifacts were losslessly archived after full per-file SHA256 and byte-count readback. Source pages, accepted stage receipts, baseline inputs and all saved checkpoints remain unchanged. The packager expands selected archived evidence at its original work paths and reapplies the same unchanged-source exclusion; no compressed evidence archive or earlier checkpoint ZIP is nested in a delivered ZIP. The index identifies every byte sequence. The first compression cache exhausted the remaining disk space before any original evidence was removed; that incomplete cache was hashed, recorded and discarded, then the verified archive was created on available storage. Existing checkpoint names, bytes, logical links and persistent identities are preserved.

## VI-026 — final image findings and exact reuse of prior actual views

The 151-policy French reading candidate has 1,811 physical pages, all 3,565 source identities in map order, zero missing characters, no box above 2pt, eleven measured sparse pages, and no physical-boundary flags. Actual review of its 285-page plan nevertheless finds additional arrow/label intersections, a source foliation/scan-marker collision, and table-rule intersections. These remain open; a clean compiler log does not supply the missing visual evidence. Each reviewer finishes the entire assigned shard, then prepares finite geometry changes with the same endpoints, labels and reading payload. The exact candidate and all observations remain preserved.

A local repair may leave some already-viewed pages byte-identical. The options are to view those identical images again or prove identity and retain the original view record. The selected procedure requires equality of the complete PNG bytes at the same rendering settings and of the exact parsed page geometry, raw glyph/style/position values, paths/clips, images/masks, links and annotations, with no coordinate rounding, Unicode change or tolerance. The original current observation must pass and retain its actual artifact, tool reference and original timestamp. Open findings and changed pages require fresh actual views. A separate identity receipt records the mapping; the program creates no actual-observation rows and reports fresh views and identical retained views separately. The current plan, original plan, immutable PDF paths, source-to-page maps, original ledgers and checker implementations are bound by hash and rechecked at completion. Independent code review and negative checks precede use. No identity receipt or completed first form is claimed at the time this decision is first recorded.

## VI-027 — fourth checkpoint save and runtime reset

The fourth timed archive was created at the scheduled boundary and fully verified: 660,772,150 bytes, SHA-256 33279549ddb8dbd6df0dcb4fd184200082d08ce45f8dfc3acaf8577ec14639ea. Its single-file save returned a failure without a successful receipt. The original write was not repeated; subsequent metadata lookups returned no checkpoint04 item. During transport preparation the execution service disconnected. When it returned, the task RAM directories were empty and the disk files remained. The observed sequence does not establish a cause.

The current source pages,151 page policies, style/back policies, scripts and audits survived on disk. The exact saved checkpoint03 supplied893 missing historical files, with per-file hash checks, while8,555 surviving newer files were preserved. All7,130 current source pages remain. The151-policy master was regenerated and its SHA-256 equals the lost master exactly. The original baseline08 PDF and its actual baseline review images/ledgers are restored. Later temporary PDFs and final04 image ledgers require fresh builds and actual reviews; reconstructed historical notes do not count as new observations or identity transfers. No completed form existed before the reset.

To finish the same fourth scheduled checkpoint without repeating its uncertain original write, create an updated archive from the recovered exact state and deliver it through uniquely named ordered transport parts plus a byte-count/SHA-256 reassembly record. This remains one logical ZIP and one checkpoint number. Earlier saved checkpoints keep their names, bytes and identities. The next scheduled checkpoint remains23:42:09.606196UTC. The final package records both the initial failure and the completed transport.


## VI028 — Finite final geometry and scan-index spacing

The 25 locally compiled and actually viewed page-policy additions were integrated after exact forward and inverse replay of all 176 policies on 97 source pages. The exact previous 151-policy file is preserved with its SHA-256 in publication05_staging/ACTIVE_151.json. Each diagram edit records its unchanged printed payload, endpoint identities and finite placement/route substitution; the 107/023 and 107/024 internal-node renamings record exact identifier bijections. The scan-index policy preserves all 3,565 ordered row payloads and link targets, wraps each row for consistent justification, and changes only the index column gap. Local probes remain local evidence. The freshly compiled complete reader must pass the complete audit and fresh actual page review before acceptance. MERGE176.json binds all inputs and exact inverse checks.


## VI029 — Measured reserve for the six enlarged manuscript enclosures

The actual publication05 page152 exposes a consequence of retaining the required 70-percent drawing floor: the six original zero-width enclosure overlays still reserve only their formula widths. The first frame crosses the following text, the third crosses the following expression, and the last extends beyond the ordinary body reserve. A first isolated2em gap corrected the first collision but did not address the remaining containers; that proposal remains inactive.

The six finite replacements retain each complete formula/text payload and each already-scaled drawing byte-for-byte, evaluated once. Each container reserves the larger of its measured drawing width and its previous formula-plus-padding width. The five display formulas share their frames’ vertical centers. The marginal trivial annotation keeps its original vertical placement. The paired full-source probes each compile twice with zero overflows above2pt and zero missing characters; both full pages were actually viewed. All872 printed glyphs retain exact Unicode, font glyph IDs and complete styles, with131 explicitly recorded position changes. All18 links retain their identities and destinations. The unchanged ARCH16 dotted-leader command emits three segments at its old horizontal phase and two at the new phase; that exact marked group is recorded as a3-to2 primitive correspondence, without asserting a segment bijection. Every original enclosure drawing payload and scale remains exact. The source and generated-text container inverses are recorded in enclosure_reserve_01; acceptance still requires the complete rebuilt book.


## VI030 — Measured enclosures for recurring textcircled payloads

Actual publication05 views of Hot1,3bis and the compound mathematical labels on157-1/243 show the fixed-size font circle crossing multi-character payloads. The frozen style fragment measures the current native empty-circle advance and its actual glyph height/depth. Arguments fitting the stated measured interior keep the original circle command. Wider or taller arguments are evaluated once into a box and receive a vector capsule around that exact box, with no payload scaling. The exact fragment is appended after the generated edition-book style’s definitions, preserving the tested dependency order.

Paired reading/full controls and the three complete affected source blocks compiled twice per variant: six pages each, zero overflows above2pt, zero missing characters and zero measured off-sheet ink. All six resulting pages were actually viewed. The147 ordered argument calls and single evaluation per call match. All3050 ordered payload glyph/font/size entries,33 link destinations and27 source-mark ledger rows correspond exactly. The98 original enclosures map to28 retained native circle glyphs and70 vector capsules. Six extracted arrow-path widths on source243 change by the explicitly listed amounts, at most0.001403PDFpt, as their endpoint geometry changes; the complete source drawing payload and path-command order remain unchanged. No unrecorded geometric identity is asserted. Full evidence is in textcircled_proposal03/READY.json and its bound correspondence files.

The merged active policy contains193 page rows across104 sources, four style rows and two backmatter rows. MERGE193.json preserves the preceding176-row and three-style files exactly and binds133 checked evidence files. The new complete build remains unaccepted until its own log, scale, bounds, fill and actual-page checks finish.

## CLEAN-R-001. Which French reading master to resume

The retained edition/books master has the checkpoint hash for publication 05. The legacy typesetting report records a later publication 06, whose inputs the checkpoint package manifest identifies separately. Use the retained local repair programs to reconstruct the publication 06 master and edition-book style. Require their recorded SHA-256 values to match before compiling. The restored master contains the 3,565 source leaves in map order. The publication 06 review had open collisions, which require the rebuilt PDF.

## CLEAN-R-002. Authorial English preserved for later verification

On cote 134-3 scan 011, the source is a typescript in English. The inherited English changes a second use of the French loanword “étourderie” to “careless mistake”. The first occurrence remains in French in both files. The relevant lines are in verification/english/author_english_case.tsv. Record the discrepancy for Part C and confirm source language and attribution during the specified review.

## CLEAN-R-003. Public archive witnesses and the unavailable grayscale files

The University of Montpellier serves all 37 cote PDFs at the archive viewer addresses in the supplied master. Their catalogued lengths and linked scan numbers cover every leaf in the book. Native JPEGs extracted from cote 103, scans 2 and 3 have different hashes from the requested grayscale images. The manifest identifies those missing derivatives exactly. Keep official source bytes, derivatives and any future uploaded bytes separately identified. No reading has been certified from this availability check.

A numerical comparison used only image patterns. On cote 162-5 the supplied example 03_3.jpg matched the embedded image from physical page 46 with normalized correlation 0.804. The two neighboring pages scored 0.405 and 0.406 or lower. Example 02_3.jpg did not yield a distinct match in this test. The stored comparison records the PDF, native image and example hashes, method and coordinates. The source PDF at https://grothendieck.umontpellier.fr/162-5.pdf has SHA-256 55d9fd895577f8fa32cd8eeef13747b02189b7a3c10ae0e764d10484452a8f88. Pages 45–47 were used for image registration only.

## CLEAN-R-004. Marginal insertion at the Poincaré passage

In the French reading PDF, physical page 148, a curved handwritten mark after the closing parenthesis in “degré zéro)” runs across “la” in “la dualité de Poincaré”. In the generated text for cote 162-5, scan 015, give the existing drawing its natural width with an mbox. A two-pass comparison of the same source leaf shows the curved mark in its own space and the article fully legible. Every stroke, font and word is retained. verification/FR_lecture/poincare_annotation holds the detailed views and build logs. The new full-book output must be inspected after integration.

## CLEAN-VI-004. Four unreceived grayscale archives and public equivalents

The image inventory in the attached manifest names 3,565 grayscale JPEGs. The attached master points each of them to a physical PDF page in the Montpellier viewer. This continuation acquired the 37 PDF files from those URLs and verified their lengths and page counts against the archived file metadata. Addresses, complete file hashes and sizes are in verification/source_inputs/official_pdf_downloads.tsv. The 103/2 and 103/3 embedded original image streams have different hashes from the expected grayscale derivatives. For manuscript work, use the attached grayscale image if available and checksum-verified. Otherwise use the native full-resolution Montpellier witness for that cote and physical scan, confirming the actual neighboring words, page content and marks before making any reading decision. Record which witness was used. A PDF metadata check or a programmatic image comparison alone establishes no manuscript reading.

## CLEAN-VI-005. Repair of inherited printed layout

Keep a manuscript reading fixed during Part R. Where the typesetting hides a live character, places an arrow label on top of another word or enlarges a small diagram across the entire column, change the local container or the separation between objects. Where a group of paragraphs is entirely cancelled, preserve it literally in full mode and keep its empty paragraph breaks out of reading mode. The focused probes for cote 109, the Poincaré annotation, the contents list, the gray region labels, the eight enlarged diagrams and the four further cancelled runs record the applicable languages, modes and preserved matter.

## CLEAN-VI-006. Existing English prose in the Pursuing Stacks typescript

Part R incorporates the earlier instruction to preserve the author's own English. An English-only departure from a passage that the current text of record unambiguously gives as his own English can therefore be corrected now on the alignment evidence. Enter each such change in the continuing English ledger. A genuinely French editorial or marginal addition still needs translation. Any question that requires a new reading of the scan belongs to Parts A or B.

CLEAN-R-002 was settled during the author-English check under CLEAN-VI-006. The second “étourderie” on 134-3/11 has been restored in the English file. Both readings in this check came from the supplied aligned transcriptions. The author's French manuscript reading was unchanged. See the 134-3_scan011 entry in verification/english/AUTHORED_ENGLISH_CORRECTION_JOURNAL.json and its line-specific check event.

## Inherited READERS flag count (CLEAN_BOOK_VI.READERS_FLAGS.COUNT)

The instruction calls for 33 inherited flags. The supplied flag table contains 32 distinct data records and a header. Its SHA-256 matches the upload manifest, the historical checkpoint manifest and the copied outgoing ledger. Three component tables reproduce RF1–RF18 byte for byte, and the historical consolidation script supplied RF31 and RF32 explicitly. The other two source components survive as digests. Every supplied data record will have its own RF1 through RF32 decision after tier 3. A documented, newly supplied missing row may enter as RF33. The missing locator, mark and context would establish that additional task. The count and constituent digests are in verification/source_inputs/READERS_FLAG_COUNT.json.

## CLEAN-VI-007. Page-level claims without a line or mark

All 488 tier-1 records have empty mark and context fields. Of these, 480 give zero as the line. For a claim that does not identify its physical position without disclosing the disputed reading, an independent locator may consult the supplied claim and locate the passage. The person who adjudicates it first receives only the scan identifier and an uncaptioned original photograph or crop. That reader records the visible ink before opening the claim. The locator and reader identities and the crop fingerprint are recorded. Where a mark is specified unambiguously within its context, the adjoining text can be read with the mark omitted. This resolves the tension between finding the correct sentence on a page and describing its ink independently.

## CLEAN-VI-008. Subsequent print geometry

The accepted older French reading proof already contains several local diagram repairs which did not carry to the French full and English books. PDF overflow counters do not detect two captions printed on top of each other. Inspect the previous physical crops and the finite difference table of the 104 known historical layout repairs. Apply only the verified correction to each affected form, inspect the new native proof, and reissue all dependent books in the original order. Retain the receipt of each older edition as evidence identifying that PDF.

## CLEAN-VI-009. Checkpoint 04 storage

Checkpoint 04 reached the size limit of the available personal storage. A second, fully compared ZIP was 27,952,273 bytes smaller, and its save also failed. The Space file writer accepts up to 10 MiB. The current Drive setting does not guarantee the review-free write requested for this book. The whole checkpoint is linked in the conversation. Its measured size, checksum and save errors are in verification/continuation/checkpoint04_delivery.json. The original earlier durable checkpoints retain their original files and names.

## CLEAN-VI-010. Telegram 001 and the four missing source archives

The environment reported “The following user attachments could not be made available in the workspace.” Each of CLEAN_BOOK_VI_part02.zip, CLEAN_BOOK_VI_part03.zip, CLEAN_BOOK_VI_part04.zip and CLEAN_BOOK_VI_part05.zip had status “unavailable”. The received files were CLEAN_BOOK_VI_part01.zip (38,062,262 bytes) and PROMPT(20261205-105815).md (21,797 bytes).

The genuine CLEAN_BOOK_VI_in_001.md supplied PRO_SOURCES/ARCHIVE/33_CLEAN_BOOK_VI/ as the alternate source. The read-only listing contained the following files.

| Source | Bytes |
|---|---:|
| CLEAN_BOOK_VI_part01.zip | 38,062,262 |
| CLEAN_BOOK_VI_part02.zip | 471,768,201 |
| CLEAN_BOOK_VI_part03.zip | 471,691,378 |
| CLEAN_BOOK_VI_part04.zip | 471,996,598 |
| CLEAN_BOOK_VI_part05.zip | 459,929,107 |
| PROMPT.md | 21,797 |

Each source Drive file and its exact address is identified in verification/source_inputs/telegram_001_drive_sources.tsv. Reads for all four missing archives were initiated at the checkpoint. As an independent witness, the message specifies the largest embedded photograph on the correct Montpellier PDF page, converted to L, autocontrasted with cutoff 1 and written at native dimensions as a quality-85 JPEG. A recreated image may be used only after both its bytes and its SHA-256 agree with the manifest.

The Drive connector returned HTTP 413 for all four ZIP reads. Its exact message was “HTTP error prior to action invocation. HTTPException: 413: File too large to download: [file size] bytes exceeds the 268435456-byte limit.” The full messages and Drive-provided container hashes are in verification/source_inputs/telegram_001_source_metadata.json. Parts 02, 03, 04 and 05 contain only manuscript JPEGs (717, 844, 1,019 and 985). We are taking their individual contents from the University PDFs using the sender’s byte-exact recipe. The two successfully received files matched the size and SHA-256 of their Drive originals.

All 12,949 unique manifest members have been reconciled. 9,384 were checked directly against the ZIP that arrived. All 3,565 remaining members are individual JPEGs generated from the 37 university PDFs, each matching the exact expected byte count and SHA-256. Their total is 1,874,904,208 bytes. Verification is in verification/source_inputs/ALL_SUPPLIED_MEMBER_IDENTITIES.json. The review scripts recreate a needed scan from its recorded native source and verify its identity before displaying it.

## CLEAN-VI-011. Checkpoint 05 delivery

The complete ZIP reached 473,246,649 bytes. A fresh streaming read after the packaging process ended verified all 14,665 stored members and resolved the complete restoration inventory. Its SHA-256 is 8258b9143e4846ab4b26f7d11e7d56f28ed4e4ba269b5566e2ae9528ce4525d7. The permanent save exceeded the available storage by 380,229,258 bytes. The download link was supplied immediately. Prior checkpoints retain their original names and the last verified permanent save is checkpoint 03.

## Printer listing on 107/15

The full editions show the author’s inserted IBMUPDATE label with angle brackets. Its closing angle crosses the 00090/00100 number column on French full sheet 814 and English full sheet 816. Moving the label 12 TeX points to the left preserves the listing, the arrows and the surrounding text. Comparison of both pairs of corrected proofs measured 5.78 PDF points of clearance. The French reading and English reading sheets have a clear gap in their original setting. The four views and their whole-book identities are in verification/reader_handoff/107_15_printer_label/. The four revised forms will be checked in the edition’s original order before the manuscript reading begins.
