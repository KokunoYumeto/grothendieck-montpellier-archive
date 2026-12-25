# Task `158_VI_F` Return Summary

## Method
All 12 pages listed in `ITEMS.tsv` (406 FR lines, 406 EN lines) were visually verified line by line from 4 overlapping full-resolution horizontal strips per page, plus upright rotated crops for all slanted marginal notes (`092`, `094`, `127`, `135`, `137`), without OCR. Every discrepancy was re-examined on tight closeups (`<= 680` px on the longest side) saved in `out/closeups/` and visually verified. Exact 1:1 line counts, `$` parity, and brace balance are preserved on all modified FR and EN pages.

## Counts
- Pages read: 12 / 12
- Modified pages: 12 FR, 12 EN
- `EXTRA.tsv` rows: 49 (48 `high`, 1 `medium`, 0 `low`)
- `CHANGES_FR.tsv` rows: 49
- `CHANGES_EN.tsv` rows: 48
- `READING_FLAGS.tsv` rows: 9 (`his slip`: 8 `sure`, 1 `likely`)
- `CHECK_EVENTS.tsv` rows: 12
- Remaining `\unsure`: 31 FR, 31 EN (down from 66 in base)
- Settled `\illegible{checked: ...}`: 4 FR, 4 EN (0 unchecked `\illegible` remaining)

## Breakdown by page
- `157-5_scan091.tex`: 2 EXTRA (`EXTRA-VI-C158001--EXTRA-VI-C158002`), 0 flag(s)
- `157-5_scan092.tex`: 9 EXTRA (`EXTRA-VI-C158003--EXTRA-VI-C158011`), 1 flag(s)
- `157-5_scan093.tex`: 3 EXTRA (`EXTRA-VI-C158012--EXTRA-VI-C158014`), 0 flag(s)
- `157-5_scan094.tex`: 2 EXTRA (`EXTRA-VI-C158015--EXTRA-VI-C158016`), 1 flag(s)
- `157-5_scan125.tex`: 2 EXTRA (`EXTRA-VI-C158017--EXTRA-VI-C158018`), 0 flag(s)
- `157-5_scan126.tex`: 3 EXTRA (`EXTRA-VI-C158019--EXTRA-VI-C158021`), 1 flag(s)
- `157-5_scan127.tex`: 3 EXTRA (`EXTRA-VI-C158022--EXTRA-VI-C158024`), 0 flag(s)
- `157-5_scan128.tex`: 4 EXTRA (`EXTRA-VI-C158025--EXTRA-VI-C158028`), 3 flag(s)
- `157-5_scan129.tex`: 5 EXTRA (`EXTRA-VI-C158029--EXTRA-VI-C158033`), 1 flag(s)
- `157-5_scan135.tex`: 9 EXTRA (`EXTRA-VI-C158034--EXTRA-VI-C158042`), 0 flag(s)
- `157-5_scan136.tex`: 3 EXTRA (`EXTRA-VI-C158043--EXTRA-VI-C158045`), 1 flag(s)
- `157-5_scan137.tex`: 4 EXTRA (`EXTRA-VI-C158046--EXTRA-VI-C158049`), 1 flag(s)
