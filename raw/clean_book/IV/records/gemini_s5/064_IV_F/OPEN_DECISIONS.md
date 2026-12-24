# Open Decisions — 064_IV_F

1. **Reversed folio in cote 82 (`82_scan005` vs `82_scan006`).**
   - *Case:* Archival scan 5 (sheet 4, equations (16)–(19)) mathematically and textually follows archival scan 6 (sheet 5, equations (11)–(15)), which itself directly continues scan 4 (sheet 3, ending at (12)). The bottom of scan 6 ends « et » and the top of scan 5 resumes « que l'effet d'une permutation circulaire... ».
   - *Decision:* Kept strict archival scan order in the transcription per archival rules, and recorded the reversed sheet order in `README.md`.

2. **Grothendieck's repeated `\wedge` inside Lie brackets (`82_scan005` L5–L6, `82_scan006` L8/L21/L26/L27, `82_scan007` L37).**
   - *Case:* Grothendieck repeatedly writes $[e'_i \wedge e'_j]$ instead of $[e'_i, e'_j]$ by habit from $\alpha'(e'_i \wedge e'_j)$.
   - *Decision:* Preserved plain-ink `\wedge` in the diplomatic transcription and logged every occurrence in `READING_FLAGS.tsv` as `his slip`.

3. **Orphaned word fragment `dérons` (`82_scan007` L10).**
   - *Case:* On line 6 Grothendieck struck `et consi-` and inserted `d'où identification` and display (20) $E \simeq \underline{\mathrm O}_S^3$, leaving the second half `dérons` (of `considérons`) un-deleted at the start of line 10.
   - *Decision:* Transcribed plain ink `dérons` in FR (and kept `dérons` in EN so the broken manuscript word is visible rather than silently invented) and flagged it as `his slip` in `READING_FLAGS.tsv`.

4. **Overwritten glyphs (`82_scan004` L43/L45 `$\overtyped{\varphi}{f}$`, `82_scan009` L11 `$\overtyped{y}{x}$`).**
   - *Case:* Where the base text used `$\deleted{\unsure{\varphi}}f$` or read only the underlying letter (`y_{2i+1}`), the 3x closeup clearly shows one letter overwritten directly on the other.
   - *Decision:* Encoded as `\overtyped{old}{new}` per the edition macro specification.

5. **English correspondence on `82_scan010` L26 (`\unsure{explicité|explicit.}` $\to$ `\unsure{explicité|explicit}`).**
   - *Case:* Removing the erroneous period in the French second alternative does not change the English phrasing `\unsure{made explicit|explicit}`, while lines 14, 16, and 20 of `82_scan010.tex` all update in both FR and EN.
   - *Decision:* Kept 1:1 line count and updated EN on every changed line where English wording or markup changed.
