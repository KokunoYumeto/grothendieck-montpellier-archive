# Clean-book working texts, records and masters (`raw/clean_book/`)

Each subfolder holds the newest per-page French (`pages/fr/`) and English (`pages/en/`) transcriptions, scan-checking records (`records/`), and Edition-11 LaTeX masters/logs (`books/`) for one book of the Montpellier archive edition.

| Book | Status | Latest checkpoint / final | Edition-11 PDFs vs. `pages/` | Provenance & files |
|---|---|---|---|---|
| **D** (*Esquisse d'un programme*) | **Finished** | Final (4 Dec 2026) | Synced (unchanged from edition-2..10) | [SOURCE.md](D/SOURCE.md) · [`pages/`](D/pages/) · [`records/`](D/records/) · [`books/`](D/books/) |
| **I** (Elements, continued) | **Finished** | Final + Edition-5/6/7 fixes (22–23 Dec 2026; 20,800 / 20,800 decided; 12,177 live marks in `REMAINING.tsv`, 0 placeholders) | Synced (unchanged from edition-7..10) | [SOURCE.md](I/SOURCE.md) · [`pages/`](I/pages/) · [`records/`](I/records/) · [`books/`](I/books/) |
| **II** (Cohomology and motives) | **Finished** | Final + Edition-4/5/6 crop-verified patches (7–22 Dec 2026; 21,177 / 21,177 decided; 14,320 live marks) | Synced (unchanged from edition-6..10) | [SOURCE.md](II/SOURCE.md) · [`pages/`](II/pages/) · [`records/`](II/records/) · [`books/`](II/books/) |
| **III** (The Long March) | **Finished** | Final (22–23 Dec 2026) — 11,440 / 11,440 listed places decided + all 258 / 258 single-read pages re-read (`records/gemini_s5/002`–`044_III_F`, 1,046 fixes; 4,308 live marks in `REMAINING.tsv`) | Synced (unchanged from edition-7..10) | [SOURCE.md](III/SOURCE.md) · [`pages/`](III/pages/) · [`records/`](III/records/) · [`books/`](III/books/) · [`metadata/`](III/metadata/) |
| **IV** (Maps and polyhedra) | **Tier-1/2 + Single-Read Complete (23 Dec)** | Checkpoint 66 + Edition-4/5/6 fixes + all 148 / 148 single-read pages re-read (`records/gemini_s5/050`–`074_IV_F`, 511 fixes; 2,500 / 14,309 listed places decided; 0 Tier-1/Tier-2 and 0 single-read pages left; 373 checked marks in `REMAINING.tsv`) | Synced (unchanged from edition-8..10) | [SOURCE.md](IV/SOURCE.md) · [`pages/`](IV/pages/) · [`records/`](IV/records/) · [`books/`](IV/books/) |
| **V** (Tame topology & forms) | Stopped (15 Dec) | Checkpoint 103 + Edition-4/5/6 fixes (13–22 Dec 2026; 5,153 / 14,451 decided; all 84 single-read pages re-read; 0 Tier-1/Tier-2 left) | Synced (unchanged from edition-6..10) | [SOURCE.md](V/SOURCE.md) · [`pages/`](V/pages/) · [`records/`](V/records/) · [`books/`](V/books/) |
| **VI** (Stacks and derivators) | **Tier-1/2 Complete + Single-Read Batches 1–3 (24 Dec)** | Checkpoint 101 + 436 Tier-2 (`055`–`077_VI_P`) + `157-2` + `134-8/53` + **360 / 1,115 single-read pages re-read** (`records/gemini_s5/076`–`106_VI_F`; Batch 3: 1,229 fixes) (2,411 / 27,365 unique places decided; 0 Tier-1/Tier-2 left; 755 single-read pages left; 583 checked marks in `REMAINING.tsv`) | Synced (rebuilt 24 Dec 2026 from `pages/`) | [SOURCE.md](VI/SOURCE.md) · [`pages/`](VI/pages/) · [`records/`](VI/records/) · [`books/`](VI/books/) |
| **W** (The workshop) | **Finished** | Final + edition-3 title fixes + Edition-5 front-matter & `1/040` fix (6–22 Dec 2026; 5,343 / 5,343 decided; 3,080 live marks) | Synced (unchanged from edition-5..10) | [SOURCE.md](W/SOURCE.md) · [`pages/`](W/pages/) · [`records/`](W/records/) · [`books/`](W/books/) |

See [edition/EDITION_11/README.md](../../edition/EDITION_11/README.md) for the release summary and [README.md](../../README.md) for project-wide attribution and rights.

## Changed since edition 11

These page files are newer than the PDFs of edition 11 (24 December 2026); the next edition will have them (Claude Opus 5.6 at effort max):

- **Book VI:** 17 corrected readings on 14 pages, French and English, each checked on the scan: [`VI/records/reader_corrections_20261224/`](VI/records/reader_corrections_20261224/).
- **Books I, II, III, V and W, English only:** idioms that had been translated word for word, on 7 pages ("putting my feet in my own dishes", "like hair in soup"): [`IDIOMS_20261224.tsv`](IDIOMS_20261224.tsv).
