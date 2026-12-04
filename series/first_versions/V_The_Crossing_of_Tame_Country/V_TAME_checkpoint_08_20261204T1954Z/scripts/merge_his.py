"""Merge authored passage selections and regenerate the separate quotation layer."""
from pathlib import Path
import csv, subprocess, sys

base = Path(__file__).resolve().parents[1]
rows = []
owners = {}
for path in sorted((base/'records_parts').glob('*_HIS_PASSAGES.tsv')):
    for row in csv.DictReader(path.open(newline=''), delimiter='\t'):
        previous = owners.setdefault(row['id'], path.name)
        if previous != path.name:
            raise ValueError(('passage id used by different writers', row['id']))
        rows.append(row)
with (base/'HIS_PASSAGES.tsv').open('w', newline='') as stream:
    writer = csv.DictWriter(stream, fieldnames=['id','cote','page_file','first_line','last_line','why'], delimiter='\t')
    writer.writeheader()
    writer.writerows(rows)
subprocess.run([sys.executable, 'tools/fill_his.py', 'HIS_PASSAGES.tsv', str(base.parent/'source')], cwd=base, check=True)
print(f'{len(rows)} selected page-ranges in {len(owners)} passages')
