# Open and editorial decisions — 067_VI_P

1. **Barred script/Fraktur \(X\) on scans 353 and 355 (VI-002213, VI-002216).**
   - *Case*: The ink shows Grothendieck's curved opposed arcs crossed by a short left horizontal bar (matching `CHEATSHEET/16_script_capitals.md` example 4). The options in the prompt are `\mathcal X` vs `\mathscr X`.
   - *Options*: Adopt `\mathscr X` (matching 219 occurrences in cote `157-3` and 0 occurrences of `\mathfrak X` in `157-3`), adopt `\mathcal X`, or introduce `\mathfrak X`.
   - *Decision*: Adopted `\mathscr X` for both VI-002213 and VI-002216 to hold cote-wide consistency across `157-3` per `COMMON_ERRORS_SHEET.md` §1, while recording the barred curved stroke form explicitly in `seen`.

2. **Grothendieck's shorthand \(=\) for "même" on scan 003 of 157-2 (VI-002222).**
   - *Case*: Line 38 has `sont des \unsure{$=$} sommes`. The ink clearly shows two parallel horizontal strokes (the lower hooked at the left), Grothendieck's shorthand for "même".
   - *Options*: Write bare `$=$` or use the archive macro `\ArchiveWord{$=$}{même}`.
   - *Decision*: Used `\ArchiveWord{$=$}{même}` in FR (matching all 37 other instances in `157-2` and 39 in `157-3`) and resolved `\unsure{likewise}` to `likewise` in EN.

3. **Unsettled and indecipherable places retained as `open` or `indecipherable`.**
   - `VI-002194` (`157-3_scan321.tex` line 15): closed oval loop intersected by a comma tail after \(p_0\in W\); retained as `open` with `\unsure{,|\deleted{,}}`.
   - `VI-002202` (`157-3_scan339.tex` line 7): stray \(k\)- or \(x\)-like mark under \(U^{\prime}\); ruled out `\downarrow` and narrowed to `\unsure{k|x}` (`open`).
   - `VI-002205` (`157-3_scan339.tex` line 15): heavy overwriting of `préf.` with `rapport`/`rapports` at the right margin; retained as `open` with `\unsure{rapport|rapports|préf.}` (EN: `\unsure{relation|relations|préf.}`).
   - `VI-002214` and `VI-002215` (`157-3_scan353.tex` line 33): heavily zigzag-struck delimiters flanking `Chose fausse ... dans X !` (with clean stepped top-right and bottom-left rules at VI-002214); marked `indecipherable` with `\illegible{checked: ...}`.
