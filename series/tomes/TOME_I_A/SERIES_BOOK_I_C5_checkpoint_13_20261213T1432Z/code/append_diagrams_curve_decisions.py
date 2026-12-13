#!/usr/bin/env python3
"""Append this specifically reviewed batch; never auto-certify other rows.

The root read the recorded reconstructions/comparisons and accepted these scopes.
This is a ledger operation, not a proof verifier. No printed entry is manufactured.
"""
from pathlib import Path
import csv,datetime,hashlib,json
R=Path(__file__).resolve().parents[1]; D=R/'records'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; worker'
def read(p):
 with p.open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)
def write(p,fs,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fs,delimiter='\t'); w.writeheader(); w.writerows(rows)
fs,old=read(D/'ADJUDICATIONS.tsv'); prior={x['row_id']:x for x in old}; new=[]
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
def add(rid,cluster,status,scope,relation,proof,review,credit,human,pending):
 if rid in prior: return
 x=dict(row_id=rid,cluster=cluster,mathematical_status=status,checked_scope=scope,relation_to_input=relation,proof_record=proof,comparison_record=review,credited_to=credit,human_source_placement=human,remaining_admission_work=pending,who=WHO,human_expert_review='none recorded',formal_certificate='none',printed_label='not printed',recorded_at=stamp,event_id='CURRENT:'+hashlib.sha256(rid.encode()).hexdigest()[:16],proof_sha256=hashlib.sha256((R/proof).read_bytes()).hexdigest(),comparison_sha256=hashlib.sha256((R/review).read_bytes()).hexdigest())
 new.append(x)

snapshot=json.loads((D/'APPROVED_DIAGRAMS_CURVE_BATCH_01.json').read_text())
review=snapshot['diagrams_review']
assert hashlib.sha256((R/review).read_bytes()).hexdigest()==snapshot['diagrams_review_sha256']
for x in snapshot['diagrams_rows']:
 proof='records/independent/DIAGRAMS_MIXED_ROOT_REPROOF.md' if x['label']=='theorem-mixed' else review
 credit="Luc Illusie's bounded comparisons, module adjoints and equivariant formalism; The Stacks Project authors for derived inputs; unbounded extensions and explicit constructions inherited from the recorded GPT-6 Astra (OpenAI), ChatGPT Pro mode manuscript; current source-aware review by /root/sources and root"
 human="Illusie II VI8.1.1–8.2.7, 8.4.2, 8.4.2.1, 8.4.8–8.4.8.2: exact scope and access limits in DIAGRAMS_SOURCE_REVIEW.md. Whole-entry tier not assigned automatically from component citations."
 relation=x['check_scope']+'; '+x['version_limit']+'; current statement SHA256 '+x['statement_sha256']
 if x['unadjudicated_crosswalk_aliases']:relation+='; unadjudicated aliases: '+x['unadjudicated_crosswalk_aliases']
 add(x['inventory_id'],'diagrams current: '+x['label'],'proved',x['source_statement'],relation,proof,review,credit,human,'The current '+x['label']+' statement is checked at its recorded scope. Group/pinched-group applications, older variants, whole-volume human placement and chapter admission remain pending. No human expert or formal check is asserted.')
x=snapshot['curve_row']; review=snapshot['curve_proof']
assert hashlib.sha256((R/review).read_bytes()).hexdigest()==snapshot['curve_proof_sha256']
add(x['eid'],'arithmetic placement: '+x['eid'],'proved',x['checked_statement_scope'],x['statement_faithfulness']+'; unrestricted smooth-curve premise at cote29/058',review,review,'Alexander Grothendieck, question at Montpellier cote29/058; Michèle Raynaud, SGA7I II2.3.1; Michel Raynaud, SGA1 XIII2.13; Shinya Harada and Toshiro Hiranouchi, Lemma2.7, with their proof credit to Makoto Matsumoto; The Stacks Project authors; assembly by GPT-6 Astra (OpenAI), ChatGPT Pro mode, TOME_I_A, /root/arithmetic_continue, checked by root',x['human_exact_locations']+'; whole-entry tier(d), component tiers in HUMAN_ARITHMETIC_ENTRY_MAP.tsv.','The curve-to-scheme implication is checked for all finite-type schemes, including nonnormal and nonseparated ones. The stronger equivalence needs a separate printed row if retained. Whole-volume provenance and chapter admission remain pending.')
fi,inventory=read(R/'INVENTORY.tsv'); lookup={x['row_id']:x for x in inventory}
for d in new:
 assert d['row_id'] in lookup,d['row_id']
 x=lookup[d['row_id']]; assert not x['statement'] and x['printed_label']=='not printed'
 assert not x['status'],(x['row_id'],x['status'])
 x.update(status=d['mathematical_status'],credited_to=d['credited_to'],reason=d['remaining_admission_work'])
 x['checks']+=' Current run: '+d['event_id']+' in records/ADJUDICATIONS.tsv; scope, sources, exposure and hashes recorded there.'
write(R/'INVENTORY.tsv',fi,inventory)
fw,states=read(D/'WORK_STATE.tsv'); changes={x['row_id']:x for x in new}
for x in states:
 if x['row_id'] in changes:
  d=changes[x['row_id']]; x.update(workflow_state='mathematical verdict recorded; chapter admission pending',mathematical_status=d['mathematical_status'],current_run_mathematical_check=d['event_id'])
write(D/'WORK_STATE.tsv',fw,states); write(D/'ADJUDICATIONS.tsv',fs,old+new)
a=old+new; summary={'recorded_at':stamp,'inventory_rows_with_verdict':len(a),'proved':sum(x['mathematical_status']=='proved' for x in a),'known_cited':sum(x['mathematical_status']=='known, cited' for x in a),'distinct_scope_clusters':len({x['cluster'] for x in a}),'printed_rows':0,'admitted_chapters':0,'human_provenance_census':'pending','human_expert_review':'none recorded','new_rows_in_this_batch':len(new),'count_note':'Row and cluster counts are accounting units, not a claim of that many distinct new theorems.'}
(D/'ADJUDICATION_SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
