# Book VI, packet 073_VI_P

These AI-produced diplomatic corrections cover 39 places (`VI-002302` through `VI-002340`) on 12 scans of Alexander Grothendieck's handwritten manuscript, Montpellier, cote `157-2` (*Les Dérivateurs*). 33 were read directly, 3 inferred, 3 left open, and 0 marked indecipherable. The counts for `not on the page`, `already in the text`, and `superseded` are all zero.

Both language trees contain changed pages for scans 190, 191, 192, 198, 199, 200, 201, 202, 363, 364, 365, and 366 (12 French and 12 English files, 31 changed lines in each language). Each French correction is carried into the corresponding English source line without altering page line counts.

`DECISIONS.tsv` links each reading to an enlarged Pillow crop with its source coordinates (`closeups/VI-002302.jpg` through `closeups/VI-002340.jpg`, 39 files, with `VI-002314.jpg` rotated 42 degrees clockwise so the slanted marginal note lies level). The 39 decisions have 39 check events (`who = GEMINI_S5:073_VI_P`, `date = 2026-12-22`, `type = targeted proof check`) and 39 sequential entries in each of `CHANGES_FR.tsv` and `CHANGES_EN.tsv`, where `french_change` matches the decision ID. `READING_FLAGS.tsv` records six authorial slips preserved intact in the diplomatic text (scans 191, 192, 198, 201, and two on scan 364).

Each of the 12 scans was inspected once as a coordinate-indexed whole sheet for context and comparison glyphs, followed by individual enlarged close-ups (`2x` to `4x`, cut at under 40% of scan width and capped at `<=700px`) and zoomed comparisons against confirmed strokes on the same and neighbouring sheets.
