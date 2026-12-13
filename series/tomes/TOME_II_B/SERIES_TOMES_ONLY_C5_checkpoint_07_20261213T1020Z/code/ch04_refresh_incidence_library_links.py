"""Bind split incidence statements to cleanup survivors; refresh all compiled locators."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,io,json,re
root=Path(__file__).resolve().parents[1];p=root/'LIBRARY_LINKS.tsv'
receipt=root/'records/CH04_INCIDENCE_LIBRARY_LINKS.json';assert not receipt.exists()
before=p.read_bytes();reader=csv.DictReader(io.StringIO(before.decode()),delimiter='\t');fields=reader.fieldnames;rows=list(reader)
catalog={r['eid']:r for r in csv.DictReader((root.parent/'source/index/LIBRARY.tsv').open(),delimiter='\t')}
specs=[('E:VOL_III_A_MOTIVES:lem-height-incidence-detection','433.11',['lem:ch04-incidence-odd-detection','cor:ch04-incidence-parameter-detection']),
 ('E:VOL_III_A_MOTIVES:thm-height-hyperplane','433.8',['thm:ch04-incidence-hyperplane-restriction','thm:ch04-incidence-smooth-axis-fixed-part','cor:ch04-incidence-abelian'])]
units={}
for line in (root.parent/'source/index/LIBRARY_UNITS.jsonl').open():
 r=json.loads(line)
 if r.get('id') in {s[0] for s in specs}|{'E:VOL_III_A_MOTIVES_papers:thm-height-hyperplane','E:VOL_III_A_MOTIVES_papers:lem-height-incidence-detection'}:units[r['id']]={'same_as':r.get('same_as'),'clean':r.get('clean')}
for eid,number,labels in specs:
 assert catalog[eid]['library_number']==number and not units[eid]['same_as']
 alias=eid.replace('E:VOL_III_A_MOTIVES:','E:VOL_III_A_MOTIVES_papers:');assert units[alias]['same_as']==eid
 for label in labels:
  assert not any(r['eid']==eid and r['label']==label for r in rows)
  rows.append(dict(eid=eid,library_number=number,tome='TOME_II_B',label=label,theorem_number='',page=''))
aux=(root/'TOME.aux').read_text();changes=[]
for row in rows:
 found=re.findall(r'\\newlabel\{'+re.escape(row['label'])+r'\}\{\{([^{}]*)\}\{([^{}]*)\}',aux)
 assert len(found)==1,row['label'];old=[row['theorem_number'],row['page']]
 row['theorem_number'],row['page']=found[0]
 changes.append({'eid':row['eid'],'label':row['label'],'old':old,'new':list(found[0])})
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
result={'at_utc':datetime.now(timezone.utc).isoformat(),'prior_sha256':hashlib.sha256(before).hexdigest(),'new_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
 'source_aux_sha256':hashlib.sha256((root/'TOME.aux').read_bytes()).hexdigest(),'rows':len(rows),'added':5,'changes':changes,'cleanup_survivors':units,
 'scope':'Every previously printed locator refreshed from the final360-page main aux; five split results cite two verified cleanup survivors. Inventory status adjudication remains separate.'}
receipt.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'rows':len(rows),'added':5,'new_sha256':result['new_sha256']},indent=2))
