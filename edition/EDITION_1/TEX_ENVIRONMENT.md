# TeX environment and portable dependencies

The edition is built with LuaLaTeX and ordinary TeX Live packages. A complete current TeX Live installation can run the supplied scripts without reproducing any of the execution host’s repairs. No unpublished font, reader-specific plugin, external Lua module, or downloaded manuscript image is needed by `archive.sty` or `archive_links.lua`.

The package uses the standard LaTeX and AMS mathematics stack; `fontspec` and Latin Modern for Unicode text; `mathrsfs`; `mathtools`; TikZ and `tikz-cd`; `graphicx`; `geometry` supplied by the document; `pdflscape` for explicit local landscape layouts; `hyperref`; and the standard LuaTeX underline/color packages `lua-ul` and `luacolor`. `lua-ul` brings its normal TeX Live Lua dependencies. Libertinus Serif supplies the isolated Cyrillic proper name. The source of truth for the exact package list is the `RequirePackage` section of `archive.sty`.

The companion `archive_links.lua` uses LuaTeX’s own node, font, attribute, and PDF interfaces plus the callback machinery already supplied by LaTeX. It must be next to the generated master, as the builder arranges. It creates the scan URI annotations and writes the link and scale audit files. The package deliberately uses `fontspec` with `no-math`, preserving the traditional encoding of legacy math accent commands in the source. It also loads the standard `rsfs` font map explicitly.

## Repairs specific to this execution host

The initial host contained an incomplete TeX installation: the LuaLaTeX format, several ordinary package dependencies, and usable font filename databases were absent. Missing standard TeX Live packages were installed locally, a LuaLaTeX format was generated, and a user font database was built. The fetched dependency archive filenames and SHA-256 checksums are recorded in `reports/TEX_DEPENDENCY_ARCHIVES.tsv`. These were installation repairs; no alternative implementation was substituted for manuscript macros and no compiler errors were suppressed.

`tex_environment.py` is an optional compatibility helper for that host. It first asks `kpsewhich` to find `cmr10.tfm`. If the ordinary lookup succeeds, it leaves the caller’s environment unchanged. Otherwise it first supplies the existing user filename database and, only if needed, a direct-search list of existing standard TeX trees. It never installs packages or changes the user’s home directory. The edition builder and test scripts call the helper so that the host repair is reproducible; the generated TeX documents themselves have no dependency on it.

## Verification boundaries

Missing glyphs are fatal (`tracinglostchars=3`). Printed overfull boxes and actual resize ratios are audited separately from compilation success. Only the discarded marginal-note measurement box locally mutes its own overflow diagnostics; the final printed note is measured again in its real placement and retains strict diagnostics. Every explicit local reduction records its actual scale, and `ArchiveFit` rejects a scale below 0.7. Local foldouts and landscape pages are logged source layout decisions, not a global scaling mechanism.

The retained before and after cote tests use the same installation and page geometry. The before tests use the supplied v7 draft with only the same host font-map repair, allowing the macro comparison to distinguish source/package failures from an unusable TeX installation. Publication layout, exact PDF annotations, and normalized source preservation are checked independently of a compiler exit code.
