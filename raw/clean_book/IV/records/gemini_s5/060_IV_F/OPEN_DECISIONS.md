# Open Decisions — 060_IV_F

1. **Rotated thesis defense notices (`77_scan075`, `077`, `079`, `081`):**
   - *Case:* All four reused sheets are scanned upside down.
   - *Decision:* Rotated all four full-resolution scans 180 degrees in temporary `_strips/rot180/` and verified every printed word, underline, accent, and signature right-side-up; closeups saved to `out/closeups/` are also oriented right-side-up for legibility.

2. **Consistent stencil signature resolution (`E. Siau` on `77_scan075`, `077`, `079`, `081`):**
   - *Case:* Base files marked `\handwritten{\unsure{E. Siau|E. Si}}` on all four notices.
   - *Decision:* Resolved to `\handwritten{E. Siau}` on all four pages: the rotated closeups show the same official stencil signature `E. Siau` with paraph directly above typed `\uline{E. SIAU}`.

3. **Unresolved struck opening words (`77_scan116.tex` L15):**
   - *Case:* `\deleted{\unsure{Passant aux} cônes épointés...}` has a thick horizontal strike running right through `assant aux`.
   - *Decision:* Kept `\unsure{Passant aux}` unchanged because the letters under the bar are not all plain on the tight closeup.

4. **Grothendieck's algebraic sign slip on `77_scan117.tex` (L35, L36, L48):**
   - *Case:* On L35–36, Grothendieck plainly writes $\det(s-u) = s^2 + \det u$ and $\det\beta = t^2 + \det v$ (omitting $-s\operatorname{tr}u=-2s^2$), which propagates into minus signs on L48.
   - *Decision:* Preserved his plain ink verbatim in the transcription and documented the exact sign error in `READING_FLAGS.tsv` (`his slip`).

5. **French-only secretarial spelling correction (`77_scan081.tex` L25):**
   - *Case:* `phylogénétique` -> `phyllogénétique` fixes a silently normalized double-l typo in the typed French abstract without changing the English word `phylogenetic` (while L35 updates EN for `E. Siau`).
   - *Decision:* Applied in FR and logged in `EXTRA.tsv`, `CHANGES_FR.tsv`, and `READING_FLAGS.tsv` (`his slip`).
