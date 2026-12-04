# The Detour through Combinatorial Geometry — Book IV

This package contains the complete authored exposition and its supporting evidence, source concordances, exact calculations, and build tools. It is current to 3 December 2026. The work is AI-authored; the afterword and checking registers identify the models, the inherited source credits, and the actual scope of this preparation's reading and calculations.

## Release contents and verification

The final deposit edition has **111 pages**; the bilingual reader has **118 pages** and **12 selected passages from 13 page ranges**. The merged records contain **182 statements**, **220 check events**, **39 reported current-result entries**, and **271 source-read records**. All **34 supplied field works** have a screening decision. The theorem concordance has **92 rows**, covering the **36 explicit main-theorem blocks** in the prepared papers and **40** in the eight successor manuscripts, plus duplicate-version and consolidation concordances. All fourteen prepared-paper dossiers are represented.

Both final PDFs pass the stated log gates and have been rendered and visually inspected throughout. The final publication audit gives the exact PDF hashes and links each visual report to the inspected version. Every one of the **4,657 source files** listed in the supplied manifest still matches its original size and hash prefix.

## The two editions

- `POST.pdf` is the Hexagon edition. `POST.tex` and `chapters/` contain freshly written mathematical exposition, with the original-text layer disabled by default.
- `POST_WITH_HIS_TEXT.pdf` is the reader with selected French passages and their supplied English translations. Its two-line TeX entry point enables the same source's passage layer.
- `POST.bib` gives author–date references and precise versions. Unposted project manuscripts remain explicitly in preparation; `TO_POST.tsv` lists their publication actions.

The book develops flags and reconstruction, simultaneous triangulations and profinite operations, cubic configurations and three-nets, integral regular figures, polygons and quadratic algebra, pseudoline relative positions, conformal surgery, and convolution concentration. The final mathematical chapter integrates selected developments through the reporting cutoff, including the precise externally certified Dirichlet-GRH theorem and the different status of the newly released class-group papers.

## Rebuild

Use a reasonably complete TeX Live installation with LuaLaTeX, BibTeX, Latin Modern fonts, and the packages named in `POST.tex` and `archive.sty`. In particular the reader needs `ulem`, `lua-ul`, `luacolor`, `mathrsfs`, `newunicodechar`, and TikZ. Python 3 is used by the build and audit programs.

From the package directory:

```bash
python tools/build.py --posting-only
```

To rebuild the reader, first obtain the unchanged transcription source tree from the original supplied collection or its corresponding edition. It must contain `his_french/<cote>/<page_file>` and `his_english/<cote>/<page_file>` with the line numbering recorded in this package. Then run:

```bash
python tools/fill_his.py HIS_PASSAGES.tsv /absolute/path/to/source-tree
python tools/build.py
```

The generated `his/` directory is deliberately absent from the delivered ZIP. No source page is bundled. The French and English selected lines are not silently corrected; `READING_FLAGS.tsv` records issues for editorial comparison with the scans. Hashes of the actual selected source pages are preserved in `audit/passage_selection.json`.

The adapted `hislayer.sty` keeps passages disabled by default and treats a missing selected reader passage as an error. The adapted `archive.sty` preserves the supplied transcription marks while localizing the legacy figure macro, using block notes suitable for an inset, and supplying a portable font fallback. `archive_links.lua` is a small authored metadata auditor because the supplied style referenced an unprovided Lua dependency. Passage headings link to the public transcription repository; no external source is fetched by the TeX build.

## Evidence and concordances

`RESULTS_CITED.tsv` records mathematical statements, status, source, theorem and proof locator. `CHECK_EVENTS.tsv` records genuine checking events and their limitations. `FIELD.tsv` distinguishes the standing of every recent result reported. `FIELD_SCREEN.tsv` documents the selection from all 34 supplied current-field works and further primary literature. `MAIN_THEOREM_COVERAGE.tsv` maps original-paper and successor-volume main-theorem occurrences to their treatment in the book, including deduplicated and strengthened clauses.

`SOURCES.tsv` separates direct archival page reading from source-mediated attribution. Cotes 67, 68 and 154 are not in the supplied Book IV page selection; the corresponding mathematical bridges are attributed through the research papers. `SOURCE_READS.tsv` records source versions, actual reading scope and hashes for materialized sources. A hash of a web-tool extraction is explicitly distinguished from a raw PDF hash. Failed retrievals are recorded as failures.

`NEW_FINDINGS.md` keeps source issues and newly noticed observations outside the monograph's claims of contribution. `PLACEMENT.md` gives cross-references to the other books. `OPEN_DECISIONS.md` records resolved editorial choices and the remaining publication/transcription actions; it does not request further user input. The domain directories under `records/` retain the detailed supporting notes and check histories.

## Independent calculations

The task-authored programs in `code/` and `records/maps/maps_checks.py` reproduce finite examples and symbolic identities. They use Python 3, SymPy, NumPy, mpmath and Matplotlib where imported. Their results are in `audit/` and the domain record directories. Passing these finite computations is not represented as a proof of an unbounded classification theorem or a replay of a source's Lean certificate.

The integral-model checker can take longer than the small symbolic checks. See each program's header and output location. The registry merger (`tools/merge_records.py`) rejects schema conflicts, duplicate identifiers, missing citations, result markers without records, checkless registered results, and passage-selection mismatches. It preserves the domain records as the detailed source of the merged tables.

## Publication boundaries

The required two PDFs are intended to be read as supplied. The build gate rejects missing glyphs, unresolved references, duplicate labels, and overfull horizontal boxes wider than 2 pt. Final rendering and inspection are documented in the audit directory. The mathematical status of every reported unrefereed or partially checked result remains qualified independently of the typesetting gate.

No unchanged attachment, external paper, source scan, source text extraction, font, or downloaded TeX dependency is redistributed. The two requested compiled editions are the deliverables; the selected original passages occur only in the reader PDF. The package manifest and source-exclusion audit document this separation.
