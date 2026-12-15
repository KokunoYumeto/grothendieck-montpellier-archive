# Tome I.B — common style and local conventions

## Scope of the 14 December 2026 pass

This is the one-time editorial pass required by `STYLE_COMMON_20261214.zip` and the C7 continuation prompt. Tome B remains suspended for substantive mathematical work. No inventory status, mathematical assertion, proof argument, or independence claim is changed by this pass.

`series.sty` is installed byte for byte from the supplied common-style archive. Its SHA-256 is `32664a88b59f8bbed2f388375e92d3e15a4b09396887b1142ffc160d5998e726`. The class is `book` with `11pt,oneside,openany`; `series` is the first package and `hislayer` the second. Shared package loads, theorem definitions, fonts, page settings and macros have been removed from the local preamble. The extra `assumption` environment retains the shared theorem counter. The remaining local macros supply notation used by the existing proofs.

## Front matter and chapter order

The common front note is called inside `withouthis` on the title page. The opening, `Plan of the tome`, and `New findings` occur in that order. The plan preserves the four printed chapter numbers and page references, then specifies eight future chapters by subject, manuscript setting and present unresolved-row count. The manuscript settings come from the recovered input map; they are prospective reading locations, not claims that the printed theorems occur at those locations or that those scans have now been read.

The eight counts total 7,135 imported unresolved rows, comprising 7,133 blank statuses and two open questions. Their editorial allocation follows source families, numbered paper subjects, inherited reading-guide sections and recorded statement subjects. Imported variants and source cross-references are counted separately. The allocation does not assert 7,135 distinct theorems and may be refined after mathematical verification. The four printed chapters still represent 50 canonical units and 76 source occurrences.

`HIS_FRONT.tex` is the sole reader front. Its title is `The manuscript passages`; it explains the five transcription marks and distinguishes archive PDF scans from manuscript page numbers. No passage is selected in the inherited `HIS_PASSAGES.tsv`, so the reader edition adds no manuscript transcription. The redundant `his/front.tex` has been removed. The front-only `hislayer.sty` is copied unchanged from the inherited tools directory and placed beside `series.sty`.

## Language, notation and source credits

The pass makes 112 prose replacements in seven TeX files: American `fiber` and related forms, `labeled`, `neighborhood`, and UTF-8 `étale`. Protected mathematical spans, labels, citation keys, macro names, filenames, URLs and quoted material are excluded from this spelling pass. All 221 pre-existing source labels remain. All 3,385 captured pre-existing mathematical spans remain byte for byte and in their original order.

Fifty `sourcecredit` paragraphs follow the fifty canonical printed statements. They distinguish the exact construction from the human results used and use the previously recorded locators. This pass is not a new reading of those sources. No previously unchecked manuscript passage has been assigned a false verified locator. Existing labels are retained as aliases rather than renamed to the new-label convention.

`GLOSSARY.tsv` contains 53 entries with the nine required columns. French terms, English terms, local notation, meanings and printed-definition labels are supplied where present in the current text. The manuscript-notation and manuscript-definition fields remain blank because no corresponding exact manuscript definition was verified during this editorial pass. This is a glossary of the present exposition, not a declaration that all terminology of the future chapters is already covered.

The old mathematical notation is retained. In particular, the existing styles of blackboard-bold symbols and the explicitly distinguished uses of `M_R` in alternative constructions are not globally rewritten. Such a rewrite would exceed the authorized prose-only pass. The corresponding variations are recorded in the glossary and the existing notation file.

## Bibliography

The manual bibliography is replaced by `plainnat` over `TOME_references.bib`. All 37 inherited keys remain. Author separators and inherited year fields are normalized for BibTeX; published titles and URLs remain intact. Concise printed verification notes are separate from the complete inherited notes retained in `annote` fields. Existing published Grothendieck references remain published-source references. No manuscript citation key is invented for an unverified reading location in the prospective plan.

There is no current `SOURCE_FINDINGS.tsv` in the inherited lean Tome B. This editorial pass does not promote historical report comments into new mathematical findings or create a source-findings register. The existing mathematical counterexamples and their credits retain their exact prior scope.

## Validation state

The source-preservation checks above passed. All 221 pre-existing labels also occur in the final auxiliary file, and all 50 canonical theorem numbers are unchanged. Only page fields were refreshed in the current printed-unit table (44 changed pages) and the library links (13 changed pages). Recorded statement hashes, inventory statuses and mathematical check events were not rewritten.

Both delivered editions were rebuilt with LuaLaTeX, BibTeX, LuaLaTeX and LuaLaTeX. `TOME.pdf` has 97 pages and `TOME_WITH_HIS_TEXT.pdf` has 98 pages. Both final logs have zero errors, overfull boxes, undefined references or citations, and missing-character warnings. The extracted mathematical text and back matter are identical between the two editions. Both delivered PDFs and logs were copied from those successful builds.

The separate reader compatibility sequence was pdfLaTeX, BibTeX, pdfLaTeX and pdfLaTeX. All four commands succeeded. Its final log has one overfull box of 0.22386 pt, below the 2 pt limit, and no errors, undefined references or citations, or missing-character warnings. The compatibility PDF is not delivered.

The paper is A4, 595.276 by 841.890 PDF points. The common geometry reports text width 438.17245 TeX points, text height 685.71143 TeX points and head height 15 TeX points, with the supplied 28 mm inner and outer margins, 27 mm top margin and 29 mm bottom margin. The title, opening plan, a mathematical page with its source credits, the reader front and a bibliography page were rendered and visually inspected. They show no clipped material. No LuaLaTeX page was flagged by the overfull-box check.

The first build attempts failed before a usable PDF because the runtime lacked its formats, Lua font modules and aggregate font map, and had stale filename databases. These runtime dependencies were repaired outside the checkpoint tree; the supplied `series.sty` was not changed. Before building, the process measured nine visible CPUs, load approximately 0.03, approximately 4.9 GiB available memory and 4.35 GiB free on the research filesystem. No failed or compatibility PDF replaced a delivered PDF.

The unchanged 14 December completion checker was run against the recovered original Tome B metadata and reports `not complete: 8 problems`. Five are unfinished inventory fields; one is the absence of fresh mathematical check events for 74 previously proved occurrences; one is the empty manuscript-passage table. The remaining diagnostic is a source-parser limitation: the checker looks for the literal words `CC0` and `public domain` in the expanded TeX inputs, while the required `seriesfrontnote` supplies them from `series.sty`. The full fixed note is present in the rendered public-domain edition. Neither the checker nor the common package was altered to hide this diagnostic. There is no claim of whole-tome completion or new mathematical movement.
