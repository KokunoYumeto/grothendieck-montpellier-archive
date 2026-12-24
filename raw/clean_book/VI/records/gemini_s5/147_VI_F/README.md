# Task 147_VI_F — Book VI Full-Read Verification (cote 157-4, scans 026, 072–082)

## Summary
- **Scope:** 12 handwritten French manuscript pages from *Les Dérivateurs* (cote `157-4`: scans `026`, `072–082`; MS pp. `20`, `65–75`; archive sheets `25`, `71–81`; `266` lines total).
- **Method:** Each full-resolution Montpellier scan (`~1681 x 2360` px) was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/157-4/` (diplomatic French) and `base_pages/en/157-4/` (English translation). Every base `\unsure`/`\illegible` tag, cancellation, overwrite, false deletion, symbol/arrow discrepancy, punctuation difference, and slanted marginal note (rotated upright before inspection) was verified on enlarged closeups, with a tight JPEG closeup (`<= 680` px on its longest side) saved to `out/closeups/` for every `EXTRA` row. Every English-affecting scan-verified edit was propagated faithfully into `out/pages/en/157-4/` without altering existing English prose on unchanged lines and preserving exact 1:1 line counts, `$` parity, and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/157-4/` and `out/pages/en/157-4/`, `56` modified lines in FR and `55` modified lines in EN).
  - `EXTRA.tsv` rows: **95** (`high`: `72`, `medium`: `23`, `low`: `0`), backed 1:1 by **95** closeups in `out/closeups/EXTRA-VI-C147001.jpg`–`EXTRA-VI-C147095.jpg` (max longest side `<= 680` px).
  - `CHANGES_FR.tsv` rows: **95**; `CHANGES_EN.tsv` rows: **90** (`5` FR-only edits leave the corresponding English prose unchanged).
  - `READING_FLAGS.tsv` rows: **30** (all `his slip`, all `sure`; preserved verbatim in the diplomatic French transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:147_VI_F`).
  - Doubt marks: **61 / 63** base `\unsure`/`\illegible` tags resolved or settled into `\illegible{checked: ...}`; **2** narrowed genuine ink ambiguities retained (`scan077` L11 `comme \unsure{supposé|on sait}` and `scan079` L16 `\unsure{tâché|trouvé}`); **20** settled `\illegible{checked: ...}` items in `pages/fr/` and **20** in `pages/en/` (zero language leaks, zero raw `^`/`_` outside math mode).

## Verification
- Passed `check_bookVI_return.py` with exit code `0` and `problems: 0`.
- Independently verified exact 1:1 line counts, `$` parity, brace balance, zero `\over{}` usage, valid `\inserted[...]` optional arguments, zero Unicode math symbols, zero private/local paths or identifiers across all files in `out/`, 1:1 closeup bijection (`<= 680` px), and preserved fluent English prose across all 12 `out/pages/en/157-4/` files.
