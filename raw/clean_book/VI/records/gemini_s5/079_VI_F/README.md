# Book VI Full-Read Verification — Task 079_VI_F

Line-by-line visual verification of all 12 pages of packet `079_VI_F` (`134-2` scans 137–139, 141–143; `134-3` scans 002–007) against full-resolution greyscale scans.

## Method
- Every scan was inspected whole for layout and then read line by line across 4–5 overlapping full-resolution horizontal strips (no OCR).
- Every candidate discrepancy, doubt mark, overtype, cancellation, insertion, and margin note was re-examined on tight enlarged crops (with the slanted margin note on `134-3_scan005.tex` L28 rotated to horizontal).
- All 96 confirmed discrepancies were set in both `out/pages/fr/` and `out/pages/en/` (preserving 1:1 line counts and brace balance), logged in `EXTRA.tsv`, `CHANGES_FR.tsv`, and `CHANGES_EN.tsv`, and backed by tight JPEG closeups (`<= 700` px) in `out/closeups/`.
- All 21 plain-ink author/typist slips were kept faithfully in the transcription and logged in `READING_FLAGS.tsv`.

## Summary by page

| cote | scan | page | EXTRA rows | reading flags |
|---|---|---|---:|---:|
| 134-2 | 137 | `134-2_scan137.tex` | 1 | 2 |
| 134-2 | 138 | `134-2_scan138.tex` | 0 | 2 |
| 134-2 | 139 | `134-2_scan139.tex` | 0 | 2 |
| 134-2 | 141 | `134-2_scan141.tex` | 0 | 2 |
| 134-2 | 142 | `134-2_scan142.tex` | 0 | 1 |
| 134-2 | 143 | `134-2_scan143.tex` | 0 | 1 |
| 134-3 | 2 | `134-3_scan002.tex` | 16 | 0 |
| 134-3 | 3 | `134-3_scan003.tex` | 12 | 2 |
| 134-3 | 4 | `134-3_scan004.tex` | 21 | 3 |
| 134-3 | 5 | `134-3_scan005.tex` | 15 | 2 |
| 134-3 | 6 | `134-3_scan006.tex` | 18 | 2 |
| 134-3 | 7 | `134-3_scan007.tex` | 13 | 2 |
| **Total** | **12 pages** | | **96** | **21** |

- Modified page pairs written to `out/pages/{fr,en}/`: 7 of 12 (5 clean pages in `134-2` left unmodified).
- Closeups written to `out/closeups/`: 96 (`EXTRA-VI-C079001.jpg` through `EXTRA-VI-C079096.jpg`).
