# The text of record: our best reading of every page

One file per scan, `pages/<cote>/<cote>_scanNNN.tex`, in the archive's macros: `\unsure{a|b}` a doubtful place with the readings the ink allows, the favoured one first; `\illegible{...}` and `\ill{...}` ink not read, `\illegible{checked: ...}` a place checked on the scan and found indecipherable; `\deleted{...}` what he struck out; `\inserted{...}` what he wrote in.

Each page is the best reading we have of it, taken from the readings of the page in this order: a book run's final checked against the scans, a second reading against the scan, the settling of its doubtful places, a reading by Claude, the fix passes, a first reading. `MANIFEST.tsv` gives for every page the reading it comes from and the placed corrections it carries; `TO_PLACE.tsv` the corrections not yet placed. 14047 pages, as of 5 December 2026. The books of the edition are made from these pages; the runs now checking each book against the scans write into `raw/clean_book/<book>/`.

AI-transcribed and AI-read against the scans of the Université de Montpellier, Fonds Alexandre Grothendieck (<https://grothendieck.umontpellier.fr/>). Rights: as in the repository's README.
