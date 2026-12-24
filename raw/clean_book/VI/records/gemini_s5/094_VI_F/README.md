# Task `094_VI_F` — Full-Read Verification Report

- **Scope:** 12 pages of Book VI (*Pursuing Stacks*, cotes `134-4` scans `97--101` and `134-5` scans `2--8`, typescript pp. 183--194), 548 French lines (identical base line count in English).
- **Method:** Every page was inspected as a whole scan and then line-by-line across four overlapping high-resolution horizontal strips cut from the full-resolution scans with Pillow (plus a -58 degree rotated view for the slanted margin note on `134-5_scan003.tex`). Every discrepancy was re-verified on an enlarged closeup (at most 700 px on the longer side) saved to `closeups/<EXTRA id>.jpg`. No OCR was used.
- **Totals:**
  - Pages read: **12 / 12** (`FULL_READ.tsv`)
  - Modified pages: **12 FR, 12 EN** (`pages/fr/`, `pages/en/`)
  - Lines changed: **142 FR, 142 EN**
  - `EXTRA.tsv` rows: **168** (`EXTRA-VI-C094001`--`EXTRA-VI-C094168`; confidence: 151 high, 17 medium, 0 low)
  - `CHANGES_FR.tsv` rows: **168**; `CHANGES_EN.tsv` rows: **168**
  - `READING_FLAGS.tsv` rows: **27** (all `his slip`)
  - `CHECK_EVENTS.tsv` rows: **12**

## Per-Page Summary

| Page | EXTRA rows | Lines changed (FR=EN) | Reading flags |
|---|---:|---:|---|
| `134-4/134-4_scan097.tex` | 16 (EXTRA-VI-C094001--EXTRA-VI-C094016) | 14 | 1 (L8) |
| `134-4/134-4_scan098.tex` | 11 (EXTRA-VI-C094017--EXTRA-VI-C094027) | 9 | 1 (L41) |
| `134-4/134-4_scan099.tex` | 14 (EXTRA-VI-C094028--EXTRA-VI-C094041) | 13 | 4 (L13, L19, L22, L37) |
| `134-4/134-4_scan100.tex` | 9 (EXTRA-VI-C094042--EXTRA-VI-C094050) | 9 | 1 (L17) |
| `134-4/134-4_scan101.tex` | 8 (EXTRA-VI-C094051--EXTRA-VI-C094058) | 7 | 1 (L19) |
| `134-5/134-5_scan002.tex` | 8 (EXTRA-VI-C094059--EXTRA-VI-C094066) | 7 | 2 (L17, L32) |
| `134-5/134-5_scan003.tex` | 12 (EXTRA-VI-C094067--EXTRA-VI-C094078) | 11 | 2 (L12, L14) |
| `134-5/134-5_scan004.tex` | 13 (EXTRA-VI-C094079--EXTRA-VI-C094091) | 10 | 0 (none) |
| `134-5/134-5_scan005.tex` | 13 (EXTRA-VI-C094092--EXTRA-VI-C094104) | 11 | 3 (L27, L35, L37) |
| `134-5/134-5_scan006.tex` | 29 (EXTRA-VI-C094105--EXTRA-VI-C094133) | 18 | 3 (L6, L13, L14) |
| `134-5/134-5_scan007.tex` | 21 (EXTRA-VI-C094134--EXTRA-VI-C094154) | 19 | 4 (L22, L31, L33, L41) |
| `134-5/134-5_scan008.tex` | 14 (EXTRA-VI-C094155--EXTRA-VI-C094168) | 14 | 5 (L25, L31, L32, L38, L45) |

## Highlights of Substantive Fixes

- **`134-5_scan003.tex` L14 (slanted left-margin note):** Deciphered full deleted sentence (`However, if $A$ is aspheric, it \uline{is} true that it's product by any test category is again a test category, see below`) and corrected `\unsure{that}` to `the` and `\unsure{misrepresentation}` to `misrepresentation`.
- **`134-5_scan007.tex` L22, L33, L35, L36:** Corrected `th\overtyped{is}{e}` to `th\overtyped{e}{i}s`, `when in it \overtyped{in}{is} an` to `when in it \inserted[typed]{is} in an`, hallucinated `\deleted{\unsure{utterly}}` to `\deleted{wholly}`, bogus `\overtyped{an}{an}ything` to `\handwritten{an}ything`, and `substantial` to `substanti\overtyped{ta}{al}\xout{l}`.
- **`134-5_scan006.tex` L11, L12, L13, L21, L22, L30, L35:** Recovered `\xout{seems to be}`, `\xout{to have}`, `\xout{with a}`, `\xout{see}`; restored live `for` (L13) and live `namely` (L35) misread as deleted; corrected `anyhow` to `\handwritten{anywhere}` (L21) and `these` to `those` (`th\overtyped{e}{\handwritten{o}}\handwritten{se}`, L22); removed phantom `\margin{/}` (L30).
- **`134-5_scan008.tex` L10, L16, L21, L36, L41, L42:** Recovered `\xout{enough,}` (L16), resolved `\unsure{that|the}` to `th\overtyped{e}{\handwritten{a}}\handwritten{t}` (L21), moved typed comma outside `\inserted[typed]{attraction}` (L10), corrected cancelled semicolon to comma (L36), marked handwritten `forcibl` (L41), and recorded `B\overtyped{or}{ro}wn` (L42).
- **`134-4_scan097..101`, `134-5_scan002, 004, 005`:** Recovered numerous x-ed words (`notio`, `e in`, `may`, `has`, `is`, `ha`, `how`, `between`, `is th`, `functor map`, `to\xout{w}`), corrected bogus same-letter `\overtyped{o}{o}`, `\overtyped{h}{h}`, `\overtyped{f}{f}`, `\overtyped{A}{A}` on `134-5_scan004.tex`, removed phantom `\margin{$\checkmark$}` and `\handwritten{(}`, fixed missing underlines on `\underline{W}` (`134-5_scan002` L44--45, `134-5_scan003` L35), and corrected `(\mathrm{Hot})_{A}\text{\xout{*}}` to `(\mathrm{Hot}_{A})_{\deleted{A}}` (`134-5_scan003` L34).
