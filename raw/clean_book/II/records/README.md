# CLEAN BOOK II

All four Part R editions are typeset. Each contains 2,193 source pages. The supplied reader checker printed `complete` on 5 December 2026. The current manuscript work follows the supplied order of 21,177 TODO items, with 13 inherited reading flags after tier 3, followed by 503 first-only pages. The final corrected edition requires the separate CLEAN BOOK check.

The supplied manifest authenticates 7,216 inputs. The two unavailable upload parts were reconstructed from the university PDFs. All reconstructed JPGs matched their expected SHA-256.

The manuscript decision and amendment ledgers are cumulative. Part R is the printed baseline until the final corrected books are rebuilt. The latest counts in a named checkpoint are obtained from its own ledgers; each row of DECISIONS is one register entry, including separately attributed exact duplicates. The external source receipts for the six misplaced cote 147 claims contain citation, SHA-256, page locators, and targeted details.

| What to open | Contents |
| --- | --- |
| `books/II_FR_lecture.pdf` | French reading edition verified on 5 December 2026 |
| `books/II_FR_complet.pdf` | French full edition with all alternatives, insertions and cancellations |
| `books/II_EN_reading.pdf` | English reading edition with 13,007 working links on marked readings |
| `books/II_EN_full.pdf` | English full edition with 21,733 links on visible source marks |
| `DECISIONS.tsv`, `closeups/` | Individual decisions and their enlarged manuscript details as the review proceeds |
| `CHANGES_FR.tsv`, `CHANGES_EN.tsv` | French amendments and their corresponding English amendments |
| `EXTRA.tsv`, `FULL_READ.tsv` | Additional findings and completed line-by-line first readings |
| `PAGES_IN_BOOK.tsv` | Verified source inclusion in the published forms |
| `TYPESETTING.md` | Measurements and visual inspections by edition |
| `pages/fr/`, `pages/en/` | All 2,193 bilingual page pairs |
| `CHANGES_EN.tsv`, `FIXES.tsv`, `STANDARD_TESTS.tsv` | Translation, layout and whole-cote compilation records |
| `CHECK_EVENTS.tsv`, `OPEN_DECISIONS.md`, `FEEDBACK.md` | Checks, editorial decisions and observations on the sources |
| `RESTORE.md` | How to restore the working files |
| `evidence/source_recovery/` | University PDF citations, scan numbers and SHA-256 checks |

The historical READERS II report follows. Its Parts A, B and C refer to that earlier assignment. The section headed “CLEAN BOOK II continuation” records the subsequent work.

# READERS II — working record

This edition is being made from the manifest-verified attached READERS II
package. The target is all 2,193 source pages in four complete flowing books:
French reading, French full, English reading, English full. The supplied
`tools/check_readers.py` remains unchanged and is the final required finish gate.

## Current work

Part A is complete: all 104 stale English pages are updated and all 15 absent
English files are supplied. The latter comprise five close translations and
ten verbatim carries (nine supplied redaction notices and one source-English
page). The 634-row `CHANGES_EN.tsv` retains the literal changes. Only changed
French hunks were translated again. Original English and supplied redaction
notices were retained; the immutable supplied French remains the authority.

Part B is complete: all 4,386 language files are normalized, linted and aligned
through their last content line. All 132 whole-cote tests now pass and reach
every expected page, with no missing characters; the initial matrix had 52
passes and 80 failures. All failed phases remain in the evidence. The 997
remaining lint warnings concern required mathematical uncertainty alternatives
and each has a current-source disposition. No static error remains.

An independent exact replay reconstructs all 4,386 current page files. An
independent diplomatic comparison covers 3,048,409 tokens and confirms the
preservation of words, symbols, indices, diagrams, marks and alternatives. The
13 reading flags remain undecided; this run does not reread their scans.

Part C is in progress, beginning with the French reading form. A book is not
accepted merely because TeX produced a PDF: complete source coverage, stable
compiler inputs, overflow and glyph limits, scale, fill, actual image review
and mark-link checks must all pass. `TYPESETTING.md` and the per-form acceptance
records give the current measured status. Subsequent forms are built only after
the preceding form is accepted.

The first corrected French reading iteration has been measured and all202
required physical pages were actually viewed. It has zero overfull boxes above
2pt, zero missing characters, zero ink outside the physical sheet, all2,193
source pages, all13,011 expected visible scan/uncertainty links, and a passing
whole-PDF scale certificate. One residual15/61 annotation collision was found
visually, repaired in an independently checked local fixture, and is awaiting
confirmation in the next complete build. Closed iterations and all findings
remain in the evidence; this form is not yet accepted.

The detailed source authority, inclusion and map decisions are in
`OPEN_DECISIONS.md`. `evidence/` contains exact translation changes, validations
and source hashes. `scripts/` contains the authored replay and checking tools.
`pages/` holds the current deliverable page tree.

## External messages

Google Drive is not connected through an available tool in this session. No
Drive telegram has been received. No permission or connection flow was opened.

## Scope of verification

Translation alignment, markup, compilation and visual checks do not check the
mathematical assertions or reread the manuscripts against scans. No proof
verification is claimed; see `CHECK_EVENTS.tsv`. Any possible reading problem
is retained in `READING_FLAGS.tsv` for a later scan-based decision.

## CLEAN BOOK II continuation

The following records describe the new run. Sections above describe the inherited READERS II checkpoint. The initial Google Drive lookup found the parent TELEGRAMS folder and no CLEAN_BOOK_II subfolder. No incoming telegram was available.

The 1,917 scans belonging to the two unavailable ZIP uploads were recovered from the corresponding university PDFs. `evidence/RESTORED_INPUTS.json` records the SHA-256 checks of all 7,216 manifest entries, including 2,193 grayscale scans. The tables in `evidence/source_recovery/` give the PDF addresses and hashes and the pages used. Run `python out/scripts/recover_scan_inputs.py` from the package root to recreate absent scan files; `python out/scripts/check_restored_inputs.py` checks integrity. The complete proof-of-origin inventory and checkpoint page hashes can be checked independently of the restored TeX engine. Source files are identified by hash in the return archives.

Cote 137, scan 072, received two English line corrections after verification of the inherited translation. `CHANGES_EN.tsv` starts with the earlier checkpoint's 634 rows. The working output does not imply completion of a form or a scan reading.

The French reading master can now be rebuilt from the prepared pages with `python out/scripts/build_readers_clean.py --source-root . --page-root out/pages --out out --style-dir edition/books --word-projection out/scripts/restored_word_projection.py --form II_FR_lecture --no-compile`. Its word-sign source is `evidence/RESTORED_WORD_SIGNS.json`. Each book-specific overlay records the hash and the reversible changes. The original and newly verified English revision entries are documented in `evidence/ENGLISH_PAGE_CHECKS.tsv`.

The two English cote-137 standard tests were rerun after translation correction. Both reached all 84 source pages and reported zero missing glyphs. The raw single-cote tests each retain one 61.86 pt overflow for the book layout stage. The current rows in `STANDARD_TESTS.tsv` point to the new logs in `evidence/standard/clean_137_072/`.

The updated French reading PDF has 1,103 physical pages and contains all 2,193 source scans. It retained 13,011 verified viewer links. The independent regeneration exactly matched the 6,853,872-byte master, SHA-256 c68b691c9c5ab0352c37faf05b9eff04f1416095f3285f0563c58f55c14cfbfc. Its detailed coverage, page-fill, glyph, geometry, visual observations and PDF hash are in `evidence/II_FR_lecture/ACCEPTANCE.json`. The full French proof and both English forms have their own production states in the continuation directories.

The first French full acceptance records 1,208 physical pages, 21,733 checked viewer links, no overflows above 2 pt and fourteen pages below the 60% fill threshold. English typesetting has since revealed additional places where text and lines touched in more than one form. The source-specific repairs and their successor proofs are documented by edition. Four notebook-level entries cite three physical leaves outside the Book II selection. Their citations and original-image hashes are in `evidence/context_scans/`.
