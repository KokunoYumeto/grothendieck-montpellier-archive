# Task `140_VI_F` Return Summary

## Method
All 12 French handwritten pages listed in `ITEMS.tsv` (356 FR lines, ms pp. 119--120 and 126--135 of *Les Dérivateurs*) were visually verified line by line from 4 overlapping full-resolution horizontal strips per page, plus zoomed inspection crops and upright-rotated crops for all three slanted marginal notes (`157-3_scan177` L12, `157-3_scan182` L23, `157-3_scan184` L27). Every discrepancy is backed by a tight JPEG closeup (`<= 680` px on the longer side) saved in `out/closeups/`. Exact 1:1 line counts, `$` parity, and brace balance are preserved on all modified FR and EN pages.

## Counts
- Pages read: 12 / 12
- Modified pages: 12 FR, 12 EN
- `EXTRA.tsv` rows: 70 (68 `high`, 2 `medium`, 0 `low`)
- `CHANGES_FR.tsv` rows: 70
- `CHANGES_EN.tsv` rows: 66
- `READING_FLAGS.tsv` rows: 11 (`his slip`, all `sure`)
- `CHECK_EVENTS.tsv` rows: 12
- Base `\unsure{...}`: 70 FR / 70 EN -> Remaining `\unsure{...}`: 10 FR / 9 EN
- Settled `\illegible{checked: ...}`: 2 FR / 2 EN

## Breakdown by page
- `157-3_scan170.tex`: 6 EXTRA (EXTRA-VI-C140001--EXTRA-VI-C140006), 0 flags
- `157-3_scan171.tex`: 7 EXTRA (EXTRA-VI-C140007--EXTRA-VI-C140013), 3 flag(s) (L11, L15, L20)
- `157-3_scan177.tex`: 10 EXTRA (EXTRA-VI-C140014--EXTRA-VI-C140023), 0 flags
- `157-3_scan178.tex`: 6 EXTRA (EXTRA-VI-C140024--EXTRA-VI-C140029), 1 flag(s) (L25)
- `157-3_scan179.tex`: 6 EXTRA (EXTRA-VI-C140030--EXTRA-VI-C140035), 2 flag(s) (L3, L19)
- `157-3_scan180.tex`: 5 EXTRA (EXTRA-VI-C140036--EXTRA-VI-C140040), 2 flag(s) (L7, L20)
- `157-3_scan181.tex`: 3 EXTRA (EXTRA-VI-C140041--EXTRA-VI-C140043), 1 flag(s) (L21)
- `157-3_scan182.tex`: 7 EXTRA (EXTRA-VI-C140044--EXTRA-VI-C140050), 1 flag(s) (L15)
- `157-3_scan183.tex`: 5 EXTRA (EXTRA-VI-C140051--EXTRA-VI-C140055), 0 flags
- `157-3_scan184.tex`: 5 EXTRA (EXTRA-VI-C140056--EXTRA-VI-C140060), 0 flags
- `157-3_scan185.tex`: 6 EXTRA (EXTRA-VI-C140061--EXTRA-VI-C140066), 0 flags
- `157-3_scan186.tex`: 4 EXTRA (EXTRA-VI-C140067--EXTRA-VI-C140070), 1 flag(s) (L21)
