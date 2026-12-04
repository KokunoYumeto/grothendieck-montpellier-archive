# Our reading of the first version of Book III (4 December 2026)

Read by the archive session (Claude Opus 5.5 at effort max) on 4 December 2026, the day it came back.

## What stands

- Every one of the 1,297 pages is read, with a row each and the reading notes per cote.
- 87 lines of thought and 234 results cited.
- A "New findings" section opens the book, each item with its status and the page of its proof.
- About 95,000 words, 180 pages, no overfull box.
- The finish checker prints `complete`.
- The proofs are explained in prose with exact citations, and that reads well. Keep the style, and add an outline before every proof longer than about half a page, as the readers' paragraph of the prompt asks.

## What changes in this version

- **The front matter.** It sends the reader to our transcription on GitHub and mentions the separate reader. The Hexagon version now
  does neither:
  - it says it is dedicated to the public domain under CC0 1.0;
  - it cites his manuscripts by cote and page in the Montpellier archive;
  - the GitHub version's front matter goes in `HIS_FRONT.tex`.
- **The 28 passages** keep their places and get their `commentary`.
- **Our research this version did not have:**
  - `index/ENTRIES_PART_III.tsv`: every result and claim of our runs on these subjects, 10,841 entries;
  - the volumes' own inventories in `volumes/*/INVENTORY.tsv`.
  
  Results with proofs that no volume of the first package took in:
  - the Selmer and Ogg series (SER_SELMER_OGG, 355 entries);
  - KTOWER (183);
  - DELTA23 (137);
  - K17 (124).
  
  About 2,700 claims of the Longue Marche runs and the dossiers were never taken into a volume: they are material for
  `RESEARCH_DIRECTIONS.tsv`.
- **`READING_FLAGS.tsv` (135 rows)** is ours to decide on the scans. Do not re-read for it.
