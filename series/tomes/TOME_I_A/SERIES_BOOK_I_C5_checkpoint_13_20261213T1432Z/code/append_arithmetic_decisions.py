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

snapshot=json.loads((D/'APPROVED_ARITHMETIC_BATCH_01.json').read_text())
review=snapshot['review_file']
assert hashlib.sha256((R/review).read_bytes()).hexdigest()==snapshot['review_sha256']
for x in snapshot['rows']:
 known=x['whole_entry_tier']=='a'
 external=x.get('external_theorem_input','')
 credit='Human authors at the exact locators: '+x['human_source_keys']
 if not known:credit+='; assembly from the preceding input credited to its recorded AI authors and checked by '+WHO
 if external:credit+='; L. Alpöge and an anonymous collaborator, statements at https://alpo.ge/statements_only, 7 Dec 2026, ExtendedRiemannHypothesis.lean; historical November input A preserved separately'
 add(x['eid'],'arithmetic placement: '+x['eid'],'known, cited' if known else 'proved',x['checked_statement_scope'],x['statement_faithfulness']+'; source identity and scope at required index line '+x['required_index_line'],review,review,credit,x['human_exact_locations']+' Whole-statement search: '+x['whole_statement_search'],'The individually placed scope is supported by the named human passage'+(' and the checked assembly' if not known else '')+'. The separate surrounding model/coherence claims remain governed by their own records. Whole-volume provenance, exact printed LaTeX and chapter admission are pending.')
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
