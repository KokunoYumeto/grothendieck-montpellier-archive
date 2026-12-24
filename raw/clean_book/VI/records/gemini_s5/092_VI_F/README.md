# Packet `092_VI_F` — Visual Full-Read Summary

## Scope & Method

- **Packet**: `092_VI_F`, cote `134-4`, scans `72`–`83` (*Pursuing Stacks* English typescript pages 159–170; site pages 71–82; sections `63.`, `64.`, and `7.4.` / `65.`).
- **Lines checked**: 596 FR lines across all 12 pages (`134-4_scan072.tex` through `134-4_scan083.tex`), plus matching EN pages.
- **Inspection procedure**: Every scan was divided into 4 overlapping horizontal full-resolution strips (48 strips total) and read line by line against the base FR and EN `.tex` files, with additional rotated full-resolution crops for all slanted/vertical marginal notes (`072` L16, `073` L47, `078` L28, `080` L23) and tight enlarged closeups (`<= 700` px) generated and visually verified for every discrepancy. No OCR was used.
- **Codicology & page joins**: Continuity across all 12 pages (and from `134-4_scan071` p. 158 into p. 159) is unbroken. On `074` L44 $\to$ `075` L7, the struck end of line `\deleted{ding map A/b}` on p. 161 resumes cleanly on p. 162 with `ding map $A_{/b} \longrightarrow B_{/b}$`. On `075` L20, the final `t` of `that` is physically cropped at the right edge of the scan.

## Exact Counts by Page

| Cote | Scan | MS page | FR lines | `EXTRA` rows | Distinct lines changed | `READING_FLAGS` (`his slip`) |
|---|---:|---:|---:|---:|---:|---:|
| `134-4` | 72 | 159 | 49 | 10 | 9 | 1 |
| `134-4` | 73 | 160 | 48 | 12 | 12 | 4 |
| `134-4` | 74 | 161 | 46 | 12 | 11 | 2 |
| `134-4` | 75 | 162 | 47 | 10 | 9 | 1 |
| `134-4` | 76 | 163 | 51 | 11 | 8 | 1 |
| `134-4` | 77 | 164 | 48 | 7 | 6 | 0 |
| `134-4` | 78 | 165 | 52 | 6 | 6 | 1 |
| `134-4` | 79 | 166 | 50 | 7 | 6 | 4 |
| `134-4` | 80 | 167 | 56 | 6 | 5 | 5 |
| `134-4` | 81 | 168 | 48 | 3 | 2 | 2 |
| `134-4` | 82 | 169 | 47 | 8 | 6 | 4 |
| `134-4` | 83 | 170 | 54 | 5 | 5 | 0 |
| **Total** | **12** | **159–170** | **596** | **97** | **85** | **25** |

- **Confidence distribution (`EXTRA.tsv`)**: 90 `high`, 7 `medium`, 0 `low`.
- **Modified `.tex` files**: 12 FR pages + 12 EN pages written to `out/pages/{fr,en}/134-4/`, preserving exact 1:1 line count and brace balance against base.
- **Closeups**: 97 JPEG closeups (`EXTRA-VI-C092001.jpg` through `EXTRA-VI-C092097.jpg`) in `out/closeups/`, all visually inspected.
- **Check events**: 12 rows in `CHECK_EVENTS.tsv` (`who = CODEX_LOCAL:092_VI_F`).

## Principal Substantive Corrections

1. **Recovered slanted/vertical marginal notes**:
   - `072` L16 (`EXTRA-VI-C092003`): resolved garbled reading to `this impression is incorrect -- it would be rather the biggest if one extra requirement on $\underline{W}$ is added`.
   - `078` L28 (`EXTRA-VI-C092065`): resolved `\illegible` and false `cf p. 30` to `plus the fact that L 5 + L 3' + L 1 implies $W=W^o$ ! If this not known, we need L 5 + dual axiom on cofibrations ...`.
   - `080` L23 (`EXTRA-VI-C092079`): resolved French marginal note to `c'est vrai pour tout localisateur fondamental (i.e. une conséquence de L 1, L 3, L 4), ainsi que les \unsure{duales|duals} de L 3, L 4.` (and matched English translation in `pages/en/`).
   - `073` L47 (`EXTRA-VI-C092022`): restored plain-ink `standart` (silently normalized to `standard` in base).
2. **Live-text and mathematical formula fixes**:
   - `074` L27 (`EXTRA-VI-C092031`): replaced mathematically erroneous double-hat `\overset{\handwritten{\wedge}}{A}{}^{\wedge}` with `\deleted{\handwritten{\wedge}}\overtyped{X}{\handwritten{A}}^{\wedge}` (cancelled stray caret above `A` over `X`, single live caret).
   - `076` L13 (`EXTRA-VI-C092046`–`048`): fixed `\overtyped{have}{\unsure{had}}` (which rendered the wrong tense `had` in reading mode) to `\overtyped{can}{\handwritten{have}}`, plus typed `(` spacing and `th\overtyped{a}{e}`.
   - `082` L17 (`EXTRA-VI-C092089`): restored live preposition `on` (base had misread the curved insertion bracket under `below` as `\deleted{on}`).
   - `072` L34 (`EXTRA-VI-C092006`): `inter\xout{p}%` (fixes reading-mode duplication `interppreted`).
   - `074` L41 (`EXTRA-VI-C092034`): `ret\overtyped{r}{u}\overtyped{u}{r}ning` (fixes reading-mode `retrning`).
   - `077` L15 (`EXTRA-VI-C092057`): restored missing handwritten hyphen in `$\underline{W}$\handwritten{-as}pheric`.
   - `076` L24 (`EXTRA-VI-C092050`), `077` L32 (`EXTRA-VI-C092061`), `080` L30 (`EXTRA-VI-C092080`): removed bogus stray parentheses caused by insertion brackets or a cancelled character.
   - `078` L48 (`EXTRA-VI-C092068`): `O-admissibility` $\to$ `0-admissibility`.
   - `073` L40 (`EXTRA-VI-C092017`): moved `\inserted{is}` inside opening quotation marks (` ``\inserted{is} in W over e''`).
   - `073` L43 (`EXTRA-VI-C092019`), `074` L15 (`EXTRA-VI-C092028`), `074` L25 (`EXTRA-VI-C092030`), `077` L28 (`EXTRA-VI-C092060`), `078` L30/39 (`EXTRA-VI-C092066`–`067`), `079` L42 (`EXTRA-VI-C092075`), `081` L45 (`EXTRA-VI-C092084`), `082` L11–12 (`EXTRA-VI-C092086`–`087`), `082` L32 (`EXTRA-VI-C092090`): recovered underlying typed text beneath handwritten/typed overtypes (notably `modelizer` corrected to `localizer` on `078` L30, `078` L39, `082` L12).
3. **Noteworthy authorial slips logged in `READING_FLAGS.tsv` (kept verbatim)**:
   - `080` L32: `for any $A$ in $C$` (intended: `for any $A$ in $(\mathrm{Cat})$`).
   - `082` L7: `$W'^{-1}M$` (missing prime on target `$M'$`).
   - `079` L33, `080` L30, `082` L16: `basic modelizer` (intended: `basic localizer`).
   - `081` L15: `$W\subset \mathrm{F}\mathrm{l}(M))$` (extra closing parenthesis).

## Open Doubts

All 7 `medium`-confidence rows and 3 genuinely unreadable struck single characters (`075` L39, `077` L32, `078` L19) are detailed in `OPEN_DECISIONS.md`.
