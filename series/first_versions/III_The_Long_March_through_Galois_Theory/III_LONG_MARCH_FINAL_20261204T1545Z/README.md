# The Long March through Galois Theory

Book III of *The algebraic geometry of Alexander Grothendieck and its development*. Reference date 4 December 2026.

**Reading the book.** Open `POST.pdf` for the edition prepared for permanent deposit. Open `POST_WITH_HIS_TEXT.pdf` for the companion reader, which adds selected French passages and their facing-in-sequence English translations at the point where the argument needs them. The contents and the page references in *New findings* are live links in each edition's own pagination. Cote and scan together identify a physical leaf. A manuscript assertion, a project theorem, an outside preprint claim and an open question have different standing, specified where each first matters.

**Using the records.** `READING.tsv` has an entry for each of the 1,297 supplied French pages. The essays in `READING/` relate the mathematics of adjacent leaves and compare it with the later research record. `READING_FLAGS.tsv` records uncertain transcriptions for comparison with the scans. `IDEAS.tsv` leads from a question to its worked example. `RESULTS_CITED.tsv` and `CHECK_EVENTS.tsv` separate the assertion, its proof location, and the checks actually performed. Use `ANCHORS_AUDITED.tsv` to follow one of the 96 relationships in the supplied index to the current mathematical statement. Several leaves can lead to the same result.

`LITERATURE.tsv` gives exact source locations and their mathematical uses. `FIELD.tsv` records the standing and editorial disposition of works considered. `SEARCHES.tsv` records queries and decisions as of the reference date. `EXTERNAL_SOURCES.tsv` gives retrieval addresses, SHA-256 checksums and the portions consulted. `SOURCES.tsv` is arranged by section label. `PUBLICATION_STATUS.tsv` reconciles the supplied posting snapshot with current versions. `TO_POST.tsv` lists manuscripts cited in preparation. Publication was outside this commission.

`OUTLINE.md` follows the edition's mathematical sequence. `PLACEMENT.md` and `NEW_FINDINGS.md` retain leads for separate work. `OPEN_DECISIONS.md` records the editorial choices, including the four Long March notebooks present in the edition map but absent as individual leaves in the supplied text. The supplied 1,297-page census and the separately consulted notebooks can consequently be reproduced independently. `audits/` contains the independent readings, rechecks and numerical verifiers. The authors' intermediate concordances and source manifests are in `planning/`.

For the final chapter-by-chapter readings, proof-link tests and visual checks, start with `AUDIT.md`. The per-page publication record is `audits/PDF_PAGES.tsv`.

## Rebuilding the books

Use Python 3, LuaLaTeX and BibTeX with Libertinus and the standard TeX Live packages listed in the preamble. Put the unpacked original input in a sibling directory called `source` with its `tools`, `his_french` and `his_english` immediately inside. From this book's directory run

```sh
cp ../source/tools/archive.sty .
python ../source/tools/fill_his.py HIS_PASSAGES.tsv ../source
for job in POST POST_WITH_HIS_TEXT
do
  lualatex -halt-on-error "$job"
  bibtex "$job"
  lualatex -halt-on-error "$job"
  lualatex -halt-on-error "$job"
done
python ../source/tools/series_done.py ../source
```

The local `hislayer.sty` implements the original passage interface and formats marginal material within the reader's text width. The unchanged archive macros come from the supplied input. `archive_links.lua` supplies the transcription package's Lua callbacks. The two-line reader driver and `HIS_PASSAGES.tsv` regenerate the bilingual reader. Only that build needs the generated `his/` directory. Keep this directory and the companion PDF out of a deposit of the plain edition.

The single-file `POST.tex` is ready for the commands above. For editorial changes to the underlying sections or concordances, first run `python tools/assemble.py` and `python tools/catalogues.py` from this directory or by absolute script path. `book/` contains the original section sources. `reading_parts/`, `flag_parts/` and `planning/` retain the contributing records; these are editorial files. The proof of the long arithmetic-quotient manuscript uses 34 additional source modules restored at their recorded hashes from the earlier project archive, *06 VOL I A TOWER papers continuation from cp08*. Their source-member paths and hashes are in `planning/galois/recovered-arithmetic-sources.tsv`. No prior archive is required to compile the two books.

For an editorial restart using the historical workflow scripts, use a common parent containing `source/`, `deliver/` and `working/`. Unpack this book into `deliver/` and copy its `workflow/` scripts into `working/`. Some research scripts expect the separately cited inputs or intermediate render directories. The PDF compilation commands above work independently of these research scripts. `ZIP-MANIFEST.tsv` lists the size and SHA-256 of every other member of the archive.
