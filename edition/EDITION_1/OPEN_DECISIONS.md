# Decisions and limits of this edition build

Decisions are made under the supplied prompt; none awaits a user reply. Dates are 2 December 2026 unless otherwise stated. The technical reports contain the measurements, and no mathematical proof check is inferred from setting a statement in type.

## OD-001 — Immutable inputs and delivered overlays

The supplied source tree remains immutable. Normalization and TeX repairs act in a working tree; only changed page files are delivered as overlays. A generated book necessarily contains the requested text, but no unchanged attached source file is separately copied into a returned ZIP. The build script accepts the original input directory and overlays this edition's changed pages.

## OD-002 — Cote inventory versus executable text rows

The 178-cote `records/COTES.tsv` inventory governs the map. Each cote has an `all` inventory row. Where independent texts are evidenced, range rows become executable; the `all` row does not duplicate them. Content without sufficient new evidence keeps its inherited placement. Exact discrepancies and placements are in `MAP_CHANGES.md`.

## OD-003 — Foreign printed matter and mixed supports

The instruction excluding somebody else's printed sheets takes precedence over a literal body inclusion of every row in `PAGES.tsv`. Every supplied page still receives standard-test accounting and a page-coverage disposition. Explicitly independent foreign printed sheets are excluded from the book body and listed with reasons and scan links. On mixed supports, a source-anchored projection can omit identifiable external print while preserving all supplied autograph readings and marks. This is a book selection, not an alteration of the diplomatic page; it is recorded separately from normalization/fixes. His own typescripts and letters are retained. Uncertain medium/authorship is named neutrally rather than guessed. Incoming letters whose medium is not established by the supplied evidence are retained with neutral attribution headings.

## OD-004 — Contents of future texts

All chapters and texts of each represented book appear in its contents. An absent future text is labeled to come without fabricating a body page or page reference. A wholly future chapter is represented in the contents and does not create an empty body chapter. Independent editions (140 and157) appear as pointers, with no reset text.

## OD-005 — Proof checks versus production checks

This run edits markup, updates seven English hunks, classifies texts, and produces editions. Reading a manuscript statement or borrowing a subject description is not a proof check. `CHECK_EVENTS.tsv` identifies the scope of actual editorial/computational checks and records no new theorem verification. Notes from earlier runs remain attributed background.

## OD-006 — Page-fill measure

The raw requested measure counts all physical PDF pages whose body content ends above60% of the physical page height, excluding running headers/footers from content. Drawings count as content; otherwise a full-page drawing would be falsely classed as blank. The report additionally classifies front/back matter and unavoidable chapter endings, but retains them in the raw denominator. Flagged pages are repaired or receive an explicit explanation; adding filler, reordering text, and scaling an entire book are not remedies.

## OD-007 — Credits and rights wording

The supplied `CREDITS.tsv` wording is authoritative for transcription/translation credit. The required builder credit is printed verbatim. Where precise witness pages are not supplied, acknowledgment of Michel Hua's Commutator project is qualified accordingly and does not invent page attribution. The specified rights notice is reproduced as project policy; this run makes no independent legal determination.

## OD-008 — Source boundaries and layout

A new scan starts a paragraph; it does not force a new PDF page. Chapter starts, necessary oversize objects, and conventional front/back sections can cause page boundaries. Local source layout instructions causing scan-by-scan blank space are removed only as logged markup/layout changes. No formula or drawing may be reduced below70% of its original scale, including compounded scale changes.

## OD-009 — Environment portability

Environment repairs are documented separately. Generated masters use relative names and depend only on the delivered style/Lua support and ordinary TeX Live packages. A successful build in this session is not claimed to certify every possible TeX Live version.

## 10. Cote26 scan003: reconstructed connector anchors

The inherited reader repair defines local TikZ anchors for an otherwise undefined drawing (r,p,q11,m11). Keeping an uncompilable picture, dropping its arrows, or using the reader’s fixed-coordinate reconstruction were the available options. The latter preserves the arrow commands and all textual labels and is adopted consistently; its exact attachment geometry has not been verified against the scan. `FIXES.tsv` and `reports/FIXES_INDEPENDENT_REVIEW.md` distinguish this layout reconstruction from recovered manuscript geometry.

## 11. Empty first alternatives

If a doubtful first alternative has no printed ink after reading-form cancellation, the reading form stays empty. Selecting a later nonempty alternative would change the reading and is rejected. Full form retains the original alternatives and marks. Visible-mark counts exclude such genuinely empty reading branches; they do not erase graphic placeholders merely because they contain `phantom`.

## 12. Independent editions and foreign print

Cotes140 and157 are recorded as nine subcotes in the supplied178-cote inventory. Their individual inventory identities are preserved, with pointers rather than duplicated text. Known third-party printed texts and editorial documents receive explicit external-document pointers, not promises of future inclusion. Unidentified supports are retained unless the supplied evidence identifies nonauthorial content. Whole and partial exclusions are data in `reports/PAGE_DISPOSITIONS.tsv`, with bilingual reader-facing reasons and detailed evidence kept outside the books.

## OD-013 — Intrinsically large charts and physical sheet size

The classification charts on148_scan031 and148_scan043 remain too large for an ordinary A4 leaf after safe spacing changes. The alternatives were to split their linked structures, reduce them below the required70% scale, or give them larger physical sheets. The edition uses local sheets of594×450mm and297×420mm respectively, at natural scale, and restores the ordinary page geometry immediately afterward. The first choice is supported by the large-sheet solution in the supplied earlier reader; the second was adopted after an A4-landscape proof still overflowed vertically. All source labels, marks and drawing paths are retained. These are actual mixed-size PDF pages; an external print command that forces every sheet onto A4 will reduce their printed scale and is not the edition's native layout.

Other wide objects use local A4 landscape leaves or bounded fitting. Running author/chapter headers are suppressed on landscape leaves because the rotated header crossed the horizontal scan marker. The folio remains. Scale reports distinguish glyph/object reduction from a TikZ coordinate scale that does not transform its node fonts.

## OD-014 — Compact editorial back matter

Credits, rights, scan indexes, provenance and omission lists use10-point metadata text within the11-point book, with restrained paragraph/heading gaps. This is a local presentation change to editorial matter; source text, formulas and drawings keep their established sizes. A back heading reserves enough space for its first lines, and each independent-edition/documentary pointer keeps its heading with the beginning of its metadata. The change removes notice-only tail pages without deleting records or forcing content into the manuscript body. A natural final page can still end above60% of the physical sheet; it remains counted and is explained in the visual review.

## OD-015 — Empty reading-form display glue

Some source displays and diagrams contain only canceled material. Suppressing their words while retaining every display skip created large blank areas in the reading form, notably on151_scan007. The generated master therefore encloses a conservatively recognized, entirely canceled block in `ArchiveFullBlock`: the full literal payload remains available in the full form, while the reading form omits its otherwise empty layout space. Unknown surviving commands, printed delimiters, rules, tags, or text prevent this optimization. No diplomatic source file is changed by this projection. `reports/INKLESS_BLOCK_PROJECTION.json` records 368 affected current language-page files and 610 source blocks. The same annotation entry point used by the builder yields 612 full-form guards and 610 reading-form guards; the two additional full-only guards arise from full-form projection. Eight bounded fixtures pass. The delimiter scanner tokenizes TeX commands, so a row break with optional spacing cannot be mistaken for a display opener. This fixes the empty aligned display observed in161-1_scan005 and three other paired source pages without changing any full-form payload.

## OD-016 — Count visible marks against actual PDF annotations

A source occurrence and a visible printed mark are different audit objects. The reading form suppresses canceled branches and retains an empty first alternative as empty. A mark entirely inside a phantom layout copy has no ink; a doubt whose argument contains a phantom can still print a question mark or a graphic underline and is retained. In full form an empty doubt still prints its linked question mark. These distinctions are explicit in the inventory, not deductions from a favorable PDF count.

The audit reads the actual annotation IDs and exact URI values in every PDF, then compares their logical source IDs with the independently generated visible-mark inventory. Multiple rectangles can belong to one source mark. A missing link is investigated as a possible lost-ink defect as well as a navigation defect; changing an expected count to conceal a rendering failure is not an acceptable repair.

## OD-017 — Isolated proofs versus complete-book flow

An isolated page proof is an intermediate diagnostic. Whole-book paragraph settings and neighboring material exposed additional overflowing inline annotations even after their article-based proofs passed. Those cases receive source-local paragraph boundaries, line alignment or formula breaks with exact edit hunks, and are checked again in the real book preamble and source context. The128 cote compilation gate and the32 delivered-PDF publication gate are reported separately. Successful compilation of a raw source-cote test does not imply that its intermediate PDF is a publication deliverable.

## OD-018 — Physical fill coordinates and navigation anchors

The fill calculation transforms extracted coordinates by the PDF page rotation before measuring the final body ink against60% of physical page height. This matters for landscape leaves. Explicit source-context log messages recover overflow locations when TeX reports a boxed/output-routine warning without a usable source line; the original warning and numerical amount remain in the report.

Text and backmatter headings establish their own hyperref anchors before contents entries are written. Inherited anchors previously sent several documentary/credit headings to an earlier scan. Final navigation checks compare populated outline destinations with the heading actually rendered on that physical page, in addition to the independent source-mark URI audit.

## OD-019 — Preserve the margin collision boundary between scans

Rendered review found overlapping labels when a first-reading notice or an authorial marginal note was followed closely by the next scan. The context macro called LaTeX's `normalmarginpar` at every scan boundary; that command also resets the margin stack's occupied bottom position. The edition must restore the normal side without discarding that position. The context change therefore sets only the normal-side flag, leaving LaTeX's existing margin collision handling intact. It adds no manuscript words, spacing in the body, or forced page breaks.

A complete, 223-page French reading Book II probe settled in three passes with no box above 2 pt and no missing-character warning. Its nonspace glyph multiset is identical to the preceding build. Physical pages 16, 34 and 97 were inspected: the scan 171/172 first-reading collision, scan 200/201 collision, and authorial note/scan 107 collision are separated. The precise before/after geometry and actual rendered views are recorded in `reports/MARGIN_CONTEXT_REPAIR.json` and `reports/margin_context/`. Final PDF label geometry is checked separately from font-wide text bounding boxes, which can overlap without visible ink colliding.

## OD-020 — Cancellation must not remove mathematical ink

Actual PDF mark coverage exposed missing formula glyphs inside two nested canceled systems in Book IV. Clean compilation logs did not identify this defect. Flattening nested cancellation restored words but erased a distinct inner cancellation stroke, so that candidate was rejected. The accepted style gives each cancellation depth its own lua-ul strike cache context. A subsequent whole-book check found that the internal vtop used by the AMS variable-limit operator could still hide ink under cancellation. The style shields only that internal operator box while cancellation is active; the operator's arguments, style and limits remain unchanged. A broader underbrace boxing candidate was rejected because it removed other matrix glyphs.

The release gate compares all fourteen full books with independently compiled controls that preserve the full payload but disable cancellation rules. Comparisons include glyphs outside the default page extraction rectangle; physical visibility is checked separately. Controls are evidence about renderer behavior, not new readings or mathematical checks. The final glyph gate and the preserved rejected prototypes make the limits of this check explicit. Distinct nested strokes were also inspected at enlarged resolution; full-form deletion is not flattened.

## OD-021 — Restore the output routine after a foldout

A large sheet changed TeX's output-column height globally. Returning to A4 restored the nominal page and text dimensions but left the output routine with the previous larger height, placing later text below the visible sheet. The wide-page environment now restores the output routine's vsize, colht and colroom globally from the restored text height. This does not change the foldouts' natural scale or their source content. The two returns after148_scan031 and148_scan043 were independently compiled, measured and visually checked. The affected later text is recovered on visible A4 pages rather than discarded. Evidence is in WIDE_PAGE_RESTORATION.json and the all-ink bounds reports.

## OD-022 — Local drawings with misleading zero-size boxes

Several original annotations use overlay boxes whose reported TeX width or height is zero even when ink extends beyond the physical sheet. The alternatives were to ignore that ink, shrink whole pages, or reserve and reposition the local object without changing it. The edition uses exact local paragraph boundaries, translations, and body-note wrappers that reserve the original drawing height. Eighteen FR/EN source files across nine scan faces have twenty reversible hunks in BOUNDS_SOURCE_REPAIRS.json and FIXES.tsv; thirty-six projected proofs and forty rendered physical proof pages were checked before promotion. The local coordinate translations do not scale the object or change any word, formula, doubt, or authorial stroke.

The page-bounds audit reads text with an infinite extraction clip, transforms coordinates for page rotation, and measures the actual extrema of cubic paths rather than their unpainted control-point hulls. It includes headings, folios, marginal material and authorial drawings. Its two-point tolerance matches the publication overflow tolerance. A clean TeX log alone is not treated as evidence that overlay ink lies on the paper.

## OD-023 — Monochrome reading forms

The source can carry color instructions inside drawings as well as transcription macros. The reading-form switch selects the gray color model for the entire local rendering context, retaining the existing lighter uncertainty/scan styling. Full forms retain the source colors. A final PDF audit checks text, paths and direct color operators; the small documented RGB quantization tolerance permits neutral DeviceGray conversion, not actual chromatic operators. This is a rendering rule only and does not alter source color commands or manuscript words.

## OD-024 — Explicit global cancellation on151_scan018

The supplied source comment identifies one saved-box group and its drawn X as a global cancellation. Keeping its words in the reading form would contradict the reading contract; adding line-by-line strikes would alter the full form's drawn cancellation. A generated, exact-scoped full-only marker therefore retains the original saved box and X byte-for-byte in full form and omits that group in reading form. The scan marker and following manuscript page marker remain. Child uncertainty identifiers remain stable and are explicitly classified as suppressed in reading form. A bounded census of similar cancellation comments found the exact saved-box/X pattern only on this scan in the two languages; ambiguous crossed diagrams are retained.

On151_scan019 the same preprinted academy/inspection letterhead identified on adjacent leaves is excluded while its authorial body, scan identity and manuscript page number remain. This is the seventeenth partial projection, not a whole-page exclusion. The decision and exact selection evidence are recorded in PAGE_DISPOSITIONS.tsv and the projection reports.

## OD-025 — Review provenance and temporary storage capacity

A rendered contact sheet is not itself a completed review. Final review plans record the exact PDF hash, physical page, reviewer, image hash and finding. A previous actual inspection can be reused only when the rendered image is byte-identical and the identity proof is recorded; similarity of filenames or page numbers is insufficient. Superseded candidate reviews remain evidence of that candidate, not automatic approval of the final PDF.

When scratch capacity became constrained, reproducible raw cote-test PDFs were removed after their logs and result records were preserved. Inactive diagnostic directories were moved to another local temporary filesystem with their original paths retained. Packaging follows those paths and includes their records as ordinary ZIP entries. Earlier checkpoint ZIPs were retained unchanged. No supplied input, delivered PDF, source overlay or unique diagnostic record was sacrificed to storage limits.

## OD-026 — Upside-down computer-paper support on148_scan032

Rendered full-form review identified the final rotated GUTS/PREDONT output block as the same printed computer-paper support already excluded on148_scan030. The exact final figure contains32 repeated printout lines; the authored diagrams preceding it and the following manuscript page mark are distinct. The generated projection omits only that external-print figure in both forms and languages, retaining all outside bytes and source mark identities. The diplomatic source is unchanged. A bounded signature census across8,977 supplied/working file versions found only scans148/30 and148/32 in this class; there is no undisclosed broad text-pattern deletion. This is the eighteenth partial projection. Evidence and exact preservation checks are in COMPUTER_PRINTOUT_CENSUS.json and its validation/scope reports.

## OD-027 — Preserve bibliographic identity of the interposed Local Cohomology title leaf

The printed title/proof leaf on12_scan119 names a seminar by Grothendieck with notes by Hartshorne. Supplied second-reading notes distinguish its bibliographic credits and proof stamp from the adjacent mathematical manuscripts, and state that no autograph mathematical text is visible there. It is retained as a documentary leaf of his own seminar publication, not treated as a new autograph mathematical passage or as evidence dating the neighboring notes. The map now gives this title leaf its own unit between96–118 and120–142, all withinII.6. The exact Grothendieck/Hartshorne credits remain. See RETENTION_12_119 and MAP_12_119_REVISION reports for the supplied evidence and the policy inference.

## OD-028 — Local editorial backmatter size

Final book-context review found a three-paragraph omission-only tail in BookII and a two-line exclusion tail in BookIII. Rather than deleting notices or changing manuscript sizes, BOOK_LAYOUT.tsv specifies9.5-point type with11.2-point leading for the editorial back matter of those two books. The generic builder reads the policy data and locally redefines its small metadata style for the index, credits, rights, provenance and omission list. Source text, diagrams, formulas, headers and all other books retain their existing sizes. The final PDF report records the resulting pagination and actual review; the policy contains no cote-specific behavior in the program.

## OD-029 — Complete the academy-letterhead projection class

Two further leaves,151_scan022 and151_scan024, carry the same identifiable preprinted academy/inspection header as151/009,018,019. Their exact headers are omitted in generated forms while every authorial body byte and mark identity remains. A specific-signature census finds precisely those five151leaves; a broader printing/letterhead clue search finds no additional151case. The broader academy keyword also finds70/078 and70/125, already excluded administrative sheets. There are now20partial projections, still within the2,213included scan faces. The diplomatic source files remain unchanged by these selection decisions.


## OD031 — Compact the remaining Book I editorial tail

**Case.** Final rendered review of I_EN_reading found a closing sheet with only the continuation of the rights notice and two short omission paragraphs. **Options.** Accept an avoidable sparse metadata tail, omit prescribed matter, or apply the same local metadata typography used in Books II and III. **Decision.** Add Book I to the explicit `BOOK_LAYOUT.tsv` 9.5pt/11.2pt policy. **Reason.** This changes editorial backmatter only; the complete rights notice and exclusions, manuscript words, formula sizes and drawings remain. The final PDFs must be rebuilt and their closing pages inspected.


## OD033 — Measured framed marginal notes on cote12, scan111

**Case.** Final book review and infinite-clip bounds found one cancellation-frame path above the physical sheet in II_EN_full, while TeX reported no overfull box. A second note intruded into the running header. **Options.** Add guessed top padding, move or scale the source strokes, or repair the local overlay boxes. **Decision.** In all seven framed marginal notes on this page in each language, freeze the note box dimensions before TikZ, enter horizontal mode before the zero-width overlay, and retain its natural vertical extent. **Reason.** The frame and text must occupy the same horizontal list, and TeX must reserve their actual height. Literal drawing commands, wording, alternatives and marks are unchanged; every edit is exactly reversible. An intermediate height-only prototype incorrectly stacked frame and text and was rejected. Four corrected projected proofs passed, and all nine proof pages were actually viewed; final book-context audits and inspection remain mandatory.


## French full-form Book I closing metadata

**Case.** The carrier-repair build still ended the French full form of Book I with one nearly empty leaf containing the omission heading and two short statements; the English full form and both reading forms ended well. **Options.** Retain that avoidable leaf or reduce only the French full-form editorial metadata from 9.5pt/11.2pt to 9pt/10.6pt. **Decision.** Apply the latter through a language-and-form-specific row in `BOOK_LAYOUT.tsv`, leaving the other three Book I forms at 9.5pt. **Reason and evidence.** The isolated 308-page probe, down from 309, settles with no overrun above 2pt and no missing character. Its last two pages were actually inspected: the final provenance rows and both omission statements fit together readably. Exact removal of the single font declaration change restores the previous master; the manuscript source body is unchanged. See `reports/I_FULL_BACKMATTER_POLICY.json`.


## Reading-form canceled tail on 34/150

Actual inspection of the final French reading Book I, physical page 254, found empty vertical display glue before the next scan. The supplied source explicitly states that the whole tail beginning at Corollary 5.3 is canceled. Three starred equation tags have entirely canceled arguments; their presence appropriately prevents the conservative generic display guard from classifying them automatically. The chosen local solution uses the existing `full_only_blocks` presentation metadata, anchored at that exact comment and exact first and last canceled spans. Every non-layout token in the tail is already within a supplied cancellation. The paired diplomatic sources remain unchanged. Both complete full-book masters are byte-identical, and all source mark identities and visible reading identities are preserved. This is a presentation decision, not an additional edition-scope exclusion; the 20 partial foreign-print selections are unchanged. Reproducible checks and the final reading-book inspection are recorded in `reports/CANCELED_DISPLAY_34_150.json`.


## Surviving reading locators after canceled pages43/129 and43/134

The final Book II English reading render still overlapped p.128 with scan130, and p.133 with scan135, despite the earlier14pt reserve. Actual4x crops confirm the glyph collisions; the annotation audit measures5.833pt and5.752pt intersections. These source pages have no surviving body ink in reading form, but retain their scan and manuscript locators. The exact source-hash and inklessness-guarded metadata now reserves28pt, two ordinary body baselines, at these two boundaries. The unrelated83/27 boundary remains14pt. The helper's maximum accepted local reserve is28pt. Neither source text nor any full-form master changes. The final full-book label, canvas, and actual-page checks are in `reports/READING_LOCATOR_GAPS_43_129_134.json`.

## OD-034 — Keep block marginal-note captions with their payload

Actual paired-page inspection identified 24 caption/payload separations across 17 source pages; eight other candidates were already attached and required no repair. The shared block-note renderer now inserts `\nopagebreak[4]` immediately after its caption spacing. This retains the caption with the start of the existing prose or drawing without changing source words, mathematical content, marks or drawing paths. Controlled reading/full fixtures preserve character multisets and vector-path counts. The screen of all 32 publication PDFs found zero remaining candidates; its final hash-bound physical-page and caption counts are recorded in `reports/ORPHAN_NOTE_LABEL_FINAL.json`. See `reports/CAPTION_KEEP_FIX.md`, `reports/CAPTION_KEEP_FIX.json` and `reports/ORPHAN_NOTE_LABEL_FINAL.json`.

## OD-035 — French full-form Book III closing metadata

The 9.5-point French full-form Book III still ended with an exclusion-only leaf. A bounded 9-point/10.6-point editorial-metadata probe retained every record and source-body size while removing that leaf, producing 159 pages. All 154 body pages preceding the back matter were raster-identical in the comparison, and the final two metadata pages were actually inspected. The corresponding English 9-point probe was rejected because it removed no page and left a sparser ending; English full and both reading forms retain 9.5 points. `BOOK_LAYOUT.tsv` records the language-and-form-specific choice; `reports/III_FULL_BACKMATTER_POLICY.json` contains the exact inverse, comparison and visual evidence. Together with the separate French full Book I decision above, this explains the two 9-point exceptions.

## OD-040 — Preserve an oversized checkpoint as one verified archive through a bounded transfer

**Case.** The225-minute checkpoint05 attempt exhausted its scratch volume; those incomplete bytes remain untouched. Retry06 produced one complete823,847,472-byte ZIP, but the ordinary file service accepts at most512MiB per uploaded file. A Google Drive upload was rejected by automatic approval review, which did not accept the authorization in the supplied prompt; the rejected upload was not bypassed.

**Options.** Omit evidence; change existing checkpoint bytes; leave the completed work without durable protection; or preserve the one archive unchanged using ordered byte-range transport pieces within the ordinary file service.

**Decision and reason.** Preserve every byte of the single checkpoint06 ZIP through two transport pieces. These are not independent archives and add no new checkpoint interval. Concatenation in the manifest order reproduces exactly the original ZIP and SHA-256. The complete named ZIP remains available as one file; no archive member or checkpoint was overwritten, renamed or removed. This keeps the entire edition recoverable while respecting the upload size limit and the rejected external destination. Apply the same lossless transport to any later oversized checkpoint or final ZIP if a single-file durable upload remains unavailable.

**Evidence and recovery.** `reports/CHECKPOINT_06_TRANSPORT.json` contains the original and per-piece sizes, hashes and durable file identities. `scripts/archive_transport.py join MANIFEST --directory PARTS --output ARCHIVE_EDITION_1_checkpoint_06.zip` verifies every piece and the reassembled original. The final publication deliverable remains one ZIP; the pieces are a persistence transport only.


## OD-050 — Preserve diagnostic caption PDFs as lossless encoded evidence

**Case.** Four small before/after caption fixtures were retained in checkpoint 06 as PDFs, but the final delivery requires every delivered PDF to be a publication. The fixture masters, logs, measurements and reviewed comparison images are diagnostic evidence; their PDFs are not book or sample publications.

**Decision.** Preserve the original four PDF byte streams outside the publication tree and replace only their final-package copies with canonical base64 text and a path/hash manifest. The exact paths are `reports/caption_keep/before_reading/test.pdf`, `reports/caption_keep/after_reading/test.pdf`, `reports/caption_keep/before_full/test.pdf` and `reports/caption_keep/after_full/test.pdf`. Each has a corresponding `.pdf.b64` file. The four originals total 273,349 bytes. No publication PDF, manuscript source, generated book master or existing checkpoint ZIP is changed.

**Verification and recovery.** `reports/caption_keep/PDF_EVIDENCE.json` records original and encoded sizes, SHA-256 hashes and paths. `scripts/caption_pdf_evidence.py` verifies canonical base64, decoded PDF signatures, lengths and hashes; decoding is restricted to an output directory outside the publication tree. Earlier diagnostic reports keep their original PDF identifiers, which the manifest resolves to these recoverable bytes. Run from the package root:

```sh
python3 scripts/caption_pdf_evidence.py verify --edition .
python3 scripts/caption_pdf_evidence.py decode --edition . --output-dir ../restored_caption_fixtures
```

The checkpoint-retention audit permits encoded retention only for these four exact diagnostic paths, and only when the decoded bytes equal the corresponding original ZIP member byte-for-byte. Every other missing checkpoint path still fails. The publication release gate recursively follows packaged directory links and checks both PDF suffixes and actual PDF signatures; the only permitted PDF paths are the 28 books and four sample forms. Encoded evidence is documented as evidence and is not presented as another publication. The completed retention and release checks record the resulting status; existing checkpoint bytes remain immutable.


## OD-051 — Carry actual body-page inspection through front-only renumbering

**Case.** A compact editorial front removes one physical contents continuation without changing the manuscript body. All subsequent folios and index page numbers change. The ordinary same-physical-page, whole-PNG identity gate therefore cannot transfer otherwise unchanged actual body-page inspections.

**Options.** Inspect every selected body page again; accept unchanged source text alone; or prove that every pixel previously inspected is unchanged except for the separately verified numeric folio. Unchanged source text alone is insufficient because layout can still change.

**Decision.** Use a separate, narrowly bounded proof in `scripts/carry_front_renumbered_review.py`. For each proposed transfer, the previous review must be accepted under the previous PDF hash; its actual-view PNG must exactly match a fresh rendering of that PDF. The new PNG must exactly match the delivered PDF rendering. The page dimensions must agree. The entire page raster must then be identical, with the sole allowed exception being the union of the old and new centered numeric-folio glyph boxes, expanded by two points for antialiasing. Both numeric values must equal their respective physical page number minus the title leaf. No other text, vector stroke, or image may intersect the allowed mask. All source text, diagrams, running heads, marginal labels, and remaining page pixels must match exactly. A failure receives a fresh actual view. Front pages, changed index/provenance leaves, and all other nonmatching pages receive fresh actual inspection.

**Reason and evidence.** This preserves actual visual-inspection provenance while checking the one intentional numbering change independently. It does not infer visual identity from a matching source file or a successful build. The transfer reports record both PDF hashes, both rendered-image hashes, exact mask coordinates, verified old/new numbers, the identical remaining-raster hash, and the previous actual-view finding. `FRONT_REVIEW_CARRY_GUARD_TESTS.json` verifies the permitted folio-only case and rejects both changed body text and non-folio vector ink inside the proposed mask. The earlier strict whole-image carry remains unchanged for all other cases.


## OD-052 — Compact complete editorial fronts in Books III, IV and W

**Case.** Each of the twelve forms of Books III, IV and W left a short contents continuation on a mostly empty third physical page. The reading guide and complete contents could fit together on the page after the title through local metadata typography.

**Decision.** Three explicit rows in `FRONT_LAYOUT.tsv` apply to all four forms of those books. Book III uses a 9.5-point guide with 11.2-point leading and 9-point contents with 10.5-point leading. Books IV and W use a 9-point guide with 10-point leading and 9-point contents with 9.8-point leading; their extra chapter-entry gaps are removed. Heading and surrounding gaps are recorded explicitly. The generic builder confines these declarations to a group ending before the first manuscript chapter. No scaling, source-page change or shared-style change is involved. Book VI retains the two contents pages required by its complete entries.

**Preservation and outcome.** The twelve front-only comparisons retain every nonspace glyph. Settled contents retain the exact ordered titles, levels and destinations, with numeric page references shifted by one. All twelve generated manuscript-and-backmatter suffixes remain byte-identical, and the body glyph comparisons have zero additions or omissions. The other sixteen book masters and all four sample masters remain byte-identical. Every affected publication loses exactly one front page: the final thirty-two PDFs contain 4,754 physical pages, comprising 4,666 book pages and 88 sample pages. Each compact final contents page was actually inspected. Body-page review through the folio change follows the separate bounded proof in OD-051; changed index and provenance pages require fresh inspection.

**Evidence.** `reports/front_metadata/FRONT_METADATA_FIX.json` and its companion explanation bind the profiles, final hashes, contents comparisons and actual front views. `reports/front_metadata/RECONSTRUCTION_MASTER_IDENTITY.json` independently verifies the exact twelve changed and sixteen unchanged book masters. `reports/REBUILD_FROM_OVERLAY.json` reconstructs all twenty-eight delivered masters by both source routes. Final navigation, margin labels, canvas bounds and visual reviews remain separate publication gates; front compaction alone does not establish them.


## OD-053 — Recover supporting evidence after loss of temporary execution storage

**Case.** Checkpoint 08 completed and passed ZIP integrity checks, but the execution environment failed before its durable transfer completed. On recovery, temporary storage was empty. The 32 final publication PDFs, all 32 masters, the source overlay, standard, map and all 126 files bound by the final global publication report remained on persistent workspace storage and matched their pre-failure hashes. The completed but unsaved checkpoint 08 could not serve as the recovery source.

**Decision.** Restore the exact bytes of the latest durably saved checkpoint, 06, from its verified ordered transfer pieces, and install only missing members. Preserve newer surviving files. The restoration recovered 13,451 files (1,137,464,650 bytes) and left 5,595 existing members intact. Keep the four caption-fixture PDFs in their already verified lossless encoded representation. Preserve the original pre-failure release reports before regenerating any recovery-dependent reports.

**Reconstruction.** Recreate missing final renderings from the unchanged final PDFs. Recover review selections and findings from the surviving exact-PDF-bound review attestations, transfer proofs, final publication ledger and typesetting report. A reconstructed plan is identified as reconstructed and receives its own new hash; it is not presented as the original plan bytes or as a new actual inspection. Previously accepted views remain tied to precisely the same PDF bytes. Any observation that cannot be supported by those surviving records requires fresh inspection. Reconstruct missing front-metadata comparisons from exact old-master reconstruction and the surviving final masters, PDF hashes and preservation proofs. Rebuild only the four cote 77 corpus tests whose current post-checkpoint logs were lost; preserve the older restored records separately.

**Verification and scope.** `reports/CHECKPOINT_06_RESTORATION.json`, `reports/RECOVERY_STANDARD_EVIDENCE.json`, `reports/RECOVERY_FRONT_METADATA.json`, `reports/RECOVERY_VISUAL_REVIEW.json` and `reports/ENVIRONMENT_RECOVERY.json` document the recovery and its bounds. The final checkpoint-retention check covers all successfully saved checkpoints, 01–04 and 06; failed or unsaved attempts are explicitly recorded in `reports/CHECKPOINTS.tsv`. The pre-failure retention report, including its then-present temporary checkpoint 08, is retained as historical evidence rather than silently treated as a current archive. No publication, manuscript reading, source repair, map placement or printed build date is changed by recovery.
