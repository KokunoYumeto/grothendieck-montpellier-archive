# Task `146_VI_F` — Book VI Full-Read Verification (cote `157-3`, scans `341`, `353`–`356`; cote `157-4`, scans `7`, `9`, `11`, `22`–`25`)

## Summary
- **Scope:** 12 pages of *Les Dérivateurs* (5 pages from cote `157-3`, completing all single-read pages of `157-3`: scans `341`, `353`–`356` [MS pp. `8`, circled `17`, letterhead verso, circled `18`, letterhead verso]; and 7 pages from cote `157-4`: scans `7`, `9`, `11`, `22`–`25` [MS pp. `3`, `4`, `5`, `16`–`19`]; `361` lines total in FR and `361` lines in EN).
- **Method:** Every full-resolution scan was sliced into 4 overlapping horizontal strips and verified line by line against `base_pages/fr/` and `base_pages/en/`. All slanted marginal notes (`157-3_scan353` L26, `157-3_scan355` L8, `157-4_scan007` L38, `157-4_scan022` L28, `157-4_scan024` L26) were rotated upright on enlarged crops prior to reading, and all doubts, cancellations, overwrites, insertions, diagrams, and potential slips were re-examined on 3x–5x high-resolution micro-crops. Every edit is backed by a tight JPEG closeup (`<= 680` px on its longest side; upright-rotated for slanted marginal notes) in `out/closeups/`, visually verified on QA contact sheets. Fluent, faithful English prose is preserved in `out/pages/en/` (`fr != en` on all 12 pages), with exact 1:1 line counts, `$` parity, and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (`10` handwritten pages modified in both `out/pages/fr/` and `out/pages/en/`; `2` verified clean printed letterhead versos omitted from `out/pages/`: `157-3_scan354.tex`, `157-3_scan356.tex`).
  - Lines changed: **62** lines in FR, **62** lines in EN.
  - `EXTRA.tsv` rows: **91** (`high`: `84`, `medium`: `7`, `low`: `0`), in 1:1 bijection with **91** closeups in `out/closeups/` (max side `= 680` px).
  - `CHANGES_FR.tsv` rows: **92**; `CHANGES_EN.tsv` rows: **91** (`1` FR-only capitalization edit on `157-3_scan355.tex` L6 `catégories` -> `Catégories` preserves fluent English; `EXTRA-VI-C146090` spans `157-4_scan025.tex` L30 and L31 to relocate misplaced `\inserted{comme}`).
  - `READING_FLAGS.tsv` rows: **14** (all `his slip`: `13` `sure`, `1` `likely`; preserved verbatim in `out/pages/fr/`).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:146_VI_F`).
  - Doubt marks: **104 / 113** base `\unsure` tags fully resolved or settled; **5** retained unchanged (`007` L38, `011` L9, `022` L28 x2, `025` L27), **4** refined/consolidated (`341` L33, `355` L8 [3 base tags consolidated into 2], `023` L11), and **1** newly added for a restored bottom-edge word (`025` L35 `\unsure{comme|mais}`), yielding **10** remaining `\unsure` tags total in both FR and EN.
  - Illegible marks: **2 / 2** raw unchecked base `\illegible` spans (`157-4_scan023.tex` L13 `\illegible{3}` and `\illegible{1}`) replaced by legible text + 1 settled tail; **2 / 2** base `\illegible{checked: ...}` spans (`157-3_scan353.tex` L33) verified and retained; **13** additional unconfirmable struck/obscured base `\unsure` spans settled to `\illegible{checked: ...}`, yielding **16** settled `\illegible{checked: ...}` spans total (pure French in FR, pure English in EN, zero raw `^`/`_` outside `$...$`).

## Key Substantive Findings
1. **Deleted paragraph rescued (`157-4_scan023.tex` L10–L13, `EXTRA-VI-C146064`–`C146067`):** Base garbled the struck paragraph as `\unsure{barrer|remplacer} nos parties ... \unsure{Nous} \unsure{pouvons supposer|peut suffire} ... \unsure{Dans le} \illegible{3} de \unsure{la conclusion} \illegible{1}, \unsure{point}`. High-resolution inspection recovers `\deleted{les} remplacer $TC_0,C_0$ par leurs`, `\unsure{Mais|Alors}`, `perd seulement qu'elles soient petites. Par le`, and `\inserted{par le th.~1, les couples} th.~1, \illegible{checked: 1--2 mots biffés}`.
2. **Garbled mathematical condition restored (`157-4_scan007.tex` L42, `EXTRA-VI-C146041`):** `est exigé \unsure{seult} si but/\unsure{src|se|seul} (de $f$) est final,` -> `est exigé seult si $\mathrm{but}(f)\simeq e$ (objet final),` (EN: `is required only if $\mathrm{target}(f)\simeq e$ (final object),`).
3. **False deletions from double-`t` crossbars and bold strokes corrected:**
   - `157-3_scan355.tex` L6 (`EXTRA-VI-C146025`): `\deleted{tout} au moins` -> `tout au moins` (EN: `at the very least`).
   - `157-4_scan009.tex` L5 (`EXTRA-VI-C146048`): `dans \deleted{\unsure{les}} \unsure{sa|se} force` -> `dans toute sa force` (EN: `in all its strength`).
   - `157-4_scan007.tex` L23 & L33 (`EXTRA-VI-C146034`, `C146037`): `\deleted{en} $pi$` -> `en $pi$`; `et \deleted{\unsure{on}} n'exige pas` -> `et on n'exige pas`.
   - `157-3_scan341.tex` L6 (`EXTRA-VI-C146006`): `\deleted{\unsure{Je|J'en}} \unsure{sens|sais}` -> `\overtyped{On}{Je} sai\overtyped{t}{s}` (EN: `\overtyped{One}{I} \overtyped{knows}{know}`).
4. **Equation label, typo, and caret-placement fixes:**
   - `157-4_scan022.tex` L22 & L34 (`EXTRA-VI-C146057`, `C146062`): `\text{les}` -> `\text{(*)}` matching the reference `(*)` on L34; L30 (`C146061`): typo `$TF=,C_*$` -> `$TF=C_*$`.
   - `157-4_scan024.tex` L27 (`EXTRA-VI-C146076`): `\unsure{--} \unsure{renforcé|remplacé} $F$` -> `on a remplacé $F$` (EN: `we have replaced $F$`).
   - `157-4_scan025.tex` L12 (`EXTRA-VI-C146082`): `\unsure{cela on|cela car} on a` -> `\overtyped{Cela}{Comme} on a` (EN: `\overtyped{This}{Since} we have`).
   - `157-4_scan025.tex` L30–L31 (`EXTRA-VI-C146090`): relocated `\inserted{comme}` (EN: `\inserted{as}`) from L31 to its actual caret target on L30 between `impliquent,` and `$(\mathrm{Cof}_W)_*\subset(W^{\mathrm{univ}})_*$`.
5. **Key authorial slips preserved verbatim and logged in `READING_FLAGS.tsv` (14 total):** `admissibles` for `accessibles` (`025` L17), `\beta'_0` for `\beta_0` (`341` L10), `\bar\beta_{\unsure{1|2}}` for `\bar\gamma_1` (`341` L33), duplicated `de` in `\inserted{str. de} de Quillen` (`007` L35), uncancelled false start `où on n'ait` and omitted `avec` before `$p\in C_*$` (`007` L38), uncoordinated infinitive `pas ... exiger $p\in TF$` (`009` L5), omitted outer closing parenthesis (`355` L6), unmatched closing parenthesis (`024` L27), and 5 omitted arrowheads (`341` L6, `353` L27, `007` L13, `007` L23, `011` L15).

## Output Files
- `FULL_READ.tsv` (12 rows, all `read = yes`)
- `EXTRA.tsv` (91 rows, `EXTRA-VI-C146001`..`EXTRA-VI-C146091`)
- `CHANGES_FR.tsv` (92 rows), `CHANGES_EN.tsv` (91 rows)
- `READING_FLAGS.tsv` (14 rows)
- `CHECK_EVENTS.tsv` (12 rows, `who = CODEX_LOCAL:146_VI_F`)
- `OPEN_DECISIONS.md`, `README.md`
- `pages/fr/157-3/` (3 modified `.tex` files) and `pages/fr/157-4/` (7 modified `.tex` files)
- `pages/en/157-3/` (3 modified `.tex` files) and `pages/en/157-4/` (7 modified `.tex` files)
- `closeups/` (91 tight JPEG closeups, all `<= 680` px on the longer side)
