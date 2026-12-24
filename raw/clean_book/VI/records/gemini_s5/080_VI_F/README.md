# Task 080_VI_F — Line-by-Line Scan Verification (Book VI, Cote 134-3)

## Scope and Totals

- **Pages read:** 12 pages of cote `134-3` (*Pursuing Stacks*, typescript pages 7–8 and 12–21), totaling 570 FR lines and 570 EN lines.
- **Modified pages:** 12 FR pages (`out/pages/fr/134-3/`) and 12 EN pages (`out/pages/en/134-3/`), 125 lines changed in FR and 125 lines changed in EN (exact 1:1 line count and brace balance preserved on every page).
- **EXTRA rows:** 140 (`EXTRA-VI-C080001` through `EXTRA-VI-C080140`): 137 `high`, 3 `medium` (`EXTRA-VI-C080004`, `EXTRA-VI-C080077`, `EXTRA-VI-C080089`), 0 `low`.
- **Closeups:** 140 tight enlarged JPEG closeups (`out/closeups/EXTRA-VI-C080001.jpg` through `EXTRA-VI-C080140.jpg`), each `<= 700` px on its longer side and visually verified.
- **Changes logs:** 140 rows in `CHANGES_FR.tsv`, 140 rows in `CHANGES_EN.tsv`.
- **Reading flags:** 37 rows in `READING_FLAGS.tsv` (all `how_sure=sure`, `slip_or_misreading=his slip`), including 1 mathematical slip (`134-3_scan009.tex` L25: `left derived functors` of $\varprojlim_{C}$ for cohomology invariants) and 36 plain-ink spelling/contraction slips preserved verbatim.
- **Check events:** 12 rows in `CHECK_EVENTS.tsv` (one per page, `who=CODEX_LOCAL:080_VI_F`).

## Page-by-Page Summary

| Cote | Scan | MS p. | Lines | Lines Changed (FR/EN) | EXTRA Rows | EXTRA IDs | Flags |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 134-3 | 8 | 7 | 49 | 15 / 15 | 15 | `EXTRA-VI-C080001`–`015` | 1 |
| 134-3 | 9 | 8 | 47 | 7 / 7 | 10 | `EXTRA-VI-C080016`–`025` | 3 |
| 134-3 | 13 | 12 | 47 | 12 / 12 | 14 | `EXTRA-VI-C080026`–`039` | 6 |
| 134-3 | 14 | 13 | 47 | 9 / 9 | 9 | `EXTRA-VI-C080040`–`048` | 5 |
| 134-3 | 15 | 14 | 52 | 12 / 12 | 13 | `EXTRA-VI-C080049`–`061` | 5 |
| 134-3 | 16 | 15 | 46 | 9 / 9 | 9 | `EXTRA-VI-C080062`–`070` | 0 |
| 134-3 | 17 | 16 | 47 | 11 / 11 | 12 | `EXTRA-VI-C080071`–`082` | 2 |
| 134-3 | 18 | 17 | 46 | 15 / 15 | 16 | `EXTRA-VI-C080083`–`098` | 1 |
| 134-3 | 19 | 18 | 47 | 11 / 11 | 13 | `EXTRA-VI-C080099`–`111` | 4 |
| 134-3 | 20 | 19 | 50 | 6 / 6 | 7 | `EXTRA-VI-C080112`–`118` | 4 |
| 134-3 | 21 | 20 | 46 | 9 / 9 | 10 | `EXTRA-VI-C080119`–`128` | 2 |
| 134-3 | 22 | 21 | 46 | 9 / 9 | 12 | `EXTRA-VI-C080129`–`140` | 4 |
| **Total** | **12** | | **570** | **125 / 125** | **140** | **`EXTRA-VI-C080001`–`140`** | **37** |

## Method

Every page in `ITEMS.tsv` was inspected visually on its full scan and across four overlapping full-resolution horizontal strips cut with Pillow, checking every word, punctuation mark, formula, cancellation, insertion, overtype, and marginal note against the live Edition 8 baseline (no OCR or text-recognition tools were used). Every discrepancy was re-verified on an enlarged tight closeup (`<= 700` px on its longer side, rotated upright where needed for vertical margin notes) saved under `out/closeups/`.

## Notable Corrections

- Removed a spurious visible TikZ arrow label `"\text{(hand)}"'` on `134-3_scan015.tex` L23 (`EXTRA-VI-C080054`).
- Restored the dropped closing vertical bar in $|K| \simeq |\text{Nerve } K|$ on `134-3_scan018.tex` L30 (`EXTRA-VI-C080090`).
- Corrected misread order relation `$y \handwritten{\subseteq} x$` to `$y \handwritten{\leqslant} x$` on `134-3_scan019.tex` L10 (`EXTRA-VI-C080100`).
- Corrected misread/missing footnote marks (`(!9)` on `scan009` L13, `\deleted{(10)}` on `scan009` L40, `(\textsuperscript{14})` on `scan015` L19, `(15!)` on `scan015` L40, and removed spurious asterisks under `(15)` and `(16)` on `scan016` L14 and L38).
- Resolved `\unsure{of|or}` on `134-3_scan022.tex` L17 to `o\overtyped{f}{r}` (`EXTRA-VI-C080132`), matching both the superimposed `r` shoulder over `f` and the intended reading `or`.
- Deciphered cancelled text previously marked `\illegible{1}` or `xxxx` (`NN(K) \handwritten{\longrightarrow}`, `forma`, `p. 6-7`, `n-st`, `c\overtyped{losed}{\handwritten{ompact}}`, `again`, `arises`, `n equi`, `form`, `union`) and corrected vertical cancellation squiggles and cancelled closing quotes previously misread as `\unsure{§}`, `\unsure{S}`, and `*`.
- Resolved rotated left-margin `\S 24` doubts (`scan008` L42, `scan015` L36) and date `\overtyped{6}{7}.3.` (`scan022` L32).
- Removed spurious trailing commas and outer round brackets misread from curved insertion strokes (`scan009` L33/L40, `scan013` L37, `scan015` L40, `scan018` L46).
