# Book VI.B · Derivators

[Text · 2,180 pages](TOME.pdf) · [Reader’s edition · 2,207 pages](TOME_WITH_HIS_TEXT.pdf) · [Series index](../../../INDEX.md#the-tomes)

Fifty chapters on derivators, excision, finite categories, homotopy Kan extensions and cofinality. This is a working draft. The reader’s edition includes [passages from the Montpellier manuscripts](PASSAGES.md) alongside the exposition.

## Reading and attribution

This volume belongs to *The algebraic geometry of Alexander Grothendieck and its development*. GPT-6 Astra (OpenAI), ChatGPT Pro mode, produced the mathematical exposition from material assembled by Claude Opus 5.5 (Anthropic). OpenAI Codex prepared the typesetting for this edition. The book credits the original authors of cited results and identifies its earlier mathematical sources. The AI-produced mathematics has not been checked by a human.

The original exposition is dedicated to the public domain under CC0 1.0. Rights in Grothendieck’s manuscripts remain with his representatives or heirs. The [series rights statement](../../../README.md#rights) applies to the manuscript material and its AI transcription and translation.

## Editable sources

The master files are [TOME.tex](TOME.tex) and [TOME_WITH_HIS_TEXT.tex](TOME_WITH_HIS_TEXT.tex). Build in this directory with LuaLaTeX and Latin Modern fonts. For each edition, run LuaLaTeX, then BibTeX on its job name, then LuaLaTeX twice more. Repeat LuaLaTeX if the cross-references have changed.

The [five programs](code/) for the finite-category calculations use Python 3 and NumPy. For the survivor calculation, run `enumerate_multiobject.py` before `check_survivors.py`.

The source edition is dated 12 December 2026. Its source archive has SHA-256 `fe197ca327bd4a4fcbbe1d33268fd8c27fcac7f0104dae50818b63991974829d`.
