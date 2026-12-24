# Packet `052_IV_F` — Full-Read Visual Verification Return

## Scope and Method

- **Packet**: `052_IV_F` (Book IV, cote `70`, 12 pages: scans `24, 25, 26, 27, 29, 30, 31, 32, 33, 34, 35, 36`; 634 FR lines total).
- **Method**: Every page was read line by line against full-resolution overlapping horizontal scan strips (3–5 strips per page) visually inspected directly, with zero OCR. Every reported discrepancy against ink has a tight enlarged JPEG closeup (`<= 700` px on longer side) in `closeups/` that was visually verified before finalization.
- **Unchecked items**: 0 pages unchecked; all 12 pages read in full.

## Summary Counts

| Metric | Count |
| --- | ---: |
| Pages in `ITEMS.tsv` read | 12 |
| FR lines audited | 634 |
| Modified FR pages written (`pages/fr/70/`) | 11 |
| Modified EN pages written (`pages/en/70/`) | 11 |
| Unchanged pages omitted from `pages/` | 1 (`70_scan027.tex`) |
| FR lines modified / EN lines modified | 58 / 58 |
| `EXTRA` corrections (`EXTRA-IV-C052001`–`EXTRA-IV-C052060`) | 60 |
| Confidence breakdown (`high` / `medium` / `low`) | 55 / 5 / 0 |
| Closeups in `closeups/` | 60 |
| `READING_FLAGS` (all `his slip`: 13 `sure`, 3 `likely`) | 16 |
| `CHECK_EVENTS` rows | 12 |

Medium-confidence `EXTRA` items (5): `EXTRA-IV-C052016`, `EXTRA-IV-C052028`, `EXTRA-IV-C052031`, `EXTRA-IV-C052038`, `EXTRA-IV-C052052`.

## Per-Page Breakdown

| Cote | Scan | Page | FR lines | Changed lines | `EXTRA` IDs | `EXTRA` count | `READING_FLAGS` lines |
| ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 70 | 24 | `70_scan024.tex` | 58 | 8 | `EXTRA-IV-C052001`–`009` | 9 | `48` |
| 70 | 25 | `70_scan025.tex` | 24 | 2 | `EXTRA-IV-C052010`–`011` | 2 | — |
| 70 | 26 | `70_scan026.tex` | 56 | 4 | `EXTRA-IV-C052012`–`016` | 5 | `5; 11` |
| 70 | 27 | `70_scan027.tex` | 34 | 0 | `0` | 0 | — |
| 70 | 29 | `70_scan029.tex` | 11 | 1 | `EXTRA-IV-C052017` | 1 | — |
| 70 | 30 | `70_scan030.tex` | 68 | 5 | `EXTRA-IV-C052018`–`022` | 5 | `15; 63` |
| 70 | 31 | `70_scan031.tex` | 58 | 6 | `EXTRA-IV-C052023`–`028` | 6 | `57` |
| 70 | 32 | `70_scan032.tex` | 63 | 6 | `EXTRA-IV-C052029`–`034` | 6 | `4; 15; 17; 54` |
| 70 | 33 | `70_scan033.tex` | 58 | 6 | `EXTRA-IV-C052035`–`040` | 6 | `11; 34` |
| 70 | 34 | `70_scan034.tex` | 53 | 5 | `EXTRA-IV-C052041`–`045` | 5 | `9; 14` |
| 70 | 35 | `70_scan035.tex` | 83 | 6 | `EXTRA-IV-C052046`–`051` | 6 | — |
| 70 | 36 | `70_scan036.tex` | 68 | 9 | `EXTRA-IV-C052052`–`060` | 9 | `15; 64` |

## Principal Findings

- **Parameter symbol correction (`70_scan024.tex` L9–L10)**: `$\nu_0, \nu_1$` were misread for `$\eta_0, \eta_1$` (confirmed by descending tails on scan 24 and matching `$\eta_0, \eta_1$` notation on scans 35–36).
- **Misread vector-form symbol (`70_scan026.tex` L44–L45)**: `$h_i$` is cursive `$l_i$` on both lines.
- **Misattached insertion (`70_scan030.tex` L43 & L46)**: `\inserted{\uline{pour $\unsure{5|i}$, $0\leq i\leq n+1$}}` is actually the insertion `sur $i$, $0\leq i\leq n+1$,` hooked directly between `Par induction` and `on va prouver` on L46 (removing the spurious `\unsure{(...}`).
- **Summation bounds and index `$k$` (`70_scan030` L54/63/66; `70_scan031` L39/48/56)**: corrected mixed `$h$`/`$k$` indices to cursive `$k$` and lower limits `$0\leq$` on `70_scan031` L48/56 to `$1\leq$`.
- **Lexical and matrix-entry corrections**: `plus explicitement` $\to$ `plus extensivement` (`70_scan032` L4); `\deleted{\unsure{Commutation}}` $\to$ `\deleted{Conditions}` (`70_scan032` L27); live diagonal `$v_{i,i+2}$` entries restored in matrix `(16)` (`70_scan033` L14–L15); live `sont` restored (`70_scan033` L51).
- **Negation restored in reading mode (`70_scan036.tex` L68)**: `\unsure{\deleted{non}|$\ne$} identité` (which lost the negation in reading mode) corrected to `\overtyped{\unsure{non}}{$\ne$} identité`.
- **Eleven handwritten overwrites** recorded with `\overtyped{old}{new}`, and **five unreadable cancellations** recorded with `\illegible{checked: ...}` in French (FR) and English (EN).

## Deliverables in `out/`

- `FULL_READ.tsv`
- `EXTRA.tsv`
- `CHANGES_FR.tsv`
- `CHANGES_EN.tsv`
- `READING_FLAGS.tsv`
- `CHECK_EVENTS.tsv`
- `OPEN_DECISIONS.md`
- `README.md`
- `closeups/EXTRA-IV-C052001.jpg` .. `closeups/EXTRA-IV-C052060.jpg`
- `pages/fr/70/` and `pages/en/70/` (11 modified `.tex` files each)
