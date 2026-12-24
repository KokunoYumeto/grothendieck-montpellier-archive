# Packet `100_VI_F` — Full-Read Scan Verification Return

## Scope and Method

- **Book / Cote**: Book VI (*Pursuing Stacks*), cote `134-5`, scans `69`–`80` (`134-5_scan069.tex` through `134-5_scan080.tex`, manuscript pages 255–266).
- **Coverage**: 12/12 pages read line by line (587 FR lines, 587 EN lines).
- **Visual method**: Every scan was inspected in full layout plus 4 overlapping full-resolution horizontal strips against the live Edition 10 FR and EN `.tex` files; slanted marginal notes were rotated level; every reported correction (`EXTRA-VI-C100001`–`EXTRA-VI-C100100`) has a tight enlarged JPEG closeup (`<= 700` px max dimension) in `closeups/` that was visually verified against the recorded change. No OCR was used.

## Summary Counts

- **Pages read**: `12` (`12` modified in `pages/fr/134-5/`, `12` modified in `pages/en/134-5/`, exact 1:1 line count preserved on every page).
- **Lines changed**: `94` FR lines, `94` EN lines.
- **EXTRA rows**: `100` (`91` `high`, `9` `medium`, `0` `low`); `100` matching closeups in `closeups/`.
- **CHANGES_FR / CHANGES_EN rows**: `100` FR, `100` EN.
- **READING_FLAGS rows**: `25` (all `his slip`: `23` `sure`, `2` `likely`).
- **CHECK_EVENTS rows**: `12` (one per scan, `who = CODEX_LOCAL:100_VI_F`).

### Per-Page Breakdown

| Page | Ms p. | Lines | Changed lines (FR / EN) | EXTRA rows | READING_FLAGS |
|---|---:|---:|---:|---:|---:|
| `134-5_scan069.tex` | 255 | 45 | 9 / 9 | 11 | 3 |
| `134-5_scan070.tex` | 256 | 43 | 5 / 5 | 5 | 1 |
| `134-5_scan071.tex` | 257 | 47 | 9 / 9 | 9 | 3 |
| `134-5_scan072.tex` | 258 | 37 | 7 / 7 | 7 | 1 |
| `134-5_scan073.tex` | 259 | 47 | 10 / 10 | 11 | 3 |
| `134-5_scan074.tex` | 260 | 45 | 7 / 7 | 8 | 3 |
| `134-5_scan075.tex` | 261 | 45 | 6 / 6 | 7 | 1 |
| `134-5_scan076.tex` | 262 | 62 | 9 / 9 | 9 | 1 |
| `134-5_scan077.tex` | 263 | 49 | 14 / 14 | 15 | 5 |
| `134-5_scan078.tex` | 264 | 48 | 7 / 7 | 7 | 2 |
| `134-5_scan079.tex` | 265 | 56 | 6 / 6 | 6 | 1 |
| `134-5_scan080.tex` | 266 | 63 | 5 / 5 | 5 | 1 |
| **Total** | **255–266** | **587** | **94 / 94** | **100** | **25** |

## Principal Substantive Findings

- **Mathematical notation restored against ink**:
  - `134-5_scan071.tex` L12 (`EXTRA-VI-C100018`): `$\unsure{W}_a$` -> `$UW_a$` (typed `U` crossed by diagonal block-deletion line had been omitted).
  - `134-5_scan076.tex` L16 (`EXTRA-VI-C100063`): `\handwritten{\pi}_o(M_{o/x})\to \handwritten{\pi}_o(M_{o/y})` -> `\underline{\handwritten{\pi}}_o(M_{o/x})\to \underline{\handwritten{\pi}}_o(M_{o/y})` (both `\pi` symbols are underlined in ink, matching Grothendieck's functor $\underline{\pi}_o:(\mathrm{Cat})\to(\mathrm{Sets})$).
  - `134-5_scan079.tex` L40 (`EXTRA-VI-C100092`): circled deleted marginal formula `\margin{\deleted{$\varphi^{\underline{W}}_{M}$}}` -> `\margin{\deleted{$\varphi^{\underline{W}_0}_{M}$}}` (missing subscript `0`).
  - `134-5_scan079.tex` L46 (`EXTRA-VI-C100093`): `\handwritten{\varphi_M : M \longrightarrow (\mathrm{Hot}\deleted{_{\underline{W}}})}` -> `\handwritten{\varphi_M : M \longrightarrow (\mathrm{Hot})\deleted{_{\underline{W}}},}` (closing parenthesis precedes deleted subscript and handwritten comma ends the line).
  - `134-5_scan079.tex` L53 (`EXTRA-VI-C100095`): removed two false `\subset` symbols misread from diagonal deletion strokes crossing empty blanks around `$R_c$`.
  - `134-5_scan070.tex` L15 (`EXTRA-VI-C100014`): `$h_{W_a}$` -> `$h_{\underline{W}_a}$` (typed underscore under `W`, also flagged as `his slip`).
  - `134-5_scan073.tex` L38 (`EXTRA-VI-C100041`): `$\mathrm{Homtp}_2$` -> `$\mathrm{Homtp}_{\overtyped{3}{\handwritten{2}}}$`.
  - `134-5_scan076.tex` L11 (`EXTRA-VI-C100062`): both `$\underline{W}$\xout{\illegible{1}}` -> `$\underline{W}_{\xout{o}}$`.
- **Marginal notes and insertion braces**:
  - `134-5_scan076.tex` L5, L6, L10 (`EXTRA-VI-C100059`–`061`): consolidated the rotated top-left marginal note into L5, resolved `property`, `could call them`, and `équivalence'' with localizer $\underline{W}_0$`, dropped hallucinated `respect to the`, and removed spurious L6/L10 fragments.
  - `134-5_scan069.tex` L15 (`EXTRA-VI-C100001`): rotated marginal note updated to `\unsure{comp. our cor.?|comp. see cor. 2} p. 347 for stronger version`.
  - `134-5_scan072.tex` L30 (`EXTRA-VI-C100031`) and `134-5_scan079.tex` L49 (`EXTRA-VI-C100094`): distinguished handwritten insertion braces from parentheses (`\inserted[typed]{modelizing}`; `... from M to (Hot).`).
  - `134-5_scan080.tex` L61 (`EXTRA-VI-C100100`): restored plain handwritten `unadequate, cf note` from silently normalized `inadequate, cf. note`.
- **Decoded cancellations, resolved `\unsure` tags, stet dots, and spacing**:
  - Decoded x'd-out text across scans 69, 70, 72, 73, 75, 77, 78, 79, 80 (including `scan078` L15 `\xout{The second}` from `\xout{\unsure{This seemed}}`, `scan073` L36 `\xout{main}` from `\xout{maxim}`, `scan072` L14 `on M, presumabl`, `scan077` L17 `a $\handwritten{\pi}_0$`, `scan077` L24 `\xout{s}\overtyped{h}{w}ould`, `scan080` L18 `oo-connected (or`, L24 `of`, L25 `that th`).
  - Recorded handwritten stet dots beneath struck `being` on `134-5_scan073.tex` L12 (`\deleted{\dotuline{being}}`).
  - Fixed overtypes (`scan071` L27 `p.1\overtyped{4}{\handwritten{3}}1`, `scan074` L18 `re\overtyped{ps}{\handwritten{sp}}ect`, `scan075` L27 `\overtyped{th}{bo}th`, `scan077` L14 `\overtyped{w}{\handwritten{sh}}ould`, `scan077` L34 `val\overtyped{ea}{ue}s`, `scan079` L11 `w\overtyped{e}{\handwritten{he}}ther`) and missing word spaces before `\inserted`/`\handwritten`.

See `OPEN_DECISIONS.md` for all medium-confidence items and genuinely obscured/ambiguous passages left open.
