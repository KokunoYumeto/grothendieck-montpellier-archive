#!/usr/bin/env python3
"""Give each exact pro-Tor source occurrence its own inventory explanation."""
from pathlib import Path
import csv, datetime, hashlib, json
R=Path(__file__).resolve().parents[1]
p=R/'INVENTORY.tsv'; out=R/'records/DELIGNE_PRO_TOR_REASON_CLARIFICATION_01.json'
assert not out.exists()
def sha(x): return hashlib.sha256(x.read_bytes()).hexdigest()
before=sha(p)
with p.open(newline='') as f:
    reader=csv.DictReader(f,delimiter='\t'); fields=reader.fieldnames; rows=list(reader)
reasons={
 'PAPER:a2e9a6c5a208:theorem-deligne-tor': 'The standalone current theorem-deligne-tor is checked in its full canonical nonlocal formulation by the separately frozen reconstruction and current target comparison; it awaits placement in the complete chapter, and no printed label is assigned.',
 'PAPER:834f8b2ba46f:theorem-deligne-tor': 'The historical prepared version of theorem-deligne-tor has the identical full statement hash. Its assertion is checked by the new independent proof; this does not claim a new audit of every older proof body. It is retained as a source witness for the future consolidated statement.',
 'E:RESEARCH_SA23:SA23-B1-3': 'SA23-B1-3 carries both the inherited local pro-Tor assertion and an explicitly bound current nonlocal variant. The complete canonical comparison proves the current variant and its local specialization. Both source formulations and historical checks remain retained until consolidated printing.',
 'E:VOL_III_D_SCHEMES:theorem-deligne-pro-tor-comparison': 'The indexed Deligne pro-Tor comparison contains the older local formulation together with the current nonlocal paper variant. The new canonical-map proof covers both scopes, while the earlier local proof history remains distinct. This identity has no printed statement or chapter placement yet.'
}
changes=[]
for r in rows:
    if r['row_id'] in reasons:
        changes.append({'row_id':r['row_id'],'before':r['reason'],'after':reasons[r['row_id']]})
        r['reason']=reasons[r['row_id']]
assert len(changes)==4 and len({r['after'] for r in changes})==4
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
receipt={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'trigger':'The unchanged completion checker found one generic inventory explanation repeated on four new pro-Tor rows. Each is replaced by its precise source-variant and admission explanation.',
 'inventory_before_sha256':before,'inventory_after_sha256':sha(p),'changes':changes,
 'proof_verdicts_changed':False,'historical_events_changed':False,'frozen_approvals_changed':False,
 'strict_movement':False,'printed_admission':False}
out.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'at':receipt['recorded_at_utc'],'rows_clarified':4,'receipt_sha256':sha(out)},indent=2))
