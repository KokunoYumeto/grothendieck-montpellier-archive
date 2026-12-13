"""Bind seven already printed retained-result links and refresh stable aux locators."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,io,json,re
R=Path(__file__).resolve().parents[1]
p=R/'LIBRARY_LINKS.tsv'
out=R/'records/CH04_RETAINED_LIBRARY_LINKS_REFRESH_20261206.json'
assert not out.exists()
before=p.read_bytes();reader=csv.DictReader(io.StringIO(before.decode()),delimiter='\t')
fields=reader.fieldnames;rows=list(reader)
catalog={r['eid']:r for r in csv.DictReader((R.parent/'source/index/LIBRARY.tsv').open(),delimiter='\t')}
specs=[
 ('E:HODGE_MEETS_OUR_AG:lem:centresgram','766.62',['prop:ch04-axes-gram-polynomial']),
 ('E:HODGE_MEETS_OUR_AG:lem:centresmonodromy','766.77',['prop:ch04-axes-coherent-full-orthogonal','prop:ch04-axes-moment-full-orthogonal']),
 ('E:HODGE_MEETS_OUR_AG:lem:frobeniustorus','766.91',['lem:ch04-axes-maximal-torus-open','prop:ch04-axes-density-and-spectrum']),
 ('E:HODGE_MEETS_OUR_AG:lem:pairtensors','766.104',['prop:ch04-axes-positive-diagrams']),
 ('E:HODGE_SIGN:sl:order','245.17',['ch04-classical-order-indices']),
]
units={};wanted={s[0] for s in specs}
for line in (R.parent/'source/index/LIBRARY_UNITS.jsonl').open():
 r=json.loads(line)
 if r.get('id') in wanted:units[r['id']]={'same_as':r.get('same_as'),'dropped':r.get('dropped'),'clean':r.get('clean')}
for eid,number,labels in specs:
 assert catalog[eid]['library_number']==number and not catalog[eid]['survivor']
 assert eid in units and not units[eid]['same_as'] and not units[eid]['dropped']
 for label in labels:
  assert not any(r['eid']==eid and r['label']==label for r in rows)
  rows.append(dict(eid=eid,library_number=number,tome='TOME_II_B',label=label,theorem_number='',page=''))
aux=(R/'TOME.aux').read_text();changes=[]
for row in rows:
 found=re.findall(r'\\newlabel\{'+re.escape(row['label'])+r'\}\{\{([^{}]*)\}\{([^{}]*)\}',aux)
 assert len(found)==1,row['label']
 old=[row['theorem_number'],row['page']];row['theorem_number'],row['page']=found[0]
 changes.append({'eid':row['eid'],'label':row['label'],'old':old,'new':list(found[0])})
history=R/'records/history/ch04_library_links_before_retained_refresh_20261206.tsv'
assert not history.exists();history.write_bytes(before)
with p.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
assert len(rows)==114
result={'at_utc':datetime.now(timezone.utc).isoformat(),'prior_sha256':hashlib.sha256(before).hexdigest(),'new_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'source_aux_sha256':hashlib.sha256((R/'TOME.aux').read_bytes()).hexdigest(),'rows':len(rows),'added':7,'changes':changes,'cleanup_records':units,'scope':'Every printed locator refreshed from the stable current main aux. Seven printed links bind five retained eids; existing 465-series bindings remain. No enclosing inventory occurrence is admitted by this table operation.'}
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['at_utc','rows','added','new_sha256']},indent=2))
