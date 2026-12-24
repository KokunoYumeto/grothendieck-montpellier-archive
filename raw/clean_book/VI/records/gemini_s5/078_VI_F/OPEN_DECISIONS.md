# Open Decisions (`078_VI_F`)

1. **`134-2_scan131.tex`, `134-2_scan134.tex`, `134-2_scan136.tex` foliation macros (`\margin{131}` vs `\mspage{\handwritten{130}}`):**
   - *Case:* The base files use `\margin{...}` on scans 131, 134, 136 and `\mspage{\handwritten{...}}` on scans 129, 130, 132, 133, 135 for the same bottom-left pencil foliation numbers.
   - *Options:* Unify macro syntax across untouched pages or leave macro-only conventions unchanged.
   - *Decision:* Left unchanged per archival guidance (macro syntax alone is not a reading discrepancy).

2. **English-language typescript pages (`134-2_scan020` and R. Brown translations `134-2_scan123`, `134-2_scan129`--`136`):**
   - *Case:* These pages are written in English; both FR and EN base files preserve the English text identically.
   - *Options:* Diverge FR/EN or apply identical diplomatic changes in both files.
   - *Decision:* Applied identical changes to both FR and EN files on every modified page (`134-2_scan020.tex`, `134-2_scan123.tex`, `134-2_scan133.tex`).

3. **Plain-ink typographical/mathematical slips in R. Brown's typescript (`134-2_scan123.tex`, `134-2_scan136.tex`):**
   - *Case:* Plain typed text contains clear mathematical/translation slips (`$F(Y) \to F(X)$` with dangling `$i \leq n$` on scan 123; `two closed strata`, omitted `$F_0$`, `$i_{1*}^*(F_1)$`, `$X \xrightarrow{i_1} X_1$`, and `true of $X_1$` on scan 136).
   - *Options:* Silently correct or preserve faithfully and flag.
   - *Decision:* Preserved exact typed ink in the transcription and logged all five slips in `READING_FLAGS.tsv` (`his slip`).
