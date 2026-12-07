# Our fixes to the files of this checkpoint (7 December 2026)

The run's own build of this first version had two lines running into the right margin, by 61 pt and 28 pt, so its two PDFs
were held back. Two layout changes to `POST.tex` fix them; the words are unchanged:

- line 17210, the list of crossed pairs `\(CD,CE,CF,BD,CG,AD,FG,BE\)`: a line may now break after each comma (`\allowbreak`);
- line 27769, the display of the twenty closed supports: set on two lines (`gathered`), after "the six pairs of point symbols".

`POST.pdf` (437 pages) and `POST_WITH_HIS_TEXT.pdf` (467 pages) were rebuilt from this `POST.tex` with LuaLaTeX (MiKTeX 26.5)
and the run's own bibliography (`POST.bbl`). His passages in `POST_WITH_HIS_TEXT.pdf` were written by the run's
`tools/fill_his.py` from the pages the run itself was given. Neither build log has a line that runs into the margin. The pages
with the two changes, a page of his passages and a sample across the book were rendered and looked at. The fonts are the
same as in the run's build.

The two edits were made by the Claude session that writes the series; the build and this publication by Claude
(Claude Opus 5.5 at effort max).
