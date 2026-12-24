# Verification Return — Packet `096_VI_F` (`134-5`, scans 21–32)

## Scope and Method
- **Pages read**: 12 pages (`134-5_scan021.tex` through `134-5_scan032.tex`, *Pursuing Stacks* typescript pages 207–218, 610 FR lines).
- **Method**: Every full-resolution greyscale scan was inspected whole for layout and in four overlapping horizontal strips cut with Python Pillow, verified line by line against the base FR/EN `.tex` transcriptions without OCR. Every candidate discrepancy was re-examined on an enlarged tight closeup (`<= 700 px` on the longer side), saved as `closeups/<EXTRA-ID>.jpg`.
- **Summary counts**:
  - Pages read in full: `12` (`FULL_READ.tsv` and `CHECK_EVENTS.tsv`: 12 rows each)
  - Modified pages: `12` FR pages and `12` matching EN pages (exact 1:1 line count preserved on all 12 pages)
  - `EXTRA.tsv` corrections: `140` (`EXTRA-VI-C096001`–`EXTRA-VI-C096140`; high: `133`, medium: `7`, low: `0`)
  - `CHANGES_FR.tsv` rows: `140`; `CHANGES_EN.tsv` rows: `140`
  - `READING_FLAGS.tsv` rows: `21` (all `his slip`, kept verbatim in transcription)
  - Closeups in `closeups/`: `140` JPEG files (`<= 700 px`)

## Per-Page Breakdown

| Cote | Scan | Page | MS Page | EXTRA rows | Reading flags |
|------|------|------|---------|------------|---------------|
| 134-5 | 21 | `134-5_scan021.tex` | 207 | 9 | 0 |
| 134-5 | 22 | `134-5_scan022.tex` | 208 | 17 | L7, L38 |
| 134-5 | 23 | `134-5_scan023.tex` | 209 | 9 | L10, L36 |
| 134-5 | 24 | `134-5_scan024.tex` | 210 | 8 | L44 |
| 134-5 | 25 | `134-5_scan025.tex` | 211 | 21 | L19, L46 |
| 134-5 | 26 | `134-5_scan026.tex` | 212 | 13 | L23 |
| 134-5 | 27 | `134-5_scan027.tex` | 213 | 7 | L23 |
| 134-5 | 28 | `134-5_scan028.tex` | 214 | 11 | L9, L11 |
| 134-5 | 29 | `134-5_scan029.tex` | 215 | 8 | L29, L47 |
| 134-5 | 30 | `134-5_scan030.tex` | 216 | 14 | L11, L33, L49 |
| 134-5 | 31 | `134-5_scan031.tex` | 217 | 15 | L10, L27, L52 |
| 134-5 | 32 | `134-5_scan032.tex` | 218 | 8 | L34, L44 |

## Principal Substantive Corrections
- **`134-5_scan024.tex` L23 (`EXTRA-VI-C096037`)**: Removed editorial prose wrongly placed inside authorial `\margin{...}` and moved it to a trailing `%` comment.
- **`134-5_scan028.tex` L35 (`EXTRA-VI-C096091`) & L47 (`EXTRA-VI-C096093`)**: Removed two false deletions (`Same \deleted{as} (i)` -> `Same as (i)`; `\mathrm{Ho}\deleted{t}_B` -> `\mathrm{Ho}\overtyped{\mathrm{\unsure{s|e}}}{\mathrm{t}}_B`, restoring `$\mathrm{Hot}_B$` in the reading edition).
- **`134-5_scan029.tex` L12 (`EXTRA-VI-C096096`) & `134-5_scan032.tex` L26 (`EXTRA-VI-C096136`)**: Corrected inverted TikZ-cd label-side swaps (`'`) so `if A,B $\underline{W}$-asph.` sits outside the curved arrow and `$g$` sits above `$B \leftarrow B'$`.
- **`134-5_scan030.tex` L34 (`EXTRA-VI-C096111`)**: Restored live `the` wrongly marked `\deleted{the}` (ink line is the insertion bracket for `\inserted[typed]{between}`).
- **`134-5_scan030.tex` L38–L43 (`EXTRA-VI-C096112`–`EXTRA-VI-C096115`)**: Replaced editorial prose inside `\diagram{...}` and `\margin{...}` with the actual curved leftward arrow `$\overset{\overline{\lambda}_i}{\sim}$` and stacked marginal symbol.
- **`134-5_scan031.tex` L18–L19 (`EXTRA-VI-C096121`–`EXTRA-VI-C096122`)**: Repaired misplaced insertion that split `inter-val` across `\inserted[typed]{satisfying ...}`; resolved `\deleted{TH} \handwritten{(T H 1)} of page 50.`.
- **`134-5_scan031.tex` L49–L50 (`EXTRA-VI-C096130`–`EXTRA-VI-C096132`)**: Deciphered two-line `x`-out + pen strike (`as i is in $\underline{W}$ and A is $\underline{W}$-aspheric, so is B, hence B is` / `a local $\underline{W}$-test category, and being even`) and recorded `locally` -> `totally` in the typed insertion.
- **`134-5_scan032.tex` L41 (`EXTRA-VI-C096138`)**: Corrected `\xrightarrow{\sim}` to `\handwritten{\simeq}` (no arrowhead in ink).
- **Systematic first-pass fixes**: Cleaned `x`-outs over spaces transcribed as literal `x`, added outer `\deleted{...}` pen-strike layers over `\xout{...}`, restored `[typed]` on typed insertions, and resolved 40+ overtypes and cancelled words.
