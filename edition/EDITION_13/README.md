# Edition 13 of the books (24 December 2026)

The release [edition-13](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/releases/tag/edition-13) holds every book of the edition in all four forms: a French reading form (`FR_lecture`), a French full form (`FR_complet`), an English reading form (`EN_reading`) and an English full form (`EN_full`), 32 PDFs in all. Edition 13 delivers **Batch 5 of Book VI's line-by-line single-read scan verification (`117_VI_F`–`126_VI_F`, 120 more pages -> 600 / 1,115 single-read pages completed; 515 remaining)**, completing all remaining single-read pages of cote `134-7` (`112/112`) and opening `134-8/2, 6–27`, **and** compiles into PDFs both of Claude Opus 5.6's 24 December 2026 text updates (`VI/records/reader_corrections_20261224/`: 17 scan-checked readings on 14 Book VI pages; `raw/clean_book/IDIOMS_20261224.tsv`: 7 English idiom corrections across Books I, II, III, V and W). In total, **14 PDFs** were rebuilt on 24 December 2026 (Book VI × 4 + Books I, II, III, V, W English × 2); the other **18 PDFs** (Books D and IV × 4 + Books I, II, III, V, W French × 2) carry forward their verified Edition-12 files unchanged.

| Book | Text | Date on the title page | PDFs | Pages (FR reading, FR full, EN reading, EN full) |
|---|---|---|---|---|
| The front door: *Esquisse d'un programme* | its run's final | 2026-12-04 | edition-2..12 files (unchanged) | 59, 59, 56, 57 |
| Book I: Elements, continued: schemes, groups and cohomology | finished + Edition-7 p. 2 cleanup + 2 EN idiom fixes (`IDIOMS_20261224.tsv`) | 2026-12-22 | FR unchanged (ed-7..12); EN rebuilt here | 1,217, 1,401, 1,222, 1,409 |
| Book II: Cohomology and motives | finished + Edition-6 patches + 1 EN idiom fix (`IDIOMS_20261224.tsv`) | 2026-12-22 | FR unchanged (ed-6..12); EN rebuilt here | 1,105, 1,238, 1,110, 1,256 |
| Book III: The Long March: Galois, Teichmüller and anabelian geometry | finished + 2 EN idiom fixes (`IDIOMS_20261224.tsv`) | 2026-12-22 | FR unchanged (ed-7..12); EN rebuilt here | 1,410, 1,519, 1,422, 1,533 |
| Book IV: Maps and polyhedra | cp66 + Wave-1 + all 148/148 single-read pages verified | 2026-12-22 | edition-8..12 files (unchanged) | 968, 1,057, 976, 1,067 |
| Book V: Tame topology and the geometry of forms | cp103 + Edition-6 patches + 1 EN idiom fix (`IDIOMS_20261224.tsv`) | 2026-12-22 | FR unchanged (ed-6..12); EN rebuilt here | 688, 757, 688, 762 |
| Book VI: Stacks and derivators | cp101 + Codex + 436 Tier-2 + `157-2` + `134-8/53` + `reader_corrections_20261224` + **Batches 1–5 (600/1,115 single-read pages)** | 2026-12-22 | all 4 rebuilt here from `pages/` | 1,807, 1,957, 1,811, 1,961 |
| The workshop: early work, documents and other writings | finished + Edition-5 fixes + 1 EN idiom fix (`IDIOMS_20261224.tsv`) | 2026-12-22 | FR unchanged (ed-5..12); EN rebuilt here | 582, 620, 579, 621 |

## What changed since Edition 12

- **Book VI (*Stacks and derivators*) single-read pass — Batch 5 complete (600 / 1,115 single-read pages done; 515 remain):**
  - Completed line-by-line visual second reading of **120 more single-read pages** (finishing all remaining single-read pages of `134-7` [`134-7/17–113`, all `112/112` complete] and covering `134-8/2, 6–27`; 5,554 FR lines) across **10 packets** (`117_VI_F`–`126_VI_F`) against 3–4 overlapping horizontal strips per full-resolution Montpellier scan plus tight enlarged closeups (`<= 700 px`) for every change.
  - **Exact counts:** **1,771 scan-verified EXTRA fixes** (`1,718` high confidence, `53` medium, `0` low) across **119 French and 119 English pages** (1,771 FR and 1,771 EN change rows; exact 1:1 line counts; `10/10` packets verified `problems: 0` on `check_bookVI_return.py` + 10/10 S5 visual closeup spot-audit).
  - **Records & ledgers:** `raw/clean_book/VI/records/FULL_READ.tsv` expanded from `480` to **`600`** rows (`515` single-read pages remain across `43` tasks `127_VI_F`–`169_VI_F`); all `80` privacy-scrubbed Batch-5 packet records staged in `raw/clean_book/VI/records/gemini_s5/<task>/`; `raw/clean_book/VI/records/REMAINING.tsv` updated cleanly from `752` to **`897`** checked marks (`297` open, `600` indecipherable; `17` resolved marks removed and `162` newly verified indecipherable marks added without altering unvisited Tier 3–5 places); **`513`** newly verified Book VI authorial ink slips logged in `raw/text_of_record/AUTHORIAL_SLIPS.tsv` alongside Claude's restored `READER-VI-RF01` row (`1,823` total).
  - **Master badge & checked-note updates:** flipped exactly the `120` verified Batch-5 pages' `\ArchiveContext{...}{1}` -> `{0}` across all 4 Book VI forms (leaving exactly `515` `{1}` flags and keeping Book VI's page-2 `première lecture` / `first reading` legend intact), and lifted all `\illegible{checked: ...}` descriptions in full forms cleanly to `\ArchiveCheckedPointer{n}` + end-of-scan notes.
- **Book VI 24 December scan-checked corrections compiled into PDFs (`ce39055bb2` / `VI/records/reader_corrections_20261224/`):**
  - Spliced all **14** scan-checked Book VI pages (`19/31, 32, 78, 79`, `134-2/36, 79`, `134-3/16`, `134-8/59`, `135/26, 36`, `161-3/31, 39, 43`, `162-5/48`; 17 readings verified on the scans by Claude Opus 5.6) into all 4 Book VI Edition-13 masters and PDFs (total `133` pages spliced per Book VI form: `119` Batch-5 + `14` reader-correction pages), and restored `READER-VI-RF01` in `AUTHORIAL_SLIPS.tsv`, the 14 `french_sha256` hashes in `STATUS.tsv`, and the provenance note in `VI/SOURCE.md`.
- **Books I, II, III, V and W English idiom corrections compiled into PDFs (`710026afd2` / `raw/clean_book/IDIOMS_20261224.tsv`):**
  - Spliced all **7** English idiom-fixed pages (`I`: `22/28`, `36/27`; `II`: `130/29`; `III`: `140-3/456`, `140-3/486`; `V`: `156-7/70`; `W`: `157-4/111`; edited by Claude Opus 5.6) into all **10** English reading and full masters and rebuilt their PDFs.
- **Synchronized ledgers:** all `238` Batch-5 modified `clean_book` page files (119 FR, 119 EN) propagated across `raw/clean_book/`, `raw/text_of_record/`, and `raw/english_layer/`; all `133` touched Book VI FR page `french_sha256` hashes (119 Batch-5 + 14 `ce39055bb2`) synchronized in `raw/english_layer/STATUS.tsv` (`13,957 / 13,957` `English, current`).

## How it was made and verified

- **Rebuilt here (14 PDFs: Book VI × 4 + Books I, II, III, V, W English × 2):** compiled on 24 December 2026 by Gemini 4 Neon (Google) at extra high effort using MiKTeX LuaLaTeX (`-no-shell-escape --disable-installer`, 3–5 passes until `.aux`/`.toc`/`.out` settled) from block-spliced Edition-13 masters preserving all layout overrides. Every build log verifies **0 TeX errors**, **0 missing characters**, **0 undefined references**, **0 overfull boxes > 2 pt** (maximum across all 14 rebuilt PDFs `1.929 pt` in `VI_EN_full`), **0 unlinked archive markers**, and **0 private-data hits**. Full PyMuPDF inspection across all 32 PDFs verifies **0 physical page-edge clips**, **0 raw LaTeX title strings**, **0 blank pages**, **0 broken internal links**, `p2_has_first_reading = False` on **7 of 8 books** (`D, I, II, III, IV, V, W`) and `True` on Book VI, and embedded Type-1 `BBOLD10`/`BBOLD7` across all 24 `I–VI` PDFs; 16 rendered QA PNGs (12 Batch-5 + 2 `ce39055bb2` + 2 `710026afd2`) were visually inspected before release.
- **Unchanged finals / Edition-12 carry-forwards (18 PDFs: Books D and IV × 4 + Books I, II, III, V, W French × 2):** byte-identical to Edition 12.

## What still remains open

- **Finished books (5 of 8):** **D, I, II, III, W** (every listed doubtful place decided and every single-read page read twice against its scan).
- **Single-read pages complete (7 of 8):** **D, I, II, III, IV, V, W** (`0` single-read pages left); only **Book VI** has single-read pages left (**515**, across `43` tasks `127_VI_F`–`169_VI_F`).
- **Tier-1 and Tier-2 status across all 8 books:** **0 Tier-1 and 0 Tier-2 live mathematical doubt places remain anywhere in the archive.**
- **Stopped 15 December lower-tier (Tier 3–5) listed-place backlogs (Books IV, V, VI only):**
  - **Book IV:** **11,809** lower-tier listed places left; **0** single-read pages left.
  - **Book V:** **9,298** lower-tier listed places left; **0** single-read pages left.
  - **Book VI:** **24,954** lower-tier listed places and **515** single-read pages left (`43` tasks `127_VI_F`–`169_VI_F`).

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription, translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.
