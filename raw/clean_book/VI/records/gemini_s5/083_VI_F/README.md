# Packet 083\_VI\_F Full-Read Verification Summary

- **Scope:** 12 pages of Book VI, cote `134-3`, scans `052`--`063` (typescript pages 51--62 of *Pursuing Stacks*, 577 FR lines and 577 EN lines).
- **Method:** Every scan was opened whole for layout and read line by line against 4 overlapping full-resolution horizontal strips; slanted marginalia were rotated level; every candidate discrepancy was re-examined on a tight enlarged JPEG closeup (\(\le 700\) px on the longer side) saved under `out/closeups/` before modifying any `.tex` file. All changes were mirrored 1:1 into `out/pages/fr/134-3/` and `out/pages/en/134-3/` with exact line-count and brace-balance preservation.
- **Totals:**
  - Pages read: `12` (`FULL_READ.tsv`: 12 rows, all `read=yes`; `CHECK_EVENTS.tsv`: 12 rows)
  - Modified pages: `12` FR pages, `12` EN pages
  - `EXTRA.tsv` rows: `135` (`EXTRA-VI-C083001`--`EXTRA-VI-C083135`; confidence: `130` high, `5` medium, `0` low)
  - `CHANGES_FR.tsv` rows: `135`; `CHANGES_EN.tsv` rows: `135`
  - `READING_FLAGS.tsv` rows: `28` (all `his slip`, `sure`)
  - Closeups saved: `135` JPEGs in `out/closeups/`

## Breakdown by Page

| Cote | Scan | Page | EXTRA rows | Count | Flagged lines (`READING_FLAGS.tsv`) |
|---|---:|---|---:|---:|---|
| `134-3` | 52 | `134-3_scan052.tex` | `EXTRA-VI-C083001`--`EXTRA-VI-C083015` | 15 | 35 (1) |
| `134-3` | 53 | `134-3_scan053.tex` | `EXTRA-VI-C083016`--`EXTRA-VI-C083026` | 11 | 28; 47 (2) |
| `134-3` | 54 | `134-3_scan054.tex` | `EXTRA-VI-C083027`--`EXTRA-VI-C083041` | 15 | 13; 16 (2) |
| `134-3` | 55 | `134-3_scan055.tex` | `EXTRA-VI-C083042`--`EXTRA-VI-C083056` | 15 | 17 (1) |
| `134-3` | 56 | `134-3_scan056.tex` | `EXTRA-VI-C083057`--`EXTRA-VI-C083068` | 12 | 14; 16; 44 (4) |
| `134-3` | 57 | `134-3_scan057.tex` | `EXTRA-VI-C083069`--`EXTRA-VI-C083074` | 6 | 9; 35 (2) |
| `134-3` | 58 | `134-3_scan058.tex` | `EXTRA-VI-C083075`--`EXTRA-VI-C083083` | 9 | 12; 14; 41 (3) |
| `134-3` | 59 | `134-3_scan059.tex` | `EXTRA-VI-C083084`--`EXTRA-VI-C083093` | 10 | 25; 37; 44; 47; 48 (5) |
| `134-3` | 60 | `134-3_scan060.tex` | `EXTRA-VI-C083094`--`EXTRA-VI-C083102` | 9 | 8; 39 (2) |
| `134-3` | 61 | `134-3_scan061.tex` | `EXTRA-VI-C083103`--`EXTRA-VI-C083115` | 13 | 14; 32; 37; 43 (4) |
| `134-3` | 62 | `134-3_scan062.tex` | `EXTRA-VI-C083116`--`EXTRA-VI-C083126` | 11 | 11; 38 (2) |
| `134-3` | 63 | `134-3_scan063.tex` | `EXTRA-VI-C083127`--`EXTRA-VI-C083135` | 9 | -- (0) |

## Highest-Impact Corrections

- **Uncancelled words wrongly marked deleted:** `scan052` L6 (`\deleted{any}\inserted{for}` \(\to\) `\inserted{for} any`), `scan055` L26 (`\deleted{under the}\inserted{pinpointing by} name` \(\to\) `\deleted{under}\inserted{pinpointing by} the name`).
- **Cancelled/blotted marks wrongly kept live:** `scan060` L9 (`\inserted{$C_u$}` \(\to\) `\deleted{\inserted{$\unsure{C_u}$}}`), `scan062` L23 (`\handwritten{*} i^*` and `\overset{\handwritten{*}}{A\hat{}}` \(\to\) `\deleted{\unsure{*|\wedge}} i^*` and `\overset{\deleted{*}}{A\hat{}}`).
- **Mathematical symbols and reversed/misplaced edits:** `scan054` L39 (`V_o \neq \emptyset` and `U_o \neq \emptyset` \(\to\) `=` twice), `scan056` L31 (`\handwritten{(*)}` \(\to\) `\handwritten{(41)}`), `scan059` L45 (`bec\overtyped{o}{a}me\unsure{s}` \(\to\) `bec\overtyped{a}{\handwritten{o}}me\handwritten{s}`), `scan061` L13 and `scan062` L11 (`\wedge` \(\to\) `\handwritten{\cap}`), `scan063` L36 (`\inserted{(unique)} a homotopy` \(\to\) `a \inserted{(unique)} homotopy`).
- **Slanted pencil marginalia decoded:** `scan053` L6 (`non empty? cf p. 351 Proof of Cor. 1`, struck out), `scan055` L21 (`strictly (comp. 39)` without `p.`), `scan059` L9 (`cor. not included`), `scan063` L14 (`Look at sequel in \unsure{cor.|vol.} 2 pages 64--65`).
- **Readable cancelled text recovered:** `scan053` L14 (`\xout{coeffi-}`), `scan053` L34 (`amoun`), `scan054` L18 (`\xout{i.e}`), `scan060` L37 (`\xout{unit}`), `scan061` L14 (`\xout{propertu however will be used in}`), `scan063` L20 (`\xout{variant of Kunneth formula}` replacing hallucinated `variant of the homotopy lemma`), `scan063` L32 (`\overtyped{impli}{\handwritten{condi}}\deleted{ca}tions;`).
