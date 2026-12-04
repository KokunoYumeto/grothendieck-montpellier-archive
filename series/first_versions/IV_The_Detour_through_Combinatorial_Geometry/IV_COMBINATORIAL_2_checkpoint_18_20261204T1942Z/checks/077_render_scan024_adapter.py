"""Reproduce the notation-only repair of the temporary cote83 rendering.

Usage: python 077_render_scan024_adapter.py <generated temporary .tex>
Run the shared source renderer first. This adapter refuses immutable sources;
it changes only ASCII L-prime tokens to an explicit TeX prime superscript in
the temporary reading copy, avoiding nested-alignment prime expansion.
"""
from pathlib import Path
import sys

path=Path(sys.argv[1]).resolve()
workspace=Path(__file__).resolve().parents[2]
assert path.is_relative_to(workspace/'tmp'), 'Only temporary rendering files may be adapted.'
text=path.read_text()
count=text.count("L'")
path.write_text(text.replace("L'",r'L^{\prime}'))
print({'file':str(path),'notation_tokens_replaced':count,'immutable_source_edited':False})
