# Task `098_VI_F` — Full-Read Visual Verification (`134-5/45..56`)

## Scope and Method
- **Pages read**: 12 pages (`134-5_scan045.tex` through `134-5_scan056.tex`, manuscript pp. 231–242, pencil 44–55; 577 lines in `fr/` and 577 lines in `en/`).
- **Method**: Every full-resolution greyscale scan was inspected whole for layout and then cut into 4 overlapping horizontal strips (48 strips total) and read line by line against the base `.tex` files without OCR. Every candidate discrepancy was re-examined on a tight enlarged close-up (never shrunk below scan resolution, capped at 700 px on the longer edge) saved under `out/closeups/<EXTRA id>.jpg`. All 12 pages are written by Grothendieck in English (`fr/` and `en/` are identical in the base edition), so every correction in `out/pages/fr/134-5/` is mirrored identically in `out/pages/en/134-5/`.

## Summary Counts
- **Pages read**: 12 / 12 (`FULL_READ.tsv`: 12 rows, all `read=yes`; `CHECK_EVENTS.tsv`: 12 rows).
- **Pages modified**: 12 / 12 in `fr/` and 12 / 12 in `en/` (113 modified lines per language, exact 1:1 line count preserved on every page).
- **EXTRA corrections (`EXTRA.tsv`)**: 133 (`EXTRA-VI-C098001` through `EXTRA-VI-C098133`; 133 rows in `CHANGES_FR.tsv`, 133 rows in `CHANGES_EN.tsv`, 133 JPEGs in `out/closeups/`).
  - Confidence breakdown: `high`: 127, `medium`: 6, `low`: 0.
- **Reading flags (`READING_FLAGS.tsv`)**: 21 (all `sure`, `his slip` — plain-ink author typos/French spellings kept verbatim in the diplomatic text).
- **Remaining doubts**: 8 `\unsure{...}` and 6 `\illegible{...}` where the ink remains genuinely undecidable (detailed in `OPEN_DECISIONS.md`).

## Breakdown by Page

| Cote | Scan | Page file | Ms p. | Lines | Modified lines | EXTRA rows | Reading flags |
| :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: |
| 134-5 | 45 | `134-5_scan045.tex` | 231 | 48 | 8 | 11 | 4 |
| 134-5 | 46 | `134-5_scan046.tex` | 232 | 53 | 11 | 12 | 0 |
| 134-5 | 47 | `134-5_scan047.tex` | 233 | 47 | 8 | 9 | 4 |
| 134-5 | 48 | `134-5_scan048.tex` | 234 | 50 | 8 | 8 | 2 |
| 134-5 | 49 | `134-5_scan049.tex` | 235 | 48 | 8 | 11 | 1 |
| 134-5 | 50 | `134-5_scan050.tex` | 236 | 47 | 9 | 14 | 0 |
| 134-5 | 51 | `134-5_scan051.tex` | 237 | 47 | 15 | 19 | 0 |
| 134-5 | 52 | `134-5_scan052.tex` | 238 | 44 | 11 | 12 | 2 |
| 134-5 | 53 | `134-5_scan053.tex` | 239 | 49 | 5 | 7 | 1 |
| 134-5 | 54 | `134-5_scan054.tex` | 240 | 45 | 6 | 6 | 3 |
| 134-5 | 55 | `134-5_scan055.tex` | 241 | 50 | 11 | 11 | 1 |
| 134-5 | 56 | `134-5_scan056.tex` | 242 | 49 | 13 | 13 | 3 |
| **Total** | | **12 pages** | | **577** | **113** | **133** | **21** |

## Principal Substantive Corrections
- **8 silently dropped insertions restored on `134-5_scan050.tex` (Prop. 4)**: Base lines `L21, L26, L28, L35, L36` placed manuscript text in `\inserted[...]{}`, which `archive.sty` discards (`of $M_{as}$`, `weak equivalence`, `a weak equivalence`, `if $A$ and`, `are`, `six`, `except the last`, `moreover`). All 8 restored.
- **Insertion cradles untangled from parentheses/underlines**: `scan047 L13`, `scan048 L14`, `scan050 L36`, `scan052 L14–15`, and `scan056 L14–15` (entire inserted sentence `We assume moreover M has a final object $e_M$ .` previously marked as underlined with stray parentheses).
- **Notation and reading-mode fixes**: `$F\!\!/(M)$` corrected to `$\mathrm{Fl}(M)$` (`scan049 L34, L38`); 10 broken `\hat{}` replaced by `^{\wedge}`; `re\overtyped{a}{l}ization` (which read `relization`) corrected to `re\overtyped{la}{\handwritten{al}}ization` (`scan052 L26`); `a\unsure{pp|sp}heric` fixed to `a\overtyped{ps}{sp}heric` and hallucinated comma after `weak test functor` removed (`scan051 L43`); diagram labels `\simeq` corrected to `\sim` (`scan054 L29`); missing spaces before `\inserted` / `\handwritten` restored on `scan051`, `scan054`, and `scan056`; underline extents corrected on `scan046 L16, L20` and `scan056 L10`.
- **Word-level ink fixes and recovered cancellations**: `are` -> `\unsure{were|are}` (`scan045 L13`), `objects` -> `object` (`scan045 L33`), `moreoever` -> `moreover` (`scan047 L08`), `still` -> `atill` (`scan047 L16`), `similatrly` -> `simila\overtyped{t}{r}ly` (`scan048 L22`), missing period in `to contain it.)` (`scan049 L26`), `(Spaces)` -> `(Spaees)` (`scan052 L20`), missing comma after `(contractors)` (`scan055 L21`), `recalled` -> `rëcalled` (`scan055 L42`), plus 35 legible `\xout{...}` cancellations recovered (including `be the functor`, `the notion property`, `allimportant`, `"aspheric"`, `tota` previously misread as `small`, and `"modelizing" ,`).
