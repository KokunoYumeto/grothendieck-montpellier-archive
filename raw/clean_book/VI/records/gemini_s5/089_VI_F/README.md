# Book VI Full-Read Return: `089_VI_F` (`134-4`, scans 36--47)

- **Pages read**: 12 of 12 (`134-4_scan036.tex` through `134-4_scan047.tex`, *Pursuing Stacks* typescript pages 123--134; 598 FR lines total).
- **Method**: Every full-resolution grayscale scan was inspected whole for layout and cut into 4 overlapping horizontal full-resolution strips inspected line by line against the base FR and EN transcriptions. Every discrepancy was verified on an enlarged tight closeup (at most 700 px on the longer side) saved to `closeups/<EXTRA id>.jpg`.
- **Totals**:
  - `FULL_READ.tsv`: 12 rows (`read=yes` on all 12 pages)
  - `EXTRA.tsv`: 123 rows (`high`: 118, `medium`: 5, `low`: 0)
  - `CHANGES_FR.tsv`: 123 rows across 12 modified pages
  - `CHANGES_EN.tsv`: 123 rows across 12 modified pages
  - `READING_FLAGS.tsv`: 18 rows (all `his slip`, `sure`)
  - `CHECK_EVENTS.tsv`: 12 rows (`who=CODEX_LOCAL:089_VI_F`)

## Per-page summary

| Page | Scan | EXTRA rows | Reading flags |
|---|---:|---|---|
| `134-4_scan036.tex` | 36 | 10 (EXTRA-VI-C089001..EXTRA-VI-C089010) | 1 (L20) |
| `134-4_scan037.tex` | 37 | 10 (EXTRA-VI-C089011..EXTRA-VI-C089020) | 1 (L23) |
| `134-4_scan038.tex` | 38 | 9 (EXTRA-VI-C089021..EXTRA-VI-C089029) | 0 |
| `134-4_scan039.tex` | 39 | 9 (EXTRA-VI-C089030..EXTRA-VI-C089038) | 3 (L14, L22, L36) |
| `134-4_scan040.tex` | 40 | 13 (EXTRA-VI-C089039..EXTRA-VI-C089051) | 1 (L28) |
| `134-4_scan041.tex` | 41 | 11 (EXTRA-VI-C089052..EXTRA-VI-C089062) | 2 (L10, L17) |
| `134-4_scan042.tex` | 42 | 8 (EXTRA-VI-C089063..EXTRA-VI-C089070) | 0 |
| `134-4_scan043.tex` | 43 | 6 (EXTRA-VI-C089071..EXTRA-VI-C089076) | 3 (L8, L31, L40) |
| `134-4_scan044.tex` | 44 | 9 (EXTRA-VI-C089077..EXTRA-VI-C089085) | 3 (L16, L25, L26) |
| `134-4_scan045.tex` | 45 | 15 (EXTRA-VI-C089086..EXTRA-VI-C089100) | 0 |
| `134-4_scan046.tex` | 46 | 14 (EXTRA-VI-C089101..EXTRA-VI-C089114) | 1 (L28) |
| `134-4_scan047.tex` | 47 | 9 (EXTRA-VI-C089115..EXTRA-VI-C089123) | 3 (L16, L38, L46) |

## Highlights of substantive corrections

- **Equation reference fix** (`134-4_scan039.tex` L39, `EXTRA-VI-C089033`): `(\overtyped{\unsure{*}}{1})` corrected to `(\handwritten{2})` (matching equation `(2)` on L32 and L42, not `(1)`).
- **Misattached insertion fixed** (`134-4_scan046.tex` L16--17, `EXTRA-VI-C089102`--`103`): `\inserted{Clearly,}` moved from L16 to L17 between `$h\handwritten{\leq}h_W$ .` and `\overtyped{F}{f}or`, following its ink leader.
- **False deletion removed** (`134-4_scan045.tex` L37, `EXTRA-VI-C089095`): `\deleted{the} \inserted{natural}` corrected to `the \inserted[typed]{natural}` (the stroke above `the` is the insertion bracket of `natural`, not a strikeout).
- **Omitted live word restored** (`134-4_scan042.tex` L14, `EXTRA-VI-C089064`): `or homotopism` corrected to `or \handwritten{of} homotopism`.
- **False underlines & paragraph mark fixed** (`134-4_scan040.tex` L35, `EXTRA-VI-C089046`; `134-4_scan041.tex` L37--38, `EXTRA-VI-C089060`--`061`): removed false `\uline{may}` (overline of `$\overline{G}$` below) and false `\uline{sums in M,}` / `\uline{reflection.}` (French Z-shaped paragraph break mark, now `\handwritten{$\Vert$}`).
- **False opening parenthesis removed** (`134-4_scan041.tex` L37, `EXTRA-VI-C089058`): `\inserted{(highly non auto-dual}` corrected to `\inserted{highly non auto-dual}` (the left curve is the insertion bracket).
- **Double underline restored** (`134-4_scan038.tex` L20, `EXTRA-VI-C089025`): `\uline{both}` corrected to `\uuline{both}`.
- **Silent typo normalization undone** (`134-4_scan043.tex` L8, `EXTRA-VI-C089071`): `convenient` restored to plain-ink `convehient` and logged in `READING_FLAGS.tsv`.
- **Overtypes, cancelled words, and `\unsure`/`\illegible` resolved**: `crept`/`flew` (scan 37 L32), `the`/`$G'=$` and `canonical` (scan 40 L35--36), `= $e_N$`/`is` (scan 43 L25), `in W. To prove` and `Then` (scan 44 L33, L42), `a weak`, `to`/`with`, `is not`, `handies` (scan 47 L6, L7, L10, L44), plus all remaining resolvable `\xout` and `\overtyped` layers.
