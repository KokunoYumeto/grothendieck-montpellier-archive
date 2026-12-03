# Decisions applied consistently

## D01 — Governing inclusion record
`records/PAGES.tsv` is the authoritative list of 925 page files. Forty-eight entries in `records/HELD.tsv` also occur in that list, and their source files are present. They are included, and the contradictory hold reason is reported as a superseded record in the book provenance table. The only absent held pages are 81_scan015, 81_scan054 and 81_scan055.

## D02 — Original checker versus explicit translation rules
The supplied checker is run unchanged. Its regular expressions do not recognize every permitted expansion of shorthand and can mistake a TeX row-spacing bracket for a display opener. Genuine fidelity defects are repaired. A legitimate translation is not corrupted to satisfy a false positive; each remaining case is documented by source page and line in REPORT_EXCEPTIONS.md and checked separately. This resolves the conflict between the explicit translation rules and the narrower wording of the original-checker exception condition.

## D03 — First reading
A first-reading notice is printed whenever either the English-state field explicitly calls the page a first reading or the French-base field is `Pro first reading`. The broader rule avoids implying scan verification that the provenance does not record.

## D04 — Third-party printed material
The specific exclusion of somebody else’s printed sheet takes precedence over printing every supplied text in the books. Every PAGES record remains represented by a linked scan marker. Clearly identified third-party printed sheets receive an omission notice and an entry in the omissions list; their complete requested page translations remain in english_new. The same rule covers Hoang Xuan Sinh’s annotated article (103 scans 2–7): the sender note does not establish who wrote the annotations, so authorship is not invented.

## D05 — Mathematical checking
Reading, translating and typesetting are not proof checks. Only actual targeted reasoning or computations are recorded as checks; all other statements remain unverified in this run. No mathematical statement or possible manuscript slip is corrected in the editions.

## D06 — Build scope
BOOKS.tsv has nine rows, so nine sets (36 PDFs) are built. The prompt’s reference to six sets is treated as an obsolete count.

## D07 — Source duplication
The deliverable excludes the attached ZIP, untouched French page files, source metadata, example files and downloaded TeX packages. Explicitly requested translations, annotated masters and editions are included, including unchanged English pages. Rebuilding from raw pages uses the original attachment as an external input.

## D08 — A homotopy term
The unlisted French term `homotopisme` is translated consistently as `homotopy equivalence`; `équivalence faible` remains `weak equivalence`. The author’s pages already written in English are preserved byte for byte.

## D09 — Family-specific glossary alternatives
Where the supplied glossary expressly distinguishes EGA/SGA terms (inductive/projective limit, filtered) from the stacks family (direct/inverse limit, filtering), the stated family rule takes precedence over the general demand for one word globally. Mathematical context and grammatical inflection do not create competing terminology.

## D10 — Full-edition register and large passages
Every differing mark is represented by a four-argument variant in the shared master. The full edition displays its complete manuscript form, and each register entry links back to that exact passage, states the edition-fragment line locator and kind, and describes the reading operation. This avoids reproducing entire cancelled diagrams and paragraphs a second time in the register. VARIANTS.tsv also retains both exact forms, including every alternative. Nested variants keep their own identifiers.

## D11 — Marks suppressed in the reading edition
Doubts and illegibility marks wholly inside an omitted deletion, or in a nonselected alternative, have no printed reading-edition passage to link. They are counted as suppressed source marks, while every surviving mark and each scan number must be linked. The scan number continues to provide access to the whole original sheet. The full edition exposes all those marks.

## D12 — Program listings and mixed sheets
A printed program listing is not attributed to someone else without evidence. Listings supplied with the author's mathematical notes and corrections remain in place; a mixed sheet is never omitted merely because it contains machine-printed material. Specific named third-party articles and notices are treated under D04.

## D13 — Author's emphasis and notation labels
The reading edition retains the author's own underlining as emphasis. Only doubt receives the faint dotted editorial underline. Conventional mathematical labels such as can., def/déf, AU and ACU are notation, whereas ordinary prose abbreviations are expanded under the translation rules.

## D14 — Fonts
Normal text is 11pt. The tiny and scriptsize source requests are raised to 8pt in the books so that reproduced diagrams and printouts remain readable; no global reduction is applied. Explicit source scaling is audited separately and repaired locally if it would reduce a formula or drawing below seventy percent.

## D15 — Original-English status is a language flag
The registry labels some mixed-language sheets and a Hartshorne letter as already English. That field does not establish authorship. Those English page files remain byte-identical as instructed; named third-party mechanical sheets are excluded from the books under D04. Original English passages embedded in other pages likewise retain their wording and spelling.

## D16 — Conditional equivalence and strict graphs
French ssi/sss is translated as “if and only if”, one of the expressly permitted glossary forms. The author’s existing English “iff” is retained. The author’s “graphe strict” is “strict graph”: later notes expressly allow loops, so replacing his term globally by “simple graph” would be inaccurate.

## D17 — Mathematical text fonts
The books retain the source distinction between script and calligraphic alphabets, using mathrsfs with Unicode mathematics. The optional mathtools package was removed after a minimal compilation demonstrated a package interaction that broke operator names in aligned formulas. The standard amsmath commands used by the source remain available. Legacy AMS glyphs supply the exact black-triangle and diagonal symbols absent from Latin Modern Math.

## D18 — Margin fitting diagnostics
Margin-note measurement creates temporary boxes that are discarded when a note is moved into the text. Their overflow is counted separately from printed boxes; actual overfull boxes retain the engine’s numeric diagnostic. Both left and right margin columns fit within the sheet, including the author’s explicit reversed margins.

## D19 — Institutional service notices within computer output
Cote 105 scan 17 contains only explicitly identified JESNEWS/C68 Cadarache and IBM Saclay institutional service announcements. Its scan and manuscript-page marks remain, with an omission notice. In scan 26, only the fourth-column institutional announcements on source lines 6–37 are omitted; the three timestamp/status columns and all subsequent computing log data remain. This is the same authorship rule as D04, applied to a mixed log without discarding the whole sheet. The requested page translations remain complete.

## D20 — Invisible diagram duplicates
Some source drawings deliberately include phantom copies of marked text to retain a deletion annotation while drawing a separately visible overlaid label. These are retained in the full master. Every full-edition doubt/illegibility register entry has its own scan link under the same source identifier, so even an intentionally invisible duplicate is linked without adding another visible mathematical label. Reading-edition suppression is determined by projecting the master, before counting its expected links.

## D21 — Cached underline decorations and link identity
Lua-ul caches some decorative rule boxes. A cached decoration can retain an attribute from an earlier scan, although the visible passage's link points to the correct current scan. The link collector now accepts nested source identifiers only when they belong to the same scan as the enclosing visible run. Source pages are separated by explicit page breaks, so no legitimate cross-scan passage is removed. Every final annotation is independently checked against the exact viewer URL in PAGES.tsv; counts refer to source marks, not cached decoration artifacts.

## D22 — Graphic cancellation strokes
Reading/full selection follows the diplomatic deletion and insertion macros supplied in the transcription. Free drawing strokes whose semantic deletion extent is not encoded remain drawn; the typesetting does not infer a new range of cancelled words from a curve or cross-hatching without the scans. Structured deletions are omitted in the reading edition, including those nested inside doubts. This preserves uncertain cancellation extents for the next scan review.

## D23 — Monochrome reading editions and named colors
The reading-edition instruction forbids chromatic ink. Where the supplied drawing explicitly uses red or green, the generated reading form locally renders that ink in black; the full form retains its supplied color. Literal author prose such as “marked in green” is unchanged. Gray editorial doubt rules remain faint. A PDF path/text RGB audit verifies the reading editions.

## D24 — Readable machine-printout grids
Several supplied TikZ printouts place adjacent baselines only 0.14–0.24 cm apart. With the common readable 8 pt monospaced font, that geometry overlaps the lines. Local edition repairs enlarge the grids and place wide banners in landscape, preserving every node, character and path. Tall machine arrays become breakable longtables; only four wide ASCII listing sections use local 10 pt type, above the 70% floor. Computing content is not guessed or corrected.

## D25 — Source syntax required for compilation
Bare mathematical symbols inside deleted text receive missing math delimiters; nested underlines receive explicit argument groups; invalid ellipse radius separators receive TikZ’s valid “and” separator; a literal bracketed matrix cell receives protective braces. These are edition-only syntax changes. The raw French and line-aligned English page files keep their source content, and every repair has exact target/replacement evidence.

## D26 — French first-reading notices on landscape pages
The longer French notice initially extended approximately 3 pt beyond the sheet on 17 landscape pages. It is broken between its two unchanged words, “première” and “lecture.” The note remains beside the scan number with its existing link; no first-reading status changes.

## D27 — Compact audit evidence without duplicate source pages
Layout audit tables retain before/after SHA-256 values and changed-line hunks rather than complete before/after pages. Redundant whole-page layout rows in CHANGES_EN similarly retain exact changed-line snippets, physical-line counts, line spans and original/revised hashes. Row coverage and the original checker output are unchanged. This meets the audit requirement without duplicating complete supplied page files outside the explicitly requested translations and editions.

## D28 — Limits of mathematical check events
A targeted proof check can be a local type, sign, range or adjacent-formula consistency check; its outcome states that scope. There are 354 such targeted events and 3 computation/certificate events. No translation-only reading or typesetting operation is counted as a proof check, and statements without a recorded event remain unverified in this run. Proposed corrections stay exclusively in the suspect-reading audit.

## D29 — Line locators in the variant register
The optional line locator in the printed full-edition register and VARIANTS tables counts lines in the processed edition fragment, after documented local syntax and layout repairs. Display reflow can shift that locator from the raw diplomatic file. Stable source IDs and linked scan addresses are the primary identifiers. Translation, terminology, checker-exception and suspect-reading audits continue to use original page-file line numbers. Renumbering the register to suggest unmodified raw-file coordinates would be misleading; the distinction is explicitly documented here and in README.

<!-- MERGED REVIEW DECISIONS -->

# Decisions from the page reviews

## review_mixed

# Review decisions

- Conventional AU/ACU/AUC structure acronyms are retained consistently after their source definitions.
- Incomplete or unrecognized lexical fragments remain literal when no secure expansion follows from context (including v. f., flagged separately).
- A source-spanning word receives an English source-spanning word: 103_scan006–007 obli-/ge.
- Full diplomatic marks and even repeated identical translated alternatives are retained.
- Exact source-English passages remain unchanged; spelling normalization applies only to translated prose.

## Quillen notes and English source sheets
All 63 pages of162-5 were read in full. Scans51–56 are the printed Quillen article on Hermitian forms; scans58–69 are the signed Quillen typescript on Adams’s conjecture. These were reported to the book builder as third-party sheets. The full English page tree retains their original wording, including French noun “drapeaux” in66. Scan20 is an unsigned publication list and attribution remains open. The repeated notes in111 and162-5 were read independently; duplicate likely defects each have their own page/line audit row. Some source text is truncated at a line edge; such fragments were retained, never silently completed. The corrupted inserted “ann...xp...gradués” in46 was translated with the same seven uncertainty/deletion marks and its unexplained p retained.

No raw bilingual reading dump was saved inside deliverable; batch output was read in the tool results only.

## SGA and EGA correspondence
All92 pages of37 were read. The English of54–55 byte-matches both source trees, including its French marginal note; these pages are signed R.Hartshorne despite metadata saying “already English”. Original English text on34–35 and English halves of bilingual lists41–45 are also preserved. Bibliographic p./l. labels in translated French were expanded. English labels and punctuation in original-English passages were not normalized. “Exposé” is lecture throughout translated text. “Type fini” for modules over a ring means finitely generated; for sheaf-theoretic O_X-Modules it remains finite type because generation is local, not global. “Canular” is translated as mathematical error and “canulé” as bogus; no allegation of intentional deception is introduced. Unreadable fragments and ambiguous abbreviations remain in the terms notes.

Some source formulas contain bare blanks instead of arrows or signs. They stay untouched in English; likely omissions have exact page/line entries in SUSPECT_READINGS. The B-linear independence claim on93 was locally checked and refuted; only the audit records the counterexample. No edited English formula repairs that proof.

## Final mixed review

All 321 assigned pages were semantically read: 37 (92), 78 (129), 103 (16), 134-1 (5), 111 (16), and 162-5 (63). The five missing English pages in 78 were translated and audited. Each current English physical line count equals its French source. There are no hunks in the supplied HUNKS table; fidelity/layout repairs have hunk 0 and explanatory notes.

The glossary explicitly translates the prefixed one-half glyph as semi-; the earlier exploratory literal half-simplicial rendering on37_scan039 was therefore reverted to semi-simplicial and audited. The shared homotopisme term is homotopy equivalence. The shared ssi/sss term is if and only if. Genuine local mathematical checks are distinguished from semantic reading: no PAGE_REVIEW entry claims to prove its page.

Source ambiguities, including apparent mistakes in the cyclotomic computations, are retained. The mathematical counterexamples and type checks in CHECK_EVENTS apply only to their cited statements, not to an entire page or theorem corpus.

The original checker reports 18 formula-only false positives, fully itemized in exceptions.md and EXCEPTIONS.tsv. All other checker categories and all physical line counts pass. The two assigned metadata-protected English pages byte-match both source trees.

## AR78 final typesetting

The 14 scoped replacements in layout_repairs.json affect only edition generation on nine source sections: scans 021, 030, 077, 110, 113, 115, 124, 126, and 128. They allow prose to wrap, isolate a ruled block, make cancellation-only line breaks legal in the reading edition, break long identities at existing signs, and give nested uncertainty/illegibility marks complete direct PDF annotations. The source French and english_new page files are untouched by this typesetting work.

The final release audit found a pre-existing source resize reducing the complete identity on 78_scan110 line 43 to 60.289%. It is replaced by three aligned rows at existing plus/equality signs, with every term and mark retained at natural size. The final AR78 scale-log check contains no factor below 70%.

On scans 030 and113, the selected first alternative of an unsure mark is itself an illegible mark. A local hbox/strut wrapper preserves all alternatives, marks and source IDs while making both parent and child appear in a direct PDF annotation. Final geometry checks confirm that all 40 dotted strokes across the four reading cases, including their half-stroke widths, lie within the actual annotation rectangles. The checker and common style were not changed.

All four final AR78 editions compiled in two successful passes against the final shared style (SHA256 b0e30ca76a63fbe1091685aa2586fdd19751a0fb5d369c89ff4de55320b6b0c4). Each final log has zero boxes above 2 pt and zero missing characters. The largest residual box excess is 0.02478 pt. The unchanged strict PDF checker reports zero missing annotation IDs, wrong scan URLs, missing/unlinked source markers and items outside the sheet.

The completed visual sample comprises 195 PDF pages: French full 57, French reading 42, English full 54, and English reading 42. It includes every PDF page belonging to the historical overflow sections, all local repair sections, and distributed samples. Comparing every one of the 666 old/final PDF page rasters found exactly 12 changed pages; all 12 were opened individually and inspected. Of the prior 191 observed pages,183 unchanged rasters carried their observation forward and8 were re-opened; four newly selected continuation pages were also inspected. The four final nested-link detail crops were examined at five-times enlargement. All final PDF and image hashes match the records.

Exact coverage and findings are in VISUAL_REVIEW.tsv and TYPESETTING_AR78.md; the reproducible validation summary is in TYPESETTING_AR78.json. The complete raster comparison and nested annotation geometry are in audit/release_review/AR78_RASTER_RECONCILIATION.tsv and AR78_NESTED_LINK_FINAL.json. Register/VARIANTS line numbers are positions within the processed edition fragment after layout substitutions; stable source IDs and scan links are the canonical locators. Raw translation and suspect-reading audit line numbers remain those of the original French page files.

## review_topology

# Review decisions: cotes 79 and 81

## Scope and completion

All 342 supplied pages assigned to this review were read semantically in French and paired English: 293 in cote 79 and 49 in cote 81. PAGE_REVIEW.tsv contains one row per page, including source pages consisting primarily of diagrams, tables, or printed administrative sheets. This is coverage of reading and translation, not a claim that every mathematical assertion was proved. The nine missing translations are 79_scan002, 071, 236, 241, 274, 288, 290, 292, and 297; all were written in English and checked against the exact French line count.

There are no HUNKS rows, and no assigned page has the “older, its first French not at hand” state. Additional fidelity/layout corrections in existing English are therefore recorded as hunk 0 and described individually. All supplied French files remain untouched. English page files keep all mathematical slips, doubtful readings, alternatives, deletions, insertions, manuscript marks, and diagram code, apart from the expressly required translation of words in labels. Physical English and French line counts agree on all 342 pages.

## Rules versus the supplied checker

The original checker flags 27 pages (26 in cote 79; 1 in cote 81). Each is individually listed, with stable source lines and exact short excerpts, in exceptions.md and CHECKER_EXCEPTIONS.tsv. The flags concern mandatory word-sign expansion, superscript abbreviation expansion, ordinary words in unmasked diagram/parbox/rlap labels, movement of an inserted adjective expressly authorized by TRANSLATION_RULES, or a parser defect that mistakes row spacing for a display opener. The decision is to obey the explicit translation rules, retain the original checker and its honest reports, and document every conflict. Reintroducing French signs to suppress a flag would make the translation less faithful to the rules.

The checker is a structural aid, not a proof of fidelity: its masking of complete transcription marks can hide mathematical differences inside those marks. Semantic reading and targeted comparisons therefore accompanied it. Three late true discrepancies were restored to the French exactly: an escaped closing set brace at 79_scan143:17, the conventional can label at 79_scan166:35, and the unfinished tag at 79_scan267:7. The notation Et at 79_scan281 was also restored after detecting a translator’s ordinary-language substitution.

## Terminology and abbreviation boundary

TERMS_CHANGED.tsv records every applied terminology edit, and TERMS_ADDED.tsv records the choices made for terms absent from the supplied glossaries. The final choice for graphe strict is strict graph. A provisional simple graph normalization was reversed after the full context showed a star-injectivity condition and expressly allowed loops (79_scan205 and 79_scan214:20). Both operations remain in the audit history; strict graph is the final text. Repère is frame, antipodisme is antipodism, commutant is centralizer, double pyramide is bipyramid, and non panaché is unmixed. Application antipodique remains antipodal map, and mathematical group order remains order while vertex/face incidence order is degree. The chosen spellings are semi-local, semi-symplectic, semidirect, and bicircularization.

Conventional operator and arrow labels can/can. and déf/def retain their exact source form as mathematical notation. Ordinary prose abbreviations and ordinary adjectives in labels are expanded. The ordinary label surj. is therefore surjective; cart. describing a square is cartesian. The conjunction ssi/sss is translated if and only if consistently; mathematical commands such as \iff remain unchanged. The parent’s shared choices homotopisme -> homotopy equivalence, produit fibré -> fiber product, and module de type fini -> finitely generated module apply where those phrases occur.

An abandoned prefix inside a deletion is not silently completed when several expansions remain possible. NOTES.tsv lists these cases, the uncertain retained forms, institutional abbreviations, and author terms needing explanation. Complete alternatives are translated even when another alternative is an uninterpretable fragment. All alternatives remain separate, including two French readings that translate to the same English word. At 81_scan041:3, the two entire doubt groups change order for English adjective placement; their 2 and 5 alternatives remain intact.

## Protected own-English metadata

The records mark 81_scan010, 81_scan011, and 81_scan013 as already English. Their delivered English is byte-for-byte identical to the supplied English, as explicitly required. This metadata conflicts with visible non-English content: 81_scan010 includes ou labels, and 81_scan013 is substantially a French/German table. The decision is to honor the explicit state instruction rather than infer authority to retranslate a protected page. This conflict is recorded rather than concealed. The diagram-label ou on the unprotected 81_scan012 is translated or.

## Third-party printed sheets and inclusion

All nine missing English pages were translated, including the third-party sheets, to complete english_new. The books should retain a scan marker and an explicit omission notice for the four full-page third-party printed sheets: 79_scan288 (teaching-committee notice signed J.J. Moreau, lines 10–24), 79_scan290 (differential-geometry seminar notice announcing P. Molino, lines 10–14), 79_scan292 (seminar notice announcing C.-C. Chou, lines 10–18), and 79_scan297 (university doctoral-defense form for André Touboul, lines 19–72, signed A. Gentil). These identifications are strongly supported by the transcribed letterheads, named authors/speakers, administrative headings, and signatures; scans are not supplied, so visual provenance cannot be independently checked. The specific exclusion of somebody else’s printed sheet takes precedence over the general all-page-content rule for the books. Their scan markers remain represented in coverage. 79_scan296 is retained: it contains Grothendieck’s mathematical text with only a small printed address label, not a full-page third-party sheet.

PAGES.tsv is the inclusion authority. Rows also present in HELD.tsv are not thereby removed. For cote 81 only scans 15, 54, and 55 are absent from this package; no supplied assigned page was omitted from the translation review.

## Suspected readings and check events

SUSPECT_READINGS.tsv records likely local language, index, type, sign, or arithmetic slips, with the proposed reading and confidence. It excludes mere unusual wording. Without scans, attribution to transcription versus author remains explicitly uncertain in most cases. No proposed mathematical correction was inserted into English. CHECK_EVENTS.tsv records actual targeted consistency/type/index checks and computations, including successful computations where performed. It does not upgrade ordinary reading to a mathematical verification or assert a general independent proof of this material.

## Reproducibility and helper scripts

audit.py supplies line-indexed audit operations. view_batch.py was used for full paired reading in manageable batches; it prints comparisons and saves no source dumps. write_missing.py records the initial nine translations. normalize_lines.py and consolidate_terms.py document earlier implementation steps and are historical work scripts, not a clean replay against final output: in particular, some replacements have subsequently been refined and preserved in the audit history. finalize_audit.py regenerates the derived exception, note, term-choice, and verification files and asserts complete review/translation coverage. The unchanged supplied check_pages.py is run from source/tools; it is not copied into the deliverable.

The audit directory contains only English changes, short diagnostic excerpts, derived registers, decisions, reports, and our helper code; it does not contain raw full-page French reading dumps or copies of the supplied sources. Edition-only syntax/layout proposals, when prepared, are kept separately in layout_repairs.json for the parent build process to apply and record.

## review_categories

# Review of cotes 105, 106, 107, 161-2, 161-3 and 161-4

## Coverage and method

Every one of the 262 assigned French pages and its English counterpart was read in manageable paired batches. `PAGE_REVIEW.tsv` records each page once: 48 in 105, 16 in 106, 25 in 107, 99 in 161-2, 46 in 161-3 and 28 in 161-4. Reading included displayed mathematics, diagram labels, deletions, insertions, alternatives, marginalia and original English passages. It did not constitute a general proof verification. The supplied scans were unavailable; no manuscript reading was decided anew.

All 48 pages designated “older, its first French not at hand” in this scope were compared directly with current French. Their fidelity changes have hunk 0. The supplied HUNKS table contains no actual hunks. Repairs to other current pages also have hunk 0, with notes identifying current-French fidelity, line-alignment, original-English restoration, or a new-translation correction rather than implying an unavailable earlier-French comparison. The broad provisional change-kind labels were replaced with applicable row-level categories; notes identify restored mark counts and physical line alignment where relevant.

The seven missing English pages were written here: 161-2 scans 058, 063, 064, 065, 067 and 068, and 161-4 scan 003. Scan058 contains mathematics only; its English is therefore necessarily the same mathematics. All others have the French prose translated. The final checker caught an accidental double-prime escape on scan063 and malformed helper-string output on scan003; both were corrected and the affected translations reread. These intermediate corrections remain in the audit history. All 262 English pages now have exactly the physical line count of current French.

The source French has not been edited. Later book-generation syntax and layout repairs are separate from these diplomatic page translations.

## Terminology decisions

The supplied global glossary was searched by script for all 107 rows and their lexical forms, including plural forms, accents and manuscript abbreviations. `GLOSSARY_COVERAGE.tsv` records each search pattern and count; `GLOSSARY_CONCORDANCE.tsv` supplies aligned locations and short contexts. The automatic cue check is a candidate finder, not a mathematical or linguistic verdict. Its remaining candidates were read: they are mathematical notation, context-dependent senses, interrupted phrases, original English, or explicitly unresolved fragments. Examples include `Pt` and `Th` as category notation, `car.` meaning characterization or the conjunction “for,” and `carte` meaning a computer card. Full semantic coverage is recorded separately in `PAGE_REVIEW.tsv`.

The following choices were applied in French-origin prose and logged in the terminology tables:

- French ssi/sss is **if and only if**. The author's original English **iff** remains unchanged.
- Direct/inverse limits and filtering are used in stacks, universal-category and topos passages (105–107, 161-2, 161-3). The algebraic-geometry course (161-4) uses the family's inductive/projective limits and filtered. Mathematical limit symbols remain unchanged.
- Explicit cône projectif and cône inductif are **projective cone** and **inductive cone**. An unqualified cône remains **cone**; source qualifications are not silently supplied or deleted.
- Produit fibré is **fiber product**, including 2-fiber product. Catégorie fibrée remains **fibered category**. An original English “fibered product” is preserved.
- General categorical noyau/conoyau of a pair is **equalizer/coequalizer**; algebraic, additive and group kernels are **kernel/cokernel**. The author's `Ker`, `Coker`, `ker`, and `coker` notation is retained.
- An algebraic module over a ring of type fini is **finitely generated**; de présentation finie is **finitely presented**. A sheaf or O_X-module of finite type retains **of finite type**, since that is a local sheaf condition. Schemes, algebras and morphisms retain their finite-type terminology.
- Mathematical paquet is **collection**. Grand devant a cardinal is **large compared with** that cardinal.
- The author's analyseur is **analyzer**; pseudocorps is **pseudofield**; pro-représentable is **prorepresentable**.
- Modulaire is **modular**, and classifiant is **classifying**; their distinction is retained even where the objects serve similar universal purposes.
- Topos/catégorie ponctuel is **one-point topos/category**; ensemble ponctuel is **singleton set**. The author's punctual object/subterminal-functor notion is **punctual**, not a claim that every value is a singleton.
- Net/formellement net is **unramified/formally unramified**. Extension radicielle of fields is **purely inseparable extension**; a radicial morphism of schemes remains **radicial**.
- Homéomorphisme dans is **homeomorphism onto its image**. Topological ouverts are **open sets/subsets**; where the objects are subtopoi, **open subtopoi** is used when the context explicitly supplies the topos.
- American spelling is used in translated French. Lowercase noetherian, artinian and henselian is used in translated prose. Proper names and original English are preserved.

The shared homotopisme decision is homotopy equivalence. Instances of the author's English “homotopism” are not translations of French and remain as he wrote them. AU/ACU/AUC and names of categories such as Ens, Ann, Cat, Hom, Isom and Spec remain notation. A computer program's ordinary French output string is translated, while executable identifiers, numerical data and program syntax remain unchanged.

## Original English, uncertainty and fragments

Original English is preserved even when the record labels the page current or older. Full original-English page restorations include 105_scan036 and 161-3 scans035,037,039,049,053,055. Other pages contain mixed French/English passages; only their French prose was translated. For example, 161-3_scan041 retains its English marginal abbreviations, and 161-4_scan023 retains the English course introduction. British spelling and existing abbreviations inside those author-written English passages are intentional exceptions to the translation glossary.

All uncertainty alternatives are retained, including two alternatives that translate to the same English word. Recoverable abbreviations are expanded even when deleted, inserted or inside uncertainty marks. A word-sign for même or a superscript abbreviation ending is written out as the explicit translation rules require. Where the source fragment does not determine one expansion, the fragment is retained. `UNCERTAIN_ABBREVIATIONS.tsv` locates 64 such forms. This is not a claim that those source readings are correct; only likely actual misreadings, rather than unusual wording alone, are included in `SUSPECT_READINGS.tsv`.

## Mathematical checks and suspect readings

There are 92 suspect-reading rows. The English retains the French mathematics at every such location. The 89 check events comprise local type/index/adjacent-formula comparisons and two explicitly computed finite-set counterexamples. They do not certify the surrounding arguments. `finite_set_checks.py` reproduces the two cardinality certificates: 256 versus 16 at 107_scan014:L21, and 4 versus 2 at 107_scan016:L20. Purely linguistic suspect readings have no invented mathematical check event.

## Institutional printouts

On textual evidence, 105_scan017 consists entirely of institutional computing service notices: JESNEWS C68 CADARACHE and JESNEWS FR1, with IBM Saclay/NOS announcements. The parent book builder excludes their text, retaining scan/manuscript-page markers and an omission notice. On 105_scan026 the fourth array column of lines 6–37 contains GETIA/CISI/EDF computing announcements; the parent builder omits that notice column while retaining timestamps/status columns and the actual computing log at lines 38–64. Both English page files remain complete translations, as required for `english_new`. Other printouts are retained without assigning speculative authorship. No verified author-typed letter or typed-text heading was inferred from transcription format alone.

## Checker policy

The unmodified supplied checker reports 25 assigned pages for inspection and no line-count differences. All 25 are documented at 73 exact lines in `CHECKER_EXCEPTIONS.tsv` and summarized in `exceptions.md`. None is left unexplained. The remaining flags are required translations of word-signs/abbreviations, ordinary words in `texttt` or legacy `rm`, or the checker's non-nesting dollar parser. Reinserting French word-signs or abbreviations to obtain a false zero would conflict with the explicit translation rules. The parent records this shared decision in OPEN_DECISIONS. The original reports remain unchanged; no adjusted checker output is represented as the supplied checker's result.
