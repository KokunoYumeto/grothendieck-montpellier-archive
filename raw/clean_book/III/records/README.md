# READERS III — Book III of the Montpellier manuscripts

This work assembles all **2,891 allocated scan identities** in Book III, with **2,891 French** and **2,891 English** page files, into the four requested forms. Work follows the required order: English maintenance, complete standard testing, then French reading, French full, English reading and English full, each checked before the next.

## Current status

Part A is complete: 85 English pages were updated against the current French, and 23 missing English page files were supplied. `CHANGES_EN.tsv` and the frozen translation evidence retain the exact work.

**Production 009 is closed and verified: 32 source files in 16 French/English pairs, with 56 exact journal operations.** All four batches passed their four-form local probes, content/line-ending checks, independent preservation replay and actual affected-page reviews before application. The application receipts are `evidence/APPLIED_production_{root,a,b,c}_014.json`, with the aggregate in `evidence/PRODUCTION_009_APPLICATIONS_ROOT.json`. All 28 fresh native cote/language/form tests across seven cotes pass, and the current global gate verifies all 72 cells and all 5,782 source bindings. There are no normalization edits, unreviewed lint warnings, integrity gaps, overflows above 2 pt, missing characters or unresolved printed scales below 70 percent. The minimum printed local scale is 0.71589283344393. `evidence/PRODUCTION_009_CONFIRMATION_C.json` and `evidence/PRODUCTION_009_INDEX_CLOSURE_A.json` bind the closed proof set. The cumulative source-preservation history contains 25 receipts, 308 ordered file transitions and 262 distinct repaired source files, with exact initial-to-current hash chains.

**There are 0/4 current accepted delivery forms.** Historical French reading acceptance r002 remains preserved for its captured sources. French full 002 is an unaccepted diagnostic, and both English whole books remain pending. No historical acceptance is promoted to the changed current sources.

French reading 014 is frozen and unaccepted: 1,406 physical pages, all 2,891 source identities, no overflow above 2 pt, no missing glyph, 22,298 linked visible marks, 180 footer backlinks and 72 passing navigation checks. Its complete 286-page review has 234 unique directly inspected pages and 52 strict whole-page RGB carries, including all 25 raw-overflow events on 38 pages. Eighteen issue pages are retained in that historical version; the applied 009 repairs address them and still require whole-book verification. Its 7,876-file immutable capture is bound by `evidence/UNACCEPTED_III_FR_lecture_014.json`.

Recovery after the environment interruption is verified: 99 private compile files and 205 old PDF backing targets have exact restored bytes and supported original metadata, with unchanged logical aliases and current guards. Checkpoint 08 was rebuilt normally with a truthful capture time, independently validated, and successfully saved; `evidence/READERS_III_checkpoint_08_SAVE.json` records its exact identity, 512,748,758 bytes and SHA-256. It is the latest confirmed checkpoint. The original failed local attempts, restart observations, reconstruction proofs and complete outgoing message remain documented.

French reading 015 produced no PDF: an incorrectly based preparation check stopped before the style copies, but an orchestration error still launched compilation, which failed on the missing private style. The failed tree and transcripts are retained in full. RIII047 records the exact diagnosis and the corrected validation of the adapter's `out/`-relative source paths and derived metadata.

**French reading 016 is built and audited, with visual review in progress.** Its 1,406-page PDF contains all 2,891 source identities, has no overflow above 2 pt, missing character or unsettled reference, and verifies all 22,298 linked visible marks, 180 footer backlinks and 72 navigation destinations. The minimum printed local scale is 0.71589283344393. There are 16 low-fill pages and 25 raw overflow events mapped to 37 physical pages, including events below the numerical tolerance. The complete current review union has 296 pages, including all sixteen production 009 repair identities and the historical issue contexts. `evidence/III_FR_lecture_016_AUDIT_CLOSURE_C.json` binds the actual clean build and audits; it is explicitly not an acceptance. The separately observed private compilation files are retained for the next scheduled checkpoint, with exact byte and dependency closure in `evidence/PRIVATE_CHECKPOINT09_016_VERIFIED_C.json`.

French full, English reading and English full follow in order after each preceding form is accepted. The task continues until all four current forms pass the final gate and the unchanged supplied checker prints `complete`.

No French manuscript reading has been corrected in this run. Markup/layout changes are journaled in `FIXES.tsv`, the chronological journals and exact inverse evidence. Suspected readings remain in `READING_FLAGS.tsv` for later scan decisions. No mathematical statement or manuscript reading was independently verified; `CHECK_EVENTS.tsv` contains its header and `none`.

## Contents

| Path | Purpose |
|---|---|
| `books/` | The four production PDFs, self-contained LaTeX masters, logs, style files and source/compile/link/scale manifests, added in the prescribed order |
| `pages/fr/`, `pages/en/` | Every allocated page in its current diplomatic transcription/translation and corrected markup |
| `CHANGES_EN.tsv` | Passage-level English maintenance and new-page translation record |
| `FIXES.tsv`, `journals/` | Consolidated markup/layout changes and chronological source journals |
| `STANDARD_TESTS.tsv` | Complete before/after cote test history; raw logs and snapshots are under `work/standard/` |
| `PAGES_IN_BOOK.tsv` | Final built-book coverage, derived from actual production artifacts; written as forms pass their audits |
| `READING_FLAGS.tsv` | Source readings left unchanged for a later scan-based decision |
| `TYPESETTING.md` | Before/after overflow, glyph, fill, scale and actual rendered-page review evidence for each PDF |
| `OPEN_DECISIONS.md` | Explicit treatment of schema gaps, printed sheets, word signs, layouts and other unresolved cases |
| `CHECK_EVENTS.tsv` | No mathematical checks claimed |
| `FEEDBACK.md` | What helped and what would improve a later run |
| `metadata/` | Explicit compact-record adapter, page dispositions and reversible French word-sign printing decisions |
| `evidence/` | Source hashes, exact replay reports, font evidence, gate reports, PDF measurements and actually viewed image ledgers |
| `scripts/` | This run's extraction, translation, testing, projection, building, auditing, packaging and restoration tools |
| `work/` | Diagnostic proofs, before/after logs, frozen source evidence and reproducible local probes |

## Scope and editorial decisions

The 18 cotes are 132, 138, 140-1, 140-2, 140-3, 140-4, 141, 142, 143, 144, 145, 146, 147, 148, 149, 159, 64 and 67. La Longue Marche supplies 1,583 allocated identities. Its five other indexed cover/blank scans are recorded explicitly as unallocated; they are outside the 2,891-page count. The French and English LM body text was extracted by its actual scanpage markers. Editorial packet scaffolding from the earlier English master was removed with an extraction ledger; the manuscript text and its readings were retained. The books point to the earlier independent LM edition as another edition.

All allocated independent printed sheets remain at their mapped positions in this all-pages run, with neutral provenance headings. The current request takes precedence over the historical recommendation to exclude them. This choice does not attribute those sheets to Grothendieck. Mixed printed supports bearing autograph mathematics remain intact.

In the French reading form, the short lexical barred-m/equals signs print as “même” according to the explicit, reviewed projection tables. The diplomatic page files remain unchanged, and the reading master retains the original token in ArchiveWord's first argument. Doubt marks and alternatives surrounding the sign remain in place. The full form prints the original signs.

In both reading editions, 180 repeated institutional footer blocks are retained word-for-word in a source-linked appendix after the scan index. Their literal payloads, wrappers and folios are preserved; the reading body and retained blocks reconstruct the source files exactly. The full forms keep every active footer inline, and 57 already commented footer records remain unprinted. `metadata/book_furniture.json`, its raw payload files and the book-specific furniture reports record the complete census and placement evidence.

## Rebuild

Unpack the original `READERS_III_part01.zip` into a directory named `READERS_III`, then unpack this deliverable over that directory. The supplied original edition tools, map, names, term rules and source inventory are rebuild dependencies; the unchanged originals are not duplicated here. Run commands from that directory.

If restoring a checkpoint or inspecting historical proof snapshots, first run:

```bash
python out/scripts/restore_work.py
```

Use a fresh extracted tree for restoration. During this live run, 233 old noncurrent standard-test PDFs use individually verified file aliases to another temporary volume; packages contain their ordinary bytes or exact reconstructible references at the original paths, so restored files need no external backing directory. The restorer deliberately refuses the live external-alias layout. The additional 28-file operation after production 009 is bound by `evidence/PARTB_OLD_PDF_RELOCATION_POST009_APPLIED_B.json`; all current jobs and proof guards remain unchanged.

This reconstructs omitted duplicate diagnostic files and immutable-baseline inputs from identical delivered bytes, the original attachment, or verified lossless PDF patches, checks their SHA-256 values and byte counts, and installs the two modified edition tools from `out/scripts/patched/`. Packages containing PDF deltas require the `zstd` command with `--patch-from` support (tested with Zstandard 1.5.7). `evidence/PACKAGING_DELTA_REFERENCES.tsv` records each base, patch and restored target; `evidence/PDF_SNAPSHOT_DELTA_FORMAT.md` documents the format. The restorer resolves these dependencies in order and rejects missing, corrupt or cyclic references. The source page deliverables, production books, reports and this run's programs are retained at their promised paths. `evidence/PACKAGING_FILE_REFERENCES.tsv` documents every omitted duplicate. Active diagnostic logs in a checkpoint can be captured prefixes; only completed hash-bound builds are described as completed work.

Use LuaLaTeX with the supplied archive/edition styles and their dependencies. The isolated TeX bootstrap instructions and package URL/SHA evidence are in `evidence/TEX_RUNTIME.md`, `TEX_RUNTIME.json` and `TEX_DEPENDENCY_ARCHIVES.tsv`. The runtime itself is reproducible and is not included in the ZIP. Existing system fonts, including Libertinus Serif and Noto Serif CJK JP where needed for the original source glyphs, are recorded by exact font evidence and production recorder manifests. The original `edition/tex_environment.py` supplies the isolated environment when running through the adapter.

Build one form at a time:

```bash
python out/scripts/book_adapter.py --form FR_lecture --compile
python out/scripts/book_adapter.py --form FR_complet --compile
python out/scripts/book_adapter.py --form EN_reading --compile
python out/scripts/book_adapter.py --form EN_full --compile
```

For this run, each form is audited and visually checked before the following command is executed. Rebuilding alone does not reproduce an assertion of visual review; the delivered review ledgers bind the PDF/image hashes that were actually inspected. The master `.tex` files are self-contained and can also be compiled directly beside the delivered styles in a compatible TeX environment.

The final required command is the unchanged supplied checker:

```bash
python tools/check_readers.py out
```

The final package is created only after it prints `complete`, in addition to the more detailed production gates. `scripts/final_delivery_gate.py` also requires the newest valid immutable acceptance revision for all four forms, complete all-overflow visual supplements, current PDF and source hashes, all 11,564 physically backed presence rows, the fresh 72-cell Part B proof and the unchanged supplied checker. A newer revision names its exact predecessor; prior certificates and their captured evidence remain unchanged. `scripts/package_readers.py --mode final` applies that gate and checks the validated bytes while writing the final archive. If the working volume lacks room, `--output-directory /absolute/existing/directory` selects another local volume while preserving the filename and all guards. The same option is available for a checkpoint only when its scheduled 45-minute interval has elapsed; see `evidence/PACKAGE_OUTPUT_DIRECTORY.md`. A persistent save receipt is still required after creation.

## Provenance and messages

The run is `READERS_III_20261204`, performed by GPT-6 Astra Pro in ChatGPT. This environment does not expose a numeric/named reasoning-effort setting; none is invented. Supplied model credits and LM attribution are retained. The compact record table does not assign individual translators to every inherited English page, so the limitation is explicit in the credits.

Google Drive is unavailable in this session without installing or authorizing a connector. No setup, approval or confirmation is opened. No incoming telegram has been taken in. Checkpoint messages are included in each checkpoint ZIP, and the task continues without Drive access. The first checkpoint interval began at 2026-12-04 19:55:20 UTC; each later 45-minute deadline is recorded from the preceding actual capture time in `work/run_state.json`. Checkpoints have new sequential names; earlier checkpoint ZIPs are never nested in later packages.

## Retired stale full002 working aliases

The unaccepted French full attempt002 is preserved in `work/production_attempts/III_FR_complet_002_unaccepted/`, including its exact PDF, master, logs, reports and visual evidence. Its 24 duplicate generated working aliases under `books/` were retired to recover space; they are not current full-form deliverables. Shared styles, sources, the private002 tree and every historical snapshot remain untouched. `evidence/RETIRED_FULL002_CANONICAL_ALIASES_C.json` and its bound plan map each former path to retained bytes with its hash, original mode and timestamp. Checkpoint restoration restores those captured paths; recreating the retired working aliases is a separate exact-copy operation. A later successful full003 build will publish new canonical files.
