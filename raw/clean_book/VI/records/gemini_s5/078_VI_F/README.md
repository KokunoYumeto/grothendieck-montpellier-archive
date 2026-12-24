# Task `078_VI_F` Return Summary

## Method
All 12 pages listed in `ITEMS.tsv` (375 FR lines) were visually verified line by line from 3--4 overlapping full-resolution horizontal strips per page, without OCR. Every discrepancy and marginal mark was re-examined on tight enlarged closeups (`<= 700` px on the longer side) saved in `out/closeups/` and visually checked. Exact 1:1 line counts and brace balance are preserved on all modified FR and EN pages.

## Counts
- Pages read: 12 / 12
- Modified pages: 3 FR, 3 EN (`116_scan002`, `118_scan002`, `134-2_scan129`--`132`, `134-2_scan134`--`136` had no transcription discrepancies)
- `EXTRA.tsv` rows: 7 (7 `high`, 0 `medium`, 0 `low`)
- `CHANGES_FR.tsv` rows: 7
- `CHANGES_EN.tsv` rows: 7
- `READING_FLAGS.tsv` rows: 5 (`his slip`)
- `CHECK_EVENTS.tsv` rows: 12

## Breakdown by page
- `116_scan002.tex`: 0 EXTRA, 0 flags
- `118_scan002.tex`: 0 EXTRA, 0 flags
- `134-2_scan020.tex`: 2 EXTRA (`EXTRA-VI-C078001`--`EXTRA-VI-C078002`), 0 flags
- `134-2_scan123.tex`: 4 EXTRA (`EXTRA-VI-C078003`--`EXTRA-VI-C078006`), 1 flag (L25)
- `134-2_scan129.tex`: 0 EXTRA, 0 flags
- `134-2_scan130.tex`: 0 EXTRA, 0 flags
- `134-2_scan131.tex`: 0 EXTRA, 0 flags
- `134-2_scan132.tex`: 0 EXTRA, 0 flags
- `134-2_scan133.tex`: 1 EXTRA (`EXTRA-VI-C078007`), 0 flags
- `134-2_scan134.tex`: 0 EXTRA, 0 flags
- `134-2_scan135.tex`: 0 EXTRA, 0 flags
- `134-2_scan136.tex`: 0 EXTRA, 4 flags (L22; L24; L25; L30)
