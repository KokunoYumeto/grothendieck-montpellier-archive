# Task 142_VI_F — Book VI Full-Read Verification (cote 157-3, scans 199–201, 205, 212–216, 232–234)

## Summary
- **Scope:** 12 handwritten French manuscript pages from *Les Dérivateurs* (cote `157-3`: scans `199–201`, `205`, `212–216`, `232–234`; MS pp. `148–150`, `154`, `161–165`, `182–184`; `309` lines total; `fr != en` on all 12 pages).
- **Method:** Each full-resolution Montpellier scan (`~1680 x 2360` px) was sliced into 4 overlapping horizontal strips and read line by line against `base_pages/fr/157-3/` (diplomatic French) and `base_pages/en/157-3/` (English translation). Every base `\unsure` tag, cancellation, overwrite, insertion, arrow/diagram detail, punctuation difference, and slanted marginal note (rotated upright) was visually verified on enlarged closeups, and each applied change is backed by a tight JPEG closeup (`<= 680` px on its longest side) in `out/closeups/`.
- **Totals:**
  - Pages read: **12 / 12** (all 12 pages modified in both `out/pages/fr/157-3/` and `out/pages/en/157-3/`; `55` modified lines in FR, `53` modified lines in EN).
  - `EXTRA.tsv` rows: **76** (`high`: `63`, `medium`: `13`, `low`: `0`).
  - `CHANGES_FR.tsv` rows: **76**; `CHANGES_EN.tsv` rows: **74** (`2` French-only diplomatic edits have no corresponding English prose change: `EXTRA-VI-C142009` on `scan200` L5 and `EXTRA-VI-C142026` on `scan205` L6).
  - `READING_FLAGS.tsv` rows: **10** (all `his slip`: `9` `sure`, `1` `likely`, preserved verbatim in `out/pages/fr/157-3/`).
  - Base `\unsure` tags: **54** $\to$ **3** remaining in FR (`3` in EN): `scan212` L6 (`\unsure{pui|puis}`), `scan215` L4 (`\unsure{Ca|G}`), and `scan216` L15 (`\unsure{,|.}`).
  - Settled `\illegible{checked: ...}` spans: **6** in FR (French descriptions) and **6** in EN (matching English descriptions), zero raw `^`/`_` outside `$...$`.
  - Closeups: **76** files (`EXTRA-VI-C142001.jpg`..`EXTRA-VI-C142076.jpg`), 1:1 bijection with `EXTRA.tsv`, all `<= 680` px on longest side.
