"""Move the separately assigned earlier-route sections out of the A/B file."""
from pathlib import Path

root = Path(__file__).resolve().parents[1]
source = root / "chapters/03_chow_finite_criteria.tex"
target = root / "chapters/03_even_and_finite_field.tex"
marker = r"\section{The full-motive criterion in the purely even case}"
text = source.read_text()
if marker in text:
    position = text.index(marker)
    before = text[:position].rstrip() + "\n"
    after = text[position:]
    temporary_target = target.with_suffix(".tex.tmp")
    temporary_target.write_text(after)
    temporary_target.replace(target)
    temporary_source = source.with_suffix(".tex.tmp")
    temporary_source.write_text(before)
    temporary_source.replace(source)
elif not target.exists():
    raise RuntimeError("Neither source block nor target exists")
