# Task `081_VI_F` — Full-Read Scan Verification Return (Book VI, cote `134-3`, scans 023–034)

## Scope & Summary Counts
- **Pages read line by line against full-resolution scans:** 12 (`134-3_scan023.tex` through `134-3_scan034.tex`, *Pursuing Stacks* manuscript pages 22–33, sections 25–29; 576 FR lines total).
- **Language structure:** All 12 pages were typed by Grothendieck in English; base FR and EN files are identical, and all edits are mirrored identically in `pages/fr/134-3/` and `pages/en/134-3/`.
- **EXTRA rows (`EXTRA.tsv`):** 132 (`EXTRA-VI-C081001` through `EXTRA-VI-C081132`; confidence: 129 high, 3 medium, 0 low).
- **Closeups (`closeups/`):** 132 enlarged JPEG crops (each `<= 700` px on its longer side).
- **Modified pages:** 12 FR pages (114 lines changed) and 12 EN pages (114 lines changed), preserving exact 1:1 line count and brace balance against the Edition 8 base pages.
- **Changes logged:** 132 rows in `CHANGES_FR.tsv`, 132 rows in `CHANGES_EN.tsv`.
- **Reading flags (`READING_FLAGS.tsv`):** 11 rows (all `his slip`, `sure`; plain ink kept verbatim).
- **Check events (`CHECK_EVENTS.tsv`):** 12 rows (`who = CODEX_LOCAL:081_VI_F`, `type = targeted check`).

## Page-by-Page Breakdown

| Scan | Page | Ms p. | FR/EN lines | Lines changed | EXTRA rows | READING_FLAGS lines |
|---:|---|---:|---:|---:|---:|---|
| 23 | `134-3_scan023.tex` | 22 | 45 | 11 | 13 (`EXTRA-VI-C081001`..`EXTRA-VI-C081013`) | L18; L24 |
| 24 | `134-3_scan024.tex` | 23 | 48 | 8 | 8 (`EXTRA-VI-C081014`..`EXTRA-VI-C081021`) | — |
| 25 | `134-3_scan025.tex` | 24 | 50 | 9 | 9 (`EXTRA-VI-C081022`..`EXTRA-VI-C081030`) | L48 |
| 26 | `134-3_scan026.tex` | 25 | 48 | 14 | 14 (`EXTRA-VI-C081031`..`EXTRA-VI-C081044`) | — |
| 27 | `134-3_scan027.tex` | 26 | 45 | 7 | 10 (`EXTRA-VI-C081045`..`EXTRA-VI-C081054`) | — |
| 28 | `134-3_scan028.tex` | 27 | 45 | 13 | 16 (`EXTRA-VI-C081055`..`EXTRA-VI-C081070`) | L29 |
| 29 | `134-3_scan029.tex` | 28 | 46 | 9 | 9 (`EXTRA-VI-C081071`..`EXTRA-VI-C081079`) | L15 |
| 30 | `134-3_scan030.tex` | 29 | 46 | 10 | 13 (`EXTRA-VI-C081080`..`EXTRA-VI-C081092`) | L7 |
| 31 | `134-3_scan031.tex` | 30 | 51 | 8 | 9 (`EXTRA-VI-C081093`..`EXTRA-VI-C081101`) | L20 |
| 32 | `134-3_scan032.tex` | 31 | 53 | 7 | 9 (`EXTRA-VI-C081102`..`EXTRA-VI-C081110`) | — |
| 33 | `134-3_scan033.tex` | 32 | 52 | 10 | 11 (`EXTRA-VI-C081111`..`EXTRA-VI-C081121`) | L33; L44; L47 |
| 34 | `134-3_scan034.tex` | 33 | 47 | 8 | 11 (`EXTRA-VI-C081122`..`EXTRA-VI-C081132`) | — |

## Method
Every scan was inspected visually in full using four overlapping horizontal strips cut from the full-resolution greyscale JPEG, read line by line against the Edition 8 base `.tex` file without OCR. Every candidate discrepancy was re-examined on a tight enlarged closeup (with level rotation applied to the four slanted marginal notes on scans 025 and 028). Substantive corrections include the missing closing parenthesis in `((\mathrm{Cat}),T_N)_{/A})` (`scan023` L24), full recovery of the slanted marginal note on `scan025` L50 (`just`, `namely`, `contractible` without `weakly`), corrected footnote numbers `(23)` (`scan027` L35) and `(24)` (`scan028` L10, L22), recovery of omitted `arises` and `\deleted{for}` in the slanted margin of `scan028` L28, restoration of live `the` and removal of two spurious math symbols from a single vertical pointer stroke on `scan029` L29/L35–36, inline handwritten `on` and cancelled closing quote on `scan030` L6/L32, `simply` for `sinply` and diagram hooks/$\square^\wedge$/$\eta$-label placement on `scan032` L6/L45–46, edge closing `)` and deleted subscript `$p,q$` on `scan033` L11/L52, and `$\alpha$` over `$\xi$` on `scan034` L7, together with resolved doubt marks, legible `\xout` texts, word-boundary spacing around insertions/deletions, and verified `\overtyped{old}{new}` corrections.
