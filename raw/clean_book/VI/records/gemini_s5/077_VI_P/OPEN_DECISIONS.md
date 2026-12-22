# Editorial decisions (`077_VI_P`)

This return covers the 31 assigned tier-2 mathematical doubt places of `077_VI_P` (`VI-002381` through `VI-002411`), spanning 5 manuscript pages across Montpellier cotes `157-2` (scans `420`, `421`, `422`), `114` (scan `003`), and `135` (scan `036`).

## Five places with surviving uncertainty

| Decision | Scan and French line | Retained reading and grounds |
| --- | --- | --- |
| VI-002389 | `157-2` scan 421, line 19 | A closed dark oval sits below and to the left of the stem of \(T\) (while the comma sits to its right where subscripts normally stand). The next phrase writes ``tout \(T\)-morphisme'' without subscript \(0\). Reordered from `\unsure{T_0|T}` to `\unsure{T|T_0}` (`open`) so bare \(T\) stands first while retaining \(T_0\) for the visible inked oval. |
| VI-002391 | `157-2` scan 422, line 7 | A thick straight diagonal stroke slopes down-right directly into the opening parenthesis of \((a',b')\). It is real ink rather than a speck, makes no sense as set-minus \(\backslash\), and appears to be a stray pen-landing slip or aborted start. Recorded as `indecipherable`: `\illegible{checked: diagonal down-right pen stroke before opening parenthesis, possibly pen slip}`. |
| VI-002402 | `135` scan 036, line 62 | Above \(S\leftarrow e\) stands a dotless curved stem hooking left at its foot and ending at top-left in a sharp angular vee resembling either a serifed \(J/j\) or a small up-left curved 2-cell arrow \(\nwarrow\). Recorded as `open`: `\unsure{j|J|\nwarrow}`. |
| VI-002405 | `135` scan 036, line 99 | The subscript of \(\Gamma_{\unsure{w|\omega|u}}f\) opens cleanly upward with two shallow troughs, ruling out a closed looped \(\alpha\) while leaving \(w\), \(\omega\), and \(u\) open without an independent definition on the sheet. Recorded as `open`: `\unsure{w|\omega|u}`. |
| VI-002407 | `135` scan 036, line 101 | The subscript is clearly two crossed diagonals matching \(X\) in adjacent \(X_A\) (ruling out \(K\)), while the main letter merges a left \(g\)-bowl with two parallel vertical uprights resembling \(H\). Recorded as `open`: `\unsure{g_X|H_X}`. |

## Diplomatic conventions and edge cases decided

- **Shorthand sign for ``même'' (`VI-002381`):** On `157-2` scan 420 line 3, the hooked lower stroke under a longer upper bar matches `CHEATSHEET/09` examples 1 and 4 and the established Book VI convention `\ArchiveWord{$\overline{\mathrm{m}}$}{même}` (English: `same`).
- **Category \(\underline{\mathrm{Ty}}\) versus \(\underline{\mathrm{Tz}}\) (`VI-002385`, `VI-002390`):** Both assigned places plainly show the rounded top cup of cursive \(y\) whose descending tail crosses the underline. Unflagged occurrences of `\underline{\mathrm{Tz}}` / `\mathrm{Tz}` elsewhere on scans 421 and 422 (lines 8, 9, 11, 15, 17 of scan 421; line 3 of scan 422) lie outside the assigned item IDs of `077_VI_P` and were not altered here; they should be swept in a dedicated pass.
- **English-language manuscript page (`VI-002395`, `114` scan 003):** Cote `114` scan 003 is written in English by Grothendieck (scratch notes corresponding to *Pursuing Stacks* p. 319, cote `134-5` scan 133). Its Fraktur capital `\mathfrak P` (single stem, double-lobed right bowl returning across the stem to a left curl, for the poset \(\mathfrak P_f(I)\) of non-empty finite subsets of \(I\)) is set identically in both `fr/114/114_scan003.tex` and `en/114/114_scan003.tex`.
- **Single-lobed rapid \(B\) on `135` scan 036 (`VI-002397`):** Comparison with \(A\to B\to C\to D\) (line 12), \(\Omega^3 B\) (line 21), and \(\Omega^2 B\) (line 23) on the same sheet shows that Grothendieck's rapid capital \(B\) regularly collapses to a single-lobed shape with an angled shoulder, distinguishing it from rounder \(D\) and confirming \(\Omega^2 B\) on line 7.
- **Authorial slips kept faithful:** Two places on `135` scan 036 are transcribed strictly as inked and logged in `READING_FLAGS.tsv`: capital \(S\) on line 26 (`VI-002399`, where the top diagram has \(e\)), and the unpunctuated `\Gamma(gp)` on line 40 (`VI-002400`, denoting the induced morphism of homotopy fibers for the pair \((g,p)\)).
