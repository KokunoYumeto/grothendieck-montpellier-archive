# Editorial decisions (073_VI_P)

This return covers packet `073_VI_P`: 39 assigned mathematical doubt places (`VI-002302` through `VI-002340`) across 12 scans of Alexander Grothendieck's manuscript, Montpellier, cote `157-2`.

## Three places with surviving uncertainty

| Decision | Scan and French line | Retained reading and grounds |
| --- | --- | --- |
| `VI-002313` | 192, line 10 | Kept `open` as `\unsure{j_S,j_{S'}|j_{S'}j_{S'}}`. Only a single curved stroke separates the first lowered \(S\) from the second \(j_{S'}\), sitting at prime height so it can be read either as a raised comma separating \(j_S,j_{S'}\) (required mathematically) or as a prime on the first \(S\) without a comma (paralleling the plain slip \(i_{S'},i_{S'}\) directly before it). A reading with both prime and comma is ruled out by the ink, so the earlier candidate \(j_{S'},j_{S'}\) is narrowed to \(j_{S'}j_{S'}\) as the second alternative. |
| `VI-002333` | 364, line 10 | Kept `open` as `\unsure{2|\tau}`. The raised mark on \(t\) in \(\{t^{\unsure{2|\tau}}\in T_0\mid t_0\leq t_0\}\) has a sharp flat top bar turning down-left and then down-right like an angular `2` or Grothendieck's small `\tau`, ruling out both the earlier single prime `'` and dotted `?`. Because the set definition expects a running variable (`t'` or `t`), the mathematical mismatch is also flagged in `READING_FLAGS.tsv`. |
| `VI-002336` | 365, line 12 | Kept `open` as `\unsure{\varphi|g}` (order reversed to favour `\varphi`). A tall diagonal stem rises well above the round bowl as in `\varphi`, while a closed oval and lower-left hook suggest `g`; both letters are superposed in equal ink weight and the left-cofinal functor \(T'\longrightarrow T\) is never named by symbol afterward. |

Each open decision has its own enlarged JPEG (`closeups/VI-002313.jpg`, `closeups/VI-002333.jpg`, `closeups/VI-002336.jpg`) and stroke-by-stroke description in `DECISIONS.tsv`.

## Diplomatic conventions used here

- **Sequential replay**: When a single source line carries multiple assigned items (scans 190 L5, 191 L18, 192 L10, 199 L12, 363 L8, 364 L10, and 366 L23), each change row in `CHANGES_FR.tsv` and `CHANGES_EN.tsv` starts from the result of the preceding row on that line, sharing the decision ID across both ledgers.
- **Cancelled single diacritics (scan 190 L19, scan 202 L15)**: On `VI-002305`, two sharp diagonal slashes cancel only the horizontal overbar above the third \(s\) while leaving \(s\) itself live, encoded as `\overset{\deleted{-}}{s}` (matching Book VI's existing convention in `157-3_scan106.tex`). On `VI-002327`, a short horizontal stroke crosses through the top of the prime on the first subscript \(S\) in \(W_S,W_{S'}\), encoded as `S\deleted{'}`.
- **Slanted marginal note rotated level (scan 198, line 4)**: Per `CHEATSHEET/22_slanted_margin_note.md`, `closeups/VI-002314.jpg` is cut from source box `225,335,435,525`, rotated 42 degrees clockwise so the marginal line lies horizontal, and enlarged `2x`, confirming uppercase `W` in `\mathrm{hot}_{S,W}(X)`.
- **Looped asterisk tag and elongated `i`-dot (scans 200--201)**: On `VI-002322` (scan 200 L5), the single-stroke fish-loop inside parentheses matches Grothendieck's equation tag `(*)` explicitly cited back as `(*)` on line 20 of the same scan. On `VI-002324` (scan 201 L9), the single vertical stroke above-right of the `i`-stem is his characteristic offset `i`-dot rather than an added prime, yielding plain `i_X`.
- **Compressed subscript plus and stray speck (scan 363)**: At `6x` comparison zoom on `VI-002329` (line 8) and `VI-002331` (line 16), a tiny vertical stroke crosses the right end of the bar between `n` and `1` (contrasting with the flat uncrossed minus in `t_{n'-1}`), confirming `n+1`. On `VI-002330` (line 12), the small dark dot floats above the height of `n` right beneath the limit arrowhead tip like a stray pen touch, confirming bare `\underset{n}{\varinjlim}`.
- **Six plain authorial slips kept intact**: `\mathrm{HOT}^l_W(S')` (scan 191 L18, `VI-002307`), `i_{S'},i_{S'}` (scan 192 L10, `VI-002312`), `(v_X)^{-1}` (scan 198 L9, `VI-002316`), `j_X\times_S S'` (scan 201 L4, `VI-002323`), `t^{\unsure{2|\tau}}\in T_0` (scan 364 L10, `VI-002333`), and `t_0\leq t_0` (scan 364 L10, `VI-002334`) are kept faithful to Grothendieck's ink in the pages and logged separately in `READING_FLAGS.tsv`.

## Verification record

Replaying the 39 entries of `CHANGES_FR.tsv` and `CHANGES_EN.tsv` sequentially against the original Book VI page files reproduces all 24 delivered `.tex` files (12 French, 12 English; 31 changed lines in each language) byte for byte, preserving exact line counts and introducing zero Unicode mathematics. Mechanical validation via `check_codex_return.py` reports `problems: 0`. `CHECK_EVENTS.tsv` records all 39 checks under `who = GEMINI_S5:073_VI_P`, `date = 2026-12-22`, `type = targeted proof check`.

The following SHA-256 values bind the readings to their inputs and outputs. A set digest hashes UTF-8 records sorted by relative forward-slash path, each containing the path, one tab, the lowercase file SHA-256, and one line feed.

| Scope | SHA-256 |
| --- | --- |
| Assigned rows, `ITEMS.tsv` | `439c1f5b7230bb55df1ab7b8906ac2480d85ecff4fe7ee486fda5a4cdcb97924` |
| 37 inputs (`073_VI_P/ITEMS.tsv`, 12 grey scans, 24 live source pages) | `f08ec9d98959ba900cbfb2310f10b544a0393e49674090c68d0227dcbd3d97b6` |
| 70 return files, relative to `out/`, excluding this verification record's file | `a53f7efc890417db57a0489d16c5f2e36202acb11ec8b20055ccbff5330c99c9` |
