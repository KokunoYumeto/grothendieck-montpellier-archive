# The Pursuit of Stacks

Book VI of *The algebraic geometry of Alexander Grothendieck and its development*. Edition of 4 December 2026.

**Read POST.pdf** for the reference edition. Its opening findings point to the pages on which arguments, counterexamples and dated claims are discussed. **Read POST_WITH_HIS_TEXT.pdf** for the companion edition with selected passages in their recorded language and in the project's English layer. Page numbers in the findings resolve separately within each edition. The bibliography follows the notes on how the book was made.

## Reading and checking a claim

Start with a Montpellier cote and physical scan or a theorem number. The following tables use tab-separated UTF-8.

| File | Contents |
| --- | --- |
| READING.tsv and READING/ | Individual readings of all 3,565 French page files and one connected mathematical commentary per cote. The 3,543 available English counterparts were compared. |
| READING_FLAGS.tsv | Transcription problems for inspection on the original scans, with proposed readings and a degree of confidence. An unproved or refuted mathematical inference can be correctly transcribed. |
| IDEAS.tsv and OUTLINE.md | Archive ranges, mathematical themes, worked examples and positions in the book. |
| RESULTS_CITED.tsv | Project statements, precise source and version, theorem locator, proof step and standing. |
| LITERATURE.tsv, POST.bib and SOURCES.tsv | Sources by work, bibliographic metadata and sources used by each mathematical section. |
| FIELD.tsv and SEARCHES.tsv | Primary work decisions and searches dated 4 December 2026. |
| CHECK_EVENTS.tsv and SOURCE_WITNESSES.tsv | The scope of reading, re-derivation, finite computation or formal report, with addresses, representations, digests and locators of retrieved sources. |
| HIS_PASSAGES.tsv | Exact source line coordinates and the editorial reason for each selection in the companion reader. |
| TO_POST.tsv, NEW_FINDINGS.md, PLACEMENT.md and OPEN_DECISIONS.md | Unposted texts, mathematical observations set aside for separate work, connections to other parts and editorial choices. |
| editorial/audit/ | Independent mathematical and accessibility readings, corrected statements, scripts, optical proof evidence and final validation. |

The remaining editorial files preserve the chapter sources and working notes behind the book. A planned reference in the outline can have a more precise replacement in the published section or its literature record.

## Building from the source packet

Use a current LuaLaTeX installation with the standard LaTeX recommended and additional packages, Latin Modern, AMS fonts, mathrsfs, TikZ, tikz-cd, xurl and newunicodechar. The archive style has a portable reading mode for installations lacking the original annotation-font packages. The typography of superseded words and uncertain alternative readings depends on the archive style. The source coordinates and the generated bilingual input are independent of this typography.

Unpack the book archive into a new directory. Separately unpack the source packet so its root contains his_french, his_english and tools. From the book directory, run these commands, replacing /path/to/source-packet with that root.

    python /path/to/source-packet/tools/fill_his.py HIS_PASSAGES.tsv /path/to/source-packet
    lualatex -halt-on-error -interaction=nonstopmode POST.tex
    lualatex -halt-on-error -interaction=nonstopmode POST.tex
    lualatex -halt-on-error -interaction=nonstopmode POST_WITH_HIS_TEXT.tex
    lualatex -halt-on-error -interaction=nonstopmode POST_WITH_HIS_TEXT.tex
    python /path/to/source-packet/tools/series_done.py /path/to/source-packet

Repeat a LuaLaTeX pass if it requests another pass for references or the contents. The reference edition can be built directly from POST.tex with the supplied styles. Its passage calls print nothing. The companion wrapper activates those calls. The passage-generation step reconstructs the separate his/ directory locally. POST.tex includes a typeset bibliography directly; POST.bib supplies reusable records. The checked PDFs and both publication logs are included.

The manuscript documents proof review by separate AI instances. Its records distinguish the absence of a human editorial reading, an external report of formalization, and an actual independent calculation. Older work-in-progress entries persist as documentation. The published text, corrected source records and final audit reports give the conclusions of this edition.

## Publication verification

The reference edition has 314 physical pages. The companion has 326 and prints 32 selections from 33 source-page ranges. “Manuscript transcription” identifies the source layer, including passages already written in English. “English witness” identifies the project's English layer. There are 22 manuscript pages for which no English counterpart was available.

This edition records 213 lines of thought, 118 project-result entries, 182 works of literature and 96 decisions on field sources. The dated check register includes independent proof readings, calculations and the scope of third-party certificates. A reported exhaustive census remains identified as such where its case search was not rerun. The source-witness register gives 227 available representation hashes and explicitly identifies ten unavailable retrieval attempts.

The supplied completion checker returned `complete`. The two final publication logs contain no overfull boxes or missing characters. Readers inspected all 640 printed pages. Per-page raster checks, signed optical reports and the whole-book expert and newcomer readings are in editorial/audit/.
