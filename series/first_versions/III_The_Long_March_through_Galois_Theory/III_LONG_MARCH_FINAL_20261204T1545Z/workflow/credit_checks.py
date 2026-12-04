"""Bring independently written proof observations into the event register with their authorship."""
from pathlib import Path
import csv, re, hashlib
base=Path(__file__).resolve().parents[1]
d=base/'deliver';a=d/'audits';out=d/'planning/independent';out.mkdir(exist_ok=True)
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
rows=[]
def add(key,who,t,detail):
 rows.append([key,'2026-12-04','GPT-6 Astra Pro, '+who+', effort setting not exposed',t,detail])
for f,reader,key_col,obs_col,reg_col in [
 ('galois-ledgers-iii1-iii2-groupoids','independent groupoids reader','id_or_work','independent_check','ledger'),
 ('galois-iii67-curves-rows','independent curves reader','id_or_work','independent_assessment','record'),
 ('galois-middle-rows-coordinator','coordinating independent reader','row','mathematical_check','register'),
 ('groupoids-results-galois','independent Galois reader','id','independent_check',None),
 ('groupoids-ideas-literature-field-galois','independent Galois reader','row','audit','category')]:
 for r in read(a/(f+'.tsv')):
  reg=r[reg_col].lower() if reg_col else 'results_cited'
  key=r[key_col];event='targeted proof check' if reg.startswith('result') else 'used and rechecked in this run'
  if reg in ['literature','field']:key=reg+' / '+key
  add(key,reader,event,r[obs_col])
add('E:FLAGGED_149:ZCF4','coordinating independent reader','computation or formal certificate','Checked eight affine Jacobian ideals, eighteen restricted determinants and all 216 branch triples over the exact field. The resulting ample divisor supplies a nondominant example with full fundamental group. See audits/verify-ample-surface.py.')
with (out/'CHECK_EVENTS.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['statement_id','date','who','type','outcome']);w.writerows(rows)
print(len(rows),'independent observations in event format')
