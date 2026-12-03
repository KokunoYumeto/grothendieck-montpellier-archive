# Advice for the Montpellier manuscript edition

**Written before Parts B–D, 2 December 2026.** This is advice about the supplied transcription, its publication machinery, and its editorial map. It is not a new reading of the scans and not a verification of Grothendieck's mathematical assertions. References below identify the supplied evidence; historical test results remain historical until this build repeats a test. Decisions that cannot be settled by that evidence are recorded in `OPEN_DECISIONS.md`.

The governing distinction should be between **the transcription as a record**, **a deterministic choice of printed form**, and **the organization of the works**. A successful compilation establishes none of the other two. Preserve the source record, make each permitted transformation inspectable, and build the four forms from the same corrected markup.

## 1. The macro standard

### A1.1. Make the package a semantic contract

**What and why.** Adopt one `archive.sty`, with an explicit reading/full option and stable scan context. A macro should mean the same thing on a handwritten sheet, a typescript, inside a formula, and inside a diagram. The five historical preambles disagree about commands that affect the reading, not merely the appearance: in particular `\over` can mean either a fraction or overtyping. The draft's substantially improved corpus compilation is evidence for its architecture, but not a certificate of fidelity (Claude, 2026a, §§1, 5; `standard/results/compile_draft_v5.tsv`).

**How.** Separate package semantics from book geometry. Define each public transcription macro once; keep the book layer responsible for titles, contents, scan indexes, and metadata. Support both package options and the draft's single Boolean switch. Set the current cote, scan, URL, and reading status before entering each source fragment. Retain the source's tokens in both forms; the switch determines which tokens print.

**Confidence and disposition.** High. Implement in C and D. Do not perpetuate machine-specific workarounds without reproducing their failure on this TeX Live installation. In particular, the draft's `mathtools` omission arose from its author's MiKTeX environment, not from a demonstrated incompatibility of the archive notation (Claude, 2026a, §1, line 66).

### A1.2. Specify both printed forms, including the awkward cases

The following is the contract, not a proposal to rewrite the readings.

| Macro or family | Meaning | Reading form | Full form |
|---|---|---|---|
| `\unsure{a}` | The supplied reading is doubtful | `a`, with a faint dotted underline linked to the scan | The supplied doubt marked in place and linked |
| `\unsure{a|b}` | Alternative readings, where the bar is an alternative separator | The first alternative, with the same linked dotted underline | All supplied alternatives, in their original order, at the same place |
| `\illegible{n}` | An unreadable extent, whose supplied count may itself be uncertain | Small `[...]`, linked | A linked illegibility indication retaining the complete supplied count |
| `\deleted{…}` | Authorial cancellation | Omitted without executing its contents | Content struck through, including nested marks |
| `\xout{…}` | Typewriter cancellation by repeated x | Omitted | Content and its cancellation represented in place |
| `\inserted[typed]{…}` / `\inserted{…}` | Authorial insertion; optional argument records its medium | Included as ordinary text | Included between angle brackets; its markup retains the medium |
| `\overtyped{old}{new}` | Old type overwritten by new type | `new` | Both readings, with the superseded one visibly canceled |
| `\handwritten{…}` / legacy `\hand{…}` | Handwriting on a typescript | Ordinary content | Content preserved; any visual distinction must not change its mathematical class or argument binding |
| `\margin{…}` | A marginal annotation, rather than an insertion | Present | Present; canceled portions obey the full-form rule |
| `\diagram{…}`, `\figure{…}` | Transcribed diagram or drawing | Same mathematical/drawing content, subject to the selected marks | Same content, retaining the full marks |
| `\uline`, `\uuline`, `\dashuline`, `\dotuline`, `\uwave` | Authorial underlining and its pattern | Retained | Retained; distinct patterns should remain distinct |
| `\scanpage{…}` | Archive scan number | Small linked margin mark | Same |
| `\mspage{…}` | Grothendieck's own numbering as transcribed | Small linked margin mark | Same, with any nested full-form marks |
| `\cotefile{…}` | Source-file identification | Represented by the book's text heading and scan context | Same |
| `\abbr{…}`, `\wordsign{…}` | Explicit semantic encodings of abbreviations and signs used as words | Print the supplied content | Same |

**What needs repair.** Draft v7 does not underline or link the reading form of a doubt; it typesets discarded deletions in a hidden box, which can still execute counters and marks; it renders `\uwave` as a straight underline; and its scan marks carry no URL or first-reading status (`standard/preambles/archive_standard_draft_v7_20261202.tex`, lines 47–63, 93, 117, 131–132). An old/new arrow alone is a poor cancellation signal for overtyping. The distinction between a note and an insertion must survive both forms: moving every marginal note into the reading stream without identifying it could make it look like a sentence of the main text.

**How.** Provide documented, tested rendering for each family and specimen references in `MACROS.md`. Use neutral black/gray marks, with no colored reading text. Suppress cancellations by selecting tokens, not by typesetting an invisible copy. Measure marginal notes and use a labeled small-text block at their position when they exceed three lines or contain a block that cannot fit. Keep the optional insertion argument in the source even when it does not print.

**Confidence and disposition.** High for the semantic contract; medium for the exact visual choice for a canceled large drawing, which needs a rendered specimen. Implement in C/D, with any surviving representational limitation disclosed explicitly. Do not silently substitute gray ink for cancellation if the resulting drawing no longer visibly conveys cancellation.

### A1.3. Protect mathematical binding and nested structures

**What and why.** A universal argument wrapper is unsafe. The corpus uses `\handwritten{\underline}{G}`, single mathematical relation signs, and delimiters whose partners lie outside the handwriting macro. It also places diagrams, paragraphs, and display mathematics inside transcription marks. Grouping a lone command can detach its argument; a token-list wrapper can change the category of `&` in `tikzcd`; an extra math atom can change spacing or superscripts. Draft v7 deliberately treats these cases differently (Claude, 2026a, §2; draft v7, lines 94–111).

**How.** Retain the draft's lone-command pass-through and distinguish mathematical and textual contexts. Use parsed, local changes where an alignment separator has to become `\&`. Keep a circumstance suite covering text, mathematics, nested marks, diagram cells, labels, lists, and long annotations, and test the actual source cotes in addition to synthetic specimens. A fix to one context must not redefine unrelated TeX primitives globally.

**Confidence and disposition.** High. Implement in C. Treat a future general TeX parser as a separate project; do not describe the present walker as a parser for arbitrary user-defined TeX.

### A1.4. Store link identity with the marked material

**What and why.** A page can now contain several scans. A shipout callback that uses only the *current* scan can link earlier material to the last scan or omit it. The earlier reader's Lua implementation filters marks against current cote/scan state, which becomes hazardous when the page-breaking policy is changed (`readers_so_far/ARCHIVE_READERS_2/style.tex`, Lua collection and link-run functions). The URL belongs to the individual mark, not to the physical PDF page.

**How.** Allocate a stable mark identity and bind its URL when entering the source context; carry that identity through line breaking and shipout. Audit logical visible marks against emitted links. Record annotation fragments separately: a wrapped doubt can have several PDF annotations, while a doubt inside a suppressed deletion should have none in the reading edition.

**Confidence and disposition.** High as a design requirement. Implement and measure in C/D. The historical reader reports are evidence of earlier work, not evidence that the newly built PDFs have links.

## 2. The normalizer and the gates

### A2.1. Limit automatic normalization to demonstrated markup equivalences

**What and why.** The strongest proposed rules are exact renamings and syntactic repairs whose scope can be proved from context. Generalized longest-prefix repair is not safe: an unknown command can be a locally defined symbol or a transcription problem, and choosing a familiar prefix can change the reading (Claude, 2026a, §3; `standard/normalize.py`, lines 49–97).

| Rule family | Decision | Reason and implementation |
|---|---|---|
| `\hand` → `\handwritten` | Automatic | Established alias, with command-token boundaries respected |
| Typescript `\over{old}{new}` → `\overtyped` | Automatic only in the established two-argument overtyping syntax | Never rewrite the fraction primitive merely because its name matches |
| Redundant `$…$` inside a mark already in mathematics | Contextual, narrow rule | Remove only a complete redundant outer pair; do not strip arbitrary dollars from mixed text/math |
| TikZ `ellipse (a,b)` → `ellipse (a and b)` | Only inside a recognized drawing command | Coordinate values and order remain unchanged; ordinary text saying “ellipse (a,b)” must remain untouched |
| End-of-line convention and final newline | Recorded format normalization | Do not pretend a decoded text comparison establishes byte identity; keep original hashes |
| Unicode normalization | No general silent rewrite | Canonically equivalent spelling can be harmless, but an indiscriminate character replacement is unnecessary for this delivery; record any exact needed change |
| Unknown command → longest known prefix plus letters | Reject as a general rule | Repair only a demonstrated occurrence, with before/after evidence in `FIXES.tsv` |
| Empty target cell → explicit empty group | Contextual markup repair | Do not invent a missing row, object, or arrow destination; a nonexistent target remains a review case |
| Split an uncertainty on every bar | Reject | Braces, math mode, escaped bars, absolute values, and nested alternatives matter |
| Rewrite abbreviations/signs into new semantic macros | Defer | Deciding whether a sign is a word requires evidence beyond the glyph's TeX spelling |

**How.** Keep source files immutable. Normalize into a working tree; emit the changed final fragments separately. Log each edit with the file, source location, exact before/after strings, and rule. Use a fixed-point process with an explicit convergence check, followed by a second run that must produce zero edits. Do not make a whole-document regular-expression substitution where a token/context test is available.

**Confidence and disposition.** High. Implement the safe subset in C. Record exceptional local repairs independently of reusable rules. Leave semantic re-encoding of abbreviations and sign-words to a later transcription round because it would require new editorial judgments.

### A2.2. Make gates complementary, not interchangeable

**What and why.** The original lint checks braces, unknown control sequences, mathematical mode, and diagram targets, but a successful run can still discard a reading or repeat a scan. Conversely, its heuristic warnings can flag valid local definitions. The current task needs gates for fidelity, provenance, coverage, compilation, and publication layout.

**How.** Use the following sequence: inventory and source hashes; parsed structural lint; normalization idempotence; exact edit journals; French/English mark and structural comparison; per-cote compilation in both forms and languages; map coverage with no unintended overlap; book compilation; PDF links and font/glyph checks; overflow and fill measurements; visual inspection. Preserve both the raw report and any reasoned disposition. A warning is not made harmless by renaming it; it needs either a correction or a specific explanation. Use the existing `tools/check_pages.py` as one cross-check, while retaining its limits for translated prose and legitimate notation differences.

**Confidence and disposition.** High. Implement in C/D. No gate in this list rechecks a theorem. Keep mathematical proof-check events separate from compilation and editorial checks. Historical corpus percentages and historical visual inspections must not be relabeled as this run's results.

### A2.3. Treat the seven English hunks as a controlled patch

**What and why.** Only five English pages are stale, all in cote 156-5. A wholesale retranslation would introduce unrequested variation and destroy the value of the supplied line alignment. One hunk changes a multi-line display's source layout, so a word-only patch is insufficient (`records/HUNKS.tsv`; `pages/fr_before/156-5/`; current French scans 045–049).

**How.** Read the old French, current French, and English together, apply each hunk once, translate the new French words inside new marks, and keep unaffected English intact. Record one row per hunk in `CHANGES_EN.tsv`, including cases where improved certainty changes only a mark. Check the resulting one-to-one line structure before general markup normalization. The glossary determines established terms, including the sign written for *même* (`terms/TRANSLATION_RULES.txt`).

**Confidence and disposition.** High. Implement in C/D, before the final English builds. This is a translation update, not a new scan reading.

## 3. The organization

### A3.1. Retain the programme, revise its placements from content

**What and why.** Keep the front door, Books I–VI, and the workshop. They serve the user's plan for readable editions of the parts of Grothendieck's programme. The nine volumes in the later write-up plan organize *results produced from* that work and therefore answer a different question (Claude, 2026b, §3). For example, an archival grouping can carry cote 160 into a broad homotopy cluster even though its actual group-scheme subject needs a different position in an edition of the texts.

**How.** Use stable book keys `D`, `I`–`VI`, `W`, preserve the map's chapter structure unless content warrants a change, and give every book and chapter parallel French and English titles. Remove “annotated” from an edition heading when the book itself contains no editorial commentary. Record original archive titles separately from editorial titles. Use cote and scan identifiers, not a shared volume number, to cross-reference the separate research-results volumes.

**Confidence and disposition.** High for this architecture; placement confidence varies by evidence and belongs in each map row. Implement in B/D. Do not claim that a complete transcription automatically supplies a complete codicological analysis.

### A3.2. Distinguish an independent text from a section of an argument

**What and why.** `UNITS_DRAFT_20261118.tsv` contains many overlapping ranges describing mathematical argument units. Importing them as independent texts would duplicate pages and manufacture bibliographical divisions. A new title sheet, declared length, date, or explicit codicological boundary is stronger evidence. Examples requiring real divisions include cote 36's title sheets at scans 035, 047, 060, 073, and 082; cote 77's titled/count-bearing starts at 002, 007, 021, 065, 089, and 127; and cote 10's distinct crystalline/Tannakian and other texts.

**How.** Retain one aggregate inventory row per cote. Add range rows for separately evidenced texts. Once range rows exist, the builder uses those rows and suppresses the aggregate row for actual content. Enforce disjoint executable ranges and complete coverage of the supplied scans. Each split records evidence, its relation to the previous placement, and any uncertainty in the boundary. Keep a text's scan order even if its manuscript pagination is discontinuous.

**Confidence and disposition.** High for the rule; medium where only notes rather than attached pages support an unseen cote's boundary. Implement evidenced splits in B. Unsettled subdivision stays at cote level for this round, with its uncertainty explicit. The discrepancy between the older map's 179 distinct identifiers and the current 178-cote inventory must be reconciled, not hidden by adding a nonexistent catalogue item.

### A3.3. Let mixed cotes cross books where their texts warrant it

**What and why.** A cote is a storage unit, not an assurance of a single subject. The supplied content supports moving cote 10's crystalline text to the crystals chapter, distinguishing Picard/Jacobian units from monodromy within cote 36, and separating reused pages of Grothendieck's own *Récoltes et Semailles* within cote 83 from the combinatorial notes. Cote 70's title/count sheets distinguish regular polyhedra, quasi-polyhedra, local studies, and realization calculations (`pages/fr/70/`, scans 003, 029, 039, 050–051, 074, 114).

**How.** Place texts by their content and retain a complete scan index so the reader can reconstruct the archive order. Preserve cotes 140 and 157 as pointers to their independent editions; never silently reprint them. A future chapter appears in the contents as forthcoming, while the actual volume consists of the texts currently supplied.

**Confidence and disposition.** High where the title pages are attached. Implement in B/D, with individual reasons in `MAP_CHANGES.md`. An undescribed cote keeps its inherited placement with an explicit statement that content evidence is insufficient.

## 4. The books' design

### A4.1. Use a flowing page with room for mathematics

**What and why.** A scan boundary is a source locator, not a physical page break. The earlier flow rebuild removes forced breaks but leaves other ways to create large white areas: unbreakable boxes, enormous margin notes, display spacing, floats, and repeated apparatus structures (`readers_so_far/ARCHIVE_READERS_4/scripts/rebuild_readers_flow.py`, lines 40–58; its `style.tex`, lines 79–103).

**How.** Start with 11-point type on A4, a roughly 162 mm text width, restrained paragraph spacing, and an outer margin for scan/page references. Permit appropriate display breaks, use a ragged bottom, and start only actual chapters on new pages. Let text headings and scan paragraphs flow. Do not construct an apparatus and suppress it afterward: omit its generation. Repair a wide object locally with spacing, a mathematical line break, a permitted local reduction, or a landscape page. Never reduce a complete book, and measure every reduction against the 70% floor.

**Confidence and disposition.** High for flow and local repair; medium for exact geometry until the sample is viewed. Implement in D. The initial geometry is a tested starting point, not a claim that one column width fits all drawings.

### A4.2. Make the front and back matter useful and compact

**What and why.** A reader needs to choose a form, know what is present, and find a scan. Technical build commentary belongs in the reports, not between Grothendieck's sentences.

**How.** Provide the required title page, followed immediately by eight plain sentences explaining the four forms (two each). Explain first reading in one sentence. Include the complete chapter/text contents with forthcoming labels; do not turn every absent text into an empty body chapter. Head each present text with the editorial and archive titles, cote, date/range, and viewer link. Add a compact scan-to-page index. Print the supplied credits for the layers actually present, the required builder credit and rights notice, and the excluded/held-page list. Full forms receive the detailed per-source-page status table. Keep the two languages parallel, without translating the manuscript afresh.

**Confidence and disposition.** High. Implement in D. An index of subjects would require new interpretation and controlled terminology; defer it to a later round because the requested scan index provides exact, verifiable navigation now.

### A4.3. Measure white space honestly

**What and why.** The requested 60% measure is reproducible only if its denominator, coordinate system, and treatment of drawings are stated. A footer cannot count as the end of the text, and a nearly full-page drawing must not be classified as empty merely because text extraction finds few words. Title pages, the last page of a chapter, and a short required credits section can be intentionally sparse, but they must remain visible in the raw measurement.

**How.** Report the literal all-page proportion before and after repair. Also classify flagged pages by role and distinguish body text from headings, running material, and drawings. Preserve a list of all flags; inspect them rather than removing them from the denominator. Use the before/after pair from the same newly built book, not an unrelated old reader. Render consecutive pages in every present chapter and every page implicated in an overflow. Record precisely which pages were seen, at what stage, and what was changed.

**Confidence and disposition.** High for the audit method. Implement in D. A low-fill page is a prompt for an explanation or repair, not permission to move source content out of order or add filler.

### A4.4. Build and inspect a representative chapter first

**What and why.** The sample should exercise actual difficult marks and structures, rather than only a clean title sheet. It tests the interaction of macros, source grouping, margins, and scan links before a large build makes errors expensive.

**How.** Select an attached chapter containing mathematics, multiple scans, uncertainties, cancellations, insertions, and marginal material. Build all four forms, inspect representative consecutive pages and all flags, and record observations and revisions in `SAMPLE/`. Then build the remaining books with the same interfaces.

**Confidence and disposition.** High. Implement first in D. The sample does not substitute for the per-book inspections.

## 5. Anything else

### A5.1. Resolve physical-sheet exclusions without throwing away autograph work

**What and why.** “Every page in PAGES” and “no printed sheet of somebody else's” can conflict. The attached transcription includes a standalone seminar announcement signed A. Micali (`pages/fr/142/142_scan107.tex`). It also includes stationery with a preprinted letterhead and extensive autograph mathematics (`pages/fr/151/151_scan009.tex`, `151_scan018.tex`). Excluding those mixed sheets wholesale would delete Grothendieck's work.

**How.** Exclude an explicitly independent third-party printed sheet from the book body, but keep a linked, reasoned disposition in coverage/back matter. Include reused supports bearing his mathematical text; identify their material type without correcting their transcription. Keep his own typed texts and letters, with a heading line. Do not treat every printed appearance as another author's work.

**Confidence and disposition.** High for these examples, medium for unclassified leaves. Implement the same evidence-based rule consistently in D and record it in `OPEN_DECISIONS.md`. All supplied pages still receive normalization/lint/compilation accounting, even where an editorial exclusion prevents publication in the body.

### A5.2. Preserve reproducibility and provenance at the right level

**What and why.** The user must be able to add cotes without modifying program logic. Reproducibility requires the map, metadata, source identity, style version, and exact transformation journals. It does not require returning unchanged copies of all attached material, which the prompt forbids.

**How.** Make `build_edition.py` accept an input root and an edition/output root, with book/chapter/cote selectors. Read `MAP.csv`, `NAMES.csv`, and the supplied metadata as data. Overlay the delivered changed pages on the original source tree. Inline the selected fragments into each delivered master so it compiles with the delivered style files and standard TeX Live. Use no personal absolute paths in generated masters. Record source and output hashes and the exact build commands. Keep logs, reports, visual-review manifests, and checkpoint status together; checkpoints contain deliverables and work records, not unchanged inputs or earlier checkpoint ZIPs.

**Confidence and disposition.** High. Implement in C/D and packaging. Archive web links are locators, not evidence that this run fetched or rechecked those scans.

### A5.3. Do not promote editorial work into mathematical authority

**What and why.** Existing notes mix observations, conjectures, proposed repairs, and statements of results. An edition can use those notes to identify a text without adopting their mathematical claims. “Read,” “compiled,” “translated,” and “proved” are different events.

**How.** Record technical and editorial checks with their scope and evidence. Record no new proof check unless an actual proof was checked. Preserve Grothendieck's slips and alternatives. Print the requested rights notice as supplied editorial policy, with a faithful French equivalent; this task does not establish a legal conclusion about authorship or copyright. Credit Michel Hua's work only where supplied evidence establishes its use as a witness, and say that the witness itself is not reproduced.

**Confidence and disposition.** High. Implement throughout. New mathematical commentary, correction of his mathematics, legal analysis, and independent scan rereading remain outside this edition-building round because they would change its purpose.

### Sources used for this advice

Claude Opus 5.5. (2026a, December 2). *One markup standard for the Montpellier archive: Design (draft 1)* [Supplied project document]. `standard/ARCHIVE_MACRO_STANDARD_DESIGN.md`. Read together with `MACROS_TABLE_DRAFT.md`, draft v7, the normalizer, lint, census, and historical test tables.

Claude Opus 5.5. (2026b, November 29). *The full write-up: One planned work, volume by volume* [Supplied project document]. `map/FULL_WRITEUP_PLAN_20261129.md`.

Archive project. (2026). *Programme map, manuscript units, source-page records, reader masters, and reader build reports* [Supplied working records]. `map/`, `records/`, `notes/NOTES_INDEX.tsv`, and `readers_so_far/`. Specific paths and scans accompany the recommendations above; their author/model fields are retained in the source records rather than inferred.

Grothendieck, A. (n.d.). *Montpellier manuscripts* [Supplied AI diplomatic transcriptions, various dates of originals]. `pages/fr/` and `pages/en/`. Manuscript attribution does not attribute the transcription or translation to Grothendieck.
