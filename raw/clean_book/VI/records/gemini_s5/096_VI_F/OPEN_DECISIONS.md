# Open Decisions — Packet 096_VI_F (`134-5`, scans 21–32)

All twelve pages are English-written typescript pages of *Pursuing Stacks* (typescript pages 207–218) with handwritten corrections, diagrams, and marginal marks. Below are the editorial and paleographic edge cases encountered during line-by-line visual verification, the options weighed, and the uniform decisions applied.

## 1. Double-struck bigon/lens glyph on `134-5_scan023.tex` L29
- **Case**: In the trilogy of basic test categories (`\handwritten{$\Box$}, \handwritten{$\triangle$} and \handwritten{$\Diamond$}`), the third handwritten symbol in ink is a vertical double-struck bigon/lens (two curved arcs meeting at top and bottom vertices, corresponding to the hemispherical / globular test category).
- **Options**: (a) Keep `\Diamond` (the existing base macro and closest standard AMS geometric shape without inventing a custom macro); (b) Draw an inline TikZ graphic or custom glyph.
- **Decision**: Kept `\handwritten{$\Diamond$}` unchanged to stay strictly within standard `archive.sty` / AMS macros and avoid introducing unapproved inline TikZ macros into running prose.

## 2. Ambiguous handwritten word over typed `and hence` on `134-5_scan025.tex` L6 (`EXTRA-VI-C096044`)
- **Case**: The base transcription had `\overtyped{\unsure{where}}{whence}`. High-resolution inspection shows plain typed `and hence` underneath; the handwritten replacement written directly over it has strokes compatible with `whenever` (an open loop and downward stroke after `when` before final `er`) while grammatical/mathematical sense (`the final (one point) topos, ... $D(T)$ is just the homotopy category`) favors `whence`.
- **Options**: (a) Commit to `whence`; (b) Commit to `whenever`; (c) Retain explicit doubt `\overtyped{and hence}{\handwritten{\unsure{whenever|whence}}}`.
- **Decision**: Used `\overtyped{and hence}{\handwritten{\unsure{whenever|whence}}}` (`confidence=medium`), recording the certain base layer (`and hence`) while leaving both ink-admissible readings explicit.

## 3. Cursive `\mathcal{S}` over typed `$A$` on `134-5_scan028.tex` L8, L9, L17, L33
- **Case**: Grothendieck changed the base category in Loc 3) from typed `$A$` to a handwritten cursive `$\mathcal{S}$` in six places (`\overtyped{A}{\mathcal{S}}`), while leaving the element variable as `$a$` (`for any $a$ in ...`, `$u_{/a}$`).
- **Options**: (a) Change `\mathcal{S}` to `\handwritten{S}`; (b) Keep base `\overtyped{A}{\mathcal{S}}` and log L9 `$a$ in $\mathcal{S}$` as a `possible` authorial leftover in `READING_FLAGS.tsv`.
- **Decision**: Kept `\overtyped{A}{\mathcal{S}}` (consistent with the cursive script shape in ink and the base edition) and logged L9 in `READING_FLAGS.tsv` without altering the plain-ink `$a$`.

## 4. Mechanical shift-release / platen bounce on AZERTY typewriter
- **Case**: On several pages (`134-5_scan021.tex` L36 `There`, `134-5_scan022.tex` L33 `The` / L42 `They`, `134-5_scan023.tex` L23 `Picard`, `134-5_scan024.tex` L18 `They`, `134-5_scan029.tex` L23 `Then`, `134-5_scan031.tex` L49 `Indeed`, `134-5_scan032.tex` L7 `tion`), the letter immediately following a shifted capital drops slightly below the baseline or lightly double-strikes the same letter.
- **Options**: (a) Mark each mechanical bounce as `\overtyped{x}{x}`; (b) Treat mechanical same-letter bounce as plain text and remove false base overtype markup (`134-5_scan021.tex` L36 `T\overtyped{\unsure{h}}{h}ere` -> `There`, `EXTRA-VI-C096007`).
- **Decision**: Treated mechanical same-letter bounce as plain typed text throughout and removed the spurious `\overtyped{\unsure{h}}{h}` on `134-5_scan021.tex` L36.

## 5. Language of `\illegible{checked: ...}` descriptions on English-written pages
- **Case**: Eleven corrections across scans 23, 25, 26, 28, 29, 30, and 31 retain `\illegible{checked: ...}` where ink under pen blots or heavy `x`-outs is genuinely unreadable. Because the manuscript pages are written in English, the FR and EN files share verbatim English manuscript text.
- **Options**: (a) Put English in both FR and EN `\illegible{checked: ...}`; (b) Put French descriptions (`1 lettre`, `1 signe`, `rature courte`, `7 signes`, `3 signes`) in `pages/fr/` and English equivalents (`1 letter`, `1 sign`, `short scribble`, `7 signs`, `3 signs`) in `pages/en/`.
- **Decision**: Used French editorial descriptions in `pages/fr/` (matching the FR diplomatic apparatus convention) and English descriptions in `pages/en/`, while keeping all authorial text verbatim identical across both copies.

## 6. Line reallocation on `134-5_scan031.tex` L18–L19 (`EXTRA-VI-C096121`, `EXTRA-VI-C096122`)
- **Case**: In the base transcription, L17 ended `inter-%`, L18 placed `\inserted[typed]{satisfying the homotopy condition ...}`, and L19 began `val\inserted{$\underline{I}=$}$(I,\delta_o,\delta_1)$,  Consider...`. Because L17 ends with `%`, TeX concatenated L18 directly into the middle of `inter-val`, breaking both the word and the actual caret target (the ink caret points *after* `$(I,\delta_o,\delta_1)$,` and *before* `Consider`).
- **Options**: (a) Merge L18 and L19 onto one line (breaking the 1:1 line-count contract); (b) Move `val\inserted{$\underline{I}=$}$(I,\delta_o,\delta_1)$,` up to L18 (completing `inter-%` cleanly) and place `\inserted[typed]{satisfying the homotopy condition \deleted{TH} \handwritten{(T H 1)} of page 50.}  Consider the following conditions:` on L19.
- **Decision**: Applied option (b), restoring the exact ink insertion point and unbroken word `inter-val` while preserving the exact 53-line count of `134-5_scan031.tex`.

## 7. Editorial prose wrongly placed inside authorial `\margin{...}` and `\diagram{...}` (`134-5_scan024.tex` L23, `134-5_scan030.tex` L38–L43)
- **Case**: `134-5_scan024.tex` L23 wrapped an AI transcriber's English description of a rearrangement arrow inside `\margin{...}`; `134-5_scan030.tex` L41 placed a prose description of the 2-cell arrow inside `\diagram{...}` and L43 placed prose inside `\margin{...}`.
- **Decision**: Moved the rearrangement-arrow note on `134-5_scan024.tex` L23 into a trailing TeX `%` comment (preserving the word space before L24), encoded the actual curved leftward arrow `\overset{\overline{\lambda}_i}{\sim}` inside the `tikzcd` on `134-5_scan030.tex` L38–L39 (replacing L41 with `%` to preserve line count), and replaced the L43 prose margin note with the actual mathematical symbol `\margin{\handwritten{$\overset{\overline{\lambda}_i}{\overset{\sim}{\longleftarrow}}$}}`.
