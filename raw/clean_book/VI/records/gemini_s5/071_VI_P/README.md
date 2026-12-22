# Book VI, packet 071_VI_P

These AI-produced diplomatic corrections cover 40 places (`VI-002262` through `VI-002301`) on 21 scans of Alexander Grothendieck's handwritten manuscript, Montpellier, cote `157-2` (*Les Dérivateurs*). 33 were read directly, 5 inferred, 0 left open, and 2 marked indecipherable. The counts for `not on the page`, `already in the text`, and `superseded` are all zero.

Both language trees contain changed pages for scans 110, 111, 112, 148, 149, 151, 153, 155, 156, 157, 158, 159, 160, 162, 173, 174, 175, 176, 177, 188, and 189 (21 French and 21 English files, 36 changed lines in each language). Each French correction is carried into the corresponding English source line without altering page line counts.

`DECISIONS.tsv` links each reading to an enlarged Pillow crop with its source coordinates (`closeups/VI-002262.jpg` through `closeups/VI-002301.jpg`, 40 files). The 40 decisions have 40 check events (`who = GEMINI_S5:071_VI_P`, `date = 2026-12-22`, `type = targeted proof check`) and 40 sequential entries in each of `CHANGES_FR.tsv` and `CHANGES_EN.tsv`, where `french_change` matches the decision ID. `READING_FLAGS.tsv` records four flags: one recurring transcription misreading (`\gamma` transcribed as `\sigma` on non-assigned lines of scans 110 and 111) and three authorial slips kept faithful in the diplomatic text (scans 151, 188, and 189).

Each of the 21 scans was inspected once as a coordinate-indexed whole sheet for context and comparison glyphs, followed by individual enlarged close-ups (`2x` to `4x`, cut at under 40% of scan width and capped at `<=700px`) and same-hand side-by-side comparisons against confirmed letters and signs across cote `157-2`.
