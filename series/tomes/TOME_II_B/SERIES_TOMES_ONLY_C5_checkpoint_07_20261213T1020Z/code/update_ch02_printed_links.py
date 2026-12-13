#!/usr/bin/env python3
"""Current scope-aware link supplement; no mathematical or master admission."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,re
R=Path(__file__).resolve().parents[1];D=R/'records';W=R.parent
read=lambda p:list(csv.DictReader(p.open(),delimiter='\t'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=D/'CH02_CURRENT_PRINTED_LIBRARY_MAP.tsv';rows=read(p)
hist=D/'CH02_PRINTED_LIBRARY_MAP_FIRST_SNAPSHOT.tsv'
if not hist.exists():hist.write_bytes(p.read_bytes())
fields=list(rows[0]);by={(r['printed_label'],r['library_number']):r for r in rows}
lib={r['library_number']:(i,r) for i,r in enumerate(read(W/'source/index/LIBRARY.tsv'),2)}
inv={r['source_id']:r['row_id'] for r in read(R/'INVENTORY.tsv')}
units={}
for i,l in enumerate((W/'source/index/LIBRARY_UNITS.jsonl').open(),1):
 x=json.loads(l)
 if x['id'].startswith('E:VOL_III_A_MOTIVES'):units[x['id']]=i
labels={}
for f in (R/'chapters').glob('02*.tex'):
 for i,l in enumerate(f.read_text().splitlines(),1):
  for z in re.findall(r'\\label\{([^}]+)\}',l):labels[z]=f'{f.relative_to(R)}:{i}'
def add(number,labs,subject,scope,limit):
 line,x=lib[number];eid=x['eid']
 assert all(l in labels for l in labs.split(';'))
 y=dict.fromkeys(fields,'')
 y.update(printed_label=labs,subject=subject,label_present='true',source_eids=eid,
   inventory_rows=inv.get(eid,''),library_entry_eid=eid,library_survivor_eid=x['survivor'] or eid,
   library_number=number,library_url=x['url'],library_catalogue_line=str(line),matching_scope=scope,
   opened_source_locator=f'source/index/LIBRARY_UNITS.jsonl:{units[eid]}; '+ ';'.join(labels[l] for l in labs.split(';')),
   residual_or_limit=limit,status='source mapping only; no master admission or mathematical pass created')
 by[(labs,number)]=y
for x in read(D/'CH02_CANONICAL435_PRINTED_MAP.tsv'):
 if x['library_number']=='435.2':continue
 add(x['library_number'],x['printed_labels'],'canonical Albanese-parameter result',x['matched_scope'],
   'Split label scopes are intentional. Existing canonical source comparison and exposed proof referee remain separate evidence; the link adds no check event.')
add('401.1','thm:effective-albanese-sixfold','specified effective sixfold and transcendental point',
 'Full specified degree14 data, zero integral Betti family class, and every transcendental marked-point nontorsion assertion; the countable exceptional-set statement is also retained in the earlier sixfold theorem.',
 'The present every-transcendental-point formulation implies the catalogue countability conclusion because the algebraic closure of the coefficient field is countable. The existential theorem alone was not sufficient.')
add('401.2','lem:quadric-primitive-cycle;thm:effective-albanese-sixfold','specified quadric class and generic smoothness',
 'The lemma proves the degree -2 middle class and integral homological vanishing for a smooth section; the effective theorem supplies smoothness and proper intersections for the specified generic coefficients.',
 'Do not omit the generic smoothness/proper-intersection clause when linking the whole catalogue statement.')
add('401.3','prop:effective-lawson-survival','Lawson survival in every degree at least11',
 'Every complex realization of the geometric generic section of degree d>=11 has nonzero rational Lawson suspension; degree14 is its specified specialization.',
 'The degree11 extension is part of the full statement and is explicitly retained.')
add('401.5','cor:effective-elliptic-cylinder','effective elliptic cylinder and finite targets',
 'All three conclusions for the specified degree14 family: rational Lawson cylinder injective; family map to J_W^4 zero; family map to J_a^4 zero.',
 'The preceding contraction identity is a proof component; the corollary now gives the complete catalogue assertion at its specified geometric data.')
for x in by.values():
 if x['printed_label']=='eq:lawson-elliptic-contraction':
  x['residual_or_limit']='This is the contraction component. Full specified-family 401.5 scope is now printed separately at cor:effective-elliptic-cylinder.'
 if x['printed_label']=='thm:albanese-sixfold-family':
  x['residual_or_limit']='This existential theorem remains weaker than the complete catalogue statement; the latter now has its own thm:effective-albanese-sixfold placement.'
rows=list(by.values())
with p.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
md=['# Current Chapter2 catalogue-link map','','This is a statement-specific source-placement proposal, not mathematical admission. Exact survivors and URLs come from the supplied catalogue. A split statement may need more than one printed label.','','| Printed labels | Catalogue | Scope |','|---|---|---|']
for x in rows:
 number=f"[{x['library_number']}]({x['library_url']})" if x['library_number'] else 'No exact standalone entry'
 md.append('| '+x['printed_label'].replace('|','/')+' | '+number+' | '+x['matching_scope'].replace('|','/')+' |')
(D/'CH02_CURRENT_PRINTED_LIBRARY_MAP.md').write_text('\n'.join(md)+'\n')
(D/'CH02_PRINTED_LIBRARY_MAP_RECEIPT.json').write_text(json.dumps({'created_utc':datetime.now(timezone.utc).isoformat(),
 'rows':len(rows),'distinct_catalogue_numbers':len({r['library_number'] for r in rows if r['library_number']}),
 'no_exact_standalone_entry_rows':sum(not r['library_number'] for r in rows),'output_sha256':sha(p),
 'master_files_written':[],'mathematical_admissions':0,'new_check_events':0},indent=2)+'\n')
print(len(rows),sha(p))
