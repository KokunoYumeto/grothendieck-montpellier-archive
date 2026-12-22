# Editorial decisions (071_VI_P)

This return covers packet `071_VI_P`: 40 assigned mathematical doubt places (`VI-002262` through `VI-002301`) across 21 scans of Alexander Grothendieck's manuscript, Montpellier, cote `157-2`.

## Two places with surviving uncertainty

| Decision | Scan and French line | Retained reading and grounds |
| --- | --- | --- |
| `VI-002288` | 160, line 23 | Marked `indecipherable` (`\illegible{checked: tiny dot and inverted-T mark above struck text}`). At 5x zoom above the struck expression between \((x,1_{f(x)},c)\) and the diagram \(f(x)\xrightarrow{1_x}f(x)\xrightarrow{c}s\), only a single small dot and a tiny inverted-T stroke appear. Neither `i.e.` (which Grothendieck writes with two distinct dots and a curved `e` on scans 149 and 153) nor `\mathrm{id}` (which requires a visible `d`-bowl) matches the visible ink. |
| `VI-002300` | 188, line 11 | Marked `indecipherable` (`\illegible{checked: raised clockwise loop with down-left tail}`). In \(\mathrm{Hot}^{?}=(\mathrm{Cat})W_\infty^{-1}\), the raised mark closes clockwise at the top with a diagonal down-left tail and no dot beneath, matching neither Grothendieck's open dotted question mark (scan 175) nor his counter-clockwise capital \(S\). Because all four other occurrences of \(\mathrm{Hot}\) on scan 188 carry no superscript, the slip is also flagged in `READING_FLAGS.tsv`. |

Each decision has its own enlarged JPEG (`closeups/VI-002288.jpg`, `closeups/VI-002300.jpg`) and stroke-by-stroke description in `DECISIONS.tsv`.

## Diplomatic conventions used here

- **Sequential replay**: When a single source line carries multiple assigned items (scans 155 L14, 159 L13, and 160 L6), each change row in `CHANGES_FR.tsv` and `CHANGES_EN.tsv` begins from the result of the preceding row on that line, using the same decision ID in both ledgers.
- **Retraction morphism \(\gamma\) vs \(\sigma\)**: Close-up comparison of `VI-002264` (scan 110 L13) and `VI-002265` (scan 111 L4) against Grothendieck's unambiguous \(\gamma\) (scan 148 L8) and flat-topped \(\sigma\) (scan 157 L21) shows that Grothendieck wrote \(\gamma\) throughout scans 110--111. Only the two assigned places were edited in the pages; the six non-assigned occurrences transcribed as \(\sigma\) on scan 110 (lines 16, 25, 28, 30, 33, 39) and scan 111 (line 7) are logged as `our misreading` in `READING_FLAGS.tsv`.
- **Rotated membership signs (scan 155, line 14)**: All three signs (`VI-002277`, `VI-002278`, `VI-002279`) are rounded cups with a short central prong opening toward the upper class label, encoded via Book VI's existing convention `\rotatebox[origin=c]{45}{$\scriptstyle\in$}` and `\rotatebox[origin=c]{90}{$\scriptstyle\in$}` (as in `157-2_scan006.tex`, `242`, `302`, `390`).
- **Overwritten abandoned parenthesis (scan 188, line 8)**: On `VI-002299`, a heavy dark `=` is drawn directly across a tall curved opening parenthesis that has no closing partner anywhere in the display; encoding `\deleted{(}=` preserves both ink layers while keeping the reading form syntactically clean.
- **Looped asterisk tag (scan 162, lines 23 and 28)**: Both `VI-002289` and `VI-002290` show Grothendieck's rapid single-stroke fish-loop asterisk linked into the closing parenthesis `(*)`, confirmed against his identical tag `(*)` on scan 200 L5 (explicitly cited back as `(*)` with a clear multi-stroke star on scan 200 L20) and scan 201 L5.
- **Plain authorial slips kept intact**: Bare `g\in\mathrm{Fib}` on scan 151 L17 (`VI-002274`, missing the overbar for `\overline g`), the undeciphered raised mark on `\mathrm{Hot}` on scan 188 L11 (`VI-002300`), and `W^*` for `W` on scan 189 L27 (`VI-002301`) remain faithful to the ink in the pages and are recorded separately in `READING_FLAGS.tsv`.

## Verification record

Replaying the 40 entries of `CHANGES_FR.tsv` and `CHANGES_EN.tsv` sequentially against the original Book VI page files reproduces all 42 delivered `.tex` files (21 French, 21 English; 36 changed lines in each language) byte for byte, preserving exact line counts and introducing zero Unicode mathematics. Mechanical validation via `check_codex_return.py` reports `problems: 0`. `CHECK_EVENTS.tsv` records all 40 checks under `who = GEMINI_S5:071_VI_P`, `date = 2026-12-22`, `type = targeted proof check`.

The following SHA-256 values bind the readings to their inputs and outputs. A set digest hashes UTF-8 records sorted by relative forward-slash path, each containing the path, one tab, the lowercase file SHA-256, and one line feed.

| Scope | SHA-256 |
| --- | --- |
| Assigned rows, `ITEMS.tsv` | `ef709020a5364f6bad0d4b3c6ca033d11a525aea2c0dd688b6b7b960f5720f28` |
| 64 inputs (`071_VI_P/ITEMS.tsv`, 21 grey scans, 42 live source pages) | `02d7221523ec318c2e02bb356329b0d378de34970473cfc8227ef1c693360b17` |
| 89 return files, relative to `out/`, excluding this verification record's file | `6812821d06ae6cf1e929b9831513b0b62b8ccc5dda751c8362035f7ef707ba54` |
