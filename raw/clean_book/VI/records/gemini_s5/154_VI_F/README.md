# Task 154_VI_F — Book VI Full-Read Verification (cote 157-4, scans 369, 371–381)

## Summary
- **Scope:** 12 handwritten French manuscript pages from *Les Dérivateurs* (cote `157-4`: scans `369`, `371–381`; MS pp. `93`, `95–105`; archive sheets `368`, `370–380`; `167` lines total).
- **Method:** Each full-resolution Montpellier scan (`~1683 x 2358` px) was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/157-4/` (diplomatic French) and `base_pages/en/157-4/` (English translation). Every base `\unsure` tag, raw `\illegible{N}` tag, cancellation, overwrite, false deletion, interlinear insertion, punctuation discrepancy, and slanted marginal note (rotated upright before inspection) was verified on a tight JPEG closeup (`<= 680` px on its longest side) saved to `out/closeups/`. Every scan-verified edit was propagated faithfully into `out/pages/en/157-4/` without altering existing English prose on unchanged lines and preserving exact 1:1 line counts, `$` parity, and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/157-4/` and `out/pages/en/157-4/`, `33` modified lines in FR and `33` modified lines in EN).
  - `EXTRA.tsv` rows: **74** (`high`: `65`, `medium`: `9`, `low`: `0`), backed 1:1 by **74** closeups in `out/closeups/EXTRA-VI-C154001.jpg`–`EXTRA-VI-C154074.jpg` (max longest side `680` px).
  - `CHANGES_FR.tsv` rows: **74**; `CHANGES_EN.tsv` rows: **74**.
  - `READING_FLAGS.tsv` rows: **16** (all `his slip`: `15` `sure`, `1` `likely`; preserved verbatim in the diplomatic French transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:154_VI_F`).
  - Doubt marks: **69 / 70** base `\unsure` tags resolved or converted to settled `\illegible{checked: ...}`, with **1** remaining genuinely ambiguous `\unsure{\circlearrowleft|\mathrm{G}}` tag on `157-4_scan379.tex` L14 (replacing false base `\unsure{(6)|6}`, documented in `OPEN_DECISIONS.md`); all **3 / 3** raw base `\illegible{N}` tags converted; **7** settled `\illegible{checked: ...}` items in `pages/fr/` and **7** in `pages/en/` (zero language leaks, zero raw `^`/`_` outside math mode).

## Verification
- Passed `check_bookVI_return.py` with exit code `0` and `problems: 0`.
- Independently verified exact 1:1 line counts, `$` parity, brace balance, zero `\over{}` usage, valid `\inserted[...]` optional arguments (`[below]` only), zero Unicode math symbols, zero private/local paths or identifiers across all files in `out/`, 1:1 closeup bijection (`<= 680` px), visual framing of all 74 closeups, and preserved fluent English prose across all 12 `out/pages/en/157-4/` files.
