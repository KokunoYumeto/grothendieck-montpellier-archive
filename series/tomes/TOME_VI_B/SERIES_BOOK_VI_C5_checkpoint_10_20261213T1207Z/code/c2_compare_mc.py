"""Recover the precise Montepellier comparisons from the working index, retaining only locators in deliverables."""
import csv,json
from pathlib import Path
P=Path("b/records/C2_MC")
with open('b/INVENTORY.tsv')as f: inv={r['source_id']:r for r in csv.DictReader(f,delimiter='\t') if r['source']=='index'}
with open('input/B/index/ENTRIES_TOME.tsv')as f:
 for r in csv.DictReader(f,delimiter='\t'):
  if r['source']!='SA32':continue
  try:d=json.loads(r['text'].strip().rstrip(','))
  except ValueError:continue
  if d.get('cote')!='157-3' or not set(range(241,277)).intersection(d.get('scans',[])):continue
  x=inv[r['eid']]
  if x['status']:continue
  print(x['row_id'],d.get('scans'),d.get('statement','')[:262],r['proof_at'].split('/')[-1])
