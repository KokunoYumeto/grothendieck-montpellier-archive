"""Order the authored finite-criterion blocks without altering their text.

This one-time editorial helper is idempotent and only touches the worker's
Chapter 3 fragment.  It records the exact operation used during drafting.
"""
from pathlib import Path

root = Path(__file__).resolve().parents[1]
path = root / "chapters/03_chow_finite_criteria.tex"
text = path.read_text()
orbit = text.index(r"\subsection{Finite generation of rational tensor relations}")
graph = text.index(r"\begin{proposition}[Chow reduction of diagonal graphs]")
if orbit < graph:
    text = text[:orbit] + text[graph:] + "\n" + text[orbit:graph]
    temporary = path.with_suffix(".tex.tmp")
    temporary.write_text(text)
    temporary.replace(path)
