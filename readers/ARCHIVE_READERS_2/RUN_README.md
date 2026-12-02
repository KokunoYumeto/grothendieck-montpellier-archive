# ARCHIVE_READERS_2: English pages and reader editions

This package contains the revised English page files, the translation and terminology records, the suspect-reading register, and the French and English reader editions requested for the eight book groups in the supplied archive. The French transcription remains the text of record. The original source package is needed to regenerate the books from page files, but it is not needed to compile the delivered edition `.tex` files with `style.tex`.

The translation corpus and its reports are frozen. Final PDF acceptance is documented separately, edition by edition, in `TYPESETTING.md` and `reports/BOOK_AUDIT.json`, together with the matching compilation receipts and visual-review records. A PDF should be identified by its SHA-256 when consulting those records. Historical audit waves, probes, and earlier renders document the work; they do not establish the result for a different PDF hash.

## Scope and counts

| Item | Count |
|---|---:|
| Supplied pages, and final English page files | 1,168 |
| Cotes represented in the page corpus | 35 |
| Supplied French change hunks | 4,548 |
| Additional hunk-0 rows for pages without their earlier French | 13 |
| Rows in `CHANGES_EN.tsv` | 4,561 |
| Terminology changes in `TERMS_CHANGED.tsv` | 645 |
| Added terminology entries in `TERMS_ADDED.tsv` | 74 |
| Suspect readings recorded for a later scan pass | 655 |
| Pages newly translated in this run | 34 |
| Actual local mathematical check events | 34 |
| Additional `none` row covering all other statements | 1 |
| Pages clean under the supplied, unmodified checker | 1,095 |
| Pages with individually documented checker alerts | 73 |
| Book groups / book cotes | 8 / 9 |
| Supplied scan entries represented in those books | 878 |
| Linked omission notices among those scan entries | 14 |
| Annotated masters | 16 |
| Edition TeX files / corresponding PDF targets | 32 / 32 |
| Physical pages across the 32 final PDFs | 6,719 |
| Required source-mark instances covered by PDF links | 40,642 / 40,642 |
| Actual PDF source-link annotation objects | 102,669 |
| Distinct selected/extra edition-page layouts visually verified | 1,115 |

The 878 book scan entries are part of the 1,168-page corpus. They are source entries, not physical PDF pages: a source page can occupy more than one printed page, especially when its full apparatus is included. The 14 omission notices preserve the scan identity and link without reproducing the excluded printed material.

`reports/CONTENT_INTEGRITY.json` records complete page and hunk coverage, the absence of duplicate or missing hunk rows, the newly written English pages, and the line-count and original-English checks. `reports/ENGLISH_FILE_INTEGRITY.tsv` and `reports/CHECKER_FINAL_FILE_HASHES.tsv` identify the frozen files by hash.

## Main files

| Path | Contents |
|---|---|
| `english_new/<cote>/<cote>_scanNNN.tex` | All final English pages, including unchanged pages and the 34 new translations. Each file retains one physical line for each line of the current French and the same final-newline state. |
| `CHANGES_EN.tsv` | One row for every supplied hunk, plus the 13 hunk-0 rows. The before/after English, change kind, and explanation are retained. |
| `TERMS_CHANGED.tsv` | The French expression, previous and final English, page/line locator, and rule for each terminology change. |
| `TERMS_ADDED.tsv` | Additional French-to-English term choices, their pages, and the reasons for the choices. |
| `REPORT.tsv` | The actual output of the supplied `check_pages.py`, run without modifying that checker. |
| `REPORT_EXCEPTIONS.md` | Page- and line-specific explanations for every remaining checker alert, with supporting evidence in `reports/`. |
| `SUSPECT_READINGS.tsv` | Text that may reflect a transcription error or a slip of the pen, the reason for doubt, a proposed reading or `?`, and confidence. These suggestions have not been applied to the text. |
| `EN_WRITTEN_HERE.tsv` | The 34 pages newly translated in this run and their physical line counts. |
| `CHECK_EVENTS.tsv` | Only mathematical checks actually performed, with their stated scope and outcome, plus the explicit `none` row for all other statements. |
| `OPEN_DECISIONS.md` | Editorial, translation, notation, source-selection, and implementation decisions that required judgment. |
| `AR*_FR_master.tex`, `AR*_EN_master.tex` | The two annotated masters for each book group. |
| `AR*_{FR_lecture,FR_complet,EN_reading,EN_full}.tex` and `.pdf` | The four reader editions for each group. |
| `style.tex` | The single shared style defining how the editions display marks, links, notes, diagrams, front matter, and apparatus. |
| `TYPESETTING.md` | The release account of repairs, initial/final log results, actual visual-review coverage, glyph checks, and source-mark/link counts. |
| `scripts/` | The reusable build and audit programs, their configuration, and the preserved scripts used during translation and review. |
| `reports/`, `logs/`, `renders/` | Machine-readable evidence, review decisions, compilation output, and rendered images documenting the work. |

The generated TSV reports use normal tab-separated CSV quoting where needed. When reading the original supplied `changes/HUNKS.tsv` or other raw input tables, preserve their literal TeX quoting; the consolidation code reads those raw tables with `csv.QUOTE_NONE`. Do not assume that quote characters inside a TikZ expression delimit a CSV field.

## How the English was prepared

Each changed passage was read against the earlier French, current French, and existing English in page context. Settled readings, newly added doubts, removed doubts, insertions, deletions, formulas, and layout changes were carried into the English. Layout-only hunks are explicitly accounted for rather than omitted from the change register. Pages whose earlier French was unavailable were compared directly, line by line, and recorded with hunk number 0. Pages recorded as missing English received a full translation.

The terminology pass searched the supplied glossary entries and their French forms across the corpus, with French and English shown together. The family glossaries, notation keys, and earlier consistency notes informed the choices. Translated prose uses American spelling and the package-wide choice **iff** for the relevant abbreviated French condition. The author's symbols, indices, arrows, named mathematical objects, and alternative readings were retained. Ordinary verbal signs were translated as words when their function was linguistic rather than mathematical.

Pages marked **already English** are the author's own English and remain byte-identical to the supplied text of record. This is separate from the revision of an earlier English translation. All input files themselves remain untouched; `reports/INPUT_SOURCE_INTEGRITY_FINAL.json` records verification against the supplied manifest. The source archive, its French and earlier-English directories, scans, and third-party source documents are not rebundled. Required unchanged English page outputs remain in `english_new/`, as requested.

No archive scans were supplied or reread in this run. The visual reviews concern the newly typeset PDFs, not a new reading of the manuscripts. Every suspect-reading proposal remains a proposal for a later scan pass. Neither the English page files nor the books silently incorporate a conjectural repair to the French.

## What the checker results mean

The supplied checker was run on all 1,168 current French/final English pairs without altering its code. Its output has 1,095 clean pages and 73 alert pages. Each alert is reconciled in `REPORT_EXCEPTIONS.md`; there is no unlisted alert page. The exceptions distinguish malformed source constructs and demonstrable checker limitations, including cases where a regular-expression display span absorbs translated prose or a verbal abbreviation is treated as a formula. They are not permission to leave French prose untranslated or to change mathematics.

`reports/CHECKER_RUN_METADATA.json` records the checker hash, actual invocation, corpus hashes before and after the run, and the line/newline/original-English results. `reports/CHECKER_COVERAGE.json` and `.md` reconcile the alerts and explanations. The supplementary control-word, notation, and marked-mathematics audits in `reports/` cover content that the basic checker masks, including mathematical letters, indices, numerals, and expressions inside uncertainty, deletion, and insertion marks. Their candidate dispositions distinguish intentional prose translation from mathematical changes.

Reading or translating a mathematical assertion is not a proof check. `CHECK_EVENTS.tsv` contains 34 actual local checks with the scope stated in each row. Its final `none` row makes explicit that no check is claimed for any other statement. The suspect register and technical fidelity audits do not add unperformed proof events.

## The eight book groups

| Book key | Cotes, in chapter order | Supplied scan entries |
|---|---|---:|
| `AR13` | 13 | 44 |
| `AR156-3` | 156-3 | 40 |
| `AR156-45` | 156-4, 156-5 | 135 |
| `AR149` | 149 | 135 |
| `AR148` | 148 | 58 |
| `AR142` | 142 | 116 |
| `AR10` | 10 | 187 |
| `AR12` | 12 | 163 |

For every key `K`, `K_FR_lecture` and `K_EN_reading` are the reading editions; `K_FR_complet` and `K_EN_full` are the full editions. The title is followed by the four-edition guide on physical PDF page 2. Credits and rights notices appear in the front matter. The end tables retain each source page's original provenance and list absent pages with their reasons.

The reading editions integrate insertions, omit deletions, print the first complete alternative, and use faint linked doubt marks and small illegibility signs. Mathematical support bars are distinguished from separators between alternative readings. The full editions retain alternatives, deletions, insertions, graphical cancellations, marginal notes, and the apparatus. Both forms are generated from the same annotated language master by the edition switch.

English word order sometimes changes the order of marked phrases within a line. To keep links and apparatus IDs attached to the same meaning in both languages, `scripts/source_id_overrides.json` contains 116 nonidentity ordinal correspondences across 50 pages. `reports/MASTER_INVARIANTS.json` checks the bilingual ID sets, the bijectivity of those mappings, source order and hashes, and the single-switch relationship between the master and the two forms.

The 14 excluded third-party or administrative printed sheets receive linked omission notices in the books. Their source entries remain accounted for. The supplied `HELD.tsv` reasons are represented separately in the absent-page tables. Original provenance values such as **older**, **English missing**, and **a first reading** describe the input history; they are deliberately retained in those tables even though the English corpus is now complete. A **first reading** note beside a scan number means that the supplied transcription had not yet received its second scan check. It does not mean that its English page is absent from this delivery.

## Typesetting and PDF evidence

All 32 final editions pass the release checks: zero overfull boxes above 2pt, zero missing characters, zero recorded ink beyond the sheets, and complete required source-mark/link coverage. `reports/FINAL_DELIVERY_VALIDATION.json` reconciles the current PDF hashes, successful two-pass receipts, source/master invariants, checker certification, and complete visual-review ledgers. The visual count distinguishes actual views of final images from byte-identical copies of previously viewed AR10 page images; it does not claim that every physical PDF page was visually inspected.

Typographic repairs are local and recorded in `scripts/typesetting_patches.json`, `scripts/page_layouts.json`, and `scripts/local_wrappers.json`. They include spacing adjustments, suitable line breaks, local font or table adjustments, and wider sheets for particular material. The books are not globally scaled to hide an overwide formula. The original source transcription is preserved, and the local rendering decisions are documented separately.

Compilation receipts under `reports/compile_receipts/` record the edition, two-pass result, timestamps, input TeX/style hashes, and output PDF hash. `reports/FINAL_BUILD_PLAN.json` identifies the final build window. A final visual review is accepted only after a successful two-pass receipt from that window matches the current TeX, style, and PDF.

The automated book audit checks source order and page coverage, final English source hashes, log completion, overfull boxes above 2pt, missing characters, ink beyond the physical sheet, and monochrome reading output. It compares unique source-mark coverage and actual PDF link destinations with `records/PAGES.tsv`; the number of annotation rectangles alone is not the coverage count. Nested marks can share a linked run, and nonprinting layout copies are classified separately.

The source inventories are `reports/AR*_source_marks.tsv`. The runtime evidence is in each edition's `.ar-links.tsv` and `.ar-scans.tsv`, with the PDF annotation IDs used to connect printed links back to source marks. Initial logs are retained under `logs/*.initial.log`; the compilation streams and final `.log` files provide the before/after evidence.

`scripts/render_review_set.py` selects and renders front matter, a spread of pages through the book, end tables, omission notices, and every locally repaired source span including its continuation pages. Rendering is not itself a claim of inspection. The `reports/VISUAL_REVIEW_FINAL_*.json` and `.md` files identify the images actually viewed, full-size inspections of dense passages and diagrams, exact physical page numbers, findings, and PDF hashes. Their saved images are under `renders/final/`; earlier review images and reports are retained as work history. Consult the final matching entries in `TYPESETTING.md` and `reports/BOOK_AUDIT.json` for the release result.

## Reproducing the books and checks

Run the following commands from the extracted final package directory, the directory containing `style.tex` and `scripts/`. Python 3.10 or later is suitable for the reusable scripts. PDF inspection and rendering additionally require **PyMuPDF** (`fitz`) and **Pillow**. The build uses **LuaLaTeX** from a standard TeX Live installation, including the packages loaded by `style.tex`: `fontspec`, `unicode-math`, the AMS packages, `mathtools`, TikZ/TikZ-CD, `lua-ul`, `luacolor`, `luacode`, `geometry`, `pdflscape`, `needspace`, `longtable`, `booktabs`, `enumitem`, `newunicodechar`, `xurl`, `array`, and `hyperref`. The fonts are **Latin Modern Roman**, **Latin Modern Math**, **DejaVu Serif**, and **DejaVu Sans**. A full TeX Live installation plus the DejaVu fonts supplies these dependencies.

### Compile delivered TeX files

The edition files already contain their annotated body. Compiling them does not require the original archive directories:

```bash
python scripts/build_readers.py --compile-only AR149_EN_full --passes 2
```

To compile all delivered edition TeX files and write hash-bearing receipts:

```bash
python scripts/compile_batch.py --workers 3 --passes 2
```

The masters are excluded from the batch compilation. The underlying compiler invocation is `lualatex -interaction=nonstopmode -halt-on-error -file-line-error`, repeated twice. The script recognizes the original workspace's optional local TeX runtime repair when present; a normal TeX Live installation does not need that workspace directory.

### Regenerate from the frozen page files

Keep the original supplied package separately and point `--source` to its extracted root. The examples below use the original sibling-directory convention `../archive_work`; change that path for another layout. Regeneration reads French, page records, held-page records, and book records there, and reads the final English from this package's `english_new/`:

```bash
python scripts/build_readers.py --source ../archive_work --book all --language both
python scripts/build_readers.py --source ../archive_work --book AR149 --language both --compile --passes 2
```

The `--book` option also accepts a cote. For example, `--book 156-4` produces an additional standalone cote set instead of the combined `AR156-45` group. `--language FR` or `--language EN` limits regeneration to one language. The supplied eight-group release uses the keys in the table above.

### Recheck content, masters, PDFs, and renders

Run rechecks in a separate extracted copy if you want to preserve all release evidence unchanged: the master audit and renderer write their standard report and image paths.

These commands use the original supplied checker and records. The recheck output names keep the release's recorded checker and book audit separate:

```bash
python ../archive_work/tools/check_pages.py ../archive_work/french english_new reports/REPORT_recheck.tsv
python scripts/audit_master_invariants.py --source ../archive_work
python scripts/audit_books.py --source ../archive_work --report BOOK_AUDIT_RECHECK.json
python scripts/render_review_set.py AR149_EN_full --dpi 125
```

The renderer writes a selection plan under `reports/visual_plan/` and images under `renders/final/<edition>/`. Inspect those images before recording a new visual conclusion. A fresh PDF or style hash requires fresh matching evidence; do not transfer a prior review to it merely because the filename is unchanged.

`python scripts/consolidate_reports.py --source ../archive_work` reconstructs the combined translation reports from the reviewed fragments and checks their coverage. It does not redo the translation. Preserve the frozen release or work in a separate copy when regenerating reports, because the evidence files written by these programs describe that new invocation.

## Work history and checkpoint retention

The scripts and their output records are included so that the decisions and checks can be traced. Many files with names such as `*_patch*`, `*_edit*`, `*_fix*`, or individual page-review scripts are historical, one-time work steps. They can depend on an intermediate state. **Do not replay `scripts/*.py` with a shell glob.** Use the named reusable build, consolidation, audit, and rendering entry points above. The final page files and their freeze hashes are the current translation output.

Numbered `ARCHIVE_READERS_2_checkpoint_<NN>.zip` files were created separately at the requested 45-minute intervals; `reports/CHECKPOINTS.json` records their actual persistence status. Checkpoints 01–03 have confirmed Library save receipts. Checkpoint 04 (208,662,037 bytes) and checkpoint 05 (263,707,735 bytes) remain intact locally, without a successful persistent-save receipt. Library storage was confirmed full. Automatic approval initially rejected a Drive upload because destination ownership and authorization had not been established; read-only metadata then verified an owner-only My Drive root. The explicit upload to that destination failed before invocation because the connector accepts at most 104,857,600 bytes. The browser alternative reached an ordinary Google sign-in screen; no authentication or browser upload occurred. Checkpoint 05 was created on 2 December 2026 at 15:02:48 UTC, and its own trusted Library save attempt also failed. No existing user file or earlier checkpoint was deleted to make space. Earlier checkpoint ZIPs are never overwritten, renamed, deleted, or nested inside later checkpoints. The final ZIP retains the deliverables and work documentation, not earlier ZIP containers, the attached input archive, runtime packages, or disposable probe builds. Restoring a work session requires a retained checkpoint together with the original supplied package; final compilation from the delivered edition TeX files needs only the dependencies described above.

The final export audit excludes 114 unchanged intermediate source drafts and retains their original source paths and hashes in `reports/EXCLUDED_SOURCE_DUPLICATES.tsv`. These were discovered after the earlier checkpoint containers were created; those immutable historical ZIPs were not rewritten. Required complete English outputs, changed drafts, and original work evidence are retained. The final package independently checks for unchanged input copies outside `english_new/`. `FILE_MANIFEST.tsv` gives every included file’s length and SHA-256, except its own; the packaging receipt verifies the manifest itself and the complete ZIP.
