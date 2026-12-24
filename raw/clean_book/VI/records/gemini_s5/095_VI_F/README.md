# Book VI Full-Read Return — Task `095_VI_F` (`134-5/9..20`)

## Summary Counts
- **Pages read line by line against full-res scans**: 12 (`134-5_scan009.tex` .. `134-5_scan020.tex`, manuscript pp. 195–206, 582 FR lines total)
- **Modified pages written to `out/pages/{fr,en}/`**: 12 FR, 12 EN (exact 1:1 line counts and brace balance preserved)
- **Total `EXTRA` rows**: 141 (`EXTRA-VI-C095001` .. `EXTRA-VI-C095141`)
  - Confidence breakdown: `high`: 132, `medium`: 9, `low`: 0
- **Changed lines**: 120 FR lines, 120 EN lines (`CHANGES_FR.tsv`: 141 rows; `CHANGES_EN.tsv`: 141 rows)
- **Closeups saved in `out/closeups/`**: 141 JPEGs (every image `<= 700 px` on longer side)
- **Reading flags logged in `READING_FLAGS.tsv`**: 45 (all `his slip`: 44 `sure`, 1 `likely`)
- **Check events logged in `CHECK_EVENTS.tsv`**: 12 (`who=CODEX_LOCAL:095_VI_F`)

## Per-Page Breakdown
| Scan | Page file | MS p. | EXTRA rows | Lines changed | Reading flags |
|---:|---|---:|---:|---:|---:|
| 9 | `134-5_scan009.tex` | 195 | 10 (`EXTRA-VI-C095001..EXTRA-VI-C095010`) | 9 | 1 |
| 10 | `134-5_scan010.tex` | 196 | 12 (`EXTRA-VI-C095011..EXTRA-VI-C095022`) | 10 | 5 |
| 11 | `134-5_scan011.tex` | 197 | 10 (`EXTRA-VI-C095023..EXTRA-VI-C095032`) | 8 | 6 |
| 12 | `134-5_scan012.tex` | 198 | 14 (`EXTRA-VI-C095033..EXTRA-VI-C095046`) | 12 | 3 |
| 13 | `134-5_scan013.tex` | 199 | 14 (`EXTRA-VI-C095047..EXTRA-VI-C095060`) | 12 | 2 |
| 14 | `134-5_scan014.tex` | 200 | 12 (`EXTRA-VI-C095061..EXTRA-VI-C095072`) | 11 | 5 |
| 15 | `134-5_scan015.tex` | 201 | 8 (`EXTRA-VI-C095073..EXTRA-VI-C095080`) | 7 | 5 |
| 16 | `134-5_scan016.tex` | 202 | 12 (`EXTRA-VI-C095081..EXTRA-VI-C095092`) | 9 | 6 |
| 17 | `134-5_scan017.tex` | 203 | 19 (`EXTRA-VI-C095093..EXTRA-VI-C095111`) | 17 | 2 |
| 18 | `134-5_scan018.tex` | 204 | 7 (`EXTRA-VI-C095112..EXTRA-VI-C095118`) | 7 | 1 |
| 19 | `134-5_scan019.tex` | 205 | 10 (`EXTRA-VI-C095119..EXTRA-VI-C095128`) | 7 | 4 |
| 20 | `134-5_scan020.tex` | 206 | 13 (`EXTRA-VI-C095129..EXTRA-VI-C095141`) | 11 | 5 |

## Method
Each of the 12 scans was inspected first as a full page and then in four overlapping enlarged horizontal strips cut from the full-resolution greyscale JPG scan via Python Pillow (no OCR). Every line of the base LaTeX transcription was checked letter by letter against the scan; every candidate discrepancy and every base doubt mark (`\unsure`, `\illegible`, `\overtyped`, `\xout`, `\deleted`, `\inserted`, `\handwritten`) was re-examined on tight enlarged closeups before deciding the reading. All confirmed corrections were applied programmatically to the base FR and EN pages, with matching `<= 700 px` closeup JPEGs saved in `out/closeups/` and visually verified.
