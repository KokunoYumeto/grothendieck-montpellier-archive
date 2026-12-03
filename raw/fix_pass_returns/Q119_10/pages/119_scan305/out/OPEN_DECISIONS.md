The typescript splits three words at the right margin. Both readings give the same letters. I retain the visible hyphen and the base transcription’s line division in each case.

At P01, P02, P03, readings.py folded the source newline following a LaTeX percent sign into a space. This made the next words a TeX comment. I restored the source newline in each selected entry of out/.internal/letters.json, keeping the single-line TSV notation. I ran apply.py again and compared the regenerated page with the source text selected at these places.
