# Task 128_VI_F — Book VI Full-Read Verification (cote 134-8, scans 40, 58–59, 61–69)

## Summary
- **Scope:** 12 pages of cote `134-8` (`134-8_scan040.tex`, `134-8_scan058.tex`, `134-8_scan059.tex`, and `134-8_scan061.tex`–`134-8_scan069.tex`; 803 total lines):
  - `134-8_scan040.tex`: *Pursuing Stacks* typescript p. 593 (site p. 39), written in English by Grothendieck.
  - `134-8_scan058.tex`, `134-8_scan059.tex`, `134-8_scan061.tex`–`134-8_scan069.tex`: French and bilingual mathematical scratch notes, computer-printout sheets, SGA 6 Exposé XIV errata sheet, and upside-down photocopying instructions for *Modelizing Story* (MS pp. 57–58, 60–68). On translated pages (`fr != en`), diplomatic original text is maintained in `pages/fr/` and English prose is preserved and faithfully updated 1:1 in `pages/en/`.
- **Method:** Every full-resolution Montpellier scan (rotated 180 degrees upright for `scan064`) was sliced into overlapping horizontal strips and read line by line against both `base_pages/fr/134-8/` and `base_pages/en/134-8/`. Every discrepancy, doubt tag, cancellation, overtype, diagram arrow, and settled illegible span was inspected on an enlarged tight closeup (`<= 680` px on its longest side) saved to `out/closeups/EXTRA-VI-C128001.jpg`..`EXTRA-VI-C128120.jpg`.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/134-8/` and `out/pages/en/134-8/`, preserving exact 1:1 line counts and brace balance).
  - `EXTRA.tsv` rows: **120** (`high`: 106, `medium`: 14, `low`: 0).
  - `CHANGES_FR.tsv` rows: **120**; `CHANGES_EN.tsv` rows: **118** (2 FR-only fixes on `scan064` L38 and `scan067` L57 whose English translations already rendered the intended words).
  - `READING_FLAGS.tsv` rows: **16** (all `his slip`, preserved verbatim in the diplomatic transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:128_VI_F`).
  - Doubt marks: **59 / 65** base `\unsure` tags resolved (**6** genuinely ambiguous ink items remain); **2 / 4** base raw `\illegible{1}` spans decoded (`our`, `where`) and **2 / 4** settled, plus **10** previously guessed obliterated scribbles converted to settled `\illegible{checked: ...}` (**12** total settled `\illegible{checked: ...}`, French in `pages/fr/` and English in `pages/en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | Lines | FR/EN lines chg | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---:|---|---|
| `134-8_scan040.tex` | 40 | 593 | 47 | 14 / 14 | 18 (`EXTRA-VI-C128001`..`EXTRA-VI-C128018`) | 3 (L8, L35, L42) |
| `134-8_scan058.tex` | 58 | 57 | 72 | 20 / 20 | 20 (`EXTRA-VI-C128019`..`EXTRA-VI-C128038`) | 1 (L34) |
| `134-8_scan059.tex` | 59 | 58 | 80 | 6 / 6 | 6 (`EXTRA-VI-C128039`..`EXTRA-VI-C128044`) | 1 (L42) |
| `134-8_scan061.tex` | 61 | 60 | 112 | 15 / 15 | 15 (`EXTRA-VI-C128045`..`EXTRA-VI-C128059`) | 3 (L41, L45, L49) |
| `134-8_scan062.tex` | 62 | 61 | 113 | 7 / 7 | 7 (`EXTRA-VI-C128060`..`EXTRA-VI-C128066`) | 1 (L92) |
| `134-8_scan063.tex` | 63 | 62 | 52 | 9 / 9 | 9 (`EXTRA-VI-C128067`..`EXTRA-VI-C128075`) | 0 |
| `134-8_scan064.tex` | 64 | 63 | 40 | 9 / 8 | 10 (`EXTRA-VI-C128076`..`EXTRA-VI-C128085`) | 3 (L5, L18, L32) |
| `134-8_scan065.tex` | 65 | 64 | 95 | 11 / 11 | 11 (`EXTRA-VI-C128086`..`EXTRA-VI-C128096`) | 0 |
| `134-8_scan066.tex` | 66 | 65 | 37 | 3 / 3 | 3 (`EXTRA-VI-C128097`..`EXTRA-VI-C128099`) | 1 (L6) |
| `134-8_scan067.tex` | 67 | 66 | 58 | 9 / 8 | 9 (`EXTRA-VI-C128100`..`EXTRA-VI-C128108`) | 1 (L41) |
| `134-8_scan068.tex` | 68 | 67 | 39 | 7 / 7 | 7 (`EXTRA-VI-C128109`..`EXTRA-VI-C128115`) | 1 (L36) |
| `134-8_scan069.tex` | 69 | 68 | 58 | 8 / 8 | 5 (`EXTRA-VI-C128116`..`EXTRA-VI-C128120`) | 1 (L12) |

## Highlighted Substantive Findings
- **`scan040` (PS p. 593):** Decoded `\xout{our}` (L13), `\xout{where}` + pen-struck `\deleted{of}` (L19), `\xout{we}` (L26), `\xout{keeping it}` and removed phantom period on `kept` (L32); recovered missed overtypes/corrections (`\handwritten{f}o\overtyped{f}{\handwritten{r}}` twice on L7, `wel\overtyped{w}{c}ome` L8, `\overtyped{ht}{th}ere` L19, `c\overtyped{ir}{\handwritten{ri}}spation.` L25, `v\overtyped{i}{\handwritten{o}}mited,` L31, `decennarie\handwritten{s.}` L32, `li\overtyped{g}{\handwritten{v}}ing` L36, `hav\overtyped{(}{\handwritten{'}}nt` L42, `mathe\overtyped{ù}{m}atical` L42).
- **`scan058`:** Restored false deletions `asph. sur e` (L36) and `est tot. acyclique` (L37); fixed swapped labels `(i')` and `(ii)` and recovered missed interlinear `\inserted{tot.}` on L16; restored parallel arrows `l_\bullet \rightrightarrows l'` (L67); fixed row-2 ditto rule under `\forall x\in M` (L19–20) and `J\deleted{_I}(I)\otimes F` (L23).
- **`scan059`:** Confirmed `local Ab-test category` (L2); decoded `\deleted{\lambda^*}` (L7) and `\deleted{k\times k}` (L13); removed phantom reverse arrow on `C\times\Delta_1 \to C` (L17); fixed `\lambda^*(l_\bullet\deleted{)}\otimes\lambda^*(\widetilde\Theta_k)` (L42) and `?\wr` (L43).
- **`scan061`:** Restored three horizontal staircase arrowheads (L14–16) and right-pointing arrow in the `k`-square (L59–60); resolved `\deleted{\&}` (L91), `\deleted{A}` (L100), and `\deleted{\mathrm{ch}_\bullet^A}\ \overset{\deleted{\mathrm{def}}}{\simeq}` (L110); fixed `\overtyped{\otimes}{\boxtimes}` (L45).
- **`scan062`:** Decoded `\deleted{k}` (L67), `\deleted{\lambda_\bullet(x)}` (L68), and `C^{n\deleted{+1}}` (L82); widened underbrace to `l_\bullet\otimes\Theta` (L76); added missed horizontal cancellation on `\deleted{\lambda^*(\mathbf Z)=C^0}` (L85); fixed `\alpha`/`\beta` arrow-label placement (L92–93).
- **`scan063`:** Replaced hallucinated `\deleted{\unsure{Objet final}}` with actual `\deleted{$\mathrm{Ch}_\bullet(\mathrm{Ab}_k)$}` (L32); fixed diagonal formula `\delta_M(\overtyped{x}{\xi})=\xi\otimes\xi\longmapsto\lambda_\bullet(\xi)` (L49, base misread second `\xi` + `\longmapsto` bar as `1\longrightarrow`); fixed `\lambda_{\deleted{*}}^*` (L13), `\kappa_!^{\mathrm{Ab}}` (L35), `\overtyped{\boxtimes}{\otimes}` (L45), and vertical arrow label sides.
- **`scan064`:** Read upright (rotated 180 degrees); converted typewriter x-outs and typed insertions to `\xout` / `\inserted[typed]`; decoded `àu\xout{la}` (L5), removed dust-speck period in `aux pages` (L7), resolved `\xout{Photoco}` / `\xout{l'un}` (L11), `North` (L17), `mes remerciement` (L32), `A Grothendieck` (L34), and `a\overtyped{u}{o}ût.` (L38).
- **`scan065`:** Fixed target `\mathrm{Ch}_\bullet(\mathrm{Ab})` (L10, base misread `\mathcal M`); resolved `\mathrm{Ch}_\bullet(\mathrm{Ab})` (L14), `\deleted{\mathrm{Ch}}` (L17), `\deleted{\text{équiv.}}` and `x` in `\lambda_!(x\otimes y)` (L65), `\deleted{\sim}` (L68), and arrowhead on `i_*` (L93).
- **`scan066`:** Decoded `\deleted{u_a}` (L6) and `\deleted{I}` above `inj` (L23, base misread `\mathbf Z`); caught `\overtyped{x}{b}` and `\uline{injectif}` (L36).
- **`scan067`:** Fixed SGA 6 erratum `flâches (au lieu de flèches)` (L16); fixed `LH_\bullet(A,\int F)` (L48, base had `LH_0`), `\deleted{$H_i(\quad C^i(F$}` (L35), `\deleted{\mathrm{Ab}_k}` and `(\overtyped{A}{B},F)` (L39), arrowhead on `B^o\to\mathrm{Ab}_k` (L25), and `contra` (L57).
- **`scan068`:** Resolved `W_k` (L4, L7) and Latin `item` (L33, base had `\unsure{itou}`); fixed adjunction arguments `\operatorname{Hom}_{\mathrm{Ab}_k}(\xi,\operatorname{Hom}(a,x))\simeq\operatorname{Hom}_k(a\otimes_k\xi,x)` (L35–36, base misread both `x` as `a`); restored arrowhead on L23.
- **`scan069`:** Resolved `LH_{\deleted{\bullet}}^{\bullet}(B,F)` (L12), `\mathbf{Ab}_k^{\deleted{o}}` (L29), and `\deleted{\text{assez}}` (L30); fixed vertical `\rotatebox{90}{$\in$}` beneath `F` (L26, base had `\arrow[u]`); removed 4-line duplicate phantom TikZ figure of `\deleted{$\varinjlim$}` (L39–42).

## Validation
Verified with `check_bookVI_return.py` (`problems: 0`, exit code `0`) plus independent checks for `$` parity, brace balance, valid `\inserted` optional arguments, zero `\over{}`, French-in-FR / English-in-EN `\illegible{checked: ...}`, closeup dimensions `<= 700` px, and zero private paths anywhere in `out/`.
