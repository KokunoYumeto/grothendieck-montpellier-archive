# Task `087_VI_F` Return Summary

## Method
All 12 pages listed in `ITEMS.tsv` (cote `134-4`, scans 12--23; *Pursuing Stacks* typescript pages 99--110; 586 FR lines, 586 EN lines) were visually verified line by line from 4 overlapping full-resolution horizontal strips per page, without OCR. Every discrepancy was verified on tight enlarged JPEG closeups (`<= 700` px on the longer side) saved in `out/closeups/` and inspected visually. Because these *Pursuing Stacks* pages are written in English and base FR/EN pages are identical, every correction is mirrored 1:1 into both `out/pages/fr/` and `out/pages/en/`, preserving exact line counts and brace balance.

## Counts
- Pages read: 12 / 12
- Modified pages: 12 FR, 12 EN
- Lines modified: 140 FR, 140 EN
- `EXTRA.tsv` rows: 160 (149 `high`, 11 `medium`, 0 `low`)
- `CHANGES_FR.tsv` rows: 160
- `CHANGES_EN.tsv` rows: 160
- `READING_FLAGS.tsv` rows: 5 (`his slip`)
- `CHECK_EVENTS.tsv` rows: 12

## Breakdown by page
- `134-4_scan012.tex`: 5 EXTRA (`EXTRA-VI-C087001--EXTRA-VI-C087005`), 1 flag (L11)
- `134-4_scan013.tex`: 11 EXTRA (`EXTRA-VI-C087006--EXTRA-VI-C087016`), 0 flags
- `134-4_scan014.tex`: 19 EXTRA (`EXTRA-VI-C087017--EXTRA-VI-C087035`), 1 flag (L42)
- `134-4_scan015.tex`: 15 EXTRA (`EXTRA-VI-C087036--EXTRA-VI-C087050`), 1 flag (L39)
- `134-4_scan016.tex`: 13 EXTRA (`EXTRA-VI-C087051--EXTRA-VI-C087063`), 1 flag (L25)
- `134-4_scan017.tex`: 12 EXTRA (`EXTRA-VI-C087064--EXTRA-VI-C087075`), 0 flags
- `134-4_scan018.tex`: 13 EXTRA (`EXTRA-VI-C087076--EXTRA-VI-C087088`), 0 flags
- `134-4_scan019.tex`: 13 EXTRA (`EXTRA-VI-C087089--EXTRA-VI-C087101`), 0 flags
- `134-4_scan020.tex`: 12 EXTRA (`EXTRA-VI-C087102--EXTRA-VI-C087113`), 1 flag (L17)
- `134-4_scan021.tex`: 13 EXTRA (`EXTRA-VI-C087114--EXTRA-VI-C087126`), 0 flags
- `134-4_scan022.tex`: 15 EXTRA (`EXTRA-VI-C087127--EXTRA-VI-C087141`), 0 flags
- `134-4_scan023.tex`: 19 EXTRA (`EXTRA-VI-C087142--EXTRA-VI-C087160`), 0 flags
