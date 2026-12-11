# Building the two editions

With a complete LuaLaTeX installation and the original source package unpacked, run:

```bash
python code/build_editions.py --package /absolute/path/to/unpacked/TOME_VI_B
```

The script uses the source package's unchanged `tools/fill_his.py`, `hislayer.sty`, and `archive.sty`. Those supplied tools are intentionally not copied into this output ZIP. It writes the passages requested in `HIS_PASSAGES.tsv`, compiles both editions with LuaLaTeX and BibTeX, and records the actual commands and diagnostics in `build/BUILD_AUDIT.json`. Source citations, selected manuscript passages, and our comments are part of the requested edition; full source books, papers, and scans are excluded.

The execution environment initially had the LuaHBTeX binary and most LaTeX files but lacked an available format, filename databases, the Lua font-loading package, and usable font maps. The run repaired only a temporary private TeX tree, without modifying the supplied archive style. The main text uses Latin Modern. The archive style also loads Libertinus Serif for its supported character repertoire.

Runtime-only recovery used Debian `texlive-luatex_2024.20250309-1_all.deb`, CTAN font-loading sources, `ulem.sty`, and the Libertinus Serif font. Their download URLs and hashes are retained in the runtime receipts. These third-party packages are not deliverables. A normal complete TeX Live installation supplies them directly.

The completion checker must be run separately, from this tome directory:

```bash
python /absolute/path/to/unpacked/TOME_VI_B/tools/tome_done.py /absolute/path/to/unpacked/TOME_VI_B
```

A successful build does not imply a completed tome or a passed visual review. Pending inventory rows remain pending, and no placeholder verdicts are inserted to satisfy the checker.

The driver also runs our `code/align_his.py` after the unchanged supplied extraction. The selected French and English page files do not have matching physical line numbers. `HIS_ALIGNMENTS.tsv` supplies the exact independent English ranges; the alignment receipt hashes the source page and generated block. This step is essential for the bilingual edition.

## Restored archive-link helper

The supplied reader style also needs the public `archive_links.lua`, which is absent from the input ZIP. The 10 December recovery uses the unchanged helper from `KokunoYumeto/grothendieck-montpellier-archive`, path `raw/clean_book/II/books/archive_links.lua`, pinned git blob `b3b6ca0445856422412e79da9c1b77e0a39bc12d`, SHA256 `3e4e75b697105df2491f1829dd73bb2bf03f714b9c02086e64022299460cdfad`. Put it in a TeX-searchable runtime directory. The helper is a runtime dependency and is not bundled with the deliverables; the precise download and private-runtime receipts are retained in `records/runtime_recovery_20261210/`. This recovery does not claim byte identity with the lost earlier runtime.
