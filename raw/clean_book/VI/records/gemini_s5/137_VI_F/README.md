# Task 137_VI_F — Book VI Full-Read Verification (cote 157-2, scans 384–387, 403–407, 418–420)

## Summary
- **Scope:** 12 handwritten French manuscript pages from *Les Dérivateurs* (cote `157-2`: scans `384–387`, `403–407`, `418–420`; MS pp. `123–126`, `142–146`, `157–159`; archive sheets `383–386`, `402–406`, `417–419`; `421` lines total).
- **Method:** Each full-resolution Montpellier scan (`~1680 x 2360` px) was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/157-2/` (diplomatic French) and `base_pages/en/157-2/` (English translation). Every base `\unsure` tag, cancellation, overwrite, false deletion, shorthand sign, arrow/symbol discrepancy, punctuation difference, and slanted marginal note (rotated upright before inspection) was verified on a tight JPEG closeup (`<= 680` px on its longest side) saved to `out/closeups/`. Every English-affecting scan-verified edit was propagated faithfully into `out/pages/en/157-2/` without altering existing English prose on unchanged lines and preserving exact 1:1 line counts, `$` parity, and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/157-2/` and `out/pages/en/157-2/`, `68` modified lines in FR and `68` modified lines in EN).
  - `EXTRA.tsv` rows: **94** (`high`: `80`, `medium`: `14`, `low`: `0`), backed 1:1 by **94** closeups in `out/closeups/EXTRA-VI-C137001.jpg`–`EXTRA-VI-C137094.jpg` (max longest side `680` px).
  - `CHANGES_FR.tsv` rows: **94**; `CHANGES_EN.tsv` rows: **90** (`4` FR-only edits leave the corresponding English prose unchanged).
  - `READING_FLAGS.tsv` rows: **33** (all `his slip`: `31` `sure`, `2` `likely`; preserved verbatim in the diplomatic French transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:137_VI_F`).
  - Doubt marks: **66 / 66** base `\unsure` tags resolved (`0` remaining `\unsure` tags in both FR and EN); **17** settled `\illegible{checked: ...}` items in `pages/fr/` and **16** in `pages/en/` (zero language leaks, zero raw `^`/`_` outside math mode).

## Verification
- Passed `check_bookVI_return.py` with exit code `0` and `problems: 0`.
- Independently verified exact 1:1 line counts, `$` parity, brace balance, zero stray over-macro usage, valid `\inserted[...]` optional arguments (`[below]` only), zero Unicode math symbols, zero private/local paths or identifiers across all files in `out/`, 1:1 closeup bijection (`<= 680` px), and preserved fluent English prose across all 12 `out/pages/en/157-2/` files.
