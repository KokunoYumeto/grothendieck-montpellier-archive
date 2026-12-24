# Task `076_VI_F` Return Summary

## Method
All 12 pages listed in `ITEMS.tsv` (367 FR lines) were visually verified line by line from 3--4 overlapping full-resolution horizontal strips per page (plus rotated crops for `107_scan020`), without OCR. Every discrepancy was re-examined on tight enlarged closeups (`<= 700` px on the longer side) saved in `out/closeups/` and visually checked. Exact 1:1 line counts and brace balance are preserved on all modified FR and EN pages.

## Counts
- Pages read: 12 / 12
- Modified pages: 11 FR, 11 EN (`107_scan018.tex` had no discrepancies)
- `EXTRA.tsv` rows: 49 (43 `high`, 6 `medium`, 0 `low`)
- `CHANGES_FR.tsv` rows: 49
- `CHANGES_EN.tsv` rows: 47
- `READING_FLAGS.tsv` rows: 2 (`his slip`)
- `CHECK_EVENTS.tsv` rows: 12

## Breakdown by page
- `105_scan004.tex`: 1 EXTRA (`EXTRA-VI-C076001`), 0 flags
- `105_scan036.tex`: 11 EXTRA (`EXTRA-VI-C076002`--`EXTRA-VI-C076012`), 1 flag (L6)
- `105_scan043.tex`: 9 EXTRA (`EXTRA-VI-C076013`--`EXTRA-VI-C076021`), 0 flags
- `106_scan003.tex`: 11 EXTRA (`EXTRA-VI-C076022`--`EXTRA-VI-C076032`), 1 flag (L45)
- `106_scan004.tex`: 11 EXTRA (`EXTRA-VI-C076033`--`EXTRA-VI-C076043`), 0 flags
- `107_scan002.tex`: 1 EXTRA (`EXTRA-VI-C076044`), 0 flags
- `107_scan018.tex`: 0 EXTRA, 0 flags
- `107_scan020.tex`: 1 EXTRA (`EXTRA-VI-C076045`), 0 flags
- `108_scan002.tex`: 1 EXTRA (`EXTRA-VI-C076046`), 0 flags
- `113_scan002.tex`: 1 EXTRA (`EXTRA-VI-C076047`), 0 flags
- `114_scan003.tex`: 1 EXTRA (`EXTRA-VI-C076048`), 0 flags
- `115_scan002.tex`: 1 EXTRA (`EXTRA-VI-C076049`), 0 flags
