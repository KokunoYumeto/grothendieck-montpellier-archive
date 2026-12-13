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

# Root read the full frozen reconstruction, source comparison and current main-A proof.
assert hashlib.sha256((D/'independent/HENSELIAN_CLASSIFICATION_REPROOF.md').read_bytes()).hexdigest()=='1b31a64f6f0c2e0b7e585403c395b3182d8d4cc2433a4928caf7646d4bb0f871'
_, hs=read(D/'HENSELIAN_A_ENTRY_CHECKS.tsv')
assert len(hs)==28 and len({x['row_id'] for x in hs})==28
for x in hs:
 credit=x['credited_to']
 if x['label']=='proposition-proper-henselian-comparison':
  credit='Haine, Holzschuh and Wolf, with the Stacks Project Authors for set-valued comparison; classical Gabber input reported through HHW and Pippi, not claimed directly inspected'
 add(x['row_id'],'henselian A: '+x['label'],x['recommended_mathematical_status'],x['checked_scope'],x['version_note']+' Exact per-version bindings: HENSELIAN_A_VARIANT_BINDINGS.tsv.',x['independent_record'],x['comparison_record'],credit,x['human_sources']+'; source receipts: HENSELIAN_A_SOURCE_RECEIPTS.json.','The recorded '+x['label']+' scope is checked. Whole-volume provenance admission, final attribution and printed proof remain pending; the separate counterexample and finite/cyclic tests are not certified here.')
# Root and a separate worker checked the whole field theorem source-aware.
review='records/independent/INTEGER_FIELD_AND_SCALAR_TARGET_REVIEW.md'
assert hashlib.sha256((R/review).read_bytes()).hexdigest()=='6b6fdfb45eb8238465df75e96c6cd7f83f7d5c992d1375f0054378009b9ab366'
_, fields=read(D/'INTEGER_FIELD_ENTRY_CHECKS.tsv')
assert len(fields)==4 and len({x['row_id'] for x in fields})==4
scope=r'For a field k and a nonzero k-algebra C, the scheme of relative integer-valued polynomials admits a biring structure with the prescribed coordinate exactly when k is infinite, C=k, or k is finite of characteristic two and C is the dual-number algebra. In the last case compatible birings exist but no compatible cocommutative multiplication realizes ordinary polynomial substitution, hence no such ordinary-composition plethory exists. For a nontrivial finite extension C/k of finite fields, the underlying scheme admits no group law at all.'
for x in fields:
 add(x['row_id'],'relative integer polynomials: field classification','proved',scope,x['statement_agreement']+'; '+x['proof_alignment']+'; exact proof block SHA256 '+x['proof_block_sha256'],review,review,'Preceding integer-valued-polynomial AI manuscript, GPT-6 Astra (OpenAI), ChatGPT Pro mode; two current source-aware argument checks, with Stacks human inputs','Stacks00I4 (perfect fields and geometric reducedness) and047P (reduced locally algebraic groups over perfect fields are smooth); exact source receipts in INTEGER_FIELD_SCALAR_TARGET_RECEIPT.json. Hua/Elliott/Borger–Wieland credits for other tensor statements remain in their separate reviews.','The field theorem has two current source-aware checks and explicit identity of the three named proof blocks. No independently frozen field proof or human expert review is claimed. Chapter/provenance admission and printed proof remain pending.')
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
