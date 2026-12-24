# Task 101_VI_F — Full Line-by-Line Verification (`134-5/81..92`)

## Scope and Counts
- **Pages read**: 12 of 12 (`134-5_scan081.tex` through `134-5_scan092.tex`, *Pursuing Stacks* typescript pages 267--278, 553 FR lines).
- **Modified pages**: 12 FR pages (`out/pages/fr/134-5/`) and 12 EN pages (`out/pages/en/134-5/`), preserving exact 1:1 line counts and brace balance.
- **EXTRA corrections**: 128 (`EXTRA-VI-C101001` through `EXTRA-VI-C101128`), each with a verified JPEG closeup (`<= 700` px) in `out/closeups/`.
  - Confidence breakdown: 116 high, 12 medium, 0 low.
- **Reading flags (`READING_FLAGS.tsv`)**: 16 (all `his slip` in plain ink).
- **Check events (`CHECK_EVENTS.tsv`)**: 12 rows (one per page, `who` = `CODEX_LOCAL:101_VI_F`).

## Method
Each full-resolution scan (`134-5.pdf` pages 81--92 rendered at 300 dpi) was sliced into 4 overlapping horizontal strips and read line by line against the base FR and EN LaTeX pages. Every discrepancy, overtype, cancellation, insertion, doubt mark, and illegible mark was inspected on tight enlarged crops before editing the `.tex` files and emitting closeups and TSV records. Zero `\unsure` tags remain across all 12 pages.

## Summary by Page
- `134-5_scan081.tex` (ms p. 267): 10 EXTRA (EXTRA-VI-C101001--EXTRA-VI-C101010), 0 flag(s)
- `134-5_scan082.tex` (ms p. 268): 13 EXTRA (EXTRA-VI-C101011--EXTRA-VI-C101023), 2 flag(s), flags at L12, L28
- `134-5_scan083.tex` (ms p. 269): 12 EXTRA (EXTRA-VI-C101024--EXTRA-VI-C101035), 1 flag(s), flags at L25
- `134-5_scan084.tex` (ms p. 270): 12 EXTRA (EXTRA-VI-C101036--EXTRA-VI-C101047), 1 flag(s), flags at L31
- `134-5_scan085.tex` (ms p. 271): 12 EXTRA (EXTRA-VI-C101048--EXTRA-VI-C101059), 2 flag(s), flags at L8, L39
- `134-5_scan086.tex` (ms p. 272): 12 EXTRA (EXTRA-VI-C101060--EXTRA-VI-C101071), 1 flag(s), flags at L39
- `134-5_scan087.tex` (ms p. 273): 11 EXTRA (EXTRA-VI-C101072--EXTRA-VI-C101082), 0 flag(s)
- `134-5_scan088.tex` (ms p. 274): 10 EXTRA (EXTRA-VI-C101083--EXTRA-VI-C101092), 3 flag(s), flags at L19, L21, L22
- `134-5_scan089.tex` (ms p. 275): 10 EXTRA (EXTRA-VI-C101093--EXTRA-VI-C101102), 1 flag(s), flags at L24
- `134-5_scan090.tex` (ms p. 276): 9 EXTRA (EXTRA-VI-C101103--EXTRA-VI-C101111), 2 flag(s), flags at L39, L47
- `134-5_scan091.tex` (ms p. 277): 10 EXTRA (EXTRA-VI-C101112--EXTRA-VI-C101121), 1 flag(s), flags at L27
- `134-5_scan092.tex` (ms p. 278): 7 EXTRA (EXTRA-VI-C101122--EXTRA-VI-C101128), 2 flag(s), flags at L17, L26
