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











rx=r'\\begin\{(lemma|theorem|proposition|corollary|counterexample|remark)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}\s*(.*?)\\end\{\1\}'
idx={x['eid']:x for x in rows(I/'ENTRIES_TOME.tsv')}
lib={x['eid']:x for x in rows(I/'LIBRARY.tsv')}
si={i:json.loads(l) for i,l in enumerate((I/'STACKS_INTEGRATION.jsonl').read_text().splitlines(),1)}
inv,prov,tiers,events,integr,lit=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv','INTEGRATION_LINKS.tsv','LITERATURE.tsv']]
assert (len(inv),len(tiers),len(integr))==(5498,769,349)
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
flags=rows(B/'READING_FLAGS.tsv')
updates={};receipts=[];nbib=0;status=[];sections=[];finds=[];parts=[]
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)

V=B/'records/acts27';V.mkdir(exist_ok=True);G=B/'records/independent_actsblind27';F=B/'records/independent_acts27'
record='records/acts27/COMPARISON.md';alt='records/independent_actsblind27/';src='records/independent_acts27/'

receipts=rows(F/'receipt_all.tsv');prior=rows(F/'original_events.tsv');local=rows(F/'CHECK_EVENTS.tsv')
print(len(receipts),len(prior),len(local))
assert (len(receipts),len(prior),len(local))==(18,37,21)
assert not (V/'ADDITIONAL_CHECKS.json').exists()
for r in prior:
 u=ic[r['eid']]
 event(u['printed_label'],r['eid'],'historical: '+r['type'],r['outcome']+' '+src+'original_events.tsv, '+r['report_id']+' line '+r['original_check_line']+'.',r['who']+' (historical source record mapped to TOME_VI_B)',r['date'])
for r in local:
 assert r['statement_id'] in [z['label'] for z in receipts] and 'TOME_VI_B' in r['who']
 events.append(r)
for p in receipts:
 u=ic[p['eid']]
 assert u['row_id']==p['row_id'] and u['status']==p['status'] and u['printed_label']==p['label'] and p['reason'] in u['reason']
 u['checks']+=' See '+src+'receipt_all.tsv, original_events.tsv and CHECK_EVENTS.tsv. '+p['AI_source']
 u['credited_to']+= ' '+p['origin']+' '+p['AI_source']
for f in ['INVENTORY.tsv','CHECK_EVENTS.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','NEW_FINDINGS.md']:
 for a,c in [('scan 139 line 19 and edition p. 62. K157-3-09','scan 139 line 19 and edition p. 63. K157-3-09'),('Chapter XII Theorem 1, edition pp. 49–50 and 62. K157-3-09','Chapter XII Theorem 1, edition pp. 49–50 and 63. K157-3-09')]:
  if f=='NEW_FINDINGS.md':
   t=updates.get(B/f,(B/f).read_text());updates[B/f]=t.replace(a,c)
  else:
   for x in {'INVENTORY.tsv':inv,'CHECK_EVENTS.tsv':events,'PROVENANCE.tsv':prov,'SOURCE_TIERS.tsv':tiers}[f]:
    for k in x:x[k]=x[k].replace(a,c)
for r in receipts:assert r['comparison'] in ic[r['eid']]['reason'],r['row_id']
for k in ('TOME','TOME_WITH_HIS_TEXT'):
 doc=B/(k+'.tex')
 assert doc.exists()
print(len(events),[r['row_id'] for r in receipts if r['source'].startswith('SA')])
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
for p,a in updates.items():p.write_text(a)
js(V/'ADDITIONAL_CHECKS.json',dict(at=NOW,who=WHO,adjustment='B-02843 and B-02858, printed edition p. 63 confirmed. Text already cites the range 62–63. Reconcile the earlier two metadata variants with the final comparison. No change in row status.',registers={k:sha(F/k) for k in ['receipt_all.tsv','original_events.tsv','CHECK_EVENTS.tsv','PLACEMENT.tsv']},inherited=len(prior),writer=len(local),independent='See additional label-specific events and the scope in records/independent_actsblind27.'))

