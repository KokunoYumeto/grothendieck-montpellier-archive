# Editorial decisions — 059_VI_P

This return decides all 36 tier-2 mathematical doubt places of `059_VI_P` across 9 scans of cote 157-3 (scans 199, 200, 201, 205, 212, 213, 214, 215, 216).

## One place retained as open

| Decision | Scan and French line | Retained reading and grounds |
| --- | --- | --- |
| VI-002042 | 199, line 19 | A crisp, dark, hand-drawn closed ring sits directly above the subscript \(y\) and at the upper-right superscript height of \(\mathscr X\) (matching the ring in \(Q^\circ\) on line 11). This rules out plain \(y\), which dropped clearly inked writing. Because the ring sits simultaneously in the superscript slot of \(\mathscr X\) and directly centered above \(y\) while the mathematics expects plain \(\mathscr X_y\) (as on line 15 and scan 200 line 2), the reading is retained as `\unsure{\mathscr X^\circ_y|\mathscr X_{\smash{\overset{\circ}{y}}}}` (`open`) and flagged as an authorial slip in `READING_FLAGS.tsv`. |

## Recurring diplomatic conventions applied consistently

1. **Overwritten letters (Cheatsheet 15):** Where a clear earlier letter or abbreviation was corrected in place by writing the replacement directly over it (`VI-002039`, \(f\) overwritten by \(\varphi\); `VI-002061`, \(\mathrm{Cat}\) overwritten by \(\mathrm{Fib}\)), both layers are transcribed diplomatically as `\deleted{old}new`, matching `157-3_scan183.tex` (`\deleted{f}p`) and `CHEATSHEET/15_letter_written_over_another.md`.
2. **Continuous one-stroke looped capital \(X\):** Across scans 213-216, Grothendieck frequently draws capital \(X\) in one continuous stroke with a closed left loop resembling \(\alpha\) (`VI-002056`, `VI-002057`, `VI-002063`, `VI-002070`). Comparing these against his two-stroke \(X\) naming the exact same objects on adjacent lines settles all four as capital \(X\).
3. **Weakly tipped morphism arrows (Cheatsheet 01):** Where enlarged close-ups reveal a barb or downward tick (`VI-002058`, `VI-002060`, `VI-002062`, `VI-002068`), the arrow is `read`; where only a slight right-end thickening or stub appears in a morphism context (`VI-002048`, `VI-002064`), the arrow is `inferred` (`SENSE`), removing redundant `\mathbin{}`/`\mathrel{}` wrappers.
4. **Authorial slip preserved in ink (`VI-002051`):** Scan 212 line 6 plainly shows \(v'(U'_{/t'})\) with no backslash stroke, contrasting with \(v'\backslash(U_{/t})\) one line above. The diplomatic text keeps \(v'(U'_{/t'})\) and records the omitted backslash in `READING_FLAGS.tsv`.
