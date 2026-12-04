"""Show exact French primary pages beside their authored record for Part E.

No text is summarized, inferred or written to a reading record by this helper.
The original bilingual reading is documented separately; this helper supports
an independent reader's verification of the full French source and the row.
"""
from pathlib import Path
import csv, re, sys

base = Path(__file__).resolve().parents[1]
source = base.parent / 'source'
cote, first, last = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
records = {(r['cote'],Path(r['page_file']).name): r for r in csv.DictReader(
    (base/'reading_rows'/f'{cote}.tsv').open(), delimiter='\t')}
for p in sorted((source/'his_french'/cote).glob('*.tex')):
    n = int(re.search(r'scan(\d+)',p.name).group(1))
    if first <= n <= last:
        print(f'\nPAGE {cote}/{p.name}')
        print('AUTHORED RECORD:',records[(cote,p.name)])
        print(p.read_text())
