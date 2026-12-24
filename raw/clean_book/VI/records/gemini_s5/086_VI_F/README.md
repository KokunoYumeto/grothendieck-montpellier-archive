# Book VI Full-Read Report — Task 086_VI_F

## Method

All 12 pages of packet `086_VI_F` (`134-3/90`, `134-3/94`, and `134-4/2`–`11`; 568 base FR lines, *Pursuing Stacks* typescript with handwritten mathematical notation and revisions) were read line by line against their full-resolution scans. Each page was inspected as a whole-page layout view and in 4 overlapping full-resolution horizontal strips, with enlarged crops (plus rotated crops for all slanted marginal notes) inspected visually for every candidate discrepancy. No OCR was used. Every recorded correction (`EXTRA-VI-C086001` through `EXTRA-VI-C086144`) has a visually verified enlarged JPEG closeup (`<= 700` px on the longer side, never shrunk) in `closeups/`, is applied to both `pages/fr/` and `pages/en/` with exact 1:1 line-count and brace-balance preservation, and is logged in `EXTRA.tsv`, `CHANGES_FR.tsv`, `CHANGES_EN.tsv`, `FULL_READ.tsv`, and `CHECK_EVENTS.tsv`.

## Summary Counts

- **Pages read:** 12 / 12 (all 12 modified in both FR and EN)
- **Total EXTRA rows:** 144 (`high`: 136, `medium`: 8, `low`: 0)
- **Lines changed:** FR = 127, EN = 127 (145 rows in `CHANGES_FR.tsv`, 145 rows in `CHANGES_EN.tsv`; `EXTRA-VI-C086121` spans `134-4_scan010.tex` L10–L11)
- **Total READING_FLAGS rows:** 9 (`his slip`: 8, `our misreading`: 1; `sure`: 7, `likely`: 1, `possible`: 1)
- **CHECK_EVENTS rows:** 12

## Page-by-Page Breakdown

| Cote | Scan | Page | Base Lines | Lines Changed (FR/EN) | EXTRA Rows | EXTRA ID Range | Reading Flags (Lines) |
|---|---|---|---:|---:|---:|---|---|
| 134-3 | 90 | `134-3_scan090.tex` | 51 | 9 / 9 | 9 | `EXTRA-VI-C086001`–`009` | 1 (`22`) |
| 134-3 | 94 | `134-3_scan094.tex` | 39 | 9 / 9 | 9 | `EXTRA-VI-C086010`–`018` | 1 (`15`) |
| 134-4 | 2 | `134-4_scan002.tex` | 47 | 13 / 13 | 13 | `EXTRA-VI-C086019`–`031` | 0 |
| 134-4 | 3 | `134-4_scan003.tex` | 48 | 10 / 10 | 13 | `EXTRA-VI-C086032`–`044` | 0 |
| 134-4 | 4 | `134-4_scan004.tex` | 46 | 15 / 15 | 17 | `EXTRA-VI-C086045`–`061` | 0 |
| 134-4 | 5 | `134-4_scan005.tex` | 45 | 12 / 12 | 16 | `EXTRA-VI-C086062`–`077` | 0 |
| 134-4 | 6 | `134-4_scan006.tex` | 48 | 12 / 12 | 14 | `EXTRA-VI-C086078`–`091` | 2 (`9; 22`) |
| 134-4 | 7 | `134-4_scan007.tex` | 49 | 11 / 11 | 13 | `EXTRA-VI-C086092`–`104` | 0 |
| 134-4 | 8 | `134-4_scan008.tex` | 48 | 10 / 10 | 11 | `EXTRA-VI-C086105`–`115` | 0 |
| 134-4 | 9 | `134-4_scan009.tex` | 47 | 5 / 5 | 5 | `EXTRA-VI-C086116`–`120` | 1 (`9`) |
| 134-4 | 10 | `134-4_scan010.tex` | 51 | 7 / 7 | 7 | `EXTRA-VI-C086121`–`127` | 2 (`23; 39`) |
| 134-4 | 11 | `134-4_scan011.tex` | 49 | 14 / 14 | 17 | `EXTRA-VI-C086128`–`144` | 2 (`31; 47`) |

## Key Substantive Findings

- **Dropped/misparsed `\inserted[...]` optional arguments (`134-4_scan010.tex` L10–L11 and L21):** Two `\inserted[...]` calls in the base text placed live words (`on i: A \to (Cat)` on L10 and `the` on L21) inside the discarded optional argument `[...]`, silently omitting them in rendered output; L10 also split `condi-tions`, and L21 missed `$i^*$` and misread `induces` as `induced`.
- **False deletions and dropped live text:** Restored live `an` falsely marked `\deleted{an}` (`134-4_scan003` L32), live `s` falsely marked `\xout{\unsure{s}}` in `amounts` (`134-4_scan010` L44), missing `e` in `and the` (`134-4_scan011` L35), `primitive` corrupted to `primitve` (`134-3_scan090` L24), false `\deleted{\unsure{,}}` (`134-4_scan011` L40), spurious `\illegible` over dust specks (`134-4_scan007` L42), and bottom-left foliation `\margin{10}` misread as `\margin{1°}` (`134-4_scan011` L49).
- **Deciphered x-cancellations and overtypes:** Read previously illegible/placeholder `\xout` spans (`limi`, `page 1`, `again`, `$A\hat{}$`, `we`, `of course`, `ones`, `species`, `case`, `(***)`, `ties`, `condition a (iv)`, `A\handwritten{/}`, `rather ge`, `$i^*$ induces a`, `wor`, `is`, `catego`), replaced unreadable blotted cancellations honestly with `\illegible{checked: ...}`, and restored overlooked overtypes including `(\mathrm{Top}) \to (\mathrm{Spaces})` (`134-4_scan004` L40), `\overtyped{i}{W}_M` (`134-4_scan007` L15), and `\overtyped{M}{\handwritten{e}}` (`134-4_scan011` L42).
- **Diplomatic fidelity on plain-ink slips:** Restored plain typed `3.5.1884.` (`134-3_scan090` L22) and `beduce` (`134-4_scan006` L22) while logging all 9 date/math/orthographic anomalies in `READING_FLAGS.tsv`.
