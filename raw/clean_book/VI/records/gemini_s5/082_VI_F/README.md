# Task 082_VI_F: Full-read scan verification of Book VI (cote 134-3, 12 pages)

## Method
All 12 pages listed in `ITEMS.tsv` (576 lines total in FR and EN, English-written *Pursuing Stacks* typescript with handwritten ink and pencil revisions) were inspected whole and in 4 overlapping full-resolution horizontal strips per page against the base `.tex` transcriptions. Every discrepancy, doubt mark, unreadable cancellation, and marginal annotation was re-examined on tight enlarged closeups ($\le 700\text{ px}$ on the longer side, with the slanted left-margin note of scan 47 rotated $-48^{\circ}$ to level). All 107 closeups in `out/closeups/` were visually verified, every correction was mirrored in `out/pages/fr/` and `out/pages/en/` with exact 1:1 line counts and unchanged brace balance, and plain-ink authorial slips were kept verbatim and logged in `READING_FLAGS.tsv`.

## Summary by page

| Cote | Scan | Page | Base lines | EXTRA rows | Reading flags |
|---|---:|---|---:|---:|---:|
| 134-3 | 35 | `134-3_scan035.tex` | 49 | 15 (`EXTRA-VI-C082001`--`015`) | 0 |
| 134-3 | 36 | `134-3_scan036.tex` | 50 | 9 (`EXTRA-VI-C082016`--`024`) | 4 (L30, L31, L39, L40) |
| 134-3 | 37 | `134-3_scan037.tex` | 47 | 7 (`EXTRA-VI-C082025`--`031`) | 1 (L29) |
| 134-3 | 43 | `134-3_scan043.tex` | 54 | 6 (`EXTRA-VI-C082032`--`037`) | 1 (L48) |
| 134-3 | 44 | `134-3_scan044.tex` | 48 | 14 (`EXTRA-VI-C082038`--`051`) | 1 (L10) |
| 134-3 | 45 | `134-3_scan045.tex` | 46 | 14 (`EXTRA-VI-C082052`--`065`) | 0 |
| 134-3 | 46 | `134-3_scan046.tex` | 46 | 10 (`EXTRA-VI-C082066`--`075`) | 2 (L6, L19) |
| 134-3 | 47 | `134-3_scan047.tex` | 44 | 6 (`EXTRA-VI-C082076`--`081`) | 0 |
| 134-3 | 48 | `134-3_scan048.tex` | 50 | 4 (`EXTRA-VI-C082082`--`085`) | 0 |
| 134-3 | 49 | `134-3_scan049.tex` | 48 | 8 (`EXTRA-VI-C082086`--`093`) | 3 (L12, L23, L31) |
| 134-3 | 50 | `134-3_scan050.tex` | 46 | 1 (`EXTRA-VI-C082094`) | 0 |
| 134-3 | 51 | `134-3_scan051.tex` | 48 | 13 (`EXTRA-VI-C082095`--`107`) | 4 (L16, L17, L22, L31) |
| **Total** | **12 pages** | | **576** | **107** | **16** |

## Totals and confidence breakdown
- `FULL_READ.tsv`: 12 rows (`read=yes` for all 12 pages)
- `EXTRA.tsv`: 107 rows (95 `high`, 12 `medium`, 0 `low`), with 107 verified JPEG closeups in `out/closeups/`
- `CHANGES_FR.tsv`: 108 rows (107 primary EXTRA edits + 1 merged continuation line on `134-3_scan047.tex` L17 linked to `EXTRA-VI-C082077`)
- `CHANGES_EN.tsv`: 108 rows mirroring all FR edits across all 12 modified pages
- `READING_FLAGS.tsv`: 16 rows (all `his slip`: 14 `sure`, 2 `likely`)
- `CHECK_EVENTS.tsv`: 12 rows (`who=CODEX_LOCAL:082_VI_F`)
