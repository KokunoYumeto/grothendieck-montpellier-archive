#!/usr/bin/env python3
"""Accept exactly two characteristic-zero occurrences, preserving older evidence."""
from pathlib import Path
import csv,datetime,hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'records';I=D/'independent';BASE=R.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        q=csv.DictReader(f,delimiter='\t');return q.fieldnames,list(q)
def write(p,fields,rows):
    with p.open('w',newline='') as f:
        q=csv.DictWriter(f,fieldnames=fields,delimiter='\t');q.writeheader();q.writerows(rows)
out=I/'POWER_SERIES_ISOLATED_ROOT_COMPARISON_RECEIPT.json';assert not out.exists()
proof=I/'POWER_SERIES_ISOLATED_REPROOF.md';freeze=I/'POWER_SERIES_ISOLATED_REPROOF.freeze.json';comp=I/'POWER_SERIES_ISOLATED_ROOT_COMPARISON.md'
assert sha(proof)=='4ba21ed2acc60c6b12e637d08afba9ae7b9b9f56ffcb45957af360036c97520e'
assert sha(freeze)=='f9a38676abb66fe9c624d315fad20e051f19452abafae1c3140379b12fae8763'
ids=['E:VOL_III_D_SCHEMES:theorem-characteristic-zero-power-series-obstruction','E:VOL_III_D_SCHEMES_papers:theorem-characteristic-zero-power-series-obstruction']
fa,adj=read(D/'ADJUDICATIONS.tsv');fi,inv=read(R/'INVENTORY.tsv');before={}
for eid in ids:
    a=next(x for x in adj if x['row_id']==eid);v=next(x for x in inv if x['row_id']==eid)
    before[eid]={k:a[k] for k in ['mathematical_status','remaining_admission_work','credited_to','proof_record','proof_sha256','comparison_record','comparison_sha256']}
    a['remaining_admission_work']='Complete strict isolated main-statement reconstruction accepted for ordinary differentials and the discrete square-zero lifting obstruction. Whole-volume human provenance and chapter writing/admission remain pending. The positive-characteristic main statement is separate.'
    a['credited_to']+=' Additional strict isolated reconstruction: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/power_series_isolated, frozen 2026-12-10T04:16:19.990477+00:00. Separate complete source-aware root comparison and exact finite controls. The worker read only the designated main-statement packet before freezing and proved its auxiliary assertions internally. Subsequent source-aware fibration work is a separate exposure period. Existing human and inherited AI credits remain; no novelty, human-review or formal-verification claim.'
    v['credited_to']=a['credited_to']
    v['checks']+=' Additional strict isolated main-statement re-proof and separate root comparison: records/independent/POWER_SERIES_ISOLATED_ROOT_COMPARISON_RECEIPT.json; ordinary nonprojectivity and explicit failed discrete square-zero lift accepted.'
target='inputs/TOME_I_A/volumes/VOL_III_D_SCHEMES/VOL_III_D_SCHEMES_papers_stage2/papers/cohen/VOL_III_D_SCHEMES_papers_cohen.tex'
obj={'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'type':'targeted proof check after independent single-main-statement reconstruction',
 'outcome':'Full characteristic-zero ordinary-differential obstruction and explicit discrete square-zero failure accepted for both exact occurrences, without extra hypotheses.',
 'independent_worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/power_series_isolated',
 'independent_freeze_utc':json.loads(freeze.read_text())['proof_frozen_utc'],
 'exact_rows':ids,'proof_record':str(proof.relative_to(R)),'proof_sha256':sha(proof),
 'comparison_record':str(comp.relative_to(R)),'comparison_sha256':sha(comp),
 'freeze_receipt_sha256':sha(freeze),'control_receipt':'records/POWER_SERIES_CHAR0_CONTROL.json',
 'control_receipt_sha256':sha(D/'POWER_SERIES_CHAR0_CONTROL.json'),
 'target_reading':{'path':target,'sha256':sha(BASE/target),'lines_read':'1159–1166;1470–1568','scope':'Exact main statement and full characteristic-zero target proof, read by source-aware root separately from the isolated worker.'},
 'new_external_human_source_readings':[],
 'human_provenance':'Existing approved schemes-core placements unchanged. No outside source was read by the isolated worker before freezing.',
 'metadata_before':before,'historical_proofs_hashes_and_verdicts_unchanged':True,
 'whole_entry_tier':'d, unchanged','human_expert_review':'none recorded','formal_certificate':'none',
 'printed_admission':False,'strict_progress_review_movement':False,
 'exposure_boundary':'Only the main-statement packet before the frozen derivation; all subsequent source-aware work is separate.'}
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
write(D/'ADJUDICATIONS.tsv',fa,adj);write(R/'INVENTORY.tsv',fi,inv)
print(json.dumps({'accepted_rows':len(ids),'receipt_sha256':sha(out),'proof_sha256':sha(proof),'comparison_sha256':sha(comp)}))
