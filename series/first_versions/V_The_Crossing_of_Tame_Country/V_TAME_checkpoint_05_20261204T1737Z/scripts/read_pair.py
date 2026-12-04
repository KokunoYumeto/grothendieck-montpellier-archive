"""Display primary pages, retaining every line; identical FR/EN lines appear once.

This program does not summarize pages and never writes reading records.
Usage: python read_pair.py COTE START_SCAN END_SCAN
"""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[2] / "source"
cote, start, end = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
for path in sorted((root / "his_french" / cote).glob("*.tex")):
    n = int(re.search(r"scan(\d+)", path.name).group(1))
    if not start <= n <= end:
        continue
    fr = path.read_text().splitlines()
    en_path = root / "his_english" / cote / path.name
    en = en_path.read_text().splitlines() if en_path.exists() else []
    print(f"\n######## {cote}/{path.name} FRENCH + ENGLISH ########")
    if len(fr) == len(en):
        for i, (f, e) in enumerate(zip(fr, en), 1):
            if f == e:
                print(f"{i:04} BOTH {f}")
            else:
                print(f"{i:04} FR {f}\n     EN {e}")
    else:
        for language, lines in (("FR", fr), ("EN", en)):
            print(language, "(not supplied)" if not lines else "")
            for i, line in enumerate(lines, 1):
                print(f"{i:04} {line}")
