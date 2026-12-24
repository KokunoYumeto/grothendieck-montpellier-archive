# Task 113_VI_F — Book VI Full-Read Verification (cote 134-6, scans 93–104)

## Summary
- **Scope:** 12 pages (`134-6_scan093.tex` through `134-6_scan104.tex`, *Pursuing Stacks* typescript pp. 410–421, 571 lines).
- **Method:** Each full-resolution scan was sliced into 4 overlapping horizontal strips and read line by line against `base_pages/fr/134-6/` and `base_pages/en/134-6/`. Every discrepancy, doubt mark, cancellation, overtype, insertion, and margin annotation was inspected on an enlarged tight closeup (`<= 700` px on its longer side) saved under `out/closeups/`.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/134-6/` and `out/pages/en/134-6/`, preserving exact 1:1 line counts and brace/math balance).
  - `EXTRA.tsv` rows: **133** (`high`: 128, `medium`: 5, `low`: 0).
  - `CHANGES_FR.tsv` rows: **133**; `CHANGES_EN.tsv` rows: **131** (2 FR-only localizations of already-English editorial margin notes at `scan096` L29 and `scan100` L19).
  - `READING_FLAGS.tsv` rows: **35** (all `his slip`, retained verbatim in the diplomatic transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:113_VI_F`).
  - Remaining `\unsure`: **0**; settled `\illegible{checked: ...}`: **33** per language (French in `fr/`, English in `en/`).

## Per-Page Breakdown

| Page | Scan | MS p. | EXTRA count & range | READING_FLAGS count & lines |
|---|---:|---:|---|---|
| `134-6_scan093.tex` | 93 | 410 | 11 (`EXTRA-VI-C113001`..`EXTRA-VI-C113011`) | 5 (L12, L24, L26, L28, L35) |
| `134-6_scan094.tex` | 94 | 411 | 12 (`EXTRA-VI-C113012`..`EXTRA-VI-C113023`) | 2 (L22, L40) |
| `134-6_scan095.tex` | 95 | 412 | 10 (`EXTRA-VI-C113024`..`EXTRA-VI-C113033`) | 1 (L7) |
| `134-6_scan096.tex` | 96 | 413 | 9 (`EXTRA-VI-C113034`..`EXTRA-VI-C113042`) | 2 (L42, L44) |
| `134-6_scan097.tex` | 97 | 414 | 8 (`EXTRA-VI-C113043`..`EXTRA-VI-C113050`) | 0 (none) |
| `134-6_scan098.tex` | 98 | 415 | 7 (`EXTRA-VI-C113051`..`EXTRA-VI-C113057`) | 3 (L24, L29, L36) |
| `134-6_scan099.tex` | 99 | 416 | 10 (`EXTRA-VI-C113058`..`EXTRA-VI-C113067`) | 4 (L8, L20, L24, L47) |
| `134-6_scan100.tex` | 100 | 417 | 15 (`EXTRA-VI-C113068`..`EXTRA-VI-C113082`) | 3 (L21, L26, L28) |
| `134-6_scan101.tex` | 101 | 418 | 11 (`EXTRA-VI-C113083`..`EXTRA-VI-C113093`) | 4 (L23, L46, L54, L57) |
| `134-6_scan102.tex` | 102 | 419 | 13 (`EXTRA-VI-C113094`..`EXTRA-VI-C113106`) | 4 (L13, L15, L30, L46) |
| `134-6_scan103.tex` | 103 | 420 | 16 (`EXTRA-VI-C113107`..`EXTRA-VI-C113122`) | 0 (none) |
| `134-6_scan104.tex` | 104 | 421 | 11 (`EXTRA-VI-C113123`..`EXTRA-VI-C113133`) | 7 (L13, L16, L23, L28, L29, L34, L39) |

## Substantive Highlights
- **Recovered misread insertions/symbols:**
  - `scan102` L19 (`EXTRA-VI-C113098`): `\inserted{$D_{\bullet}$}` -> `\inserted{do}` (AI misread handwritten English word `do` in "categories do play" as math symbol `$D_{\bullet}$`).
  - `scan093` L18 (`EXTRA-VI-C113004`): `\xout{\unsure{\mathrm{HO}_{\underline{Z}}|\underline{\mathrm{Hom}}_{\underline{Z}}}}` -> `\deleted{\xout{L \otimes_{\underline{Z}} X}}` (cancelled tensor product before `\underline{\mathrm{H\overtyped{,}{o}m}}_{\underline{Z}}(L,X)`).
  - `scan099` L15 (`EXTRA-VI-C113059`): `\handwritten{$\mathcal{E}$}$_{\mathrm{ab}}$` -> `\handwritten{$\varepsilon$}$_{\mathrm{ab}}$` (consistent with `(80)` on p. 415).
  - `scan097` L34 (`EXTRA-VI-C113050`): `A\handwritten{\widehat{\ }}$` -> `A^{\handwritten{\wedge}}$` (superscript caret, not widehat over space).
- **Decoded cancellations and overtypes:**
  - `scan095` L30 (`EXTRA-VI-C113027`): `ob\overtyped{\unsure{h}}{j}ect` -> `\overtyped{ele}{ob\handwritten{j}}ect` (`ele[ment]` -> `object`).
  - `scan100` L18 (`EXTRA-VI-C113070`): `\deleted{\illegible{1}}\handwritten{a\vee b\backslash A}` -> `\overtyped{A_{/axb}}{\handwritten{a\vee b\backslash A}}`.
  - `scan101` L34 (`EXTRA-VI-C113088`): `\mathrm{Add}(A)^{o}` -> `\mathrm{\overtyped{Hom}{Add}}(A)^{o}`.
  - `scan102` L30 (`EXTRA-VI-C113102`): `canonical` -> `u\overtyped{ni}{an}onical` (un-overwritten `u` from `uni[que]`, also flagged in `READING_FLAGS.tsv`).
  - `scan103` L32 (`EXTRA-VI-C113119`): `\overtyped{We}{\unsure{we}}\inserted{\unsure{Just|just}} tak\overtyped{\unsure{es}}{e}` -> `\overtyped{by}{\handwritten{We}} \inserted{just} tak\overtyped{i}{\handwritten{e}}\deleted{ng}`.
  - `scan104` L13 (`EXTRA-VI-C113125`): `\xout{\illegible{1}}` -> `\deleted{\xout{(in a}}`; `scan104` L36 (`EXTRA-VI-C113132`): `(\xout{\illegible{1}}99)` -> `(\deleted{1}\overtyped{00}{\handwritten{99}})`.
- **Notable mathematical authorial slips logged in `READING_FLAGS.tsv` (kept verbatim):**
  - `scan099` L20: `((x_i)_{i\in I}, (u_i)_{i\in I})` for `((a_i)_{i\in I}, (u_i)_{i\in I})`.
  - `scan100` L21 & L26: uncircled `*` in `(84 b')` `(F \circledast L') * L''` and `(84 e')` `F * L' : B^{\wedge}_{ab} \to A^{\wedge}_{\mathcal{M}}`.
  - `scan101` L54 & L57: `F(A)` for `F(a)` twice; L23 un-underlined `Hom`.
  - `scan104` L29 & L34: omitted superscript `!` in `(98)` `\underline{Hom}(A^{\wedge o}, \mathcal{M})` and omitted dual superscript `o` on `B^{\wedge}_{k}` in `(99)`.

## Codicological Note
All 12 leaves (`134-6/93`–`104`, manuscript pages `410`–`421`, lower-left folio numbers `92`–`103`) are consecutive *Pursuing Stacks* typescript sheets with continuous prose across every page boundary, spanning the end of section 106 E) (`Hom`/`\circledast` duality and formulaire (70)–(90)) and the opening of section 107 F) (dated `17.8.`, $k$-linearization, formulas (91)–(99)).
