"""Display complete paired source lines. Identical lines appear once. Line numbers refer to the French for aligned pairs."""
import argparse
from pathlib import Path
from itertools import zip_longest
ap=argparse.ArgumentParser()
ap.add_argument("source", type=Path)
ap.add_argument("cote")
ap.add_argument("first",type=int)
ap.add_argument("last",type=int)
args=ap.parse_args()
for f in sorted((args.source/"his_french"/args.cote).glob("*.tex")):
    if not args.first <= int(f.stem.split('scan')[-1]) <= args.last:
        continue
    e=args.source/"his_english"/args.cote/f.name
    print("\n"+f.name)
    fr=f.read_text().splitlines()
    en=e.read_text().splitlines() if e.exists() else []
    for i,(a,b) in enumerate(zip_longest(fr,en,fillvalue=""),1):
        if not a.strip() and not b.strip():
            continue
        print(i,a)
        if a!=b and b.strip():
            print("  EN",b)
