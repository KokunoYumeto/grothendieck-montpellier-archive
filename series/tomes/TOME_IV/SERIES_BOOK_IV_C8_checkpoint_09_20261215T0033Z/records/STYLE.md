# Book IV: conventions in the current working source

Updated 14 December 2026 for the C8 continuation. This is an editorial record of the source actually used. It is not a new verification of the inherited mathematical arguments or source findings.

## Shared preamble and page

The tome uses the supplied `series.sty` unchanged, SHA-256 `32664a88b59f8bbed2f388375e92d3e15a4b09396887b1142ffc160d5998e726`. `TOME.tex` begins with the 11-point, one-sided, open-any book class, passes `no-math` to `fontspec`, and loads `series` followed by `hislayer`. The option preserves the ordinary mathematical accent fonts: without it, a legacy mathematical acute accent addresses a missing control-code glyph in the text font. It does not change `series.sty`.

The shared page is A4, with 28 mm inner and outer margins, 27 mm top and 29 mm bottom margins. Text fonts are Latin Modern. Numeric natbib citations and the unmodified `plainnat` bibliography style replace the earlier author-year citations and extended style. The title page has a unique hidden alphabetic page anchor; the front matter then uses Roman numbering and the main matter Arabic numbering. The main and reader editions use the same source. The root contains the current PDF and latest log of each edition; the compatibility pdfLaTeX build and intermediate stage output stay outside the checkpoint tree.

The previous checkpoint used 170 × 240 mm paper and a 128 × 196 mm text rectangle. The common page has a 154 × 241 mm text rectangle. Its larger text area changes the page count substantially; the current labels and input graph, rather than inherited printed page numbers, identify the material.

## Opening and chapter order

The common `seriesfrontnote` occurs in a `withouthis` environment at the beginning of the front matter. The opening, `Plan of the tome`, and `New findings` are unnumbered chapters in that order. The mathematical finite-evaluation and interpolation material has its own first numbered chapter; its inherited `front:methods` label is retained.

The former large regular-figures chapter is divided at existing input/section boundaries into seven chapters: regular figures over rings; quadratic algebras and their relative products; extensions, parity, and comparison maps; scalar coefficients and tensor boundaries; binary forms, value lines, and norm torsors; reflections, discriminants, and quadratic covers; and quaternion algebras and quadratic spectra. The existing statement and proof labels are retained. The whole working source now has 30 numbered chapters, followed by its appendices.

The plan reads the current chapter order and gives each chapter's title, subject, manuscript cotes found in that chapter, and a `pageref` to its starting label. Its remaining subject groups are explicitly provisional: the inherited inventory leaves thousands of rows without a mathematical placement. Counts are counts of inventory rows, not counts of distinct results. This working plan does not assert a complete final disposition of those rows.

## Statements, proofs, and references

The statement environments, shared chapter counter, equation numbering, and common operators come from `series.sty`. Existing proof-label navigation code remains in the main source so a proof label points to its own proof. References use the retained semantic labels. The six inserted chapter boundaries and first methods chapter change printed numbers; inventory page and theorem numbers must be refreshed from the current auxiliary files.

Thirty local notes already recorded as manuscript errors are formatted as `correction` environments, with their original labels and mathematical contents. Uncertain manuscript readings are not promoted to errors by this pass. Broader theorem and corollary arguments retain their original environments. The placement of an existing source note in a correction environment does not count as a newly proved inventory result.

Source-credit sentences retain the distinction between the human source, prior AI work, and the precise contribution of this tome. Actual model, mode, effort and check descriptions are retained in the provenance/check records. An author not identified by a supplied record is not silently assigned to an AI system. In particular, a dossier is no longer entered as a fictitious personal author merely to group its bibliography entries.

## Bibliography and manuscript locators

A manuscript has one bibliography entry per cote, under `GrothCote` followed by its cote number. Its catalogue title and archival date are retained; its bibliography note identifies the archive and cote. Catalogue dates containing square brackets are printed in full in the note; the natbib year label carries the same date wording without those brackets, which otherwise break the generated optional bibliography label. The full alias table is in `NOTATION.md`. Source versions, bounded-reading scopes, verification notes, run identifiers, and receipt metadata from all 513 inherited bibliography entries were transferred into the existing `LITERATURE.tsv` verification fields before the corresponding bibliography cleanup. This transfer preserves inherited information and does not attest a fresh reading of every entry.

Bibliographic fields now describe the publication or supplied research record. Actual AI authorship remains authorship. Unknown dates are `n.d.`; unknown authors receive no invented name. Distinct bibliographic `key` fields identify anonymous supplied records and avoid `plainnat`'s same-author/same-year suffix limit. Newly compared human sources retain their original titles and source authors.

A PDF page of a manuscript is called a scan. Leading zeros are omitted in reader-facing locators. A manuscript or archive sheet number is stated separately when present in the record. A distinction that is not established by the available source is not guessed. Filenames, source keys, quotations, mathematical notation, and archive titles are not respelled as prose.

## Source findings

The last appendix is `Findings in published sources`, labelled `ch:findings`. It contains the fixed `About these errata` text once. Numbered findings use `sf:` labels and the single `sourcefindingfield` macro, with the seven plain-type titles required by the common style: Source and version; What the source states; Kind; Evidence; Repair; Earlier notice; Check.

The initial editorial projection contains 53 published-source findings and 226 pointers to manuscript readings, comparisons, and corrections. Qualifications and confirmations retain that status. The appendix does not turn every entry of `SOURCE_FINDINGS.tsv` into a claim that the source is false. Earlier source-finding labels are retained beside their appendix entries. Local calculations retain an `:argument` label where their previous finding label has moved. The manuscript list points to the mathematical location with `pageref`.

The long, repeated C77 projection of receipt paths, hashes and check-event JSON is no longer printed in the mathematical chapter; its complete records remain in `SOURCE_FINDINGS.tsv` and `CHECK_EVENTS.tsv`. Printed checks state the recorded actor, model/mode when specified, kind of check, and date. Machine receipt data remain in the records. Repeated full passages that earlier rows placed identically in three fields are printed once as evidence, with the other fields referring to that evidence. No new proof or fresh whole-source validation is claimed by this arrangement.

## Manuscript layer

`HIS_FRONT.tex` is the canonical reader preface, beginning `The manuscript passages`. `his/front.tex` is an input wrapper, and `tools/fill_his.py` writes that wrapper instead of a second copy of the preface. The preface explains the supplied transcription, English rendering, mathematical commentary, transcription marks, and the meaning of scan.

The supplied `hislayer.sty`, archival helper, and fill script are local build dependencies. The helper loads already-shared packages without conflicting fontspec or hyperref options. Its Lua link support is found in `code/archive_links.lua`. The inherited OMS-to-cmsy declaration explicitly selects the same glyph previously obtained by font substitution. The common series file is untouched.

## Language and glossary

American spelling is applied to ordinary English prose, preserving mathematical content, labels, citation keys, macro names, filenames, URLs, source titles and marked quotations. Long displays or formulas are broken at mathematical separators when the current build demonstrates overflow; their expressions are preserved.

`GLOSSARY.tsv` uses the common nine columns in order: `french`, `english`, `notation`, `notation_grothendieck`, `meaning`, `defined_grothendieck`, `defined_tome`, `variants`, `notes`. Current notation is in mathematical delimiters. The general translation of *schéma en groupes* is *group scheme*; the specific one-parameter group scheme has its own row. Missing Grothendieck notation remains empty rather than being reconstructed from a modern formula.

## Build and review scope

`code/build.py` runs LuaLaTeX, BibTeX, and two further LuaLaTeX passes for each edition, plus the same main-source sequence with pdfLaTeX. It reads the final logs, measures every extracted PDF text line against the modal right endpoint, and records the current result in `records/build/BUILD_CHECK.json`. Visual review of flagged and selected pages is recorded there with its actual scope.

This is a working checkpoint. Successful compilation, stable labels, source-input coverage, and a measured line-bound check are distinct from a mathematical proof check and from visual reading of the whole tome. Neither a final all-page visual pass nor completion of the open inventory is claimed here. Any remaining current build or layout issue is reported in the build summary and handoff instead of being silently cleared.

The isolated pdfLaTeX compatibility sequence through Original318 was completed after the catalogue-date, title-anchor, and two quotation-prose corrections on 2026-12-14T17:58:03.529601+00:00. It has no undefined references/citations, missing glyphs, duplicate PDF destinations, overflow above 2 pt, or measured right-edge excess above 4 pt. The later319–320 source inputs await the next build. The next complete Lua builds will incorporate the title-anchor and archival font declaration changes; checkpoint-01 remains the last complete reviewed Lua build until then.
