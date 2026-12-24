# Task `139_VI_F` Return Summary

## Method
All 12 handwritten French pages listed in `ITEMS.tsv` (cote `157-3`, scans `74..76`, `150`, `152..156`, `167..169`; 360 FR lines) were visually verified line by line from 4 overlapping full-resolution horizontal strips per page, plus upright rotated closeups for all slanted marginal notes (`157-3_scan150`, `157-3_scan154`, `157-3_scan167`, `157-3_scan169`) and enlarged ink crops for every discrepancy and doubt mark. Every change in `EXTRA.tsv` is backed by a tight JPEG closeup (`<= 680` px on the longest side) in `out/closeups/`. Exact 1:1 line counts, `$` parity, and brace balance are preserved on all modified FR and EN pages.

## Counts
- Pages read: 12 / 12
- Modified pages: 12 FR, 12 EN
- `EXTRA.tsv` rows: 71 (66 `high`, 5 `medium`, 0 `low`)
- `CHANGES_FR.tsv` rows: 71
- `CHANGES_EN.tsv` rows: 67
- `READING_FLAGS.tsv` rows: 9 (`his slip`)
- `CHECK_EVENTS.tsv` rows: 12
- Remaining `\unsure`: 11 FR / 10 EN (down from 55 base FR)
- Settled `\illegible{checked: ...}`: 13 FR / 13 EN (0 unsettled `\illegible`)

## Breakdown by page
- `157-3_scan074.tex`: 9 EXTRA (`EXTRA-VI-C139001--EXTRA-VI-C139009`), 2 flag(s)
- `157-3_scan075.tex`: 5 EXTRA (`EXTRA-VI-C139010--EXTRA-VI-C139014`), 0 flag(s)
- `157-3_scan076.tex`: 6 EXTRA (`EXTRA-VI-C139015--EXTRA-VI-C139020`), 1 flag(s)
- `157-3_scan150.tex`: 7 EXTRA (`EXTRA-VI-C139021--EXTRA-VI-C139027`), 1 flag(s)
- `157-3_scan152.tex`: 4 EXTRA (`EXTRA-VI-C139028--EXTRA-VI-C139031`), 1 flag(s)
- `157-3_scan153.tex`: 7 EXTRA (`EXTRA-VI-C139032--EXTRA-VI-C139038`), 2 flag(s)
- `157-3_scan154.tex`: 7 EXTRA (`EXTRA-VI-C139039--EXTRA-VI-C139045`), 1 flag(s)
- `157-3_scan155.tex`: 6 EXTRA (`EXTRA-VI-C139046--EXTRA-VI-C139051`), 0 flag(s)
- `157-3_scan156.tex`: 7 EXTRA (`EXTRA-VI-C139052--EXTRA-VI-C139058`), 0 flag(s)
- `157-3_scan167.tex`: 6 EXTRA (`EXTRA-VI-C139059--EXTRA-VI-C139064`), 1 flag(s)
- `157-3_scan168.tex`: 4 EXTRA (`EXTRA-VI-C139065--EXTRA-VI-C139068`), 0 flag(s)
- `157-3_scan169.tex`: 3 EXTRA (`EXTRA-VI-C139069--EXTRA-VI-C139071`), 0 flag(s)
