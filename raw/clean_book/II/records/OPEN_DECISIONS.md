# READERS II — decisions and remaining questions

Run: GPT-6 Astra Pro, ChatGPT; reasoning-effort setting is not exposed. The date
of commencement is 4 December 2026. These are editorial and production decisions,
not fresh readings of the scans or mathematical proof checks.

## RII-001 — Source authority and line endings

The 4,698 files listed in `MANIFEST.tsv` were verified against their byte sizes
and SHA-256 digests before editing. The delivered `pages/fr` is the current text
of record. The inherited masters are a presentation starting point and cannot
override a word, sign, index, mark or alternative in that text. French files use
CRLF in many places; the edition tools decode these to LF. Both byte hashes and
decoded-text hashes are distinguished in the evidence. A line-ending difference
is not described as a changed reading.

## RII-002 — The complete 2,193-page inventory governs

The inherited masters contain 2,159 source blocks. The present prompt explicitly
requires all 2,193 pages in `records/PAGES.tsv`, in each of four forms. Therefore
all supplied pages are included, with existing redaction notices left exactly
as supplied. No private material hidden by those notices is reconstructed.
Older exclusions do not remove a current supplied page. Required transcriptions
and translations are deliverables under the explicit final sentence of the
prompt's source-copy rule; facsimiles, source ZIPs and unrelated third-party
papers are not included in the return archive.

## RII-003 — Three missing map allocations

Scans `161-5_scan003`, `161-5_scan021`, and `161-5_scan022` are in the current
page inventory under chapter II.2 but have no executable range in the older
map. Scan 003 is the title leaf of the following Serre text; scans 021–022
continue the preceding course report. Extend 4–17 to 3–17 and 18–20 to 18–22.
Retain every other map position and chapter order. This adds no invented scan.

## RII-004 — Current task and historical records

The edition README, advice and tests contain reports from earlier, wider
eight-book runs. Their numerical results and acceptance language remain
historical. This run measures its own books and records its own observations.
The current prompt's Part A/B/C sequence and four-form order govern this run.
The required short “même” projection is applied only when its lexical use is
demonstrated; the diplomatic page is not rewritten.

## RII-005 — Runtime and external messages

No connected Google Drive tool is available in this session. No connection,
permission or review window is opened. Consequently no numbered Drive telegram
has been received, and no last-message number is invented. Timed checkpoint
messages remain inside the checkpoint archive. The available durable file
destination is used at the required 45-minute intervals and for final delivery.

The execution host has a LuaHBTeX binary and ordinary TeX source trees, but lacks
generated formats and several ordinary Lua/font packages. An isolated runtime
is prepared using the supplied edition bootstrap approach. Dependency URLs,
download dates and SHA-256 digests are retained; dependency archives are not
returned as edition source material.

## RII-006 — Attribution and mathematical checks

Current reading status is taken from `records/PAGES.tsv`, including the 503
first-only pages. Earlier translation credit keys, where present, are retained
from the supplied full master and reconciled with `edition/records/CREDITS.tsv`.
New work is credited to GPT-6 Astra Pro without inventing an effort setting.
Preparing an edition does not prove its statements or validate its readings.
`CHECK_EVENTS.tsv` therefore records `none` unless a separate actual mathematical
check is performed and explicitly reported.

## Stream decisions

The precise translation decisions are recorded in the accompanying
`evidence/DECISIONS_15.md`, `evidence/DECISIONS_137.md`, and
`evidence/DECISIONS_others.md`. They remain part of the final decision record.

## RII-007 — The inherited full-form landscape interval

The supplied French and English full masters place the text heading and source
scans 16/31–33 inside one external landscape environment. Their source blocks,
and the current 16/33 page, have no internal landscape wrapper. The older
orientation tool expects an internal wrapper to lift and therefore cannot apply
that already-external policy directly. The adapter verifies the exact external
boundary in the supplied master, verifies an unwrapped unique current interval,
and retains that same full-only landscape span without changing source tokens.
Reading forms remain portrait, as in the supplied policies.

## RII-008 — English structural restoration during alignment

Thirteen inherited non-TODO English line differences are repaired at actual
corresponding French line boundaries. Twelve changes are whitespace only.
English 93/73 also lacks a standalone closing bracket supplied in French, and
English 15/72 has the surviving suffix `ly}` without its `\unsure{` opener.
The exact missing delimiter and opener are restored, with French/English
context and inverse edits retained. No prose is translated again. These are
logged as markup repairs, not new French readings or proof checks.

## RII-009 — Narrow standard extensions and literal TeX analysis

The current source uses a leftward squiggly arrow for which the inherited style
has no definition. The delivered style defines it as a reflected AMS rightward
squiggle, with relation spacing and the current mathematical style. The actual
glyph was rendered and viewed; it points left. The linter recognizes this
defined command.

The 16/27 matrix uses a literal `expanded`/`unexpanded` construction to insert a
measured width. All four raw cote-16 compiles already succeeded, while six static
findings misread that exact structure. Static analysis now reconstructs only
that demonstrated literal matrix, keeping all character positions and content
visible. Negative examples with a removed cell or unknown command still fail.
No page is exempted from lint and no general TeX expansion is guessed.

## RII-010 — A local landscape sheet for the 93/215 chart

The eight-column spectral-sequence chart on 93/215 measures about 922.54 pt wide
at its natural size. The inherited nested fit would reduce it below the 70%
floor in portrait. The same complete chart fits above that floor on an ordinary
A4 landscape sheet. Only that drawing is put in landscape, in each language;
its nodes, arrows, labels and uncertainty marks are unchanged. The orientation
adapter was checked to retain the internal pair inside one source group. Its
actual page remains part of the book's required visual inspection.

## RII-011 — Line alignment and terminal blank lines

Every French/English pair is compared through its last nonblank source line,
using the same terminal-newline convention as the supplied finish check.
Twenty-one inherited cote-93 pairs have different numbers of empty terminal
lines while every content line remains aligned. The independent all-page audit
finds 26 such pairs in total: the 21 cote-93 pairs, cote 137 scans 046/047/085,
and cote 15 scans 066/068. Those harmless terminal blanks are recorded explicitly
and retained. Source repairs preserve each file's
physical line count; empty terminal padding is not mistaken for translated text.

## RII-012 — Compiler-only diagram syntax repairs

Several pages pass static lint but have diagram syntax that fails in TeX:
unprotected quoted labels, a live width register consumed after its box has
changed, or an old center-environment hook that the current diagram macro no
longer invokes. Repairs add the necessary syntactic grouping, capture the same
measured dimensions before use, or make an already specified TikZ alias literal.
They are applied to the exact affected constructs, with literal inverse edits
and hashes. A current glyph such as a rotated simeq is retained even when an
older full master has a different reading at that location.

## RII-013 — Visual coverage and short chapters

The visual plan includes every low-fill physical page, every page associated
with any positive overfull diagnostic (including tolerated values at or below
2 pt), and a ten-page consecutive run starting at each chapter. If a chapter
has fewer than ten physical pages, the run includes the whole chapter and its
following context. Those extra pages are identified as context, not claimed as
pages belonging to the short chapter. Before/after review records bind the
actual PDF hash, image hash, viewing time and a concrete observation per page.

## RII-014 — Strict font-input discovery

The first French reading compilation produced a complete 1,104-page PDF with
settled references and no missing characters. Its strict recorder gate detected
two additional font-cache inputs used after the contents became populated.
That artifact and all its logs are retained as a build attempt, not accepted as
the baseline. Compilation is repeated with the complete input set captured
before production passes. The stable-input gate is retained unchanged.


## RII-015 — Book-only local layout overlays

The complete Part-B page tree is the fixed bilingual text record. The first actual book revealed context-dependent overflows, marginal ink outside the physical sheet, crowded labels and excessive empty leaves that whole-cote compilation alone could not resolve. Editing that tree again would mix presentation-specific changes with the already verified normalization and translation record. Each book therefore applies its own immutable exact-literal overlay from `out/layout/<form>` before the reading/full projections. Every overlay has a complete input/output SHA-256 chain, a unique exact inverse, a FIXES row and a conservative content proof. The independent all-overlay verifier replays those proofs. No mathematical symbol, French word, alternative, source edge or numerical graph coordinate is removed or replaced by these presentation changes.

## RII-016 — Actual formula scale, label size and coordinate geometry

The initial graphicx-only scale log did not cover TikZ transform-shape factors or tiny complete formula labels. An all-page PDF graphics-state audit is now a separate acceptance gate: it composes nested transforms, checks visible text and paths, compares declared complete-label font sizes, binds all2,193 source-page identities, and requires explicit source-bound decisions for PGF coordinate transforms baked into vertices. A path-only drawing defined in authored coordinate units has no separate pre-typeset box whose size was reduced; those cases are recorded individually. A transform applied to a complete labelled object does count. The58% transforms on43/144 and43/176 are increased to70.1%, allowing for rounded path matrices. The whole formula labels on8/58 are increased from6pt to8pt, with enlarged graph spacing and an annotation offset to preserve legibility. No source graph coordinates, edges or formula tokens change. The final certificate must independently pass for every PDF; an interpretive geometry decision cannot waive a failing affine or font measurement.

## RII-017 — Sparse sheets and the minimum scale floor

Every baseline low-fill page is actually viewed. Natural chapter endings remain necessary. For wide tables, test ordinary flow first and retain landscape where fitting to portrait would require less than70%; the failed153/5 portrait fixture is retained as evidence, and that exact candidate was reversed by a documented hash-chain patch. The two153/7 computer tables instead fit together on one landscape sheet after reducing only their excess row strut spacing, with original font size and every printer character retained. The final observation records explain each sparse sheet that remains. The credit legend uses its ordinary paragraph spacing without a second extra smallskip at each entry, retaining all credits and the final notice while avoiding an orphaned last paragraph.


## RII-018 — Bottom-edge marginal stack on14/122

The rendered baseline places a manuscript-page marker and two authorial question marks below the folio, with the final mark beyond the physical sheet. A local eight-baseline reservation at this one source opening keeps the combined annotation stack on the sheet. This is a finite reservation for an observed unbreakable marginal arrangement, not a rule to start scans on fresh pages. The original source order, source marks and scan-link mechanism remain unchanged. The final fill audit and actual image review determine whether the reservation introduces avoidable empty space.

## RII-019 — Scoped preservation rules for book overlays

Independent review found that a first draft of the book-only presentation proof could erase a column-width-looking expression in ordinary mathematics, a coordinate-looking expression outside a TikZ option list, or literal empty brackets. None of the actual 43 overlays used those loopholes, but the general validator was too permissive. Its rules now operate only in parsed column specifications, actual TikZ options and quoted arrow labels; literal mathematical brackets remain content. Twenty-six deliberate content-changing counterexamples are rejected, ten legitimate layout examples pass, and all 43 existing overlays are replayed forward and backward under the hardened proof. The frozen Part-B preservation module and the entire bilingual page tree remain unchanged. Subsequent overlays require the same current helper hash and an independent exact replay.

## RII-020 — Vertical clearance under the15/61 annotation

The first corrected complete French reading PDF passes numerical overflow, glyph, physical-bound and scale checks, but actual image review shows a preserved brace in the15/61 block note touching the following word « catégorie ». Its PDF path bound overlaps the next glyph box by about12.65pt. A small reservation immediately after this one intact note is therefore required; the payload, curve coordinates and following paragraph remain literal. A local fixture must demonstrate positive clearance before the next complete build. Numerical bounds alone do not replace the required image review.

## CLEAN II 001. Reconstructing absent input scans

Two archive uploads failed to arrive. The manifest assigns 952 grayscale JPEGs to part 02 and 965 to part 03. For each, the viewer link carried in the French master identifies the university PDF and its page number. Extracting the embedded image at its full dimensions, converting it to grayscale, applying a one-percent histogram cutoff and writing JPEG at quality 85 reproduced all 1,917 expected SHA-256 digests. Each replacement was installed only after it matched the expected digest. The 30 per-cote tables in `evidence/source_recovery/` give the university address, source PDF hash, page number and recovered JPEG hash for each image. The reference source is the Fonds Grothendieck at the Université de Montpellier. Downloaded PDFs and full-page JPEGs are input materials.

## CLEAN II 002. Splitting a French idiom across diagram and text

On cote 137, scan 072, French lines 7 and 9 place « défini à homotopie » in a diagram and « près » in the following prose. The same page repeats the expression below. The English now places “defined up to homotopy” in the diagram and starts the continuation with “whence a homomorphism.” The two ledger entries retain the former English and preserve one English line per French line.

## CLEAN II 003. Carrying historical checks

The historical checkpoint file inventory authenticates every prepared French and English page, the French reading master, its three support files, 44 layout records and 77 scripts. The 132 cote test results and the 634 original translation entries belong to READERS II. The CLEAN comparison independently checks hashes and bilingual line counts. The underlying manuscripts are checked when their scan readings are entered in this run.

## CLEAN II 004. Reproducing the French word-sign readings

The previous run's detailed word-sign ledger was omitted from the package. The checked-in French reading master retains the words it printed. Generating a comparison master with the historical layout and the word-sign substitutions disabled made it possible to recover those earlier decisions on 388 lines across 323 pages. Reversing the archive's presentation macros identified each substitution on a unique line of the corresponding French source file. Reapplying the resulting finite ledger reproduced the entire checkpoint master, including its apparatus, with SHA-256 45effd3bc0eb9974144e8009b8ad48d933025f86a2fd59eef327877db03edef4. The new ledger concerns presentation only.

## CLEAN II 005. Edges and their labels on cote 43

The first PDF built from the restored French reader met the measured box and glyph limits. Enlarged inspection on physical pages 89–91 showed curves passing through words and mathematical labels. Local placement adjustments on scans 178 and 180 retain each named vertex, edge direction and label. One two-row edge bends around an intermediate vertex. Page 37 needed a separate repair to keep “absolues” together around a marginal note. The three source pages remain diplomatically unchanged. Independent regeneration produced exactly the same repaired master as applying the fixes to the inherited master, with SHA-256 f715c99490fdca09b80bbbd4f001156288fc96ceeedfff8316f5001eb62ce086.

## CLEAN II 006. An arrow through its label on cote 43, scan 187

The arrow from the sixth row of the diagram's middle column to its third row crossed the words about isomorphisms. The full edition also prints cancelled expressions at the intervening and terminal cells. Moving the start and end attachment points and curving the edge clears both intermediate rows. The two original edges, their endpoints and the complete contents of all eighteen cells passed a separate structural comparison in French and English. See `evidence/arrow_43_187/`. The French reading PDF changed on physical page 95 only. The 144 dpi pixel comparison covered all 1,103 pages.

## CLEAN-II-007 · Citations outside the Book II page selection

The 59 notebook-level entries without an assigned scan each give a numbered scan reference. In four entries the first cited leaf is outside the 2,193 selected pages. These locators are 133/47 for II-000360, 8/33 for II-000404 and II-000405, and 93/32 for II-000458. A location outside the selection may identify the original passage or may be a mistaken citation. The eventual reading must settle that question on the scan. To make that check possible, the native image of each cited university PDF leaf is available separately as context. Its official URL, PDF and image SHA-256, dimensions and citing IDs are in evidence/context_scans. The context does not change the book's selection or earn a checked-in-this-run margin label in Book II. No decision on any of the four claims follows from this locator check.

## CLEAN-II-008 · Typesetting faults visible on a diagram inside the sheet

A measured page can satisfy the 2 pt limit while a drawn curve passes through a separate label. At 136/343, native renders in three forms showed the frame of one display crossing the Hom expression below it. At 93/81, the English horizontal labels collided with the diagram objects and the French and English lower analytic label touched the curved arrows. A local 12 pt vertical reserve at 136/343 and discrete label offsets at 93/81 were tested in private book builds. A discovery in one form is checked against the corresponding physical pages in the other published forms. Previously accepted PDFs retain their original records until every corrected successor passes its own tests.

## Distinguishing identical target marks on one source line

In 452 supplied contexts the marked literal occurs more than once. For 968 rows, the total number of matching rows equals the number of occurrences, and the rows have the same cote, scan, line, literal, context, tier, kind, mathematical classification, previous-look indicator and historical evidence. Those records supply no further distinction between otherwise identical entries. Their IDs are assigned in their supplied order to successive occurrences from left to right within that one printed context. The locator masks the candidates and identifies the applicable occurrence. Each ID still needs its own actual scan location and independent observation. In the other 132 rows the evidence, row classes or counts leave the correspondence ambiguous. The locator reports the ambiguity and the reviewer must identify the locus on the scan. Computation on all 1,100 rows is recorded in evidence/BLIND_REPEAT_NAVIGATION.json.

## CLEAN-A-EXTERNAL-SCAN — unrelated source quotations

For II-000024–027, 029 and 032 the historical note named the cote 147 run, while the listed Book II leaf contained a different text. We inspected each Book II leaf and the corresponding physical Montpellier cote 147 scan. The Book II decisions and flags explain the displaced locators. Their independent mathematical checks and close-ups are stored under out/evidence/math_sources with a common source PDF digest. The outside notebook is not an additional Book II chapter.

## CLEAN-A-REPEATED-CLAIM — identical historical rows

Rows 039 and 041 repeat row 037 exactly, and 042 repeats 038. The one physical locus was read together. Each duplicate keeps its own decision and named close-up, with a separate reason, an explicit attribution to the genuine original sighting, its timestamp and the later reuse time. This convention applies only on explicit verification of identical source fields and a matching original crop. Other observations in the group were made from separately cut details.
## Telegram 001, 5 December 2026

The workspace reported each of CLEAN_BOOK_II_part02.zip and CLEAN_BOOK_II_part03.zip as “unavailable” and said “The following user attachments could not be made available in the workspace.” The delivered files were CLEAN_BOOK_II_part01.zip (28,147,825 bytes), CLEAN_BOOK_II_part04.zip (126,384,744 bytes) and PROMPT(20261205-105819).md (21,686 bytes). The named Drive archive lists all four ZIPs, including part 02 (471,181,349 bytes) and part 03 (471,864,651 bytes), and lists the prompt as PROMPT.md. The 952 missing payloads of part 02 and the 965 of part 03 had already been recovered at native resolution from the individual university PDFs. The per-file tables in out/evidence/source_recovery identify their exact sources and checksums. The recovered files match the attachment manifest. Telegram 001 independently specifies the same reconstruction. The alternate Drive source is recorded in work/checkpoint05_telegram_check.json.


### Checkpoint transport after the fifth period

The fifth standard archive exceeded the available durable space. Returning the same timed snapshot transparently required lossless encoding of PDF streams, manuscript-page projections and earlier evidence images. Verified reconstruction reproduces the exact frozen ZIP without any earlier checkpoint or attached input, and the separate book command produces all four native PDFs. All 597 members were compared against all 7,216 attached-file hashes. The 4,489 supplied-identical files present under authored output names in the initial frozen representation are omitted from the returned ZIP. They are recoverable from the supplied trees or the output-derived projections. Checkpoint 06 and later standard archives apply the input-hash exclusion before handling public output paths. All earlier saved checkpoints are immutable. The fifth file, original and transport digests, two verification records and durable save receipt are named in evidence/checkpoints/05_packaging.json. No change to the transcription follows from the storage representation.

## Cumulative recovery of checkpoint 06 under the available storage

The source rule requires all current work in each timed checkpoint, while the failure rule allows restoration from earlier checkpoints named in its file list. After checkpoint 05 was saved, only 5,167,076 bytes remained. The exact native archive at 06 is 376,185,693 bytes. We tested a cumulative ZIP that uses the named 05 as an external byte dictionary. Its visible ledgers, source-linked crop instructions and recovery program reproduce every byte of the timed native 06 using the saved 05 and 59 of the supplied scans. No earlier ZIP or supplied file is embedded. This makes lossless recovery possible within the space limit, with an additional dependency beyond the preferred single-checkpoint recovery. The two delivery receipts and three independent hash reports are in out/evidence. We are separately testing regeneration of all four public books from original masters.
