# Task 105_VI_F — Book VI Full-Read Verification (cotes 134-5 scans 129–133 and 134-6 scans 2–8)

## Summary
- **Scope:** 12 pages spanning two consecutive archive cotes: `134-5_scan129.tex`–`134-5_scan133.tex` (5 pages, *Pursuing Stacks* typescript pp. 315–319, archive site pages 128–132) and `134-6_scan002.tex`–`134-6_scan008.tex` (7 pages, typescript pp. 320–326, archive site pages 1–7); 560 lines total.
- **Method:** Every full-resolution scan was rendered at 300 dpi, sliced into 4 overlapping horizontal strips, and read line by line side by side against the diplomatic LaTeX transcription (`fr/` and `en/`). Every discrepancy, doubt mark, cancellation, overtype, insertion, spacing bug, and marginal mark was inspected on an enlarged tight JPEG closeup (`<= 700` px on its longest side) saved under `out/closeups/`.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/{134-5,134-6}/` and `out/pages/en/{134-5,134-6}/`, preserving exact 1:1 line counts and brace/$ parity).
  - `EXTRA.tsv` rows: **134** (`high`: 129, `medium`: 5, `low`: 0).
  - `CHANGES_FR.tsv` rows: **134**; `CHANGES_EN.tsv` rows: **134**.
  - `READING_FLAGS.tsv` rows: **30** (all `his slip`, faithful to plain ink; `sure`: 29, `likely`: 1).
  - `CHECK_EVENTS.tsv` rows: **12**.
  - Remaining `\unsure`: **0**; settled `\illegible{checked: ...}`: **12**.

## Per-Page Breakdown

| Cote | Page | Scan | MS p. | Folio | EXTRA count & ID range | READING_FLAGS lines |
|---|---|---:|---:|---:|---|---|
| `134-5` | `134-5_scan129.tex` | 129 | 315 | 128 | 16 (`EXTRA-VI-C105001`–`EXTRA-VI-C105016`) | 3 (L11, L24, L39) |
| `134-5` | `134-5_scan130.tex` | 130 | 316 | 129 | 12 (`EXTRA-VI-C105017`–`EXTRA-VI-C105028`) | 2 (L7, L36) |
| `134-5` | `134-5_scan131.tex` | 131 | 317 | 130 | 15 (`EXTRA-VI-C105029`–`EXTRA-VI-C105043`) | 2 (L9, L17) |
| `134-5` | `134-5_scan132.tex` | 132 | 318 | 131 | 8 (`EXTRA-VI-C105044`–`EXTRA-VI-C105051`) | 6 (L15, L27, L28, L29, L39, L46) |
| `134-5` | `134-5_scan133.tex` | 133 | 319 | 132 | 9 (`EXTRA-VI-C105052`–`EXTRA-VI-C105060`) | 1 (L14) |
| `134-6` | `134-6_scan002.tex` | 2 | 320 | 1 | 13 (`EXTRA-VI-C105061`–`EXTRA-VI-C105073`) | 4 (L16, L31, L38, L48) |
| `134-6` | `134-6_scan003.tex` | 3 | 321 | 2 | 17 (`EXTRA-VI-C105074`–`EXTRA-VI-C105090`) | 2 (L19, L26) |
| `134-6` | `134-6_scan004.tex` | 4 | 322 | 3 | 10 (`EXTRA-VI-C105091`–`EXTRA-VI-C105100`) | 4 (L25, L28, L33, L36) |
| `134-6` | `134-6_scan005.tex` | 5 | 323 | 4 | 7 (`EXTRA-VI-C105101`–`EXTRA-VI-C105107`) | 4 (L9, L11, L21, L41) |
| `134-6` | `134-6_scan006.tex` | 6 | 324 | 5 | 14 (`EXTRA-VI-C105108`–`EXTRA-VI-C105121`) | 1 (L31) |
| `134-6` | `134-6_scan007.tex` | 7 | 325 | 6 | 6 (`EXTRA-VI-C105122`–`EXTRA-VI-C105127`) | 0 (none) |
| `134-6` | `134-6_scan008.tex` | 8 | 326 | 7 | 7 (`EXTRA-VI-C105128`–`EXTRA-VI-C105134`) | 1 (L37) |

## Key Substantive Findings
- **Mathematical symbols & marginalia:**
  - `134-6_scan005.tex` L11 (`EXTRA-VI-C105103`): misread `\handwritten{$\Diamond$}` corrected to the hemispherical test category symbol `\handwritten{$\bigcirc$}`, and `\unsure{of|or}` resolved to plain typed `of` (logged as `his slip` for `or`).
  - `134-6_scan006.tex` L19–L20 (`EXTRA-VI-C105112`, `EXTRA-VI-C105113`): `\handwritten{L}` corrected in both occurrences to `\overtyped{k}{\handwritten{L}}` (handwritten `L` drawn directly over typed `k`).
  - `134-6_scan007.tex` L7 (`EXTRA-VI-C105122`): nonsensical `\overset{\handwritten{\wedge}}{\overtyped{A}{A}}\hat{}\longrightarrow \overtyped{B}{B}\hat{}` corrected to `\overtyped{B}{\handwritten{A}}^{\wedge}\handwritten{\longrightarrow} \overtyped{A}{\handwritten{B}}^{\wedge}` (Grothendieck swapped the domain/codomain variance of $j^*$).
  - `134-6_scan008.tex` L38 (`EXTRA-VI-C105133`, `EXTRA-VI-C105134`): added missed left-margin symbol `\margin{\handwritten{$\underline{\approx}$}}` and corrected middle `\deleted{\illegible{1}}\inserted{\approx}` to `\deleted{\illegible{checked: ...}}\handwritten{\underline{\approx}} \handwritten{(}\handwritten{\Delta}_{/F}\handwritten{)^{\wedge}}`.
  - `134-5_scan131.tex` L20 (`EXTRA-VI-C105036`): phantom underline in `$\underline{A}_{/X}$` removed (`$A_{/X}$`); closeup shows the two dashes below `A` are the upper mechanical key-bounce feet of `h` from `The` directly below on L21.
  - `134-5_scan130.tex` L39 & L41 (`EXTRA-VI-C105026`, `EXTRA-VI-C105027`): both `$a_x$` symbols are overtyped over original `$b_x$` (`\overtyped{b}{a}_{x}` and `\overtyped{b}{\handwritten{a}}_{x}`), explaining Grothendieck's circled marginal clarification `$a_x$`.
- **Decoded cancellations & false cancellations:**
  - Decoded `\xout{in}`, `\xout{vi}`, `\xout{from A to}` (+ struck `\inserted{in}` + live `\inserted{in}`), `\xout{we}` (twice), `\xout{some}`, `\xout{w}`, `\xout{be a}`, `\xout{condi}`, `\xout{or functor}`, `\xout{t}`, `\xout{canonical}`, `\xout{note}`, `\xout{test}` (twice), `\xout{que}`, `\xout{e}`, and `\xout{... thoufg}` (correcting misread `then`).
  - Caught false `\xout` tags on transposition overtypes: `ope\overtyped{a}{r}\overtyped{r}{a}tions` (`134-6_scan003.tex` L11) and `pro\overtyped{u}{d}\overtyped{d}{u}cts` (`134-6_scan008.tex` L32), plus missed `\xout{o}` inside `invol\xout{o}ved` (`134-6_scan003.tex` L37).
- **Diplomatic faithfulness & reading-mode spacing:**
  - Restored plain typed `ambiant` (`134-5_scan131.tex` L9) and `abeliaaization` (`134-6_scan004.tex` L25), logging both as `his slip`.
  - Upgraded 12 typed interlinear insertions from `\inserted{...}` to `\inserted[typed]{...}` and repaired glued reading-mode boundaries (`whether \inserted[typed]{in}`, `functor \inserted[typed]{K\handwritten{.}} from`, `I \inserted{am}`, `to \handwritten{``}weak`, `an \xout{test}\inserted[typed]{aspheric}`).

## Codicological Note
All 12 leaves (`134-5/129`–`133`, manuscript pp. 315–319, lower-left folios `128`–`132`, and `134-6/2`–`8`, manuscript pp. 320–326, lower-left folios `1`–`7`) form an unbroken sequence across the folder boundary from cote `134-5` (end of section 91 review) into cote `134-6` (opening of section 92, dated `5.7.`), with continuous sentence joins across every leaf boundary except the new section break at p. 320.
