# Task 145_VI_F — Book VI Full-Read Verification (cote 157-3, scans 304–306, 317–321, 333, 335, 337, 339)

## Summary
- **Scope:** 12 handwritten French manuscript pages from *Les Dérivateurs* (cote `157-3`: scans `304–306`, `317–321`, `333`, `335`, `337`, `339`; MS pp. `254–256`, `267–271`, annex pp. `4–7`; archive sheets `304–306`, `317–321`, `333`, `335`, `337`, `339`; `409` lines total).
- **Method:** Each full-resolution Montpellier scan (`~1680 x 2365` px) was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/157-3/` (diplomatic French) and `base_pages/en/157-3/` (English translation). Slanted marginal notes on `scan335` and `scan339` were rotated upright before inspection. Every base `\unsure` and `\illegible` tag, cancellation, overwrite, false deletion, arrow/symbol discrepancy, diagram label, and substantive prose misreading was checked on a tight JPEG closeup (`<= 680` px on its longest side) saved to `out/closeups/`. Every English-affecting scan-verified edit was propagated faithfully into `out/pages/en/157-3/` without altering unchanged English lines and preserving exact 1:1 line counts, `$` parity, and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/157-3/` and `out/pages/en/157-3/`, `53` modified lines in FR and `53` modified lines in EN).
  - `EXTRA.tsv` rows: **86** (`high`: `65`, `medium`: `21`, `low`: `0`), backed 1:1 by **86** closeups in `out/closeups/EXTRA-VI-C145001.jpg`–`EXTRA-VI-C145086.jpg` (max longest side `680` px).
  - `CHANGES_FR.tsv` rows: **86**; `CHANGES_EN.tsv` rows: **85** (`1` FR-only edit leaves the corresponding invariable English prose unchanged: `EXTRA-VI-C145040` `scan319` L16 singular `W-asphérique,`).
  - `READING_FLAGS.tsv` rows: **32** (all `his slip`: `28` `sure`, `4` `likely`; preserved verbatim in the diplomatic French transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:145_VI_F`).
  - Doubt marks: **79 / 79** base `\unsure` tags and **3 / 3** base `\illegible` tags resolved (`0` remaining `\unsure` tags in both FR and EN); **18** settled `\illegible{checked: ...}` items in `pages/fr/` and **17** in `pages/en/` (zero language leaks, zero raw `^`/`_` outside math mode).

## Verification
- Passed `check_bookVI_return.py` with exit code `0` and `problems: 0`.
- Independently verified exact 1:1 line counts, `$` parity, brace balance, zero stray over-macro usage, valid `\inserted[...]` optional arguments, zero Unicode math symbols, zero private/local paths or identifiers across all files in `out/`, 1:1 closeup bijection (`<= 680` px), visual contact-sheet inspection of all 86 closeups, and preserved fluent English prose across all 12 `out/pages/en/157-3/` files.
