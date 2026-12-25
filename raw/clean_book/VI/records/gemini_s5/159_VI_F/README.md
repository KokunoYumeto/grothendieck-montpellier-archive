# Task `159_VI_F` Return Summary

## Method
All 12 French handwritten pages of *Les Dérivateurs* listed in `ITEMS.tsv` (`157-5/138..144`, `157-5/170..174`; 423 FR lines, 423 EN lines) were visually verified line by line against full-resolution scans sliced into 4 overlapping horizontal strips per page, without OCR. Every candidate discrepancy, `\unsure{...}` doubt, interlinear insertion, and struck-out segment was re-examined on tight high-resolution closeups (and rotated upright at `-42` degrees for the slanted marginal note on `157-5_scan172`). Every row in `EXTRA.tsv` is backed 1:1 by a tight JPEG closeup (`<= 680` px on its longer side) in `out/closeups/`, visually verified via contact sheets. Exact 1:1 line counts, `$` parity, and brace balance are preserved across all modified FR and EN pages.

## Counts
- Pages read: 12 / 12 (`FULL_READ.tsv`: 12 rows, all `read = yes`)
- Modified pages: 12 FR, 12 EN
- `EXTRA.tsv` rows: 57 (`46` high, `11` medium, `0` low)
- `CHANGES_FR.tsv` rows: 57
- `CHANGES_EN.tsv` rows: 55 (2 FR-only morphological/underline edits on `157-5_scan173` L5 and `157-5_scan174` L15 require no EN change)
- `READING_FLAGS.tsv` rows: 18 (all `his slip`: 14 `sure`, 4 `likely`)
- `CHECK_EVENTS.tsv` rows: 12 (`who = CODEX_LOCAL:159_VI_F`)
- Closeups: 57 / 57 (`EXTRA-VI-C159001.jpg`..`EXTRA-VI-C159057.jpg`, max side `<= 680` px)
- `\unsure{...}` tags: 68 in base -> 4 remaining in modified FR and EN (65 original doubts resolved or settled as `\illegible{checked: ...}`, 3 original doubts kept, 1 new honest `\unsure{4.4.10|4.4.9}` introduced for the newly read proposition number on `157-5_scan172` L16)
- Settled `\illegible{checked: ...}` spans: 22 in FR, 22 in EN (strictly French descriptions in FR, English descriptions in EN)

## Breakdown by page
- `157-5_scan138.tex` (ms p. 54): 4 EXTRA (`C159001`--`C159004`), 2 flags (L24, L39)
- `157-5_scan139.tex` (ms p. 55): 6 EXTRA (`C159005`--`C159010`), 0 flags
- `157-5_scan140.tex` (ms p. 56): 7 EXTRA (`C159011`--`C159017`), 1 flag (L14)
- `157-5_scan141.tex` (ms p. 57): 2 EXTRA (`C159018`--`C159019`), 2 flags (L9, L23)
- `157-5_scan142.tex` (ms p. 58): 6 EXTRA (`C159020`--`C159025`), 2 flags (L9, L41)
- `157-5_scan143.tex` (ms p. 59): 4 EXTRA (`C159026`--`C159029`), 1 flag (L45)
- `157-5_scan144.tex` (ms p. 60): 6 EXTRA (`C159030`--`C159035`), 0 flags
- `157-5_scan170.tex` (ms p. 86): 2 EXTRA (`C159036`--`C159037`), 0 flags
- `157-5_scan171.tex` (ms p. 87): 4 EXTRA (`C159038`--`C159041`), 3 flags (L8, L14, L19)
- `157-5_scan172.tex` (ms p. 88): 4 EXTRA (`C159042`--`C159045`), 3 flags (L8 x2, L14)
- `157-5_scan173.tex` (ms p. 89): 7 EXTRA (`C159046`--`C159052`), 2 flags (L8, L11)
- `157-5_scan174.tex` (ms p. 90): 5 EXTRA (`C159053`--`C159057`), 2 flags (L7, L26)
