# Book VI Full-Read Verification Return (`093_VI_F`)

## Scope and Codicology

- **Packet**: `093_VI_F` (cote `134-4`, scans `85..96`, 12 pages, 587 FR lines / 587 EN lines).
- **Manuscript content**: *Pursuing Stacks*, consecutive English typescript pages `171`--`182` (archive pencil foliation `84`--`95`), covering the continuation and conclusion of section `65` (pp. `171`--`179`, subsections D, E, F) and the opening of section `66` (dated `9.4.`, pp. `180`--`182`). No missing or misordered leaves.
- **Inspection method**: Every page was visually verified line-by-line against the full-resolution scan using the full page image plus four overlapping native-resolution horizontal strips, with rotated strips/crops for slanted marginalia (scans `85`, `86`, `87`, `90`) and tight enlarged closeups (`<= 700` px on the longer side) saved in `closeups/` and individually verified for every `EXTRA` edit.

## Summary Counts

| Metric | Count |
| --- | ---: |
| Pages in packet (`FULL_READ.tsv`, all `read=yes`) | 12 |
| Base lines verified (FR / EN) | 587 / 587 |
| Modified pages written to `pages/fr/` and `pages/en/` | 12 / 12 |
| Changed lines (FR / EN) | 106 / 106 |
| `EXTRA.tsv` rows (`EXTRA-VI-C093001`..`EXTRA-VI-C093120`) | 120 |
| Confidence breakdown (`high` / `medium` / `low`) | 118 / 2 / 0 |
| `CHANGES_FR.tsv` / `CHANGES_EN.tsv` rows | 120 / 120 |
| `READING_FLAGS.tsv` rows (all `his slip`: 13 `sure`, 1 `likely`) | 14 |
| `CHECK_EVENTS.tsv` rows | 12 |
| Closeups in `closeups/` (all `<= 700` px, JPEG) | 120 |
| Remaining `\unsure` in modified packet | 2 |
| Checked final `\illegible{checked: ...}` | 4 |

## Per-Page Breakdown

| Cote | Scan | Ms p. | FR lines | Changed lines | `EXTRA` rows | `EXTRA` IDs | `READING_FLAGS` lines |
| --- | ---: | --- | ---: | ---: | ---: | --- | --- |
| `134-4` | 85 | `171` | 52 | 15 | 18 | `C093001`--`C093018` | -- |
| `134-4` | 86 | `172` | 56 | 7 | 8 | `C093019`--`C093026` | 35 |
| `134-4` | 87 | `173` | 55 | 16 | 18 | `C093027`--`C093044` | -- |
| `134-4` | 88 | `174` | 46 | 9 | 11 | `C093045`--`C093055` | -- |
| `134-4` | 89 | `175` | 51 | 9 | 11 | `C093056`--`C093066` | 18 |
| `134-4` | 90 | `176` | 51 | 7 | 9 | `C093067`--`C093075` | -- |
| `134-4` | 91 | `177` | 50 | 12 | 12 | `C093076`--`C093087` | 22; 26; 34; 40; 46 |
| `134-4` | 92 | `178` | 53 | 4 | 5 | `C093088`--`C093092` | 12; 13; 14; 48 |
| `134-4` | 93 | `179` | 27 | 3 | 3 | `C093093`--`C093095` | 11; 19 |
| `134-4` | 94 | `180` | 49 | 5 | 6 | `C093096`--`C093101` | -- |
| `134-4` | 95 | `181` | 49 | 11 | 11 | `C093102`--`C093112` | -- |
| `134-4` | 96 | `182` | 48 | 8 | 8 | `C093113`--`C093120` | 14 |

## Key Substantive Corrections

- **Marginalia and interlinear insertions corrected against rotated/enlarged ink**:
  - `134-4_scan085.tex` L35 (`C093015`): `open sub topoi` (replacing `\unsure{open sets}`).
  - `134-4_scan086.tex` L32 (`C093023`): `(if $W$ str. saturated) ... transforms final object into final object` (replacing `\unsure{(ii) W str. saturated} ... transf. ... to`).
  - `134-4_scan087.tex` L14 (`C093032`): `criterion (iii) in prop 2 --` and `\uline{$\underline{W}_A$-aspheric}` (replacing `\unsure{considerations}`, `prop. 2'`, `\unsure{spheric|aspheric}`).
  - `134-4_scan087.tex` L22 (`C093035`): `restrict to $C\to e$ in $\mathrm{Cat}$, with $C$ having a final object, ... \uline{over $e_{A^\wedge}$}` (replacing `for \unsure{C in Cat}` and `over $e_A$`).
  - `134-4_scan090.tex` L35 (`C093074`): English margin note `See generalizat\abbr{on} p.g. 252` (replacing misread French `\unsure{Sa généralisation p. 252}` in FR and `\unsure{Its generalization p. 252}` in EN).
  - `134-4_scan092.tex` L13 (`C093089`): restored dropped prime in `$i_A^{\prime *}:\mathrm{Cat}_{/A}\to A^\wedge$`, and replaced unfounded `\deleted{\unsure{implies}}` with checked illegible.
- **Missed transposition loops restored**:
  - `134-4_scan085.tex` L14--15 (`C093004`, `C093006`): circled `for \xout{effecting} checking contractibility` moved to caret after `met,` on L14.
  - `134-4_scan095.tex` L28--29 (`C093108`, `C093109`): circled `the main emphasis in choice of terminology` moved to pointer after `` ``spaces'', `` on L29.
- **Mathematical notation, underlines, and false marks**:
  - `134-4_scan086.tex` L16 (`C093020`, `C093021`): removed false handwritten parentheses around `$i_A^*$` (horizontal close-up arcs) and restored semicolon.
  - `134-4_scan088.tex` L28 (`C093049`), `134-4_scan089.tex` L7 (`C093057`), `134-4_scan090.tex` L12 (`C093069`), `134-4_scan090.tex` L29 (`C093071`): restored missing underlines on `$\underline{W}$` and `\uline{Theorem}`.
  - `134-4_scan092.tex` L17 (`C093090`): corrected `\xout{E)}` to `\xout{G)}` and removed literal trailing `x` outside `\xout` in `\uline{\xout{Strict}}`.
  - `134-4_scan093.tex` L15 (`C093094`): removed spurious `<` before `\handwritten{\Longleftarrow}` and resolved `\deleted{(v)}` and `\deleted{(vi)}`.
  - `134-4_scan096.tex` L43 (`C093117`): removed false `\uline{map in}` (actually the top arc of the cancellation mark over L44).
- **Struck-out text and overtypes deciphered**: resolved `\xout{\illegible{1}}` / `\xout{xxx}` across scans 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96 (including `for`, `is to`, `$\underline{W}_A$-`, `on $\underline{W}$`, `an`, `test`, `are`, `Proposition 3`, `(iv)`, `and hence`, `THe`, `alo-`, `categ`, `res`, `implies of`, `course`, `and`, `decisions`, `to call`, `rea-`, `sonably`, `pro`, `A_{/G}`), plus numerous same-cell typewriter and pen-over-type overtypes.

## Remaining Ambiguities

See `OPEN_DECISIONS.md` for full details on the 2 retained `\unsure` readings (`134-4_scan085.tex` L11, `134-4_scan088.tex` L40), the 4 checked final `\illegible{checked: ...}` markings (`134-4_scan086.tex` L41, `134-4_scan092.tex` L13, `134-4_scan093.tex` L15, `134-4_scan094.tex` L47), and the 2 medium-confidence `EXTRA` entries (`EXTRA-VI-C093082`, `EXTRA-VI-C093118`).
