# Open decisions

P16 and the last sign after P24 are the same barred m. I used $\overline{\mathrm m}$ at both places so that the abbreviated form of même remains visible.
The final sign is outside P24. Its entire single-line context on the right is empty; every unique in-line anchor on the left would overlap P24. In the extra row, the two literal characters \n record the line break before the archive comment, preserving one physical TSV line. For this row only, the call of the packet's apply.py expands that escape in before and after before locating the unique stretch. The sealed text and the position map are unaltered.
The underlined Hom on G02 takes Γ²(E) and visibly has E at the target. Its agreement row P02 receives a mathematical flag; I retained its ink.

The packet's page validator requested the first close-up of unlisted place X01. Its crop tool expressly allows this first extra-row close-up beyond the fifteen listed-place cuts. X01_c01 shows a straight upper bar and a separate, hooked lower stroke after the second “la”.

To reproduce the newline decoding with the original packet from this page directory, run the following with Python.

```python
from pathlib import Path
import runpy
import sys
sys.path.insert(0, str(Path("tools").resolve()))
import common
read_rows = common.read_tsv
def decode_extra_anchor(path):
    header, rows = read_rows(path)
    if Path(path).name == "extra.tsv":
        for row in rows:
            for field in ("before", "after"):
                row[field] = row[field].replace("\\n", "\n")
    return header, rows
common.read_tsv = decode_extra_anchor
runpy.run_path("tools/apply.py", run_name="__main__")
```
