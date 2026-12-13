#!/usr/bin/env python3
"""Record a root-approved immutable batch, without printing or admitting entries.

This is bookkeeping after human-readable review. It is not a proof checker and
does not decide which recommendations should be approved.
"""
from pathlib import Path
import argparse,csv,datetime,hashlib,json

P=argparse.ArgumentParser();P.add_argument('approval',type=Path);args=P.parse_args()
R=Path(__file__).resolve().parents[1];D=R/'records'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def write(p,fields,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
approval=json.loads(args.approval.read_text())
assert approval['root_review_completed'] is True
fa,adju=read(D/'ADJUDICATIONS.tsv');previous={x['row_id']:x for x in adju}
fi,inv=read(R/'INVENTORY.tsv');lookup={x['row_id']:x for x in inv}
fw,states=read(D/'WORK_STATE.tsv');sl={x['row_id']:x for x in states}
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat();new=[]
for a in approval['approved_rows']:
    rid=a['row_id'];assert rid in lookup
    if rid in previous:continue
    assert a['mathematical_status'] in ('proved','known, cited','false as stated, with the counterexample and the corrected statement')
    for name in ('proof','comparison'):
        assert digest(R/a[name+'_record'])==a[name+'_sha256'],a[name+'_record']
    x=lookup[rid];assert not x['status'] and not x['statement']
    assert x['printed_label']=='not printed'
    out={k:a.get(k,'') for k in fa}
    out.update(who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; worker',
        human_expert_review='none recorded',formal_certificate='none',
        printed_label='not printed',recorded_at=stamp,
        event_id='CURRENT:'+hashlib.sha256(rid.encode()).hexdigest()[:16])
    assert out['checked_scope'] and out['relation_to_input']
    new.append(out)
    x.update(status=out['mathematical_status'],credited_to=out['credited_to'],reason=a['individual_reason'])
    x['checks']+=' Current run: '+out['event_id']+'; exact scope and exposure in records/ADJUDICATIONS.tsv; approved by '+args.approval.name+'.'
    sl[rid].update(workflow_state='mathematical verdict recorded; chapter admission pending',
        mathematical_status=out['mathematical_status'],current_run_mathematical_check=out['event_id'])
write(R/'INVENTORY.tsv',fi,inv);write(D/'WORK_STATE.tsv',fw,states);write(D/'ADJUDICATIONS.tsv',fa,adju+new)
all_rows=adju+new
summary={'recorded_at':stamp,'inventory_rows_with_verdict':len(all_rows),
 'proved':sum(x['mathematical_status']=='proved' for x in all_rows),
 'known_cited':sum(x['mathematical_status']=='known, cited' for x in all_rows),
 'false_as_stated':sum(x['mathematical_status'].startswith('false as stated') for x in all_rows),
 'distinct_scope_clusters':len({x['cluster'] for x in all_rows}),
 'printed_rows':0,'admitted_chapters':0,'human_provenance_census':'pending',
 'human_expert_review':'none recorded','new_rows_in_this_batch':len(new),
 'count_note':'Row and cluster counts are accounting units, not numbers of distinct new theorems.'}
(D/'ADJUDICATION_SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
