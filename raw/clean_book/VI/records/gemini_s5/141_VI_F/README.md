# Task 141_VI_F — Book VI Full-Read Verification (cote 157-3, scans 187–198)

## Summary
- **Scope:** 12 handwritten French manuscript pages from *Les Dérivateurs* (cote `157-3`, scans `187`–`198`, MS pp. `136`–`147`, archive sheets `187`–`198`, `397` lines total).
- **Method:** Each full-resolution scan (`~1680 x 2358` px) was sliced into 4 overlapping horizontal strips and read line by line against both `base_pages/fr/157-3/` (diplomatic French) and `base_pages/en/157-3/` (English translation). Slanted marginal notes were rotated upright before reading. Every scan-verified edit is backed by a tight JPEG closeup (`<= 680` px longest side) in `out/closeups/` and propagated faithfully into English in `out/pages/en/157-3/` while preserving exact 1:1 line counts, `$` parity, and brace balance.
- **Counts:**
  - Pages read: **12 / 12** (all 12 modified in both FR and EN; `55` modified lines in FR, `51` in EN).
  - `EXTRA.tsv` rows: **80** (`high`: `71`, `medium`: `9`, `low`: `0`), backed 1:1 by `80` closeups in `out/closeups/`.
  - `CHANGES_FR.tsv` rows: **80**; `CHANGES_EN.tsv` rows: **75** (`5` FR-only orthographic/slip/abbreviation edits).
  - `READING_FLAGS.tsv` rows: **33** (all `his slip`, `sure`, preserved verbatim in diplomatic French).
  - `CHECK_EVENTS.tsv` rows: **12** (`who = CODEX_LOCAL:141_VI_F`).
  - Doubt marks: **70** base `\unsure{...}` tags (FR & EN) -> **64** resolved/settled, **2** narrowed, **4** genuinely ambiguous tags retained unchanged (**6** remaining in FR, **6** in EN); **3** base `\illegible` spans checked (**8** total settled `\illegible{checked: ...}` in FR and **8** in EN, **0** unchecked `\illegible` remaining).

## Per-Page Breakdown

| Page | Scan | MS p. | Lines | EXTRA count & IDs | READING_FLAGS lines |
|---|---:|---:|---:|---|---|
| `157-3_scan187.tex` | 187 | 136 | 21 | 4 (`EXTRA-VI-C141001`..`EXTRA-VI-C141004`) | 2 (L6, L18) |
| `157-3_scan188.tex` | 188 | 137 | 37 | 8 (`EXTRA-VI-C141005`..`EXTRA-VI-C141012`) | 3 (L6, L17, L34) |
| `157-3_scan189.tex` | 189 | 138 | 35 | 6 (`EXTRA-VI-C141013`..`EXTRA-VI-C141018`) | 3 (L21, L24, L27) |
| `157-3_scan190.tex` | 190 | 139 | 51 | 6 (`EXTRA-VI-C141019`..`EXTRA-VI-C141024`) | 4 (L15, L23, L32, L32) |
| `157-3_scan191.tex` | 191 | 140 | 32 | 4 (`EXTRA-VI-C141025`..`EXTRA-VI-C141028`) | 0 (—) |
| `157-3_scan192.tex` | 192 | 141 | 37 | 8 (`EXTRA-VI-C141029`..`EXTRA-VI-C141036`) | 6 (L6, L7, L10, L13, L15, L15) |
| `157-3_scan193.tex` | 193 | 142 | 68 | 8 (`EXTRA-VI-C141037`..`EXTRA-VI-C141044`) | 3 (L8, L16, L38) |
| `157-3_scan194.tex` | 194 | 143 | 11 | 9 (`EXTRA-VI-C141045`..`EXTRA-VI-C141053`) | 0 (—) |
| `157-3_scan195.tex` | 195 | 144 | 27 | 3 (`EXTRA-VI-C141054`..`EXTRA-VI-C141056`) | 2 (L26, L26) |
| `157-3_scan196.tex` | 196 | 145 | 30 | 4 (`EXTRA-VI-C141057`..`EXTRA-VI-C141060`) | 2 (L12, L25) |
| `157-3_scan197.tex` | 197 | 146 | 24 | 7 (`EXTRA-VI-C141061`..`EXTRA-VI-C141067`) | 3 (L2, L8, L14) |
| `157-3_scan198.tex` | 198 | 147 | 24 | 13 (`EXTRA-VI-C141068`..`EXTRA-VI-C141080`) | 5 (L2, L18, L23, L23, L23) |

## Highlighted Substantive Corrections
- **False deletions removed (`7`):** `187` L13 (`\deleted{\unsure{tout}}` -> `tout`), `188` L15 (`\deleted{petite}` -> `petite`), `189` L19 (`\deleted{\unsure{sont}}` -> `sont`), `190` L32 (`\deleted{dans} \unsure{dans}` -> uncancelled dittography `dans dans`), `191` L10 (`\deleted{\unsure{représentent}}` -> `représentent`), and `193` L52 (`\deleted{toute catégorie}` -> `tout \deleted{catégorie}` and `\deleted{dans}` -> `dans`).
- **Mathematical / diagram corrections:** `187` L18 missing arrowhead and upper label placement on `\alpha_2^0`; `189` L6 `\Sigma(X)_{\ast}` -> `\Sigma(X_{\ast})`; `189` L24 missing arrowhead on `X_2 \to Y`; `192` L14 arrowheads restored inside cancelled diagram and `\deleted{\text{ainsi que}}` replacing `\unsure{associées}`; `193` L8 & L10 `i'_2` -> `i_2`; `193` L21 slanted margin `\unsure{(bien comm.)}` -> `(non comm.)`; `194` L10 `en ajoutant` (replacing `appendant`) and `une flèche donnée` (replacing `unique`); `196` L12 missing arrowhead on `X_0 \to X_2`; `196` L21 `X_{\overtyped{\ast}{1}}`; `198` L12 rotated margin `de rétraction` (ruling out `de lissité`) plus `hypothèse`, `pour`, `réciproque`; `198` L16 `\deleted{\mathscr X}` (replacing `y`); `198` L18 `\deleted{$W$}` (replacing `de`); `198` L23 `le carré $(\ast)$` (replacing `$(\alpha)$`).
