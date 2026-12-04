"""Display the full recorded texts, eliding only exactly identical aligned lines."""
from itertools import zip_longest
from pathlib import Path
import sys
cote,lo,hi=sys.argv[1:]
for fr in sorted((Path('source/his_french')/cote).glob('*.tex')):
    scan=int(fr.stem.split('scan')[-1])
    if not int(lo)<=scan<=int(hi): continue
    en=Path('source/his_english')/cote/fr.name
    print(f'\n=== {fr.name} | '+('paired' if en.exists() else 'French only')+' ===')
    for i,(a,b) in enumerate(zip_longest(fr.read_text().splitlines(),en.read_text().splitlines() if en.exists() else [],fillvalue=''),1):
        print(f'{i} {a}')
        if b and a!=b: print(f'  {b}')
