# Open Decisions — Task 079_VI_F

1. **English-language source pages in both `fr/` and `en/`**
   - *Case*: All 12 pages of `079_VI_F` are English-language typescripts (`134-2` scans 137–143 are R. Brown's English translation of Grothendieck's 17–19 July 1975 letter to L. Breen; `134-3` scans 002–007 are pages 1–6 of Grothendieck's *Pursuing Stacks* written in English, with one French marginal instruction `pas à la ligne` on `134-3_scan003.tex` L31).
   - *Decision*: Keep the English manuscript text verbatim in both `out/pages/fr/` and `out/pages/en/`, mirroring every ink correction identically across FR and EN while preserving the existing EN translation of the French margin note (`no new line` on `134-3_scan003.tex` L31) and using French editorial labels inside FR `\illegible{checked: ...}` and English inside EN `\illegible{checked: ...}`.

2. **Typewriter `x`-outs across word spaces**
   - *Case*: On `134-3_scan002.tex` L48 (`\xout{axsuitable}`), `134-3_scan003.tex` L22 (`\xout{\unsure{structurexx}}`), `134-3_scan007.tex` L9 (`\xout{Workingxoutxaxtheoryxof}`), and `134-3_scan007.tex` L15 (`\xout{xxxx}` for `and`), Grothendieck typed continuous `x`s across inter-word spaces; the first pass misread those space-canceling `x`s as literal `x` letters inside the deleted words.
   - *Decision*: Transcribe the underlying words with normal spaces (`\xout{a suitable}`, `\xout{structure a}`, `\xout{Working out a theory of}`, `\xout{and}`), recording each correction in `EXTRA.tsv`.

3. **Stepped paragraph-break bracket vs. underline (`134-3_scan004.tex` L37–38)**
   - *Case*: Between `category.` and `It is here`, Grothendieck drew the same stepped double-upright paragraph-break mark used on `134-3_scan003.tex` L46 (`_| ||` with a top arm extending right above `It is`). The first pass transcribed its top and bottom horizontal arms as underlines (`equi\uline{valence''}` and `\uline{category.}`).
   - *Decision*: Remove both false `\uline` wrappers (`EXTRA-VI-C079043`, `EXTRA-VI-C079044`), keeping the existing paragraph-break markup `\handwritten{||}\margin{$\lrcorner$||}`.

4. **Ambiguous or multi-layered overstrikes left unguessed**
   - *Case*: On `134-3_scan003.tex` L21 (`space`), `134-3_scan005.tex` L16 (`that`), and `134-3_scan006.tex` L44 (`beautiful`), faint or triple-colliding under-strokes cannot be assigned to a single underlying character with certainty, while the final intended word is plain. On `134-3_scan004.tex` L18 (`hav\unsure{e}`), the final `e` is clipped at the scan edge.
   - *Decision*: Do not invent uncertain underlying characters; keep the plain final word where clear and retain `hav\unsure{e}` where the scan edge clips the letter.

5. **Slanted left-margin note (`134-3_scan005.tex` L28)**
   - *Case*: The long handwritten margin note dated `3.5.` runs diagonally up-right at roughly 50 degrees; the unrotated first pass misread `using only the ``source'' and ``target'' structure` as `using the ``nerve'' and ``forgetting'' \unsure{the structure}` and left five `\unsure` marks.
   - *Decision*: Rotate the crop by -50 degrees so the handwritten lines lie level, verify every word on the leveled image, save the rotated closeup as `EXTRA-VI-C079057.jpg`, resolve all five doubt marks, and preserve the author's unclosed opening parenthesis `(i.e. ... structure.` (flagged in `READING_FLAGS.tsv`).

6. **Author/typist slips retained diplomatically**
   - *Case*: Plain-ink mathematical and typographical slips (e.g., `$T/X$` for `$T/X_0$`, `$[0, 1]$` for `$[0, 1[$`, `$X_1$` for `$\tilde{X}_1$`, `is a manifold`, `homeomorphisms`, `non-étale`, `Giradd's`, `lacking,`, `would'nt`, etc.) are clearly visible on tight crops.
   - *Decision*: Retain the exact ink in the transcription (reverting silent normalizations such as `Giraud's` back to `Giradd's` and `lacking\overtyped{,}{.}` back to `lacking,`) and document all 21 plain-ink slips in `READING_FLAGS.tsv`.
