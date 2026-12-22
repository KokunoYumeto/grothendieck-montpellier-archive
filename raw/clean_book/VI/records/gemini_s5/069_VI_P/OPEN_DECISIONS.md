# Open and editorial decisions — 069_VI_P

1. **Live page vs `ITEMS.tsv` mark at VI-002230 (`157-2_scan005.tex`, line 10).**
   - *Case*: `ITEMS.tsv` records `mark` as `\unsure{$=$}`, whereas the live page file `157-2_scan005.tex` already wraps it as `\unsure{\ArchiveWord{$=$}{même}}` (EN: `\unsure{likewise}`).
   - *Decision*: Edited directly from the live page file, removing the `\unsure{...}` wrapper to leave `\ArchiveWord{$=$}{même}` (FR) and `likewise` (EN) after rotating the slanted margin note level and verifying the ink.

2. **TikZ-CD inline doubt hack at VI-002229 (`157-2_scan004.tex`, line 24).**
   - *Case*: Line 24 encoded doubt about the arrow head between \(A_{-2}\) and \(A_{-1}\) using `\arrow[r,dash,"u_{-2}","{\unsure{\text{---}|\to}}"']`, placing the doubt mark as a synthetic lower label on a dashed shaft.
   - *Decision*: Since the closeup shows a bold rightward arrowhead with blank paper beneath the shaft, removed both `dash,` and the synthetic lower label, leaving `\arrow[r,"u_{-2}"]` in both FR and EN.

3. **Plain authorial slips preserved in transcription and logged in `READING_FLAGS.tsv`.**
   - `VI-002254` and `VI-002255` (`157-2_scan105.tex`, lines 22 and 24): both localization exponents clearly show crossed \(+1\) in contrast with plain horizontal \(-1\) on line 31 of the same page; kept \(+1\) in transcription and flagged \(-1\) as the intended mathematical exponent.
   - `VI-002253` (`157-2_scan103.tex`, line 10): clear Greek \(\varepsilon\) with no horizontal bar of \(\in\); kept \(\varepsilon\) and flagged its anomalous syntactic position.

4. **Unsettled and indecipherable places retained as `open` or `indecipherable`.**
   - `VI-002226` (`157-2_scan004.tex`, line 6): narrowed `\unsure{\alpha_{n'}|\alpha_{n}^{i}}` to `\unsure{\alpha_{\deleted{n}i}|\alpha_{n'}}` (`open`), ruling out superscript \(i\).
   - `VI-002252` (`157-2_scan062.tex`, line 30): opening parenthesis before \(\Pi S^{\circ}\) is crossed by a darker arc with no closing parenthesis on the line; narrowed to `\unsure{\deleted{(}\Pi|(\Pi}` (`open`).
   - `VI-002231` (`157-2_scan006.tex`, line 26) and `VI-002259` (`157-2_scan108.tex`, line 22): isolated or stray pen marks not matching any candidate; marked `indecipherable` with `\illegible{checked: ...}`.
