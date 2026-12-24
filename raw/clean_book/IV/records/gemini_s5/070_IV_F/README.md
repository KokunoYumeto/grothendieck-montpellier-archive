# 070_IV_F — Book IV Full-Read Verification (cote 84, 12 pages)

## Method
Every page in `ITEMS.tsv` (12 pages, 655 FR lines, all from cote 84) was cut into 4–5 overlapping full-resolution horizontal strips (plus full-page overview; landscape orientation preserved for `84_scan130` and `84_scan164`; slanted margins rotated level for `84_scan114`) and read line by line visually against the ink before comparing with the live Edition 7 base `.tex` files.
Every real discrepancy against the ink received a tight enlarged JPEG closeup (`<= 700 px` on the longer side) in `out/closeups/`, visually verified, applied with exact 1:1 line counts to `out/pages/fr/` and carried into `out/pages/en/`.

## Summary by page

| Cote | Scan | Page | EXTRA rows | Reading flags |
|---:|---:|---|---:|---:|
| 84 | 100 | `84_scan100.tex` | 10 (EXTRA-IV-C070001, EXTRA-IV-C070002, EXTRA-IV-C070003, EXTRA-IV-C070004, EXTRA-IV-C070005, EXTRA-IV-C070006, EXTRA-IV-C070007, EXTRA-IV-C070008, EXTRA-IV-C070009, EXTRA-IV-C070010) | 0 (none) |
| 84 | 114 | `84_scan114.tex` | 6 (EXTRA-IV-C070011, EXTRA-IV-C070012, EXTRA-IV-C070013, EXTRA-IV-C070014, EXTRA-IV-C070015, EXTRA-IV-C070016) | 1 (L9) |
| 84 | 115 | `84_scan115.tex` | 9 (EXTRA-IV-C070017, EXTRA-IV-C070018, EXTRA-IV-C070019, EXTRA-IV-C070020, EXTRA-IV-C070021, EXTRA-IV-C070022, EXTRA-IV-C070023, EXTRA-IV-C070024, EXTRA-IV-C070025) | 2 (L7, L20) |
| 84 | 116 | `84_scan116.tex` | 10 (EXTRA-IV-C070026, EXTRA-IV-C070027, EXTRA-IV-C070028, EXTRA-IV-C070029, EXTRA-IV-C070030, EXTRA-IV-C070031, EXTRA-IV-C070032, EXTRA-IV-C070033, EXTRA-IV-C070034, EXTRA-IV-C070035) | 0 (none) |
| 84 | 117 | `84_scan117.tex` | 7 (EXTRA-IV-C070036, EXTRA-IV-C070037, EXTRA-IV-C070038, EXTRA-IV-C070039, EXTRA-IV-C070040, EXTRA-IV-C070041, EXTRA-IV-C070042) | 0 (none) |
| 84 | 118 | `84_scan118.tex` | 6 (EXTRA-IV-C070043, EXTRA-IV-C070044, EXTRA-IV-C070045, EXTRA-IV-C070046, EXTRA-IV-C070047, EXTRA-IV-C070048) | 2 (L11, L21) |
| 84 | 130 | `84_scan130.tex` | 11 (EXTRA-IV-C070049, EXTRA-IV-C070050, EXTRA-IV-C070051, EXTRA-IV-C070052, EXTRA-IV-C070053, EXTRA-IV-C070054, EXTRA-IV-C070055, EXTRA-IV-C070056, EXTRA-IV-C070057, EXTRA-IV-C070058, EXTRA-IV-C070059) | 4 (L21, L34, L41, L58) |
| 84 | 156 | `84_scan156.tex` | 3 (EXTRA-IV-C070060, EXTRA-IV-C070061, EXTRA-IV-C070062) | 1 (L8) |
| 84 | 158 | `84_scan158.tex` | 7 (EXTRA-IV-C070063, EXTRA-IV-C070064, EXTRA-IV-C070065, EXTRA-IV-C070066, EXTRA-IV-C070067, EXTRA-IV-C070068, EXTRA-IV-C070069) | 0 (none) |
| 84 | 160 | `84_scan160.tex` | 10 (EXTRA-IV-C070070, EXTRA-IV-C070071, EXTRA-IV-C070072, EXTRA-IV-C070073, EXTRA-IV-C070074, EXTRA-IV-C070075, EXTRA-IV-C070076, EXTRA-IV-C070077, EXTRA-IV-C070078, EXTRA-IV-C070079) | 4 (L5, L15, L49, L50) |
| 84 | 162 | `84_scan162.tex` | 14 (EXTRA-IV-C070080, EXTRA-IV-C070081, EXTRA-IV-C070082, EXTRA-IV-C070083, EXTRA-IV-C070084, EXTRA-IV-C070085, EXTRA-IV-C070086, EXTRA-IV-C070087, EXTRA-IV-C070088, EXTRA-IV-C070089, EXTRA-IV-C070090, EXTRA-IV-C070091, EXTRA-IV-C070092, EXTRA-IV-C070093) | 4 (L27, L44, L66, L66) |
| 84 | 164 | `84_scan164.tex` | 2 (EXTRA-IV-C070094, EXTRA-IV-C070095) | 1 (L22) |

**Totals**: 12 pages read (`FULL_READ.tsv`: 12 rows, `CHECK_EVENTS.tsv`: 12 rows), **95 EXTRA rows** (`EXTRA-IV-C070001`–`EXTRA-IV-C070095`), **106 FR change rows** across 12 modified FR pages, **103 EN change rows** across 12 modified EN pages, **19 reading flags** (`READING_FLAGS.tsv`).
