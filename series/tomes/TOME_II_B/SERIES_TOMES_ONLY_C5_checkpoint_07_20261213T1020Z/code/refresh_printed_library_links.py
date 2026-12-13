"""Refresh compiled locators and add the three individually matched effective links.

No inventory admission or other mathematical disposition is made here.
"""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,re
R=Path(__file__).resolve().parents[1]
P=R/'LIBRARY_LINKS.tsv'
before=P.read_bytes()
with P.open() as f:
    q=csv.DictReader(f,delimiter='\t');fields=q.fieldnames;rows=list(q)
with (R.parent/'source/index/LIBRARY.tsv').open() as f:
    catalog={x['eid']:x for x in csv.DictReader(f,delimiter='\t')}
specs=[
 ('E:VOL_III_A_MOTIVES:lem-morphic-quadric','401.2','lem:quadric-primitive-cycle'),
 ('E:VOL_III_A_MOTIVES:prop-morphic-lawson-survival','401.3','prop:effective-lawson-survival'),
 ('E:VOL_III_A_MOTIVES:thm-morphic-abel-counterexample','401.1','thm:effective-albanese-sixfold')]
for eid,number,label in specs:
    assert catalog[eid]['library_number']==number
    assert not catalog[eid]['survivor']
    if not any(x['eid']==eid and x['label']==label for x in rows):
        rows.append(dict(eid=eid,library_number=number,tome='TOME_II_B',label=label,theorem_number='',page=''))
aux=(R/'TOME.aux').read_text();changes=[]
for x in rows:
    m=re.findall(r'\\newlabel\{'+re.escape(x['label'])+r'\}\{\{([^{}]*)\}\{([^{}]*)\}',aux)
    assert len(m)==1,x['label']
    old=[x['theorem_number'],x['page']];x['theorem_number'],x['page']=m[0]
    changes.append(dict(eid=x['eid'],label=x['label'],old=old,new=list(m[0])))
with P.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
receipt=dict(at_utc=datetime.now(timezone.utc).isoformat(),prior_sha256=hashlib.sha256(before).hexdigest(),new_sha256=hashlib.sha256(P.read_bytes()).hexdigest(),source_aux_sha256=hashlib.sha256((R/'TOME.aux').read_bytes()).hexdigest(),rows=len(rows),changes=changes,scope='Existing printed links plus three individually verified effective statements; further Chapter2 source-clause/library mapping remains pending. No master admission.')
(R/'records/CHECKPOINT_05_LIBRARY_LINKS.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
