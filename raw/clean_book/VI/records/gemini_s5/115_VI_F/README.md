# Task 115_VI_F — Book VI Full-Read Verification (cotes 134-6 scans 117–125 and 134-7 scans 2–4)

## Summary
- **Scope:** 12 pages across two cotes (`134-6_scan117.tex`–`134-6_scan125.tex` and `134-7_scan002.tex`–`134-7_scan004.tex`, *Pursuing Stacks* typescript pp. 434–445, 542 lines).
- **Method:** Each full-resolution greyscale scan was sliced into 4 overlapping horizontal strips and read line by line against the diplomatic LaTeX base files (`fr/` and `en/`). Every discrepancy, doubt mark, cancellation, overtype, insertion, and symbol fix was verified on an enlarged tight closeup (`<= 700` px on its longer side) saved to `out/closeups/`.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/` and `out/pages/en/`, separated cleanly into `134-6/` and `134-7/`, preserving exact 1:1 line counts).
  - `EXTRA.tsv` rows: **120** (`high`: 114, `medium`: 6, `low`: 0).
  - `CHANGES_FR.tsv` rows: **120**; `CHANGES_EN.tsv` rows: **120**.
  - `READING_FLAGS.tsv` rows: **37** (all `his slip`, kept verbatim in diplomatic ink).
  - `CHECK_EVENTS.tsv` rows: **12**.

## Per-Page Breakdown

| Page | Cote/Scan | MS p. | EXTRA count & IDs | READING_FLAGS lines |
|---|---|---:|---|---|
| `134-6_scan117.tex` | 134-6/117 | 434 | 3 (EXTRA-VI-C115001, EXTRA-VI-C115002, EXTRA-VI-C115003) | 4 (L19, L30, L32, L38) |
| `134-6_scan118.tex` | 134-6/118 | 435 | 11 (EXTRA-VI-C115004, EXTRA-VI-C115005, EXTRA-VI-C115006, EXTRA-VI-C115007, EXTRA-VI-C115008, EXTRA-VI-C115009, EXTRA-VI-C115010, EXTRA-VI-C115011, EXTRA-VI-C115012, EXTRA-VI-C115013, EXTRA-VI-C115014) | 3 (L17, L25, L28) |
| `134-6_scan119.tex` | 134-6/119 | 436 | 5 (EXTRA-VI-C115015, EXTRA-VI-C115016, EXTRA-VI-C115017, EXTRA-VI-C115018, EXTRA-VI-C115019) | 3 (L7, L13, L37) |
| `134-6_scan120.tex` | 134-6/120 | 437 | 7 (EXTRA-VI-C115020, EXTRA-VI-C115021, EXTRA-VI-C115022, EXTRA-VI-C115023, EXTRA-VI-C115024, EXTRA-VI-C115025, EXTRA-VI-C115026) | 2 (L22, L34) |
| `134-6_scan121.tex` | 134-6/121 | 438 | 11 (EXTRA-VI-C115027, EXTRA-VI-C115028, EXTRA-VI-C115029, EXTRA-VI-C115030, EXTRA-VI-C115031, EXTRA-VI-C115032, EXTRA-VI-C115033, EXTRA-VI-C115034, EXTRA-VI-C115035, EXTRA-VI-C115036, EXTRA-VI-C115037) | 5 (L13, L16, L20, L25, L25) |
| `134-6_scan122.tex` | 134-6/122 | 439 | 10 (EXTRA-VI-C115038, EXTRA-VI-C115039, EXTRA-VI-C115040, EXTRA-VI-C115041, EXTRA-VI-C115042, EXTRA-VI-C115043, EXTRA-VI-C115044, EXTRA-VI-C115045, EXTRA-VI-C115046, EXTRA-VI-C115047) | 4 (L12, L17, L18, L35) |
| `134-6_scan123.tex` | 134-6/123 | 440 | 13 (EXTRA-VI-C115048, EXTRA-VI-C115049, EXTRA-VI-C115050, EXTRA-VI-C115051, EXTRA-VI-C115052, EXTRA-VI-C115053, EXTRA-VI-C115054, EXTRA-VI-C115055, EXTRA-VI-C115056, EXTRA-VI-C115057, EXTRA-VI-C115058, EXTRA-VI-C115059, EXTRA-VI-C115060) | 3 (L16, L37, L39) |
| `134-6_scan124.tex` | 134-6/124 | 441 | 11 (EXTRA-VI-C115061, EXTRA-VI-C115062, EXTRA-VI-C115063, EXTRA-VI-C115064, EXTRA-VI-C115065, EXTRA-VI-C115066, EXTRA-VI-C115067, EXTRA-VI-C115068, EXTRA-VI-C115069, EXTRA-VI-C115070, EXTRA-VI-C115071) | 5 (L10, L14, L23, L30, L33) |
| `134-6_scan125.tex` | 134-6/125 | 442 | 11 (EXTRA-VI-C115072, EXTRA-VI-C115073, EXTRA-VI-C115074, EXTRA-VI-C115075, EXTRA-VI-C115076, EXTRA-VI-C115077, EXTRA-VI-C115078, EXTRA-VI-C115079, EXTRA-VI-C115080, EXTRA-VI-C115081, EXTRA-VI-C115082) | 2 (L18, L37) |
| `134-7_scan002.tex` | 134-7/2 | 443 | 8 (EXTRA-VI-C115083, EXTRA-VI-C115084, EXTRA-VI-C115085, EXTRA-VI-C115086, EXTRA-VI-C115087, EXTRA-VI-C115088, EXTRA-VI-C115089, EXTRA-VI-C115090) | 0 (none) |
| `134-7_scan003.tex` | 134-7/3 | 444 | 14 (EXTRA-VI-C115091, EXTRA-VI-C115092, EXTRA-VI-C115093, EXTRA-VI-C115094, EXTRA-VI-C115095, EXTRA-VI-C115096, EXTRA-VI-C115097, EXTRA-VI-C115098, EXTRA-VI-C115099, EXTRA-VI-C115100, EXTRA-VI-C115101, EXTRA-VI-C115102, EXTRA-VI-C115103, EXTRA-VI-C115104) | 5 (L12, L18, L26, L35, L37) |
| `134-7_scan004.tex` | 134-7/4 | 445 | 16 (EXTRA-VI-C115105, EXTRA-VI-C115106, EXTRA-VI-C115107, EXTRA-VI-C115108, EXTRA-VI-C115109, EXTRA-VI-C115110, EXTRA-VI-C115111, EXTRA-VI-C115112, EXTRA-VI-C115113, EXTRA-VI-C115114, EXTRA-VI-C115115, EXTRA-VI-C115116, EXTRA-VI-C115117, EXTRA-VI-C115118, EXTRA-VI-C115119, EXTRA-VI-C115120) | 1 (L37) |

## Codicological Note
The 12 leaves span the boundary between folders `134-6` (last 9 typescript pages, MS pp. 434–442, lower-left folios `116`–`124`, closing Part V's homological algebra remarks) and `134-7` (first 3 typescript pages, MS pp. 443–445, lower-left folios `1`–`3`, opening Part VI *Schematization*, section 110 dated `24.8.`). A vertical rust/tape stain affects the right text column of `134-7_scan002.tex` (MS p. 443).
