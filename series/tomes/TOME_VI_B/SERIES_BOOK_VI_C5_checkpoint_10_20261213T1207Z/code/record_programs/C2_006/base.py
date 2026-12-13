"""Read only the Tome B and received Agent C inputs. Invoke from workspace root."""
import csv, hashlib, json, re
from pathlib import Path
from datetime import datetime, timezone
here=Path(__file__).resolve().parent
src=Path("input/006/parts/agent_c")
def table(file):
 with open(file, encoding='utf-8-sig',newline='') as fh:
  yield from csv.DictReader(fh,delimiter='\t')
def put(file,rows):
 with (here/file).open('w',encoding='utf-8',newline='') as fh:
  d=csv.DictWriter(fh,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
  d.writeheader();d.writerows(rows)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def indexed():return {r['eid']:r for r in table('input/B/index/ENTRIES_TOME.tsv')}
def bykey():return {r['source_id']:r for r in table('b/INVENTORY.tsv')}
def load(r):
 x=r['text'].strip().rstrip(',')
 try:return json.loads(x)
 except ValueError as e:print(r['eid'],e);return {}
def isdirect(id):return bool(re.fullmatch(r'E:SA32:C-(?:C-)?SA32-300[23]\d\d',id))
if __name__=='__main__':
 ix=indexed();inv=bykey()
 for k,r in ix.items():
  if isdirect(k):
   x=load(r)
   if '-C-' in k:print(inv[k]['row_id'],k[18:],','.join(z[-6:] for z in x.get('items',[])),x.get('computation','-')[:210])
  elif re.search(r'c2_mathematical|c4_mathematical|C4-M\d|c2_computations|c4_computations',str(r)):
   print('Adjacent',k,inv[k]['row_id'])
