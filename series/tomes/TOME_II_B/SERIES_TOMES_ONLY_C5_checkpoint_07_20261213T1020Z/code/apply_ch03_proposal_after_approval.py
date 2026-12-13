#!/usr/bin/env python3
"""Apply an exactly approved Chapter3 proposal. Never grants its own approval.

Usage: python code/apply_ch03_proposal_after_approval.py --approval PATH
The root's written approval must contain approve_chapter3_proposal=true and the
exact SHA256 of records/CH03_COMPLETE_PROPOSAL_RECEIPT.json.  The present packet
has NOT received this approval.  No fallback or automatic status promotion.
"""
import argparse,csv,hashlib,io,json,os
from datetime import datetime,timezone
from pathlib import Path
B=Path(__file__).resolve().parents[1];R=B/'records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
pa=argparse.ArgumentParser();pa.add_argument('--approval',required=True);a=pa.parse_args()
approval_path=Path(a.approval).resolve();approval=json.loads(approval_path.read_text())
receipt_path=R/'CH03_COMPLETE_PROPOSAL_RECEIPT.json';receipt=json.loads(receipt_path.read_text())
assert approval.get('approve_chapter3_proposal') is True,'Explicit root approval is absent'
assert approval.get('proposal_receipt_sha256')==sha(receipt_path),'Approval names a different proposal'
assert approval.get('reviewed_pending_scopes_retained') is True,'Root must explicitly retain the pending clauses'
assert not(R/'CH03_MASTER_PROPOSAL_APPLIED.json').exists(),'A prior application receipt exists'
assert sha(B/'INVENTORY.tsv')==receipt['master_inventory_before_sha256'],'Inventory changed since proposal'
assert sha(B/'CHECK_EVENTS.tsv')==receipt['master_events_before_sha256'],'Events changed since proposal'
for fn,h in receipt['output_hashes'].items():assert sha(R/fn)==h, 'Proposal artifact changed: '+fn
old=rows(B/'INVENTORY.tsv');oldby={r['row_id']:r for r in old};fields=list(old[0])
amend=[json.loads(s)for s in(R/'CH03_COMPLETE_AMENDMENTS_PROPOSED.jsonl').read_text().splitlines()if s]
add=rows(R/'CH03_ALL_ADDITIONS_PROPOSED.tsv');new_events=rows(R/'CH03_CHECK_EVENTS_PROPOSED.tsv')
current_events=rows(B/'CHECK_EVENTS.tsv');oldids={r['event_id']for r in current_events}
assert len({r['event_id']for r in new_events})==len(new_events)
assert not(oldids&{r['event_id']for r in new_events})
assert len({r['row_id']for r in add})==len(add)
assert not(set(oldby)&{r['row_id']for r in add})
new=[dict(r)for r in old];newby={r['row_id']:r for r in new}
immutable=['row_id','source','source_id','kind','statement','credited_to']
for change in amend:
 rid=change['row_id'];original=oldby[rid]
 assert hashlib.sha256(canon(original).encode()).hexdigest()==change['expected_before_record_sha256'],rid
 assert not(set(change['set'])&set(immutable)), 'Immutable source field mutation: '+rid
 newby[rid].update(change['set'])
 for k in immutable:assert newby[rid][k]==original[k]
 changed={k for k in fields if original[k]!=newby[rid][k]}
 assert changed<=set(change['set'])
new.extend(add)
assert new==rows(R/'CH03_PROPOSED_INVENTORY.tsv'),'Full proposed inventory does not match the amendments'

# Stage all three outputs first. Old event and amendment bytes remain exact
# prefixes; inventory preserves every source string and every unaffected row.
before_events=(B/'CHECK_EVENTS.tsv').read_bytes()
assert before_events.endswith(b'\n'),'Unexpected missing final newline in event master'
buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=list(current_events[0]),delimiter='\t',lineterminator='\n');w.writerows(new_events)
new_event_bytes=before_events+buf.getvalue().encode()
assert new_event_bytes[:len(before_events)]==before_events
amendpath=R/'INVENTORY_AMENDMENTS.jsonl';before_amend=amendpath.read_bytes()if amendpath.exists()else b''
assert not before_amend or before_amend.endswith(b'\n')
now=datetime.now(timezone.utc).isoformat()
added_amend=b''.join((json.dumps({'applied_utc':now,'approval_file_sha256':sha(approval_path),
 'proposal_receipt_sha256':sha(receipt_path),'chapter3_exact_change':c},ensure_ascii=False)+'\n').encode()for c in amend)
invstage=B/'INVENTORY.tsv.ch03-staged'
with invstage.open('w',newline='')as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(new)
evstage=B/'CHECK_EVENTS.tsv.ch03-staged';evstage.write_bytes(new_event_bytes)
astage=R/'INVENTORY_AMENDMENTS.jsonl.ch03-staged';astage.write_bytes(before_amend+added_amend)
assert sha(invstage)==receipt['output_hashes']['CH03_PROPOSED_INVENTORY.tsv']
backup=R/'HISTORY_BEFORE_CH03_APPROVED_APPLY';backup.mkdir(exist_ok=False)
(backup/'INVENTORY.tsv').write_bytes((B/'INVENTORY.tsv').read_bytes())
(backup/'CHECK_EVENTS.tsv').write_bytes(before_events)
(backup/'INVENTORY_AMENDMENTS.jsonl').write_bytes(before_amend)
os.replace(invstage,B/'INVENTORY.tsv');os.replace(evstage,B/'CHECK_EVENTS.tsv');os.replace(astage,amendpath)
result={'applied_utc':now,'root_approval':approval,'approval_file':str(approval_path),'approval_sha256':sha(approval_path),
 'approved_proposal_receipt_sha256':sha(receipt_path),'inventory_before':receipt['master_inventory_before_sha256'],
 'inventory_after':sha(B/'INVENTORY.tsv'),'events_before':receipt['master_events_before_sha256'],
 'events_after':sha(B/'CHECK_EVENTS.tsv'),'original_event_bytes_preserved_as_exact_prefix':True,
 'original_amendment_bytes_preserved_as_exact_prefix':True,'original_source_fields_unchanged':True,
 'inventory_rows':len(new),'event_rows':len(current_events)+len(new_events),'pending_scopes_retained':True,
 'not_performed':'No chapter prose, bibliography, PDF, library-link pages or source originals were edited.'}
(R/'CH03_MASTER_PROPOSAL_APPLIED.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result))
