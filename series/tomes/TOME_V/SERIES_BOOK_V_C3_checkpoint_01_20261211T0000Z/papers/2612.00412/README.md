# Standalone working revision of 2612.00412

This folder contains the full 98-page manuscript, its complete LaTeX source, bibliography, exact graph code, computation outputs and review records. It is a writer-complete revision awaiting the full standalone nonwriter review. No submission or publication has been performed.

## Reading the paper

Open `main.pdf`. The main mathematical conclusions appear in the title, abstract and introduction. The complete finite-band dependency repair is in Appendices A and B. `PROOFREAD_INPUT_HASHES.json` binds all 23 mathematical source inputs to the current PDF; `WRITER_PROOFREAD.md` gives the actual complete writer reading, and `records/standalone_repair_build/VISUAL_REVIEW.json` records actual inspection of all 98 final pages.

`PROVENANCE.tsv` covers 75 numbered environments and two paper-level dependency/question rows. The new appendix entries, revised finite-band entry and current paper-level entries are awaiting the complete standalone nonwriter review. The added row for pre-existing Remark 14.4 corrects a prior coverage omission; it is not a new mathematical result.

## Building

The source uses LuaLaTeX, BibTeX, standard LaTeX packages and `plainnat`. Run these commands from this folder, one after another:

```sh
lualatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
lualatex -interaction=nonstopmode -halt-on-error main.tex
lualatex -interaction=nonstopmode -halt-on-error main.tex
```

The actual checked build used an explicit output directory, as recorded in `records/standalone_repair_build/BUILD_RESULT.json`, and the session's prebuilt LuaLaTeX format. Its final PDF is byte-identical to `main.pdf`. The exact session orchestration is retained one directory above this paper in `build_revision.py`. Its explicit local cache and source paths describe that session; the ordinary commands above use a normal installed LuaLaTeX distribution. No custom mathematical source outside this folder is required.

## Code and evidence

`code/README.md` explains the exact stable-graph enumerator and its three command-line arguments. All ten original JSON outputs and the current exact-code replay are in `records/computations/`. The all-genus mathematical proof remains printed in full.

`SOURCE_ACCESS.md` records precise human locators, the bibliography's original verification annotations, and the actual reading limits. Every original verification note also remains verbatim in a nonprinted `annotation` field of the same BibTeX entry. Necessary mathematical versions and locators remain visible in the printed bibliography.

`records/standalone_repair_history/` preserves prior proofread files, the exact earlier hold, independent frozen derivations and post-freeze comparison records. These records retain their original scope, reader and dates. They do not automatically authorize this revised standalone text. The exact complete baseline archive and transformation scripts are preserved one directory above this paper.

Human primary PDFs, image extracts, unrelated source archives, `source_blocks/`, `hughes_author_pages.json`, `validation_stage/` trees and generated caches are not part of this standalone deliverable. The external primary URLs, hashes and locators are recorded instead.

## Authorship and status

GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V. The newly authored exposition is dedicated under CC0 1.0; cited works retain their holders' rights. No human expert review or proof-assistant verification is claimed. See `GATES.md`, `DEPOSIT.md` and `PROOFREAD.md` for the current review hold.
