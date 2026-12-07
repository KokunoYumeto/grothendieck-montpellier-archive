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

## Checkpoint 07 restoration

The public edition, four exact book PDFs, 39 supplemental pictures and editorial files now restore from the inputs without an older checkpoint. The remaining private build history uses named dictionaries from checkpoints 05 and 06 to reproduce the 388,492,110-byte native 07. A reconstructor reproduced its SHA-256 8c3d8f736bcb2c88c624a9f2a3e5dc7bd6074b6a7dbf3646ffccfa9dded43810. The returned archive took 2,805,070 bytes. Full details and dependence of private historical files are in out/evidence/checkpoints/07_packaging.json.

## 6 December 2026, continuation from checkpoint 11

The workspace reported “The following user attachments could not be made available in the workspace.” It reported `status` as `unavailable` for `CLEAN_BOOK_II_part02.zip`, `CLEAN_BOOK_II_part03.zip`, `CLEAN_BOOK_II_part04(1).zip` and `CLEAN_BOOK_II_CONTINUE_CP11_part01.zip`. The two files physically supplied were `CLEAN_BOOK_II_part01(1).zip` (28,147,825 bytes) and `PROMPT(20261206-015635).md` (23,845 bytes). All 5,023 manifest-listed payloads in Part 01 passed size and SHA-256 checks.

The earlier run’s authenticated scan tree provided 952 Part 02 images, 965 Part 03 images and 276 Part 04 images. A fresh comparison of all 2,193 image files against this run’s manifest passed both byte length and SHA-256. Drive also provided the original Part 04 ZIP. The connector imposed its 268,435,456-byte per-file limit on Parts 02, 03 and the reduced continuation ZIP. The eleven separately published Drive fragments of the original checkpoint 11 reproduced the 504,738,866-byte archive with SHA-256 `dbc32737c6c046b5a7da23f97a2f76ff72cdfed83964edc87d47d3e0ed638874`. The outgoing report in it matched the independently posted report. Its 1,578 decisions and four PDFs were recovered. See `evidence/continuation_20261206/drive-recovery.json` for original dates, addresses and digests. Direct member comparison with the 315,261,074-byte reduced wrapper remains outstanding.

Telegram 001 identifies `PRO_SOURCES/ARCHIVE/34_CLEAN_BOOK_II/` as an alternate source. Checkpoint 11 already recorded its receipt. The telegram folder contained no higher-numbered message at intake.

The earlier run continued past its checkpoint 11. Its later work includes an independent checkpoint 12 with 1,991 decisions and a working tree with 2,480. All seven checkpoint 11 ledgers remain byte prefixes of the adopted ledgers. All 902 subsequent numbered entries have a receipt, photographed detail and ink observation, and their 2,706 linked evidence hashes were verified against the earlier records. The extra work is carried with its original attribution. It was not reread in this verification. The four frozen PDFs, masters and logs match the original checkpoint 11 byte for byte. The supplied Part R validator printed `complete` on the assembled working tree.

The clean checker reports two superseded intermediate strings. On 136/56, II-002074 subsequently resolves both digits opened under II-000133. On 43/100, II-000955 resolves the surviving letter left open under II-000954. The subsequent amendments account for both strings. The chronological rows, their receipts and the current manuscript and English are preserved. This discrepancy remains explicitly open for final ledger reconciliation.

## Checkpoint 12 of the December 6 continuation

The earlier run had an independently numbered checkpoint 12 after the original checkpoint 11. Its historical outgoing message is retained under `work/CLEAN_BOOK_II_checkpoint_12_out.md`. The top-level `CLEAN_BOOK_II_checkpoint_12_out.md` belongs to this December 6 continuation. The new ZIP contains the restored private build history, the current four reader PDFs, and the individual evidence records. `READ_CHECKPOINT.md` documents recovery from this one ZIP and the original supplied volumes. The reduced 315,261,074-byte continuation wrapper awaits direct comparison. The recovered original checkpoint 11 and its independently matched outgoing message are documented in the intake receipt.

II-002526 initially reached a neighbouring navigation detail. The observer recorded a separate reading of the requested clause on cote 137, scan 73. Both locations and the independent optical description are retained under `evidence/continuation_20261206/`. II-002579 ends at the scanned right edge of cote 4, scan 11. Its likely denominator is recorded in the reading flag and the case remains open.

## Blank archival objections and ink at the page edge

The ARCHIVE_READERS_5 entries II-002709, II-002711 and II-002713 have a location but an empty subject, proposed reading and test. Each numbered entry records the visible expression and the scope of its check. The missing editorial objections cannot be identified from those rows. More specific adjacent claims have their own decisions. At 100/37, II-002725, the last J reaches the photographed edge. A closing parenthesis is mathematically inferred. An uncropped right margin could settle whether it was written.

## Checkpoint 13 of the December 6 continuation

A higher-resolution or alternate exposure of cote 129, scan 80 would help distinguish an erased +1 from weak typescript at the upper W target. An alternate view of the two J exponents on cote 129, scan 92 would help distinguish n from 2. On 60/5 the inner curved stroke following λⁱ still merges with the L in II-002973. A higher-resolution view of the bottom two equations would help determine whether it is a separate parenthesis.

The optical cases still classified open since checkpoint 12 are II-002839, II-002840, II-002841, II-002902, II-002903, II-002906, II-002907, II-002931, II-002948, II-002966, II-002985, II-003001, II-003008, II-003022, II-003026, II-003042, II-003051, II-003053, II-003054, II-003065, II-003069, II-003070, II-003078, II-003086, II-003087, II-003088, II-003098, II-003099, II-003106, II-003107, II-003119, II-003123, II-003124, II-003126, II-003137, II-003141, II-003143, II-003148, II-003151, II-003152, II-003153, II-003155, II-003156, II-003158, II-003166, II-003182, II-003193, II-003194, II-003195, II-003199, II-003202, II-003203, II-003204, II-003208, II-003224, II-003229, II-003232, II-003233, II-003235, II-003236, II-003238, II-003241, II-003242, II-003243, II-003244, II-003247, II-003252, II-003253, II-003254, II-003258, II-003259, II-003260, II-003261, II-003262, II-003263, II-003264, II-003265, II-003266, II-003267, II-003268, II-003270, II-003284, II-003285, II-003296, II-003297, II-003298, II-003299, II-003301, II-003302, II-003308, II-003315. Their alternatives, evidence and tests appear in the per-ID annex. Earlier open decisions remain in the preceding sections.

## Checkpoint 14 of the December 6 continuation

Accepted places still classified open since checkpoint 13: II-003393, II-003400, II-003402, II-003405, II-003408, II-003431, II-003436, II-003460, II-003466, II-003479, II-003481, II-003499, II-003501, II-003504, II-003506, II-003508, II-003514, II-003515, II-003516, II-003519, II-003530, II-003531, II-003532, II-003533, II-003534, II-003549, II-003550, II-003551, II-003552, II-003553, II-003554, II-003556, II-003557, II-003558, II-003559, II-003564, II-003574, II-003607, II-003613, II-003620, II-003627, II-003628, II-003635, II-003640, II-003642, II-003655, II-003659, II-003663, II-003665, II-003668, II-003670, II-003675, II-003683, II-003688, II-003692, II-003693, II-003697, II-003713, II-003715, II-003717, II-003730, II-003731, II-003732, II-003746, II-003747, II-003751, II-003752, II-003755, II-003759, II-003764, II-003775, II-003783, II-003785, II-003786, II-003787, II-003788, II-003791, II-003792, II-003794, II-003798, II-003802, II-003803, II-003804, II-003809, II-003816. The annex preserves alternatives, supporting evidence and tests for each. An alternate exposure of the short word above λ(p) on 5/47 could distinguish a dé- or déf-initial instruction. The existing strokes cross one another. Legendre’s factorial valuation identifies the neighbouring calculation but does not identify that word.

## Checkpoint 15 of the December 6 continuation

167 new listed decisions are open: II-003823, II-003825, II-003826, II-003836, II-003842, II-003843, II-003844, II-003847, II-003854, II-003859, II-003860, II-003865, II-003867, II-003868, II-003872, II-003874, II-003885, II-003890, II-003892, II-003894, II-003898, II-003902, II-003903, II-003907, II-003913, II-003916, II-003923, II-003924, II-003931, II-003938, II-003940, II-003941, II-003951, II-003954, II-003955, II-003956, II-003963, II-003973, II-003982, II-003985, II-003986, II-003987, II-003992, II-003994, II-004013, II-004018, II-004019, II-004021, II-004023, II-004026, II-004027, II-004028, II-004029, II-004030, II-004032, II-004033, II-004034, II-004035, II-004042, II-004048, II-004050, II-004051, II-004055, II-004056, II-004067, II-004068, II-004069, II-004072, II-004073, II-004075, II-004096, II-004098, II-004116, II-004117, II-004118, II-004123, II-004124, II-004125, II-004131, II-004132, II-004133, II-004138, II-004139, II-004143, II-004153, II-004159, II-004160, II-004169, II-004174, II-004181, II-004184, II-004186, II-004187, II-004189, II-004190, II-004195, II-004202, II-004214, II-004217, II-004220, II-004221, II-004222, II-004229, II-004242, II-004243, II-004244, II-004246, II-004247, II-004248, II-004250, II-004257, II-004260, II-004271, II-004272, II-004273, II-004281, II-004282, II-004283, II-004286, II-004292, II-004296, II-004304, II-004306, II-004308, II-004309, II-004313, II-004323, II-004325, II-004328, II-004329, II-004334, II-004335, II-004337, II-004338, II-004341, II-004342, II-004343, II-004344, II-004348, II-004351, II-004352, II-004354, II-004367, II-004369, II-004380, II-004387, II-004389, II-004400, II-004402, II-004403, II-004415, II-004421, II-004426, II-004433, II-004434, II-004437, II-004438, II-004442, II-004444, II-004446, II-004448, II-004449, II-004450, II-004452, II-004457, II-004465, II-004466. Each retains the photographed alternatives and individual mathematical test in the annex.

## Checkpoint 16 of the December 6 continuation

174 new listed decisions are open: II-004470, II-004482, II-004485, II-004499, II-004504, II-004505, II-004513, II-004514, II-004515, II-004519, II-004527, II-004531, II-004532, II-004535, II-004538, II-004542, II-004544, II-004550, II-004551, II-004553, II-004555, II-004556, II-004557, II-004559, II-004566, II-004569, II-004570, II-004571, II-004583, II-004588, II-004594, II-004595, II-004599, II-004600, II-004601, II-004602, II-004605, II-004610, II-004613, II-004617, II-004618, II-004622, II-004623, II-004625, II-004634, II-004635, II-004636, II-004643, II-004649, II-004652, II-004655, II-004661, II-004662, II-004664, II-004667, II-004669, II-004670, II-004677, II-004678, II-004680, II-004681, II-004683, II-004690, II-004693, II-004695, II-004698, II-004699, II-004700, II-004704, II-004705, II-004717, II-004731, II-004737, II-004738, II-004739, II-004743, II-004744, II-004745, II-004748, II-004749, II-004751, II-004752, II-004754, II-004756, II-004762, II-004763, II-004767, II-004768, II-004779, II-004781, II-004784, II-004790, II-004795, II-004800, II-004803, II-004805, II-004806, II-004807, II-004825, II-004826, II-004827, II-004829, II-004835, II-004836, II-004839, II-004841, II-004845, II-004848, II-004849, II-004856, II-004857, II-004863, II-004867, II-004871, II-004876, II-004877, II-004878, II-004882, II-004885, II-004888, II-004889, II-004891, II-004892, II-004893, II-004894, II-004909, II-004910, II-004917, II-004918, II-004919, II-004923, II-004924, II-004925, II-004926, II-004927, II-004928, II-004937, II-004938, II-004945, II-004957, II-004961, II-004963, II-004964, II-004965, II-004968, II-004969, II-004973, II-004974, II-004976, II-004978, II-004979, II-004983, II-004984, II-004985, II-004990, II-004991, II-004994, II-004998, II-005003, II-005004, II-005005, II-005006, II-005007, II-005009, II-005013, II-005014, II-005017, II-005019, II-005022, II-005025, II-005029, II-005032, II-005037, II-005043. Each retains the photographed alternatives and individual mathematical test in the annex.

## Checkpoint 17 of the December 6 continuation

126 new listed decisions are open: II-005051, II-005057, II-005059, II-005066, II-005073, II-005078, II-005080, II-005081, II-005086, II-005087, II-005089, II-005090, II-005091, II-005098, II-005110, II-005120, II-005121, II-005123, II-005125, II-005128, II-005130, II-005142, II-005153, II-005160, II-005167, II-005168, II-005170, II-005171, II-005179, II-005181, II-005182, II-005190, II-005195, II-005196, II-005199, II-005204, II-005209, II-005214, II-005216, II-005231, II-005233, II-005237, II-005238, II-005253, II-005258, II-005259, II-005260, II-005261, II-005262, II-005263, II-005266, II-005270, II-005275, II-005278, II-005279, II-005282, II-005287, II-005292, II-005293, II-005296, II-005297, II-005315, II-005316, II-005320, II-005321, II-005322, II-005328, II-005335, II-005336, II-005337, II-005341, II-005342, II-005367, II-005371, II-005372, II-005375, II-005376, II-005378, II-005380, II-005381, II-005388, II-005389, II-005392, II-005393, II-005395, II-005399, II-005400, II-005401, II-005404, II-005410, II-005411, II-005416, II-005421, II-005422, II-005423, II-005432, II-005434, II-005449, II-005450, II-005453, II-005455, II-005457, II-005470, II-005472, II-005475, II-005480, II-005499, II-005500, II-005501, II-005502, II-005504, II-005510, II-005513, II-005514, II-005517, II-005520, II-005521, II-005531, II-005541, II-005546, II-005549, II-005551, II-005552, II-005555, II-005557, II-005561. Each retains the photographed alternatives and individual mathematical test in the annex.

## Checkpoint 18 of the December 6 continuation

67 new listed decisions are open: II-005565, II-005567, II-005570, II-005574, II-005579, II-005581, II-005583, II-005585, II-005587, II-005588, II-005589, II-005593, II-005610, II-005619, II-005621, II-005622, II-005635, II-005639, II-005643, II-005647, II-005649, II-005651, II-005656, II-005657, II-005658, II-005659, II-005661, II-005665, II-005667, II-005669, II-005671, II-005672, II-005674, II-005675, II-005676, II-005678, II-005679, II-005683, II-005684, II-005691, II-005692, II-005693, II-005694, II-005698, II-005699, II-005705, II-005707, II-005723, II-005731, II-005734, II-005739, II-005762, II-005764, II-005765, II-005767, II-005770, II-005771, II-005772, II-005773, II-005780, II-005781, II-005782, II-005784, II-005787, II-005788, II-005789, II-005794. Each retains the photographed alternatives and individual mathematical test in the annex.

## Checkpoint 19 of the December 6 continuation

The 481 post-checkpoint-17 places ending at II-006044 have 1036 original source-evidence bodies verified against the historical transaction SHA-256 values, out of 1,443. 324 places retain all three exact bodies. 300 paths have a different current body and 107 of the recorded original bodies were unavailable at this cut. The inventory separates byte-identical recovery, independently reexamined substitutes and missing proofs. Next numbered place: II-006107; 15,071 numbered places and 503 first-only leaves remain.

## Checkpoint 20 of the December 6 continuation

The ordered numbered register now reaches II-006419, with all 13 original reader-flag decisions retained. This interval adds 313 numbered decisions, 213 French and 214 English changes, 22 reading flags, 2 incidental findings and 1035 checks. 103 new numbered readings remain open. There are 14,758 numbered places and 503 first-only leaves remaining. The next numbered place is II-006420. The current scan-evidence audit for the 481 numbered places II-005564 to II-006044 found 1,037 of 1,443 active bodies byte-identical to their historical transaction digests, 406 active replacements and 0 absent bodies. 325 places have all three original streams. Each changed or absent path and both digest fields appear in out/evidence/recovery_after_6044/checkpoint-20-optical-audit.tsv. Newly photographed and enlarged details have their actual reinspection date, source box and output digest.

## Historical source addresses for the cote 12 and 162-6 no-file counts

For cote 12, scans 15–17, the CLEAN register gives seven, six and one earlier box with no file. The original workshop address is `SP136_RD_12_final_20261126T2134Z_unzipped`, in particular `second/12_scan015_comparison.tsv`, the corresponding 016 and 017 comparisons, and their `records/12_scanNNN.json` entries. The missing compilation selection would link older IDs with the no-file designation. The new physical surveys mark their native locations as new. Scan 15 has 25 separately reviewed loci and scans 16–17 have 36 between them. None is assigned a historical serial number without evidence. The corresponding four counts for cote 162-6, scans 2–5, are six, twelve, eleven and one. Fifty new source details on scans 2–4 and ten sheet landmarks on scan 5 provide independently located evidence. The dated return or original box list identifying its 30 old decisions is still sought. Drive title search and the earlier ARCHIVE_EDITION_2 checkpoint 19 directory provided no matching original. The independently verified formula checks for the fourth leaf are entered under II-006171-TATE and II-006171-GAMMA.

Cote 12, scan 44, admits a closer identification. Twelve historical decisions and their rectangles survive in SP137. Its crop retention register marks only R02665’s primary, b29, as omitted among the crops cited by those decisions. The anonymous single no-file count agrees. The two separate records and the exact newly photographed rectangle support this identification. Both manuscript texts retain the raised phrase beginning “degré de trans.” The possible preceding equality and syllable cannot be separated from the adjacent baseline. The source inspection, comparator hashes and 14 renewed details are preserved at `evidence/continuation_20261206/cote12/II-006325/`.

## Checkpoint 22 of the December 6 continuation

The serial register reaches II-006819 with all 13 earlier reader flags retained. Since checkpoint 20 the team examined 400 more numbered cases, recorded 312 French and 314 English changes and added 28 reading flags, 9 incidental findings and 1136 check events. 186 newly decided places retain alternative readings. II-006820 is next. 14,358 numbered places and 503 first-only leaves remain. At 09:30:00 UTC the native checkpoint 21 probe received a gateway error. The independent incoming-folder query completed at 09:30:03.402 UTC and found only the previously read message 001. The last confirmed numbered decision prior to that interruption was II-006469. The recovered incoming receipt is preserved in telegram-boundary-21.json.

## Checkpoint 23 of the December 6 continuation

The serial register reaches II-007219 with 13 earlier reader flags. The team examined 400 numbered cases since checkpoint 22, made 319 French and 319 English changes, and recorded 34 reading flags, 15 incidental findings and 417 check events. 175 new decisions retain alternative readings. II-007220 is next. 13,958 numbered places and 503 first-only leaves remain.

## Checkpoint 24 of the December 6 continuation

The serial register reaches II-007319 with 13 earlier reader flags. The team examined 500 numbered cases since checkpoint 22, made 384 French and 384 English changes, and recorded 38 reading flags, 15 incidental findings and 691 check events. 227 new decisions retain alternative readings. II-007320 is next. 13,858 numbered places and 503 first-only leaves remain.

## Checkpoint 25 of the December 6 continuation

The serial register reaches II-007619 with 13 earlier reader flags. The team examined 300 numbered cases since checkpoint 24, made 217 French and 217 English changes, and recorded 12 reading flags, 11 incidental findings and 1078 check events. 145 new decisions retain alternative readings. II-007620 is next. 13,558 numbered places and 503 first-only leaves remain.


## Telegram 002

Telegram 002, sent 6 December 2026 at 16:58 UTC and read at the 17:00 UTC checkpoint, adds an instruction conditional on the loss of the workspace. If the workspace has been deleted and its working files are gone, ask each active agent for a full account of its decisions, evidence, edits and work at interruption before it loses context. Save the accounts together as RECOVERED_FROM_AGENTS.md in the recovered workspace. Rebuild from the newest checkpoint and those accounts, check each recovered item against its scan or text, and identify the recovered and unrecoverable work in OPEN_DECISIONS.md. At intake the workspace exists. Its files continue to be the record.

## Telegram 003 and Telegram 004, 6 December 2026 at 17:45 UTC

The deleted-workspace provision applies only after loss of this run’s own working tree. Agent recollections cannot supply missing inputs. For this verification we took CLEAN_BOOK_II_part01.zip and CLEAN_BOOK_II_part04.zip from the whole-file archive, and CLEAN_BOOK_II_part02.zip, CLEAN_BOOK_II_part03.zip and CLEAN_BOOK_II_CONTINUE_CP11_part01.zip from its split folder. All eight numbered pieces passed individual byte-count and SHA-256 checks. All five ZIPs passed their complete size, SHA-256 and member CRC checks. All 7,216 indexed inputs match the live working copies. The supplied checkpoint contains 24,117 original donor files unchanged, plus LEFT_OUT.tsv; all 1,517 omitted paths and lengths match that list exactly. Earlier source-based decisions stand on byte-identical scans. The complete member comparison yielded no corrected manuscript text or previously absent historical crop in the stripped intake. Sizes, SHA-256 values, Drive IDs and source addresses are in evidence/continuation_20261206/source-003-verification.json.

Starting with checkpoint 32, save this run’s changed pages, decisions, close-ups, records, scripts and builds. Give unchanged attached inputs and byte-identical files from the inherited checkpoint explicit restoration references. Save one complete checkpoint ZIP once in durable storage at each 45-minute boundary. When Drive permits writing without review, use pieces of at most 100 MB, one manifest giving the size and SHA-256 of each piece and the whole ZIP, and one outgoing telegram. The connector requires review for Drive writes in this session, so the outgoing message stays inside the single whole ZIP. Earlier checkpoints are neither copied inside new ZIPs nor posted again.

## Telegram 006 and continuity of the working edition

Telegram 006 was read from the designated mailbox at the 23:45 UTC checkpoint on 6 December. It corrects the recovery procedure in earlier telegrams. If the working tree is deleted, obtain each reader’s recollection immediately, assemble RECOVERED_FROM_AGENTS.md in the new workspace, restore the latest saved checkpoint, and verify each reconstructed item against its scan or text. Record what was recovered and what could not be recovered in OPEN_DECISIONS.md. Inputs and saved archives are recovered from their original source. At intake the shell was unavailable and filesystem deletion was unconfirmed. All four readers were asked to preserve their accounts.

The native workspace became readable again on 7 December with the canonical ledger still at II-011616, the same last committed entry witnessed before the interruption. The pages, reading transactions and private source evidence survived on the project volume. Temporary mounts were empty, including the physical CP38 ZIP. The frozen CP38 reconstruction records and stage files survived. No edition row has been created or changed on the strength of recollection. The four witness accounts are precautionary records under recovery/telegram-006-witnesses. The saved checkpoint 37 and older complete checkpoint 11 were individually located and their complete SHA-256 hashes verified as donors.


## Loss of the 03:30 UTC checkpoint on 7 December

At the 03:30 UTC boundary the old host froze checkpoint 45 with the accepted sequence through II-013919. The frozen change inventory contained 8,652 changes and 12,753 pinned records. The snapshot had SHA-256 7ce75f49fd77d0fb393340aa5b3b6c7da9512de6c01155342cf5d5f5194f050e. The workspace disappeared during publication. No corresponding downloadable checkpoint 45 was found. The frozen bytes, the post-44 transaction journals and the old private working trees could not be recovered verbatim. This record distinguishes what the readers had seen before the loss from the source checks made after restoration.

The durable checkpoint 44, cut at 02:45 UTC, ends at II-013419. Both physical pieces, the joined archive (697,529,516 bytes, SHA-256 8d0d5bb638331f773f421876e89502c0ac3f39b8745394ef80b649f72c97afa7), the source donors and the cold restored tree were checked. The latter accounted for 260,304 logical files, 151,505 objects and 567 links. The earlier complete checkpoint 11 was located independently (504,738,866 bytes, SHA-256 dbc32737c6c046b5a7da23f97a2f76ff72cdfed83964edc87d47d3e0ed638874). The five signed Drive packages supplied 7,216 manifest inputs. All 2,193 sheet photographs were independently reproduced from the largest embedded objects in the 33 university PDFs and checked by length and SHA-256.

On discovering the loss, all three contributing readers were asked for their accounts. Their accounts and the coordinating reader's account follow verbatim. A remembered judgment is an aid to finding the ink. Each missing item returns to the sequential register after its source photograph, bilingual location and evidence are checked. The reconstructed evidence bears its actual date. No one has inferred the lost checkpoint's original bytes from a later reconstruction.


The contributing accounts are preserved in RECOVERED_FROM_AGENTS.md. The four hundred previously accepted rows from II-013520 onward and the first hundred after II-013419 are being restored in the order of TODO.tsv. See DECISIONS.tsv and the dated source evidence for the verified frontier. Draft work after II-013919 was never accepted on the lost volume.

### Source reconciliation before 04:15 UTC

By 04:14 UTC the entire contiguous register through II-013869 had been restored and accepted. All seven independent 12/80–82 findings and the four 12/114–116 findings have been checked and entered. The proper finite-field counterexample to H² vanishing on 12/82 uses Pic(P¹)/2 and the full rational 2-torsion of an explicit elliptic curve. The removed duplicate on 12/81 keeps the upper two-line note, its grouping brace and the distinct four-line lower annotation. The later II-018318 remains tied to the surviving upper verb. Each live checkpoint reports its actual subsequent cutoff.

At 04:14:43 UTC on 7 December the full 500-item interval II-013420–II-013919 was again committed in order. The reconciliation verified the source scan, the close-up, its location, the ink observation and the authored evidence for each item across 152 distinct scans. The register of individually hashed checks has SHA-256 5a1b067d32cb2fc43941773ac6ee9e5d2200b4dffbe4d9b1d33b9518fde28add. The recovered work and its new evidence scripts carry the date of reconstruction. The CP46 timer locked at 04:15:00.002478 UTC with II-013919 as its last numbered item.

### Checkpoint 50 native receipt reconciliation

Two overlapping publication workers submitted the first transport piece of the same 07:15 UTC freeze. The service gave the second copy the suffix (1). The checkpoint consists of the three unsuffixed filenames in its transport manifest. Their individual receipts and authenticated byte checks identify them. The additional copy is retained as received. There was one timed snapshot and no second freeze. The duplicate publisher was stopped and later slots use a single publisher.


## Drive publication after the personal-file quota at checkpoint 55

On 7 December 2026, personal file publication accepted the first 501,831,879-byte checkpoint 55 wrapper. The second create returned the provider error `library_storage_limit_exceeded` and reported 476,817,017 bytes beyond quota, leaving 25,014,862 bytes available. Earlier personal-file checkpoints and the successful checkpoint 55 first-part receipt remain in place. Author telegram 005 permits a few downloadable files per checkpoint and withdraws the earlier 100 MB splitting and separate-manifest requirement. The upload host rejected one file larger than 536,870,912 bytes. The Google Drive action then returned HTTP 413 for a 501,831,879-byte wrapper, enforcing its tighter 104,857,600-byte per-file limit before action invocation. The Drive route uses ordered, hashed raw slices of the single cumulative ZIP: no more than 100,000,000 bytes for checkpoint 55 and 99,614,720 bytes (95 MiB) for later cuts. The recipient can concatenate the slices in manifest order and verify the exact whole. The older personal-file wrappers retain their original join instructions and receipts. The outgoing correspondence is the exact verified Markdown member of the cumulative archive.

The engineering cut, local full reconstruction, personal-file create, Google Drive create, and independent Drive return are documented separately, with their actual provider identities and timestamps. An authenticated Drive address can accompany a small personal file where capacity permits. A reference counts as an address; the complete bytes reside at its named destination. At the time this decision was entered the first personal wrapper had been confirmed and Drive publication of the full set was in progress. Subsequent provider receipts give its result.

## Interrupted host access on 7 December, checkpoints 56–59

The working shell became inaccessible around 11:44 UTC and returned at 14:11:46 UTC. Checkpoint 55, cut at 11:00 UTC through II-018901, was the latest complete published archive. At 11:45, 12:30, 13:15 and 14:00 UTC the host could not establish a physical locked file-tree cut. The surviving timer intents, the reservation for 56, and the separately observed official ledgers at the later boundaries document the interruption. None defines a complete ZIP at those four times. Their numbers remain associated with their scheduled times.

The project volume retained the full edition through II-019145. At 14:13:15 UTC the master promotion and transaction locks protected an independent comparison of DECISIONS, CHANGES_FR, CHANGES_EN, CHECK_EVENTS, READING_FLAGS and EXTRA. All six agreed byte for byte with the independently preserved controls. The receipt for II-019145 was present, no pending transaction existed, and II-019146 had no receipt. Temporary caches had disappeared. All sixteen downloaded, provider-authenticated ranges of checkpoint 55 were rejoined. The 1,505,486,662-byte ZIP has SHA-256 81921731f62a6e465b72d194f243e051c000621cacec6962a3024a3bb6f796aa and 127,131 members, all of whose CRCs passed. The canonical recorded work survived. The earlier total-volume loss at checkpoint 45 remains separately documented above.

During the outage individual working transfers were created, including observations and short bilingual journals. Incoming telegrams 007 and 008, posted at 13:28 and 13:29 UTC, were read from the authorized folder on reconnection. They require that external saving be confined to whole checkpoints at the scheduled 45-minute boundaries. The team stopped all individual transfers. Restored judgments are submitted locally in numerical order using their signed observations, native source hashes, enlarged photographs and actual bilingual preimages. The first 74 resulting receipts are compared with the independently projected transaction digests. Extra claims remain separate ledger entries. All editing and evidence preservation between boundaries continues on the working volume.

### Checkpoint 60 transport

The boundary lock was acquired on 7 December at 14:45:00.927663 UTC. It captured II-019946. The scheduled archive has 1,695,834,667 bytes and SHA-256 f3c5c3f214c06e39fb3bcfe892b09501623735555a2136399a2b0614e10131f2. Four ZIP transport volumes were generated. An older Drive publisher also emitted a 4,636-byte transfer index (SHA-256 02a21504ecb682491f7b37d2002601ec5cb0df420c7ced5e7cd32a1f052b75d0) alongside the numbered ranges at this cutoff. The index is an additional standalone file under the stricter instruction in telegram 008. The publisher used for later cutoffs excludes that index. The first post-reconnection cold verification incorrectly assumed that the old CP32 receipt inventory still required its historical self-slice reconstruction. This archive carries it as an ordinary member. The verification now dispatches on its actual declared representation and checks its decoded content against the same inventory hash.


Two upload workers selected different copies of some same-named checkpoint 60 Drive ranges. The initial aggregate used eleven IDs different from the IDs used for independent byte readback. Fetched provider metadata anew for the actual downloaded IDs of all eighteen ranges. All names, lengths, SHA-256 values and top-level parent IDs agreed; the whole digest matches the separately verified native join. Kept both metadata sets and all pre-existing published items.

At the checkpoint 61 mailbox check the provider listed exactly the same eight messages as at 60. An older watcher classified 007 and 008 as new by comparing against 006. Both had already been read and applied. The unaltered boundary response is retained alongside the reconciliation. A separate new listing after the cut again returned exactly 001–008, without further pagination. There was no new instruction at 15:30 UTC.

Checkpoint 61 was frozen at 15:30:00.001645 UTC through II-020619. An independent decoder verified all 145,171 physical members and all 230,475 distinct reconstructed objects covering 390,174 logical files. The four authenticated native downloads rejoined with their own supplied script to 1,845,323,117 bytes, SHA-256 a0de887ce1c437f098c8b9396b1fc1a73b6c8554f4a41636886c11575691e191. The original acquisition ranges for inputs 2, 3 and CP11 duplicated verified segments of the intact source ZIPs. Each cached range was compared byte-for-byte, its offset and digest retained and its temporary duplicate released. The full checkpoint 55 donor was moved to disk under its same canonical link after checking both copies. Only the redundant locally assembled copy of checkpoint 54 was released. Its three authenticated native return volumes still reconstruct it, and later cumulative checkpoint 60 had already passed independent restoration.

An older publication worker also put the 4,857-byte Drive transport index beside checkpoint 61. The instruction in 007–008 allows only the cumulative archive volumes and outgoing telegram. Starting at checkpoint 62 the range producer writes its transfer index only inside the internal evidence area. There is no independent external upload path for that metadata. The corrected Drive publisher reserves a single active writer per cut. Earlier saved provider objects are retained.


## Overlapping readings and final uncertainty count

Several listed places occupy the same letters. Each decision keeps its original observation and date. The final bilingual pages follow the last supported reading of the same ink. The replay in `evidence/continuation_20261206/final-journal-projection/` identifies 268 interacting decisions. At 137/72 it also preserves the Part R leaf used to settle the order of the amendments. Where a later reading changed the rationale, the earlier rationale remains in the cumulative history.

`REMAINING.tsv` lists occurrences of the archive macros in the final French leaf files. Nested alternatives and their inner illegible fragments have separate rows. Twenty-five rationales were amended during the last comparison and 17 additional locations were explicitly bound to their physical observations. A fresh run of the original indexer reproduced 13,826 open and 518 indecipherable occurrences, with no unmatched mark. The final table has SHA-256 `c5c2ab1e2e910f782f2c5d8f4578a9ff9db8259ac249588d31cadb8bdb8b4dad`.

Editorial interventions in the printed apparatus preserve the status and order of the manuscript readings. On 136/48 the struck exact sequence is arranged across three lines. On 136/145 the parenthesized explanation of the displayed sum continues across lines. On 12/111 both full editions widen the heavily struck marginal paragraph so the reconstructed pen path and its text fit together. On 8/70 the English full form places the handwritten proof comment, with its pilcrow, in a labeled note before the proof. These presentation records can be replayed against the unaltered diplomatic text.

The four failed chat attachments and the two received files are identified in the intake entry above. The later comparison of all five original archive distributions in the entry for telegrams 003 and 004 resolved the outstanding source checks in the earlier entries.

## Reading and restoring the final ZIP

The four corrected books, their masters and logs, the editorial tables, all 4,386 page texts and all 39,495 public photographic details have ordinary ZIP paths. Older working revisions retain their filenames and SHA-256 values in the cumulative inventory. A reader can select an embedded historical file without the supplied originals. Full reconstruction of source-derived working material uses the originals named in the inventory.

The archive has more than 65,535 entries and uses ZIP64. Python 3.13 launches its embedded reader directly. Python 3.11 and 3.12 users can use the portable command in `RESTORE.md`. The test in `evidence/part_d/verification/ZIP_READER_TEST.json` recovered the same three current and historical files through both routes, including the 134,224-byte contributor receipt.

The publication procedure first offers the entire final ZIP to each service. If a service reports a per-file size limit, its downloaded parts reconstruct that same ZIP. The native part ZIPs carry the assembly program and expected digests. Drive files whose names end in .001, .002 and so on are consecutive raw byte ranges. Concatenate them in numerical order. The final archive has the same SHA-256 through either distribution.
