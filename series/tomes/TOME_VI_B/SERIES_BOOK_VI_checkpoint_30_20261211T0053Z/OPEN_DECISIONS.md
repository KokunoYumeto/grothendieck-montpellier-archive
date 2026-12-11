# Decisions and unresolved dependencies

## OD-001 — unavailable attachments

The environment notice says: “The following user attachments could not be made available in the workspace. Do not claim to have read or used them.” It gives status `unavailable` for `CONNES_F1_CORPUS_TEXT(4).zip`, `TOME_VI_A.zip`, and `TOME_VI_B.zip`. The other seven supplied files are accessible. The missing archives were located by read-only search in the exact Drive folder specified in the prompt, `PRO_SOURCES/00_Hexagon_series/14_SERIES_BOOK_VI_20261209/`. They will be credited as recovered Drive inputs after verification, not as initially accessible attachments.

## OD-002 — full workspace filesystem

The initial attempt to retrieve the three ZIPs failed with `OSError: [Errno 28] No space left on device`. Inspection found the workspace volume full but a separate temporary filesystem with sufficient capacity. Only this run's partial downloads were moved, and the downloads were restarted in that independent filesystem. No unrelated files were deleted. A symlink preserves paths for the agents. Persistent checkpoint saving remains required.

## OD-003 — ordering

The archive for Tome A may be retrieved and hashed as an opaque ZIP but will not be unpacked or read until Tome B satisfies the completion gate, or the prescribed progress review stops work on it. Supplementary filenames were inventoried without reading Tome A's mathematical contents.

## OD-004 — conflicting counts and copied tome identifiers

The generic prompt paragraphs contain counts and identifiers from another tome (942 integration rows; 1 gap; `TOME_III_B` in a library-links example). The explicit Book VI Tome B scope and the actual source indexes govern: expected 4,623 entries, 730 integration rows, 20 open records, and key `TOME_VI_B`. Actual counts will be recorded after parsing. No count is asserted merely because the prompt says it.

## OD-005 — announced external arithmetic results

The 7 December statements are external inputs stipulated by the task, with their exact scope retained. The attached Lean declarations contain proof placeholders; they do not themselves certify the external mathematical theorems. Any use must distinguish the supplied statement from an independently checked proof. No mathematical construction follows from a statement merely because it would be useful to that construction. Derived implications require their own proofs. Provenance claims remain subject to inspection.

## OD-006 — telegrams

The designated Drive telegram folder was located and listed at the start of the run. It contained no files. No incoming numbered message has been received.

## Update at checkpoint 01 — 2026-12-10T01:35:50.594587+00:00

OD-001 is resolved: the three missing inputs were recovered from the specified source folder, sizes and hashes in `records/work_in_progress/recovered_receipts.json`. The B/A hashes match the manifest; Connes is absent from that older manifest. The attached 112,911-byte prompt governs over the older manifest prompt entry. OD-002 is operationally resolved by the separate temporary filesystem; only this task's data were relocated. OD-004 is resolved by the actual census: 4,623 indexed entries, 730 integration rows and 20 open records. OD-006 remains no incoming messages at the pre-checkpoint listing.

## OD-007 — compiler runtime

The installed LuaLaTeX lacked a working format and some dependencies. A private runtime was completed with official distribution packages, fonts and the unchanged public `archive_links.lua`. No supplied style or tool was modified. Third-party runtime bytes are excluded from the checkpoint. Reproduction instructions and build logs are retained.

## OD-008 — pending means pending

The completion check correctly fails because 4,674 inventory rows still lack final statement-level decisions and the library-link ledger is not yet assembled. These cells have not been filled with invented verdicts to pass a gate. The chapter-level gate review is conditional; the full volume is explicitly incomplete.

## OD-009 — required links and the supplied checker

The required results-library links contain the domain string kokunoyumeto.github.io. The supplied checker also flags the case-insensitive author-handle string in any CC0 source line, even when it occurs only in a required hyperlink destination. The links are retained exactly as required; neither the checker nor its results are altered to conceal this potential false positive. A rendered link does not name a transcription source. The next checker output will record the actual diagnostic.

## OD-010 — page-level model attribution

The selected source page files do not establish their individual transcription and translation model/effort/date. Prompt-level editorial and inherited research credits are recorded at their actual scope. A page-level attribution is not invented. This attribution gap remains visible in the making-of section.

## OD-011 — physical-line mismatch in the paired source editions

The supplied fill_his.py states that French and English lines match one for one. The two selected pages disprove this assumption, because multiline diagrams and marginal notes have different physical line counts. We retain the required extractor and add an explicit, auditable alignment step to our own build driver. Each exact English range is read from the matching supplied page; no original input or supplied script is modified. The source-facing line numbers in HIS_PASSAGES.tsv continue to designate French lines, and HIS_ALIGNMENTS.tsv gives both ranges.

## OD-012 — literal composite inventory entries — 2026-12-10T03:16:05.494646+00:00

An inherited entry may be proved by several separately printed results. Its statement field contains the exact printed bodies joined by a blank line; it contains neither paraphrase nor internal notes. The primary printed_label remains one actual TeX label, as the supplied checker requires. The additional printed_components field records every actual label composing that literal body. A scripted equality check now verifies all these entries against the authored text. This avoids repeating the same theorems in Chapters1 and2 just to create another wrapper label. The earlier B11 wrapper remains a valid complete corollary. No mathematical status, scope, proof or chapter admission changes through this mapping.

## OD-013 — extended-power convention (2026-12-10T03:31:15.766260+00:00)

The inherited C1 says “extended powers” without an index bound. Standard
positive reduced powers preserve the connected lower class; the zeroth
power is S0 and cannot. The printed proposition states both conclusions,
and the inventory records a two-branch decision rather than silently
treating the unqualified phrase as including or excluding zero. All other
C1 clauses are proved at their stated scopes. This does not affect the
independent complete C3 decision.


## Recovery after interruption — 2026-12-10T07:46:19.203932+00:00

# Recovered work after the temporary-filesystem loss

Recorded at 2026-12-10T07:46:19.203932+00:00. This is the consolidated recovery index required by the prompt.

The complete immutable checkpoint07 was rematerialized and verified by its SHA256. Its central manuscript, records and both PDFs were extracted exactly. An attempted extraction onto the full workspace volume failed; it was repeated successfully on the separate temporary filesystem. No unrelated project was deleted or modified.

The editorial agent recovered 65 surviving files byte-for-byte, reconstructed the complete Hopf argument and its distinct-review record, and recorded the lost I15/I16 notes. The free-fibre agent recovered 16 surviving files byte-for-byte and reconstructed its additional Hopf proofs, finite-probe observations and a fresh arithmetic check of the thirteen-term cycle. The supplementary agent recovered 102 surviving files byte-for-byte, wrote the connected-cover and nullity work in progress, and reconstructed the A345/A346 revisions from author version one and the remembered root corrections. Reconstructed revisions carry new hashes, not the hashes of lost files.

All source directories and per-file hashes are in SURVIVING_WORK_COPY_MANIFEST.json and the agents' own manifests. The native continuity document is saved both as its raw structured response and with its text-run line breaks preserved. ROOT_SESSION_SNAPSHOT.json is an additional conversation-state capture, not a replacement for the manuscript or for that document.

The 137-statement pre-outage central integration and its 159/160-page PDFs were lost. Their historical hashes are evidence of former builds only. This checkpoint carries the exact admitted 128-statement, 140/141-page checkpoint07 PDFs plus the complete recovered authored work. The nine numbered additions and ten original adjudications must be re-integrated and checked against their sources before the reconstructed PDFs are admitted.

The three obstruction arguments, Hopf class, finite probes and new connected-cover arguments remain work in progress. None settles the primary existence question. The current manuscripts and inventories are explicitly incomplete. Reconstructing them does not count as new mathematical movement.

The recovered original source directory is not yet rematerialized. Generated checkpoint07 was recovered from Library, not confused with an initially available attachment. The Tome A filename-list incident is recorded in records/recovery_20261210/TOME_A_FILENAME_INCIDENT_RECONSTRUCTED.json.

## Strict bifibrations and the Hopf projection — 2026-12-10T09:58:34.567532+00:00

We retain the source mapping of results library \(616.1\) because it is specified by the mapping, but its current page is a withdrawal and we do not rely on it. For the manuscript question we use VIc-C022 and the continuation VIc-C023; VIc-C008 does not give this formulation. We cite Sweeney's first version, not the second, for Example 8.2. We separate successful representatives from all pseudo-actions in E:RESIDUE:A.8. The first list is empty by the two lifting obstructions. The second requires its own enumeration and an explicit equivalence convention. The additional numerical work is under separate review. None of these results resolves the independent size question for proper classes. We keep the 24 required reference links visible and report the checker's lexical warning verbatim instead of altering the checker.

## Bounded presentations, finite tests and the least monoid base — 2026-12-10T10:41:40.606314+00:00

E:STRATA:E.7 is entered as the proved negative example actually printed. Its inherited tag refutes universal existence, and the corrected positive assertion is 4.38. E:CATHOT:D.6 remains separate from E:CATHOT:D.4: the countability question requires the new six-arrow test, beyond equivalence of the conditions. This further proof exists in separate review and is not counted in the admissions for 4.34–49. The restriction to finite tests in the statement of 4.48 is essential. The exact-limit argument uses a successor strictly below the limit and not regularity. The endpoint and existence questions of E:RESIDUE:A.8 do not by themselves count all pseudo-actions.

## Integral words, countability and free tests — 2026-12-10T11:32:10.497257+00:00

The question left in the preceding note at E:CATHOT:D.6 now has a negative answer, with exact minimum six. E:FINMON:prop:E-R10-audit and E:FINMON:E4 require the former OWN_RESULTS numbering. The exact R3 list for E:S2COUNT:TASK.A1 is still missing. For E:SA32:A-SA32-100262 the negated assertion is the manuscript's proposed conservativity. The negative conclusion in the project account is correct; the present nonfullness proof treats the separate question. The two uncertain readings on ms. 52 remain flagged. The relevant discussions in the longer entries 523 and V.10 do not settle their other parts.

## Second loss of the workspace — 10 December 2026

The environment returned without the working tree at about 12:46 UTC. The last confirmed full archive was 13, restored from the user's Drive; the hash was exactly 914d7453c9c52e690f503a5d5e5d27be9cd512c55969070bf029bd57be6ea578 and all 3,258 members passed CRC. The CP14 ZIP prepared at 12:24 UTC had not been confirmed saved: its Drive writes returned internal errors and the other destination refused it for quota. Its outgoing text survived. A fresh check found no CP14 ZIP on Drive. The two PDFs previously built after it were lost. The CP13 PDFs are authoritative until recompilation. We compare the recovered decisions with the originals before returning them to the live inventory; records/PROGRESS_REVIEW_10_ROW_STATES.tsv describes the last historical state, not the status of restoration. The Drive mirror of the prompt is 112,911 bytes, unlike the older size 112,297 in MANIFEST.tsv. We used the 112,911-byte text corresponding to the original upload. Tome B source ZIP agrees exactly with its manifest. The last telegram list was empty at about 12:54 UTC.

## Relations among representatives — 2026-12-10T13:07:59.886053+00:00

Manuscript p. 40 of Chapter V has a rightward arrow for the right adjoint. Both sides of the equation on this page and the adjunction on p. 37 determine its type. See READING_FLAGS.tsv. The English and French record of scan 044 lines 4–8 retains its uncertainty marks in the reader. Scan 048 failed twice with HTTP 503; rely on the supplied texts for that page, with no claim of a fresh visual confirmation. The initial link collection ran during a partial write of the auxiliary file and refused to replace the link ledger. Rerunning on its complete third pass gave 63 rows, 58 distinct PDF destinations in each edition.

## Retractions and length, Chapter IV, section 4.25 — 2026-12-10T13:08:11.059099+00:00

Historical labels D.U1 and D.U2 say open at the time they were proposed. Their actual alternatives are now decided at 4.92, 4.93 and 4.107. Carry the question history but use the mathematical verdict at the checked scope. In the two editions the quotation about selecting a retraction appears in the reader edition alone. In the clean edition we identify the manuscript by cote and page. Keep the prescribed result links. The unmodified checker reports those 57 distinct destinations because of the hostname; preserve the diagnostics rather than changing the checker.

## Second loss, 10 December 2026 (checkpoint 15)

Restored the verified thirteenth archive, the outgoing note for 14 and the input digests; the fourteenth archive itself was unavailable. The files listed in records/checkpoint15/RESTORED_FILES.json are the recovered author packets at packaging. See the run-level RECOVERED_FROM_AGENTS.md and the local first-person receipts. All original decisions and labels from review 10 have been checked. The two rebuilt PDFs, revised registers, and reconstruction of review 10 are new artefacts. The intervening PDFs and some comparative prose and supplemental proofs could not be restored byte for byte. Independent calculations under review and the still incomplete coslice recovery confer no additional decisions. Continue the same comparisons without counting repeated work as progress.


## 10 December 2026 · §§3.16, 4.25 and 4.27 · 2026-12-10T13:45:18.486998+00:00

E:DER_LOCALIZERS:B1 stays open in general. The sieve and small presentation theorems in §3.16 give new sufficient conditions. Failure of a small bound on binary operations is not a counterexample to the lifting statement. A further extension in the branching file is undergoing independent review. The restored coslice and length packets were checked against their own signed-off identifiers and source loci; freeze digests are local checks, not timestamp certificates. The old recovery groupings of rigid results have been superseded by the precise 4.25 comparison. Page readings VII and IX are flagged on the evidence of the individual scan review. Texts and proof comparisons not yet integrated give no index decisions.


## §§4.28–29 · 10 December 2026 · 2026-12-10T14:36:17.482614+00:00

No new open docket inferred from historical E.26 and E.27. Both have affirmative prior answers. E:DER_LOCALIZERS:B1 remains open for a general class. The ideas involving definability and unbounded right maps have not passed the proof gates. Results on the actual path comparisons do not settle a general colimit-shape criterion or every statement on restricted ladders. The 107 rows in independent_paths_match/hold.tsv record overlap only. See the holds for the missing clause in each. The prescribed results URLs still collide with the literal GitHub test in the supplied checker. The checker is not changed.


## §§3.17–19 and 4.30–31 · 10 December 2026 · 2026-12-10T15:20:01.985921+00:00

The latest working records of independent workers are preserved as separate research drafts in records. They are not counted as new decisions until the chapter, provenance, source comparison and proof checks have been integrated. The seven outstanding checker findings use the original checker and the original mandatory result links. No rule is removed to make them disappear.


## §§2.13, 4.32–33 and consequences · 10 December 2026 · 2026-12-10T16:06:13.931816+00:00

Archival order incident. For the Tome B claim E:PATHS:A.8 a worker followed the source pointer in B integration line 285 and prematurely opened the Tome A archive three times read-only, checking names, an excerpt and index coordinates. Full scope and chronology: records/independent_cat_colimit/POST_FREEZE_SCOPE.md. The temporary extraction was removed and the worker stopped the access. No A edits, book work or admissions. Root only read the supplied B integration. The independent first working proof was frozen before that access. B provenance, citations and result links use B materials and the human sources. No separate A numbering is used. The order instruction remains active.


## Finite models and strict diagrams, 10 December 2026

E:CATHOT:G.17 remains open in the generality stated in the last paragraph of Chapter 6. The 49-arrow threshold and the obstruction to K(Z,2) were already in the later supplied material. The two obstructions in 6.25 and 6.26 are not the missing classification. Historical counts have been recalculated under telegram 001 in records/finite20/INDEX_COUNTS.json. Clean action, survivor flag, integration action and present mathematical status are four different fields.

The reader collar_methods reports two blocked attempts to consult sources, detailed in records/independent_ind_strict/VERIFICATION.md. The strict proofs and independent direct corollary are held separately for evaluation; the latter has no original-proof comparison. See also records/independent_cat_colimit/POST_FREEZE_SCOPE.md. Work continues on B.

## Two catalogues and the common library address, 10 December

The integration's label is the id in STACKS_INTEGRATION.jsonl (as specified in the package description). A short as_tag in LIBRARY.tsv is not this field, and it is not by itself a Stacks Project citation; for example the human project's 052R is algebra-lemma-blowup-domain. We print the 96 matched full integration labels beside their results and preserve the short library tags in INTEGRATION_LINKS.tsv. Eight older tags on the linked entries have no matching integration EID here; do not infer an integration row from the short tag alone. A shared source id addresses the principal result even when the proof has several printed components. Other integration rows still require separate adjudication.

The common library address is a publishing parameter of resultslibrary.sty. Each chapter supplies the number and relative destination; the visible text gives the number. A literal full address in each source occurrence previously produced a complaint about the account name, despite the instruction to include all result links. The unaltered checker and PDF destination audit serve different purposes. Migration retained the 108 annotations in order; 653.23, 653.27, 653.46 and 653.52 were missing before the migration and are now inserted. See records/finite20/links_relative20.json, printed_labels20.json and the PDF audit.

## Integral weights and coefficient tests — 21

2026-12-10T17:37:18.302036+00:00 UTC, GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI, TOME_VI_B.

Neither the new five-loop example nor the additional proofs of the lower bound count as original decisions. B-04513 is not closed by the strict sieve theorem. A separate same-model proof (records/independent_total_n21) and B-00343, DER_FOLLOWUP A.9, supply an infinite candidate in each finite degree at least two. Compare the entire assertion including the finite hypothesis before deciding. Do not transfer a failure for a strict sieve to a totally aspherical slice. Additional work on ordered structures and on products of spheres is held separately until comparison and incorporation.

## Exactness, composition and endpoint products — 22

2026-12-10T18:14:53.946220+00:00 UTC, GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI, TOME_VI_B.

B-04513, previously held in part, is now answered conjunct by conjunct: its crosswalk includes the strict comparison, the general composition criterion, the finite positive case and the separate countable failures. The last endpoint question uses the distinction in 1.140. The missing DER_FOLLOWUP A.9 text requested at checkpoint 21 was recovered and compared with its surrounding A statements at the pinned commit. Two missing EID assignments in the comparison of protected cycles are repaired by exact file and line locators (rows 172 and 177). Row 692 holds the merged survival assertion. A new printed statement is not a new decision if it supports a previously decided row. Only the changed index rows are counted. The two previously open classifications keep their exact qualifications. The other coefficient cases, three finite-model families and editorial chapter passes await individual decisions.

## Weights, fixed points, coefficients and supports — 23

2026-12-10T18:58:37.499005+00:00 UTC, GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI, TOME_VI_B.

One idea, VI-col-predimension, is placed at 1.148 with cote, manuscript locations, attribution and modern qualification. The ordered cyclic classification B-01228 depends on the earlier column calculation and on the actual open subgroups and is printed at 1.210. The earlier placements B-01254 and B-01262 receive supporting material, not new decisions. The indexed negative conclusions are not open problems. B-01267 is a corrected overstatement. The proposed strengthening to compact convex limits is refuted even on the ordered category. For interpretation of identifiers 174, 182 and the other incomplete joins see the comparison records; they are resolved by exact locators. The unrestricted G17 classification and B1 for a proper class of intervals are still unresolved. The raw FINMON materials requested in earlier messages would be useful. The next original decisions must still be made individually.

## Compact limits, ordered graphs and positive truncations — 23

2026-12-10T19:04:29.784939+00:00 UTC, GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI, TOME_VI_B.

All 90 TOTEX2 EIDs have scope decisions, including 89 established statements (some negative) and the corrected C.6. CD:unresolved concerns a settled failure of the implication from totality. Neither the changes of variance nor the corrected page of 134-5 open a separate mathematical problem. The French transcription at 157-3/139 line 40 has a reading flag distinct from the missing prime at line 19. Keep the actual word or glyph for the editors. Earlier G17 and B1 issues continue to stand.


## Correction of the draft-idea census — 2026-12-10T19:12:08.190929+00:00

The working census originally matched only a slash following a cote. D50 shows the failure: 157-2 followed by a space and 342–392. A rescan of all 213 draft records, confirmed by explicit review of the keys and the six cotes in map/TOME_CHAPTERS.tsv, restores D14, D29, D30, D32–58 and D63 to this tome. D14, D29 and D30 are mixed comparisons; only the relevant manuscript part is assigned here. This gives 106 B ideas, 105 undecided at correction; 4,623 separate index rows, 4,729 original obligations altogether. The other 107 draft rows are listed in DRAFT_IDEA_ASSIGNMENTS.tsv. Earlier census and review snapshots are historical and have not been altered. The 31 new rows have no decision and count as zero movement. At review 17 take the union of review 16's original snapshot and records/idea_scope24/ADDITIONAL_BASELINE.tsv, all blank. See CHANGES.tsv, CORRECTION.json and the corrected source-register procedure. The inventory comparison checks every earlier field unchanged.


## Evidence when the worker sessions were interrupted

Only temporary execution state was lost in the interruption near 19:28 UTC. Chapter text, checks, sources, preceding saves and frozen records were still readable. Keep those records including the disclosed corrections, and continue each unfinished section in its existing work folder. No worker who received the draft is described as blind to that draft. No earlier archive was replaced. For the mixed row D30 place the 157-4 comparison here. Retain the other assignment for the appropriate subject.


## Reviews of the coefficient and type arguments

The three indexing discrepancies concerning the source and locator of A.7, A.8 and the prime profile are resolved by the matched proofs and crosswalk in records/averaging24. None changes the two already open questions. Entries at the same manuscript locus can have distinct status, for example the universal assertion B-04165 and its corrected use at B-04175. The new flags about five particular readings of 157-2 remain for the editors. No transcription was changed. The source-based decisions at these loci are in records/independent_reachability23/comparison.tsv.


## Free words and bounded cuts

The last paragraph of POST.tex at sec:col-cuts poses two converses and the full cosieve problem. Let F denote the class of connected nonempty indices for which every canonical comparison from the Grothendieck construction of a free-monoid diagram to its monoid colimit is a weak equivalence, with arbitrary unit-preserving substitutions including erasure.

| Draft question | Status and effect | Proof |
| --- | --- | --- |
| Does membership in F force filteredness? | False. Integral exactness suffices for membership, so increasing injections pass the test even though the two point maps cannot be equalized. This settles the converse to filtered sufficiency negatively. | thm:cuts24-comma and ex:cuts24-words |
| Does totality force membership in F? | Open for arbitrary word substitutions. The answer is positive for indices with exact integral colimits, and for the restricted test in which letters go to letters the condition is exactly totality. The cut computation identifies the second homology of the source with a kernel. A nonzero differential with zero kernel does not refute the comparison. | par:cuts24-scope, prop:cuts24-homology, cor:cuts24-row and ex:cuts24-periodic |
| Does totality through degree n pass to every nonempty full cosieve, for n at least two? | False at each finite n at least two. Lower tests pass but the last group can be of order two. The weak terminal and preorder cases remain positive. | par:cuts24-scope, prop:tn21-criterion, thm:tn21-main and thm:weak-terminal-filtered |

The extra question of whether membership in F forces exactness arises from the stronger sufficient condition proved here. It is separate from the draft’s filteredness converse. This section does not decide whether either inclusion in exact ⊆ F ⊆ total is strict. Nor does a calculation of the homology of the source alone decide the full weak equivalence with the specified target.


## Reading of the objects of the functor on 157-1

The writers flagged the same loss of a prime, scan 190 line 22. One row records it. The independent readings are in both READING_FLAGS.tsv files under the assembly and cut records. The other three flags have distinct locations. Preserve the transcribed text and keep these suggestions separate.


## Interval presentation and implication table

Keep the research label F.1 distinct from the historical note indexed with a dot. See the source matches in records/companion26. Two complete texts remain inaccessible for historical comparison, Isbell and McDuff. Neither is used as an unchecked mathematical premise. The original finite subdivision count omits the identity of [5].


## Countable witnesses and changes of coefficient

The countable category with finite incoming slices is a reduction. Whether rational failure can occur for a total category exact over all finite prime fields remains undecided here. The commutative coefficient result is credited to Hexagon 2611.01430v1.


## Changes of objects and oriented trees

We keep G.9 and G.23 under one lemma with two derivations. The object change comparison precedes its use on gaps. The cofiber comparison and pure order antecedents have separate credit. No assertion of multiplicativity or functoriality under a change of the open group is inferred.


## Free monoids on a total index

The statements here concern the connected nonempty test class F and all free-monoid diagrams, with erasures permitted. See par:wd25-open and the comparison in the preceding cuts section.

| Question | Checked answer and remaining issue | Proof |
| --- | --- | --- |
| Must arbitrary total indices pass the comparison? | Open. Exact integral colimits suffice. Every passing index is total. Rank at most one and injective cocones give positive cases on connected total indices. There is a criterion using smooth locally free monoids for a total strong presentation. | prop:wd25-comparison and thm:wd25-group |
| Can the analogous test for groups fail with free factors? | Yes, even on the total ordered ternary index. A degree-two class survives with free group colimit. | prop:wd25-incidence and cor:wd25-scope |
| Is the degree-one derived colimit of counts ever nonzero for a free-monoid diagram on that index? | Open. Any failure of vanishing requires a proper prefix in one orbit, an absorbing idempotent other than 1, a quotient that is not locally free and an orbit with arbitrarily many rationally independent translates. A positive length or bounded ranks rule this out. | prop:wd25-prefix through prop:wd25-rank and cor:wd26-local |
| Can one lift the group incidence relation by nonconstant positive generators? | No, even with additional letters. One edge and the finite six-edge checks alone cannot establish this. | prop:wd25-rectangle and thm:wd25-global |
| Does the different order of factors in (R) yield a global diagram with the proposed counts? | Open. The two cut flags must agree. The minimum alphabet size 16 and the minimum maximum length seven can already be met simultaneously in the finite model, including with all chart maps saturated and free factors. All positive lattice indices occur with one word allowed to lengthen. A global system compatible with every embedding is still required. | prop:wd25-synchronize, prop:wd25-finite, prop:wd26-short and prop:wd25-sharp |
| Do equal positive cones force amalgamation of saturated bifix free-factor inputs? | No. Even identical count matrices can force each leg of every cocone to identify the two orders of independent letters. The particular overlaps forced in (R) are an additional condition. | ex:wd25-saturated |

The corrections to G.14 and G.16 apply if totality is read componentwise. They leave the stated connected-index cases intact. Neither strict inclusion around F in exact ⊆ F ⊆ total follows from the results here.


## Two labels and representability

The original Chapter 22 of the research text has not been identified in the B package or the added notes. The evidence used for the five statements consists of the draft, POST, the proofs identified in the draft, the earlier checks and the available antecedents in independent_weights26/COMPARISON.md. No reading of that missing research file is claimed. The checked assertions are those proved in this book. In particular this record does not certify whether the missing chapter has further proof variants. Keep that question for comparison if the text becomes available. The prior events include the sieve results at lines 408 and 409, which have their own places in the earlier sections. The bibliographical item at line 559 is background.


## When is the endpoint functor strictly aspherical?

Root, GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI, TOME_VI_B. Before the primary article I used the eight statements, the definitions and the existing book. The low-degree result had already been handled in Chapter 1. See BEFORE.md and C8.md with FREEZE.txt, frozen 21:21:45 and 21:22:06 UTC on 10 December 2026. The original text was fetched at 21:22:49. See retrieval.tsv and extra.tsv for addresses, checksums and the separate original review of C.8. The failed candidate program URL in extra.tsv is not evidence. The finite computation below is independent. The normalized statements at the exact eight statement ranges agree with the index. The proof ranges are fingerprinted in fingerprints.json. Statement-only worker endpointblind27, same model, had the eight statements and the stated definitions and permitted prior results. See ../independent_endpointblind27/BEFORE.md, its digest, COMPARISON.md and the event table. This is an independent re-proof by the same model. It carries no human endorsement. Scope differs between the historical audit, the frozen re-proofs, the later alternatives and production review.

C.6, lines 258–306. Identity padding gives actual natural transformations, including at the empty path. The derivation based on alternating systems uses thm:all-type-integral, prop:all-type-fibres and cor:all-type-path-operation. The second proof contracts the total space over the types and proves the comma-transition hypothesis of Theorem B directly. The project explicitly attributes the marked localization argument to INDLOCAL C.7. The more general marked representable and its proof by truncating initial edges stay assigned to that original row. This section uses neither a claim of general marked naturality nor a promise of a strict inverse.


No independent status changes for the low-degree argument, the component strengthening, the classification of represented coefficient systems or the general case with marked arrows.


## Monotone maps, small weights and the converse in Chapter XII

The writer, acts27, froze the principal derivations and the initial controls on 10 December 2026 at 21:32:10 UTC before opening the paired proofs, and froze the added argument at 21:34:13 and further readings separately. See the three freeze files and records/independent_acts27/COMPARISON.md. The separate worker actsblind27, using the same model, froze arguments at 21:37:24. The main theorems, the two-set torsor and the five-element example fall within the specified scope. Later transfer and realization variants, the added editorial correction and the nine short comparisons on the bases are distinguished in the two independent records. The source version of SA32 agent_b/items.json was not available separately. The embedded index records included the mathematics and check reasons. These were checked against the edition and scans. No claim is made to have inspected a separate file containing them. No claim of any human check.

The manuscript and edition give different formulas for the pushout. The square of the switch generates the normal subgroup and the quotient keeps the image of the original switch. The book gives tests in cyclic groups and in the symmetric group on four letters. The three uncertain readings remain unchanged and are individually recorded in READING_FLAGS.tsv. The additional reader passage uses scan 147, line 4, which aligns in both languages.


## Chapter 7. Absolute Theorem A and intrinsic factorizations

The chapter distinguishes the later numbering from the earlier cover numbering. The two minima coincide by Cisinski. Relative comparison is strictly stronger. The category [1] has a terminal object and gives no counterexample over that base. The accounts of nontriviality on XV 9.9–13 require separate tests. Near bijections do not give the connected-source example in note 56. For that example use the additional zero-homology condition of BEFORE_FOOTNOTE.md. The positive implication from separation of ordinary arrows and its contraposition on the supplementary leaves have been checked against the reversed editorial attribution. The component and product hypotheses used in the repairs are explicit. The split rule already suffices in the saturation argument with fractions. The two-arrow fence alone would not exhibit a Dwyer pair of endpoints. The associativity of spans is used at the level of ordinary homotopy pushouts before any invariance under W has been inferred.

Montpellier 157-4 was obtained directly from the archive, digest in scan314.json. I inspected the handwriting in enlargement. Page 117, scan 243 line 6 has two Xs. The ambient category has to be Cat in the construction. The text of record is retained and the reading flag is now certain. Page 38, scan 314, distinguishes retracts from detection after inversion. The final observation reports a lack of examples known to the writer. It makes no assertion of an implication. The independent results settle the mathematical question, with the four examples at the end of Chapter 7. Scan 343, manuscript p. 67, explicitly uses relative comparison in the argument marked there. This does not supply the missing absolute proof.

## New constructions and the remaining question

The two workers solving question 2 of §7 of Hexagon 2611.01424v1 used different invariants. Weakverify28 used unequal simple groups. Weakedit28 knew that a negative answer had been obtained and froze Q2_BEFORE.md without seeing the construction. Its attaching degrees and parity calculation work on simply connected spaces and retain fourth-homology torsion. The two further examples of wrestricted28 test the order-two subgroup of a cyclic group. In the Moore example the fourth torsion group changes. I checked the filtered arguments separately. Ordinary stages cofinal on objects form a final filtered subcategory. Otherwise passing to a cofinal ordered pair of levels is valid because there are only finitely many colours. Invertibility of the two transitions agrees, whereas their vanishing need not agree for cyclic groups. Four successive nonunits suffice. Countable closure must record witnesses both to vanishing and to hidden dependence modulo two. The inverse induced by g in the paper's last section uses the next stage. The equal-stage convention fails on the cyclic group of order three. This clarifies the convention without changing the conclusion.

For XVI 3.6 the cone collage was found by coeffverify28. The two-weak-leg reduction is the result of comparing my factorization argument with that construction. A separate reproof uses the collared cylinder and the projection to the fork. In particular no change of centre is presumed weak. The cone test gives restriction to any union of target components outside the two elementary classes, as proved by coeffverify28. The complementary cone is a retract of the whole cofiber. Replacing one cone tip by a discrete family then works because the new slices are exactly the fibres. The dimension filtration gives the implication under sequential closure. I also checked the simultaneous replacement of three summands by one cofibrant source and the cancellation of the two restrictions suggested by coeffverify28. This makes every object cofibrant and gives strong saturation by the cited Brown theorem. These conclusions exclude the circle and torsion tests as possible examples, and leave the unbounded-dimensional comparison open. They do not use a claim that a weak map has ordinary contractible fibres.


### The remaining fold comparison

The three unnumbered arguments following Corollary 7.33 are additional work in the current run. A split intrinsic weak cofibration suffices for the remaining test via its relative fold. The CP-infinity calculation excludes the proposed bounded cone argument and the four point lattice excludes a purely formal pushout comparison. Neither is asserted to refute the absolute implication. The relative-fold reduction and the ideal obstruction are due to coeffverify28. The four-object limitation was supplied by wrestricted28. The earlier tentative vector-space construction fails the opposite-composites test and is not used. I checked the fibrewise path pullback, strictification by simplex categories and the successive extension by zero. These tests also work when the starting space has multiple components. In the finite construction, products with positive-degree classes vanish on each attaching base because each class extends to its own cone. The diagonal obstruction is already visible on a finite projective space of dimension at least the proposed bound. For the Boolean lattice each of the two marked maps fails to be intrinsic when applied to the other.


### Finite categorical covers and domination

In addition to the finite-dimensional case, a common source dominated by finitely many stages of simultaneous cone attachment suffices. A finite numerable cover by open subsets contractible in the whole space supplies this domination. The geometric retraction uses one homotopy on the two ends of each joining interval. A test case is the suspension of an unbounded-dimensional space, obtained by two cone tips. In contrast, the cup-power calculation on infinite complex projective space forbids this finite construction. This narrows the remaining question about relative folds. See the argument following Corollary 7.33 and the construction in records/independent_implicit28/domination.tex. The finite cover construction uses the usual cone-length argument with an explicit section from a partition of unity. The application to the intrinsic factorization question here was proposed by coeffverify28. No extra row credit.


### XVI 7.7.2

Direct comparison with the manuscript page 118, 157-4 scan 394, confirms cancellation of the relative conclusion. The reader passage uses lines 13–18 with the marginal note preserved. The text of record needs no change in that interval.


## Chapter 8. Locally constant coefficients and tests in groups

The general accessibility question receives two conditional answers. This is not a theorem of independence or a resolution of intermediate cardinal regimes. The original positive enhanced settings are indexed at B.4. The group test is discrete orthogonality with the stated targets. In particular no assertion about forgetting a topology on a completed group is used. The fold, the map from the empty space, and the circle have been kept separate.


## Chapters 1, 4, 7. The hierarchy and ten manuscript comparisons

The missing table and subsequent argument at F.3 were retrieved from the corresponding pinned revision. The distinction between change of base by pushout in XII and pullback is reflected in the proof. Four new reading flags, at 157-3 scan 164 and 157-4 scans 254 and 264, distinguish mathematical type from transcription. No page was amended. See records/independent_hierarchy29/history.tsv.


## Chapter 4. Arbitrary vertical arrows and the localized mapping spaces

The number 617.1, index key E:PATHS:B.8 and integrated ID E:PATHS:B.8 have three distinct scopes. The original open question is general. It is proved affirmatively by thm:chains29-inclusion with the evaluation theorem, not just on a fixed word. At the live 617.1 heading, the actual subject is saturation on the chain. See public_match.tsv for URL, time, response length and SHA-256 and the separate live checks at ../independent_chains29/library_web.tsv. Integration row 281 treats a single marked strict arrow in an arbitrary small poset. Its theorem thm:chains29-poset contains the saturation argument and carries both visible links. The fixed lengths are proved at prop:chains29-fixed, and cor:chains29-chain identifies the walking retraction. The inventory includes all four components and uses the exact printed anchor for the linked row. The earlier canonical location in the worker's table is retained for the original question. The title in the short unit does not replace the question actually printed in the earlier paper.

At INDLOCAL C.8, strict precomposition is performed on the comma model of the presheaf. Coherent functoriality of evaluation after localization requires the localization of the intervals, not an arbitrary collection of identifications for separate words. Retaining all junctions gives the composition map over each list. The map under the representable is an equivalence by uniqueness of reflection. The positive strings give the identification under the category itself. At FINMON the diagram over the category of all simplices marks transitions between all comparable rows that happen to lie in the marking, including composites. This ensures that face and degeneracy selections give relative functors. The last-row section and its lift over the restricted indexing category yield an actual inverse in the homotopy category. This also avoids using an unproved claim of strict relative subdivision. The additional relative argument uses the section on the boundary.

Reduction for marked ladders and the short fraction statements overlap Dwyer–Kan, DHKS and Arakawa–Cnossen. We credit the known results with their locators. The added statements concern the exact type category and the unrestricted comparison. The observation on arbitrary vertical arrows is Rezk's. The statement about short words has its own hypotheses. The source warning about fixed words remains valid even when the marking is saturated. The component calculation, fixed-word local equivalence, locality after allowing all words and the maps from an actual sequence are different assertions. The INDLOCAL C.12 bibliography is located at the paragraph on scope and the resolution formulas. PATHS C.2 matches the earlier proposition on hammock enrichment.

## Telegrams 002, 003 and 004, read 10 December 2026 about 23:39 UTC

002. INTEGRATE_AS_READY is in the plan. Record each checked piece immediately in the relevant chapter, event register and inventory, without waiting for a larger batch. All thirteen H and H5 entries are already integrated. The remaining coefficient comparisons are now at final cross-check.

003. The proposed wider movement test includes decisions, printed sections and recorded checks of still undecided entries. At review 20 both counts give movement by the 120 decisions and one explicit open change alone. Record this supplemental test at review 21 too. The rule in the original telegram clause precludes replacement of the progress rule through that channel. Use the original criterion for stopping. The header date of messages 003 and 004 differs from the receipt date. Use Drive number order.

004. Add the REFERENCE_LIBRARY catalogue to the source search, consulting relevant mathematical texts as needed. Use the published locators, with preliminary transcriptions only as finding aids. No change of subject order.


## Scope of the spectral comparison and record of typesetting changes

Only one status is recorded for GALOIS B.14, which has three questions. Its earlier receipt records the first two solutions. The subsequent receipt supersedes its wording and records an exact obstruction test on a fixed space. The open classification of finite transitions is the reason to keep the combined row partial. In counting changes take the union by original identifier. The public identifier 615.4 has no listed successor and opens an empty anchor. We retained its assigned URL and made no assertion about the contents of the target.
 
The completion checker identified two arguments written inside remarks without separate proof environments. Both now print as counterexamples with separate proofs, retaining their labels and mathematical status. The two finite presentations in the full-faithfulness example are already proved in the stable-coefficient example. We use that proof at the second occurrence. The restored direct Adams splitting proof compares the same tests by an additional method. The 11 December date on the two editions is the UTC day of the new text.


## GALOIS D and the manuscript register

The twenty-one items in the separate I-b audit are a line comparison with manuscript evidence. Their coverage is recorded in records/independent_hot30/MANUSCRIPT.tsv. We did not count these a second time as newly placed inventory rows. The 13 decisions correspond to D.1–12 and the distinct earlier source entry BISITE A.20. The qualified and rejected assertions in their original headings are retained in the statement field. Where the indexed heading is negative, the negative status concerns the proposal it rejects, not the proof of the correction. The short converse for p.119 uses the same pointwise unit calculation and is retained in P119.md for explicit insertion on the next pass.

## Telegram 005

Compare FINMON checkpoint 27 at the indicated time. Identify colimits section 22 by source order, and compare with the old PDF section 20. Check Isbell 1968 and Isbell–Mitchell 1973 separately. See checkpoint 30 ledger for the corrections.
