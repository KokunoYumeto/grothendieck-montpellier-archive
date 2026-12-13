#!/usr/bin/env python3
"""Add a strict main-statement reconstruction while retaining earlier checks."""
from pathlib import Path
import csv, datetime, hashlib, json
R=Path(__file__).resolve().parents[1];D=R/'records';I=D/'independent';BASE=R.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        q=csv.DictReader(f,delimiter='\t');return q.fieldnames,list(q)
def write(p,fields,rows):
    with p.open('w',newline='') as f:
        q=csv.DictWriter(f,fieldnames=fields,delimiter='\t');q.writeheader();q.writerows(rows)
out=I/'UNIFORM_PRESENTATIONS_ISOLATED_ROOT_COMPARISON_RECEIPT.json';assert not out.exists()
proof=I/'UNIFORM_PRESENTATIONS_ISOLATED_REPROOF.md'
freeze=I/'UNIFORM_PRESENTATIONS_ISOLATED_REPROOF_FREEZE.json'
comparison=I/'UNIFORM_PRESENTATIONS_ISOLATED_ROOT_COMPARISON.md'
assert sha(proof)=='c4fc4428991907f3388b57ccbdd461e838b216f6cdaa119d6acb9dd80d05074b'
assert sha(freeze)=='f72d11d94992abd330c8d53a7b2fc354b408cc904ffb0a9ff4ea1f78bda4cb44'
eid='E:VOL_III_D_SCHEMES_papers:theorem-uniform-adic-presentations'
fa,adj=read(D/'ADJUDICATIONS.tsv');fi,inv=read(R/'INVENTORY.tsv')
a=next(x for x in adj if x['row_id']==eid);v=next(x for x in inv if x['row_id']==eid)
before={k:a[k] for k in ['remaining_admission_work','credited_to','proof_record','proof_sha256','comparison_record','comparison_sha256']}
a['remaining_admission_work']='The exact single-main-statement isolated reconstruction is accepted, including all three numerical bounds and its independent counterexample. Whole-volume human provenance and chapter writing/admission remain pending. No additional target claim or older variant receives this check automatically.'
a['credited_to']+=' Additional strict isolated reconstruction: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/uniform_presentations_isolated, frozen 2026-12-10T04:07:47.627997+00:00. Separate complete source-aware root comparison and exact finite controls. The worker consulted no human or AI source beyond the statement packet and proved its auxiliary assertions. Existing human and inherited AI credits remain; no novelty, human-review or formal-verification claim.'
v['credited_to']=a['credited_to']
v['checks']+=' Additional strict isolated main-statement re-proof and separate root comparison in records/independent/UNIFORM_PRESENTATIONS_ISOLATED_ROOT_COMPARISON_RECEIPT.json; every bound and the canonical-limit counterexample accepted.'
target='inputs/TOME_I_A/volumes/VOL_III_D_SCHEMES/VOL_III_D_SCHEMES_papers_stage2/papers/cohen/VOL_III_D_SCHEMES_papers_cohen.tex'
obj={
 'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'type':'targeted proof check after independent single-main-statement reconstruction',
 'outcome':'The complete assigned ordinary-presentation criterion, all three bounds, marked compatibility and canonical-limit counterexample are accepted without a gap or added hypothesis.',
 'independent_worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/uniform_presentations_isolated',
 'independent_freeze_utc':json.loads(freeze.read_text())['frozen_at_utc'],
 'exact_rows':[eid], 'proof_record':str(proof.relative_to(R)),'proof_sha256':sha(proof),
 'comparison_record':str(comparison.relative_to(R)),'comparison_sha256':sha(comparison),
 'freeze_receipt_sha256':sha(freeze),
 'control_receipt':'records/UNIFORM_PRESENTATIONS_CONTROL.json',
 'control_receipt_sha256':sha(D/'UNIFORM_PRESENTATIONS_CONTROL.json'),
 'target_reading':{'path':target,'sha256':sha(BASE/target),'lines_read':'165–175;1050–1145','scope':'Exact main statement and full realization proof; target counterexample, its stronger neighboring statements and contextual human/AI comparisons visible to root only after the independent freeze.'},
 'new_external_human_source_readings':[],
 'human_provenance':'Existing individually approved schemes-core human placement remains unchanged; the fresh proof is an independent internally derived argument, not a new human-source placement.',
 'metadata_before':before,
 'historical_proofs_hashes_and_verdicts_unchanged':True,
 'whole_entry_tier':'d, unchanged','human_expert_review':'none recorded','formal_certificate':'none',
 'printed_admission':False,'strict_progress_review_movement':False,
 'exposure_boundary':'Sole statement packet before all derivation; no target, auxiliary statement, team proof, external source or directory discovery. Full worker chronology remains frozen.'
}
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
write(D/'ADJUDICATIONS.tsv',fa,adj);write(R/'INVENTORY.tsv',fi,inv)
print(json.dumps({'accepted_rows':1,'receipt_sha256':sha(out),'proof_sha256':sha(proof),'comparison_sha256':sha(comparison)}))
