# Style record

The common style of 14 December 2026 is applied: unchanged `series.sty`, A4, Latin Modern, chapter-level shared statement numbering, numeric natbib citations with `plainnat`, canonical manuscript keys and scan terminology, and American prose spelling. Existing labels and mathematical content are preserved.

## Tome-specific conventions

- The inherited `\ZZ`, `\QQ`, `\FF`, `\PP`, and `\GG` macros keep their original bold glyphs. They encode existing notation; the common macros are also available.
- The additional statement kinds `construction`, `computation`, and `claim` use the common theorem counter.
- Diplomatic marginal notes in the reader edition remain displayed as blocks at their text locations because long source notes do not fit a normal margin. The underlying passages are unchanged.
- Lua garbage-collection hooks are conditional on LuaTeX; they have no mathematical or page-layout effect.
- Chapter numbers 6–11 and 13 onward remain reserved for the unfinished planned chapters; printed Chapter 12 retains its established numbering and labels.

## Inherited coverage limits

The editorial pass does not certify the still-incomplete mathematical inventory or human provenance census. Existing individual source attributions are preserved; manuscript source blocks rendered through `\sourceplace` now use the common `\sourcecredit`. Completing a distinct source-and-scope line for every inherited statement requires the remaining statement-by-statement provenance review. The glossary records the printed definitions and working conventions; additional terms are entered as their chapters are resumed. Uncertain manuscript notation is not supplied from memory.

The unchanged `plainnat` style exceeds BibTeX’s character limit when too many entries share its corporate-author/year label. The affected year fields therefore carry a unique nonprinting `\noopsort` token; the tome defines this conventional macro as empty. Displayed years and bibliographic facts are unchanged.

The archive helper for the Cyrillic name in cote 142 resolves its Libertinus font only when invoked. None of the 23 excerpts in this tome contains Cyrillic, so their build does not require that unused font. The common text remains Latin Modern.

Twenty-eight inherited theorem environments began with a paragraph break immediately after their label. An explicit `\leavevmode` now emits the deferred theorem head and its hyperlink anchor before that break; all statement text, labels, and mathematical content are preserved.

The reader archive package reuses `hyperref` without package options; the common series style owns link behavior, avoiding the old archive-only hide-links option clash.

The supplied archive renderer referenced `archive_links.lua`, which was absent from every supplied ZIP. The locally authored helper in `tools/` records mark counts and checks explicit scaling for the 23 selected excerpts; it does not reconstruct the missing original or create per-mark source hyperlinks. These excerpts use no source-context or local-fit calls, and their marginal notes render as blocks. Cote, scan, and source-line headings remain visible.
Unused source-context linking and margin-measurement entry points fail explicitly if invoked; they cannot silently record a successful audit.

The sole authorial page marker in the reader excerpts prints in the passage as `[his p. 18]`. Its former marginal position exceeded the common text edge, and the explicit qualifier distinguishes the authorial page from both scan and tome pagination.

The archive reading projection selects gray only inside `hisblock`. The inherited global gray override was removed so that the reader edition uses the common series hyperlink colors throughout our exposition and bibliography.

## Initial editorial verification on 14 December 2026

At the end of the initial editorial pass the outputs were `TOME.pdf` (467 pages) and `TOME_WITH_HIS_TEXT.pdf` (482 pages). The isolated pdfLaTeX validation produced 466 pages; its PDF is outside the deliverable, while `PDFLATEX_VALIDATION.log` and `PDFLATEX_BIBTEX.log` retain the validation evidence. There were seven successful main LuaLaTeX passes, six successful reader LuaLaTeX passes, and six successful pdfLaTeX passes in this editorial session, with BibTeX between the first and subsequent passes and regeneration after bibliography metadata edits. Extra passes addressed the concrete glyph, anchor, page-marker, and color issues described above.

The final main and reader logs have no overfull boxes, missing glyphs, undefined references or citations, unresolved destinations, or rerun request. The reader retains one harmless OMS-to-CMSY symbol-font substitution for the manuscript's circled asterisk; the glyph is present. BibTeX exits successfully with twelve inherited warnings about missing years or publishers. Those fields were not guessed. The standard runtime also emits microtype notices concerning legacy character-slot mappings; no missing characters were reported. The later exact-edge measurement below identified typewriter punctuation protrusion that the initial line test missed.

The initial text-position test used a rounded modal right edge of 516.0 PDF points and checked only right overflow. It found no line extending more than 4 points beyond that rounded edge after the authorial page-marker repair. This was insufficient: checkpoint 02 measured the exact common-style edges (79.3701 and 515.9059 PDF points) on both sides and found seven hanging list labels and eleven protruded URL-dot lines in each edition. The historical modal-edge result is superseded by the exact-edge verification recorded below; it is not evidence that the earlier PDFs passed that stricter check. Title, opening, plan, New findings, chapter, proof, manuscript passage, errata, and bibliography samples were visually inspected in the initial pass, and the final initial reader build restored the common blue URL color.

Comparison with C6 checkpoint 11 preserves all 1,199 inherited labels and all 12,845 inventory row IDs, statuses, check fields, and printed labels. The 18,116 extracted inherited mathematical blocks remain in order after the seventeen purely typographical replacements of `\mathrm{\acute et}` by `\text{ét}`, which remove missing accent glyphs without changing the notation's meaning. Forty-four printed statement cells have spelling or notation-typography edits. Four repeated inventory reasons now describe their own printed literature theorem's scope. `CHECK_EVENTS.tsv` is byte-identical to checkpoint 11; this pass adds no mathematical verification event. The bodies of all 23 reader excerpts are unchanged after their normalized heading line. All 74 library-link rows were refreshed from the main edition's stable auxiliary labels.

The final structural-check invocation with the actual supplied Tome II.A packet reports only the absence of a tome-local `HOW_THE_RUN_WORKED.md`. That record is deliberately kept once at the series root, so it is not duplicated to satisfy this path-local check. The inherited mathematical incompleteness and the remaining per-statement source-and-scope census described above remain explicit; the structural report is not a claim that those tasks are complete.

## Checkpoint 02 exact-edge repair and release

The checkpoint measurement found eighteen lines per edition beyond the unchanged four-point tolerance: seven custom condition labels in the balanced-rank theorem and eleven bibliography URL-dot lines. The exact before-state, PDF/log hashes and offending lines are retained in `records/C7_LAYOUT_CORRECTION_BASELINE.json`. The list now has a local explicit label width and left indentation; its seven labels and all mathematical text are unchanged. `TOME_PREAMBLE.tex` uses `\UseMicrotypeSet[protrusion]{alltext-nott}` to keep typewriter punctuation inside the text edge, while preserving the font and the common-style geometry. `series.sty` is unchanged.

The repaired outputs are `TOME.pdf` (467 pages, 3,156,759 bytes) and `TOME_WITH_HIS_TEXT.pdf` (482 pages, 3,396,895 bytes). This repair required one successful LuaLaTeX pass for each edition, using the existing settled bibliography/auxiliary inputs, and four successful pdfLaTeX passes with BibTeX after the first. The fourth pdfLaTeX pass used a shorter relative output path so its genuine final page-count log line remained unwrapped for the unchanged measurement parser; it changed no source or tolerance. The cumulative editorial counts are eight main LuaLaTeX passes, seven reader LuaLaTeX passes and ten pdfLaTeX passes. `records/C7_LAYOUT_BUILD_RUN.json` gives the actual commands, exit codes and durations. BibTeX retains the same twelve inherited missing-year/publisher warnings.

The unchanged II.B measurement program was run with the II.B preamble, which resolves to the same unchanged common `series.sty`. Its exact text edges are 79.3701 and 515.9059 PDF points. It visited all 26,430 main-edition text lines and all 27,352 reader-edition text lines: neither edition has a flagged line; maximum right overflow is 2.4327 points and maximum left overflow 2.1051 points. The separate 466-page pdfLaTeX output was also measured over all 26,153 lines: no flagged line, maximum right overflow 2.8582 points and left overflow 2.1161 points. Every final log has zero overfull boxes, zero missing characters, zero undefined references or citations, and zero fatal errors. The reader retains the already documented harmless circled-asterisk symbol-font substitution. No four-point tolerance was widened.

The complete measurements are `records/C7_LAYOUT_VERIFICATION.json` and `records/C7_PDFLATEX_LAYOUT_VERIFICATION.json`; release hashes are in `records/C7_LAYOUT_RELEASE.json`. Main physical pages 242 and 455 and reader physical pages 252 and 470 were rendered and actually viewed after correction, covering the repaired list and a formerly protruding bibliography URL. This is a bounded visual review plus an every-line geometry measurement, not a claim that every page was viewed. All existing main auxiliary label lines are unchanged, so the existing library-link page locators remain current. `CHECK_EVENTS.tsv` is unchanged; the repair creates no mathematical check event.
