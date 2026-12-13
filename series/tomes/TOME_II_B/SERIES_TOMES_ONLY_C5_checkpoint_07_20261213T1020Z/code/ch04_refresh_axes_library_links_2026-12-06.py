"""Refresh every printed locator and bind the nine printed prescribed-axis links."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, re

root=Path(__file__).resolve().parents[1]
p=root/'LIBRARY_LINKS.tsv'
out=root/'records/CH04_AXES_LIBRARY_LINKS_2026-12-06.json'
assert not out.exists()
before=p.read_bytes()
reader=csv.DictReader(io.StringIO(before.decode()),delimiter='\t')
fields=reader.fieldnames;rows=list(reader)
catalog={r['eid']:r for r in csv.DictReader((root.parent/'source/index/LIBRARY.tsv').open(),delimiter='\t')}
specs=[
 ('E:VOL_III_A_MOTIVES_papers:thm-axes-transfer','465.2',[
  'thm:ch04-selected-axes','thm:ch04-axes-hodge-transfer','thm:ch04-axes-tate-transfer']),
 ('E:VOL_III_A_MOTIVES_papers:lem-axes-gram','465.3',['prop:ch04-axes-gram-polynomial']),
 ('E:VOL_III_A_MOTIVES_papers:lem-axes-monodromy','465.4',[
  'prop:ch04-axes-coherent-full-orthogonal','prop:ch04-axes-moment-full-orthogonal']),
 ('E:VOL_III_A_MOTIVES_papers:lem-axes-torus','465.5',[
  'lem:ch04-axes-maximal-torus-open','prop:ch04-axes-density-and-spectrum']),
 ('E:VOL_III_A_MOTIVES_papers:lem-axes-pairtensors','465.8',['prop:ch04-axes-positive-diagrams']),
]
units={}
wanted={s[0] for s in specs}
for line in (root.parent/'source/index/LIBRARY_UNITS.jsonl').open():
    r=json.loads(line)
    if r.get('id') in wanted:
        units[r['id']]={'same_as':r.get('same_as'),'dropped':r.get('dropped'),'clean':r.get('clean')}
for eid,number,labels in specs:
    assert catalog[eid]['library_number']==number and not catalog[eid]['survivor']
    if eid in units:assert not units[eid]['same_as'] and not units[eid]['dropped']
    for label in labels:
        assert not any(r['eid']==eid and r['label']==label for r in rows)
        rows.append(dict(eid=eid,library_number=number,tome='TOME_II_B',label=label,theorem_number='',page=''))
aux=(root/'TOME.aux').read_text();changes=[]
for row in rows:
    found=re.findall(r'\\newlabel\{'+re.escape(row['label'])+r'\}\{\{([^{}]*)\}\{([^{}]*)\}',aux)
    assert len(found)==1,row['label']
    old=[row['theorem_number'],row['page']]
    row['theorem_number'],row['page']=found[0]
    changes.append({'eid':row['eid'],'label':row['label'],'old':old,'new':list(found[0])})
history=root/'records/history/ch04_library_links_before_axes_20261206.tsv'
assert not history.exists();history.write_bytes(before)
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
result={'at_utc':datetime.now(timezone.utc).isoformat(),
        'prior_sha256':hashlib.sha256(before).hexdigest(),
        'new_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
        'source_aux_sha256':hashlib.sha256((root/'TOME.aux').read_bytes()).hexdigest(),
        'rows':len(rows),'added':9,'changes':changes,'cleanup_records':units,
        'scope':'All previously printed locators refreshed from the stable current main aux. Nine displayed results carry the five individually checked library numbers. This table does not discharge every source clause or independently admit an inventory occurrence.'}
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['at_utc','rows','added','new_sha256']},indent=2))
