# Book IV · Combinatorial geometry

[Text · 861 pages](TOME.pdf) · [Reader’s edition · 863 pages](TOME_WITH_HIS_TEXT.pdf) · [Series index](../../../INDEX.md#the-tomes)

Twenty-two chapters from maps and regular figures to isotropic flags, stellar powers and quadratic equations. This is a working draft. The reader’s edition includes [passages from the Montpellier manuscripts](PASSAGES.md) alongside the exposition.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. GPT-6 Astra (OpenAI), ChatGPT Pro mode, produced the mathematical exposition from material assembled by Claude Opus 5.5 (Anthropic). OpenAI Codex prepared the typesetting for this edition. The book credits the original authors of cited results and identifies its earlier mathematical sources. The AI-produced mathematics has not been checked by a human.

The original exposition is dedicated to the public domain under CC0 1.0. Rights in Grothendieck’s manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material and its AI transcription and translation.

## Editable sources

The master files are [TOME.tex](TOME.tex) and [TOME_WITH_HIS_TEXT.tex](TOME_WITH_HIS_TEXT.tex). Build in this directory with LuaLaTeX and Latin Modern fonts. For each edition, run LuaLaTeX, then BibTeX on its job name, then LuaLaTeX twice more. Repeat LuaLaTeX if the cross-references have changed.

The [programs](code/) give finite checks for basis presentations and profinite operations.

The source edition is dated 12 December 2026. Its source archive has SHA-256 `987d99282bdce1fb7e50dbcbc3f2a887833fc493311225494824aa38d6d47411`.
