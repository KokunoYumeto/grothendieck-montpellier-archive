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
assert (len(inv),len(tiers),len(integr))==(5548,819,351)
ic={x['source_id']:x for x in inv if x['source'] in ['index','idea']}
def event(label,eid,t,why,who=WHO,at=NOW):
 events.append(dict(statement_id=label,date=at,who=who,type=t,outcome=why,original_statement_id=eid))
flags=rows(B/'READING_FLAGS.tsv')
updates={};receipts=[];nbib=0;status=[];sections=[];finds=[];parts=[]
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)




import sys
G=B/'records/independent_hierarchy29';V=B/'records/hierarchy29';V.mkdir(exist_ok=True)
units={z['id']:z for z in map(json.loads,(I/'LIBRARY_UNITS.jsonl').open())}
oldE='E:GALOIS:B.13';cur=ic[oldE];lab=cur['printed_label'];assert cur['row_id']=='B-01381'
rc=units[oldE];q=si[279]
hrecords=[]
for a in [*rc['checks'],*q['check_history']]:
 arg=(a['date'],a['who'],a['type'],a.get('scope',a.get('outcome','')))
 if arg in hrecords:continue
 hrecords.append(arg);event(lab,oldE,'historical: '+arg[2],arg[-1],arg[1],arg[0])
event(lab,oldE,'historical: integration and source-proof inventory','Integration row 279 preserves a positive enhanced assertion at B.4 and the open bare scope with the two conditional positive set-generation cases. Literal full-faithfulness accessibility kept distinct.',q['check_by'],q['check_date'])
event(lab,oldE,'targeted proof check','Cleanup fault RESLIB_CLEAN_03_HOMOTOPY. The full, faithful and constant tests are recovered at Chapter 8 and condition (9) from 157-4, scans 351–355, with the exact two universes. The independent restricted coefficient result, including the Part C list absent from the short unit, remains a separate B.4 placement. The bare hypotheses do not themselves stipulate presentability.')
cur['checks']+=' Cleanup and integration comparisons for 615.2 at CHECK_EVENTS.tsv, including the earlier checks and the 7 December audit.'
cur['reason']+=' The restriction to the enhanced setting in the short unit is a separate positive clause of 279. It is assigned to B.4. We use the original bare question, expanded definitions in A.1 and the cardinal convention of XVI §5.3.'
for r in rows(G/'READING_FLAGS.tsv'):
 assert not any((x['cote'],x['page_file'],str(x['line']))==(r['cote'],r['page_file'],r['line']) for x in flags)
 flags.append(r)
assert len(flags)==57
for x in json.loads((G/'insertions.json').read_text()):
 p=B/'chapters'/x['chapter'];a=x['insert_after'];t=x['tex']
 if x['chapter']=='compact_patterns.tex':
  t=t.replace('Nor can we detect filteredness by the comparison for free monoids.', 'The test by free monoids also fails to detect filteredness.')
 edit(p,a,a+'\n'+t)
links={r['key']:r for r in lit}
for r in rows(G/'literature.tsv'):
 u=links[r['key']];u['reading_record']+=' records/independent_hierarchy29/literature.tsv and history.tsv.'
 u['scope']+=' '+r['locator']+' '+r['comparison']
subs=rows(G/'components.tsv')
ll=set()
for x in subs:
 for f,l in zip(x['chapter_files'].split('; '),x['labels'].split('; '),strict=True):
  assert '\\label{'+l+'}' in (B/'chapters'/f).read_text(),(f,l)
  ll.add(l)
assert len(ll)==59
ad={}
for r in rows(G/'INVENTORY.tsv'):
 e=r['source_id'];u=ic[e];assert not u['status'] and r['row_id']==u['row_id'] and set(u)==set(r)
 assert e not in lib and not any(z['id']==e for z in si.values())
 u.update(r)
 u['printed_components']='; '.join(dict.fromkeys([a for x in subs if x['eid']==e for a in x['labels'].split('; ')]))
 u['checks']+=' See records/independent_hierarchy29/components.tsv, receipt.tsv, COMPARISON.md and the historical ledger.'
 ad[e]=dict(row=r['row_id'],label=r['printed_label'],status=r['status'])
 event(r['printed_label'],e,'targeted proof check',r['reason']+' Checked the assignments and added the manuscript comparisons and finite controls to their existing proofs.')
events.extend(rows(G/'CHECK_EVENTS.tsv'))
for x in rows(G/'original_events.tsv'):
 event(x['statement_id'],x['eid'],'historical: '+x['type'],x['outcome']+' '+x['report_id']+' ('+x['original_check_line']+').',x['who'],x['date'])
for r in rows(G/'PROVENANCE.tsv'):
 t=next(v for v in prov if '['+r['statement']+']' in v['statement'])
 t['read']+=' records/independent_hierarchy29/PROVENANCE.tsv and components.tsv.'
 t['locators']+=' '+r['locators']
assert len(ad)==2
print('hierarchy29',len(events),len(hrecords),len(ll),len(ad))
