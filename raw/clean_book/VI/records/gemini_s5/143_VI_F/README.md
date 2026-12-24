# Task `143_VI_F` — Book VI Full-Read Verification (cote `157-3`, scans `235`–`236`, `242`–`251`)

## Summary
- **Scope:** 12 handwritten French pages of *Les Dérivateurs* (cote `157-3`, scans `235`, `236`, `242`–`251`; MS pp. `185`–`186`, `192`–`201`; `410` lines total in FR and `410` lines in EN).
- **Method:** Every full-resolution scan was sliced into 4 overlapping horizontal strips and inspected line by line against `base_pages/fr/` and `base_pages/en/`. All doubts, overwrites, cancellations, diagrams, and potential slips were re-examined on enlarged high-resolution crops (and 3x micro-crops for the densest spots). Every edit is backed by a tight JPEG closeup (`<= 680` px on its longest side) in `out/closeups/`, visually checked on QA contact sheets. Fluent English prose is preserved in `out/pages/en/` (`fr != en` on all 12 pages), with exact 1:1 line counts, `$` parity, and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (`11` pages modified in both `out/pages/fr/` and `out/pages/en/`; `1` verified clean page omitted from `out/pages/`: `157-3_scan235.tex`).
  - `EXTRA.tsv` rows: **36** (`high`: `32`, `medium`: `4`, `low`: `0`), in 1:1 bijection with `36` closeups in `out/closeups/` (longest side `<= 680` px).
  - `CHANGES_FR.tsv` rows: **36**; `CHANGES_EN.tsv` rows: **35** (`1` FR-only punctuation fidelity edit on `157-3_scan236.tex` L27 `général. On` -> `général, On` preserves fluent English punctuation).
  - `READING_FLAGS.tsv` rows: **17** (all `his slip`: `16` `sure`, `1` `likely`; preserved verbatim in `out/pages/fr/`).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:143_VI_F`).
  - Doubt marks: **28 / 32** base `\unsure` tags fully resolved, **2** refined (`157-3_scan236.tex` L6 `\unsure{par|pour}`, `157-3_scan248.tex` L39 `\unsure{satisfaisant|satisfassent}`), and **2** genuinely ambiguous tags retained unchanged (`157-3_scan250.tex` L25 `\unsure{)|,}`, `157-3_scan251.tex` L8 `\deleted{\unsure{soit|si}}`), leaving **4** remaining `\unsure` tags total in both FR and EN.
  - Illegible marks: **1 / 2** base `\illegible{checked: ...}` spans resolved to plain text (`157-3_scan251.tex` L6 `filtrante` / `filtering`), **1** base `\illegible{checked: ...}` verified and retained (`157-3_scan250.tex` L31), and **4** newly settled from unconfirmable struck/marginal base `\unsure` tags (`243` L7, `245` L21, `247` L20, `249` L29), yielding **5** settled `\illegible{checked: ...}` spans total (French-only in FR, English-only in EN, zero raw `^`/`_` outside `$...$`).

## Key Substantive Findings
1. **Inverted stratigraphy fixed (`157-3_scan249.tex` L29, `EXTRA-VI-C143027`):** `{\mathcal C\deleted{\times\mathrm{Cat}_{/S}}}` -> `{\mathcal C\inserted{\times\mathrm{Cat}_{/S}}}`. Grothendieck inserted `\times\mathrm{Cat}_{/S}` over the original thin arrow shaft and redrew the arrow bold; deleting the product contradicted the currying on L35.
2. **Word misreading fixed (`157-3_scan246.tex` L18, `EXTRA-VI-C143019`):** `est tout aussi muni` -> `est lui aussi muni` (EN: `is equally equipped` -> `is itself also equipped`).
3. **Cross-reference resolved (`157-3_scan248.tex` L39, `EXTRA-VI-C143024`):** `\unsure{(A)|de|des}` -> `(*)`, matching the margin display tag `(*)` on L11 of the same page.
4. **Illegible word resolved (`157-3_scan251.tex` L6, `EXTRA-VI-C143030`):** `\illegible{checked: filtrante possible; ...}` -> `filtrante` (EN: `filtering`), matching `filtrant` on L14.
5. **Operator & parenthesis fixes (`157-3_scan250.tex` L8 & `157-3_scan251.tex` L14):** Removed phantom 3rd closing parenthesis (`\underline{\mathrm{Hot}}_W\overtyped{(}{)})`); fixed `\xi\circ(` -> `\xi*(` and removed phantom closing parenthesis before `:` on `157-3_scan251.tex` L14.
6. **Key authorial slips preserved verbatim and logged in `READING_FLAGS.tsv`:** Missing prime in `i_{C(X)}\circ i'_X` (`247` L12), reversed arrow `C(X) \searrow X` labeled `i_X` (`247` L16), `le carré` for a 3-vertex triangle (`248` L26), unclosed outer parenthesis (`248` L23), omitted double closing parentheses before `:` (`251` L14), masculine `défini` for feminine `\mathcal C` (`248` L33), natural transformation `u` for `i` (`243` L7), punctuation slips (`236` L27, `251` L8), and 8 omitted arrowheads on morphism strokes (`236` L18/L53, `243` L11, `244` L17, `247` L20, `248` L17, `249` L7/L13).

## Output Files
- `FULL_READ.tsv` (12 rows, all `read = yes`)
- `EXTRA.tsv` (36 rows, `EXTRA-VI-C143001`..`EXTRA-VI-C143036`)
- `CHANGES_FR.tsv` (36 rows), `CHANGES_EN.tsv` (35 rows)
- `READING_FLAGS.tsv` (17 rows)
- `CHECK_EVENTS.tsv` (12 rows, `who = CODEX_LOCAL:143_VI_F`)
- `OPEN_DECISIONS.md`, `README.md`
- `pages/fr/157-3/` (11 modified `.tex` files) and `pages/en/157-3/` (11 modified `.tex` files)
- `closeups/` (36 tight JPEG closeups, all `<= 680` px on the longer side)
