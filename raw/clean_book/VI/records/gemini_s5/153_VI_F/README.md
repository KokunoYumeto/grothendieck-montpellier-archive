# Task 153_VI_F — Book VI Full-Read Verification (cote 157-4, scans 342–343, 359–368)

## Summary
- **Scope:** 12 handwritten French manuscript pages from *Les Dérivateurs* (cote `157-4`: scans `342–343`, `359–368`; MS pp. `66–67`, `83–92`; archive sheets `341–342`, `358–367`; `170` lines total).
- **Method:** Each full-resolution Montpellier scan (`~1683 x 2358` px) was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/157-4/` (diplomatic French) and `base_pages/en/157-4/` (English translation). Every base `\unsure` tag, cancellation, overwrite, false deletion, shorthand sign, insertion caret, arrow/punctuation discrepancy, and slanted marginal note (rotated upright before inspection) was verified on an enlarged crop and backed by a tight JPEG closeup (`<= 680` px on its longest side) saved to `out/closeups/`. Every English-affecting scan-verified edit was propagated faithfully into `out/pages/en/157-4/` without altering existing English prose on unchanged lines and preserving exact 1:1 line counts, `$` parity, and brace balance.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/157-4/` and `out/pages/en/157-4/`, `28` modified lines in FR and `28` modified lines in EN).
  - `EXTRA.tsv` rows: **70** (`high`: `59`, `medium`: `11`, `low`: `0`), backed 1:1 by **70** closeups in `out/closeups/EXTRA-VI-C153001.jpg`–`EXTRA-VI-C153070.jpg` (max longest side `680` px).
  - `CHANGES_FR.tsv` rows: **70**; `CHANGES_EN.tsv` rows: **68** (`2` FR-only edits leave the corresponding English prose unchanged).
  - `READING_FLAGS.tsv` rows: **13** (all `his slip`: `12` `sure`, `1` `likely`; preserved verbatim in the diplomatic French transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:153_VI_F`).
  - Doubt marks: **64 / 67** base FR `\unsure` tags resolved or converted to settled `\illegible{checked: ...}` (**3** genuinely ambiguous `\unsure{a|b}` remaining in FR; **2** in EN, documented in `OPEN_DECISIONS.md`); **13** settled `\illegible{checked: ...}` items in `pages/fr/` and **13** in `pages/en/` (zero language leaks, zero raw `^`/`_` outside math mode).

## Verification
- Passed `check_bookVI_return.py` with exit code `0` and `problems: 0`.
- Independently verified exact 1:1 line counts, `$` parity per line vs. base, brace balance, zero `\over{}` macro usage, valid `\inserted[...]` optional arguments, zero Unicode math symbols, zero private/local paths or identifiers across all files in `out/`, 1:1 closeup bijection (`<= 680` px) with visual contact-sheet QC of all 70 closeups, zero language leaks in `\illegible{checked: ...}`, and preserved fluent English prose across all 12 `out/pages/en/157-4/` files.
