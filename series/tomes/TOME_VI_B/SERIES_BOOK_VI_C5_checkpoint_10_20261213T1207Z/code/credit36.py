from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'











N=B/'records/telegram009';ref='records/telegram009/RECEIPT.md'
changes={
'thm:total-affine-exactness':('Isbell and Mitchell (1976), Theorem 3.1, pp. 294–295, Proposition 3.3, p. 295 and the coefficient remark, p. 296.', 'For the affine criterion of Isbell and Mitchell over a nonzero commutative ring we give two explicit constructions of the equalizing arrow.'),
'lem:total-ordinal-affine-cones':('Isbell (1974), pp. 634–636, equation (*) p. 635, after Mitchell proposed the example.','Two integral recurrences recover Isbell’s simultaneous cones for increasing injections with his target size of '+r'\(2^{n+1}-1\)'+' elements.'),
'thm:total-ordered-injections':('Mitchell proposed the example and Isbell established its exactness, Isbell (1974), pp. 633–636, and Isbell and Mitchell (1976), p. 289.','For the ordered injections of Isbell and Mitchell we deduce totality and compute the three components of a marked-point cospan category, excluding siftedness.')}
s=rows(B/'SOURCE_TIERS.tsv');inv=rows(B/'INVENTORY.tsv');ev=rows(B/'CHECK_EVENTS.tsv')
if not (N/'ATTRIBUTION.json').exists():
 before={}
 for r in s:
  k=r['printed_label']
  if k not in changes:continue
  c,d=changes[k];before[k]=r['basis']
  r.update(human_inputs_access='a: '+c,basis=d,search_record=r['search_record']+' '+ref)
  ev.append(dict(statement_id=k,date=NOW,who=WHO,type='used and rechecked in this run',outcome=c+' '+d+' See '+ref,original_statement_id=''))
 assert len(before)==3
 for r in inv:
  k=r['printed_label']
  if k not in changes:continue
  c,d=changes[k]
  r['checks']+=' '+WHO+' '+NOW+' Printed-page comparison in '+ref+'.'
  if r['source']=='printed statement' or r['source_id'].startswith('E:TOTAL_ASPHERICITY:'):
   r['credited_to']=c+' '+d
  else:r['credited_to']+=' '+c
  r['reason']=r['reason'].replace(before[k],d)
 for f,v in [('INVENTORY',inv),('SOURCE_TIERS',s),('CHECK_EVENTS',ev)]:save(B/(f+'.tsv'),v)
 p=B/'NEW_FINDINGS.md';lines=p.read_text().splitlines()
 for i,t in enumerate(lines):
  for k,(c,d) in changes.items():
   if '['+k+']' in t:lines[i]=t.split(' — ')[0]+' — proved. '+c+' '+d+' See '+ref+'.'
 p.write_text('\n'.join(lines)+'\n')
 js(N/'ATTRIBUTION.json',dict(previous=before,changes=changes,checked_at=NOW,reader=WHO,movement=False))
print('Direct attribution of three statements at',NOW)

