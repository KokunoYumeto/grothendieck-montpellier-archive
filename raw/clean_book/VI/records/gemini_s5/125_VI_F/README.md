# Task 125_VI_F — Book VI Full-Read Verification (cotes 134-7/113 and 134-8/2, 6–15)

## Summary
- **Scope:** 12 pages spanning two archive cotes (**507 lines** total):
  - `134-7`: `134-7_scan113.tex` (scan `113`, MS p. `554`, folio `112`).
  - `134-8`: `134-8_scan002.tex` (scan `2`, MS p. `555`, folio `1`, redacted archive page) and `134-8_scan006.tex`–`134-8_scan015.tex` (scans `6`–`15`, MS pp. `559`–`568`, folios `5`–`14`).
- **Method:** Each full-resolution Montpellier scan was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/` and `base_pages/en/` across both cotes. Every candidate discrepancy, `\unsure` tag, `\illegible` span, cancellation, overtype, underline boundary, and insertion was verified on an enlarged tight closeup (`<= 680` px on its longer side) saved to `out/closeups/`, and all 133 generated closeups were visually audited via contact sheets.
- **Totals:**
  - Pages read: **12 / 12** (`11` pages modified identically in line count in both `out/pages/fr/{134-7,134-8}/` and `out/pages/en/{134-7,134-8}/`; redacted leaf `134-8_scan002.tex` verified unchanged and not copied to `out/pages/`).
  - `EXTRA.tsv` rows: **133** (`high`: 126, `medium`: 7, `low`: 0).
  - `CHANGES_FR.tsv` rows: **133**; `CHANGES_EN.tsv` rows: **133**.
  - `READING_FLAGS.tsv` rows: **36** (all `his slip`, preserved verbatim in the diplomatic transcription).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:125_VI_F`).
  - Doubt marks resolved: **38 / 38** base `\unsure` resolved (`0` remaining); **5 / 7** base `\illegible` decoded (`17` total settled `\illegible{checked: ...}` spans across `16` `EXTRA` rows, French in `pages/fr/` and English in `pages/en/`).

## Per-Page Breakdown

| Cote | Page | Scan | MS p. | Folio | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---|---:|---:|---:|---:|---|---|
| `134-7` | `134-7_scan113.tex` | 113 | 554 | 112 | 50 | 15 (`EXTRA-VI-C125001`..`EXTRA-VI-C125015`) | 6 (L8, L9, L19, L24, L28, L41) |
| `134-8` | `134-8_scan002.tex` | 2 | 555 | 1 | 12 | 0 (unchanged redacted leaf) | 0 (none) |
| `134-8` | `134-8_scan006.tex` | 6 | 559 | 5 | 45 | 15 (`EXTRA-VI-C125016`..`EXTRA-VI-C125030`) | 2 (L7, L27) |
| `134-8` | `134-8_scan007.tex` | 7 | 560 | 6 | 47 | 13 (`EXTRA-VI-C125031`..`EXTRA-VI-C125043`) | 2 (L18, L38) |
| `134-8` | `134-8_scan008.tex` | 8 | 561 | 7 | 42 | 10 (`EXTRA-VI-C125044`..`EXTRA-VI-C125053`) | 3 (L30, L30, L37) |
| `134-8` | `134-8_scan009.tex` | 9 | 562 | 8 | 41 | 15 (`EXTRA-VI-C125054`..`EXTRA-VI-C125068`) | 0 (none) |
| `134-8` | `134-8_scan010.tex` | 10 | 563 | 9 | 49 | 6 (`EXTRA-VI-C125069`..`EXTRA-VI-C125074`) | 1 (L17) |
| `134-8` | `134-8_scan011.tex` | 11 | 564 | 10 | 36 | 9 (`EXTRA-VI-C125075`..`EXTRA-VI-C125083`) | 2 (L8, L23) |
| `134-8` | `134-8_scan012.tex` | 12 | 565 | 11 | 45 | 7 (`EXTRA-VI-C125084`..`EXTRA-VI-C125090`) | 5 (L19, L28, L30, L37, L44) |
| `134-8` | `134-8_scan013.tex` | 13 | 566 | 12 | 47 | 12 (`EXTRA-VI-C125091`..`EXTRA-VI-C125102`) | 3 (L8, L9, L15) |
| `134-8` | `134-8_scan014.tex` | 14 | 567 | 13 | 46 | 18 (`EXTRA-VI-C125103`..`EXTRA-VI-C125120`) | 7 (L19, L31, L38, L39, L40, L41, L44) |
| `134-8` | `134-8_scan015.tex` | 15 | 568 | 14 | 47 | 13 (`EXTRA-VI-C125121`..`EXTRA-VI-C125133`) | 5 (L15, L20, L21, L29, L31) |

## Codicological Note
- `134-7_scan113.tex` (MS p. `554`, folio `112`) is the closing typed leaf of cote `134-7`, concluding the discussion of total homotopy/co-homotopy and wrong-quadrant mixed semisimplicial/cosemisimplicial models.
- `134-8_scan002.tex` (MS p. `555`, dated `22.10.`, folio `1`) opens cote `134-8` with its body masked by a Montpellier archive white redaction box; scans `3`–`5` (MS pp. `556`–`558`) lie outside this packet.
- `134-8_scan006.tex`–`134-8_scan011.tex` (MS pp. `559`–`564`, folios `5`–`10`) run continuously across every page join: p. `560` L42 opens section `135.` on the abelianization story and functoriality of `LH.(A,F)` and `Lf_!^{ab}`, concluding on p. `564` with Grothendieck's reflection on his psychological "block" around homology vs cohomology.
- `134-8_scan012.tex` (MS p. `565`, dated `27.10.`, folio `11`) continues with retrospective comments on the earlier abelianization notes, running seamlessly through `134-8_scan015.tex` (MS p. `568`, folio `14`) on derived functors, Bousfield–Kan integration, the `formulaire` of the four variances, and the comparison between `(Cat)` homology/cohomology and Verdier's six-functor duality formalism.
