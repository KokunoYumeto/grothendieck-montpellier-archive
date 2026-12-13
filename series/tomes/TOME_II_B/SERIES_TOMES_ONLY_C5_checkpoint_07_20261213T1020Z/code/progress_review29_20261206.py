#!/usr/bin/env python3
"""Actual all-row review; deliberately does not replay a historical master application."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,collections,io
root=Path(__file__).resolve().parents[1]
records=root/'records'
now=datetime.now(timezone.utc).isoformat()
prev=json.loads((records/'PROGRESS_REVIEW_28.json').read_text())
fields=['row_id','source','source_id','kind','place','printed_label','status']
def read_tsv(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def ident(p):
 b=p.read_bytes();return {'path':str(p.relative_to(root)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
rows=read_tsv(root/'INVENTORY.tsv')
old=read_tsv(records/'PROGRESS_REVIEW_28_ALL_ROW_STATES_20261206.tsv')
assert len({r['row_id'] for r in rows})==len(rows)
idx=[r for r in rows if r['source']=='index']
oldidx=[r for r in old if r['source']=='index']
assert len(idx)==8436
assert {(r['row_id'],r['source_id']) for r in idx}=={(r['row_id'],r['source_id']) for r in oldidx}
assert len({r['source_id'] for r in idx})==8436
projection=[{k:r[k] for k in fields} for r in rows]
buffer=io.StringIO(newline='');w=csv.DictWriter(buffer,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(projection)
snapshot=records/'PROGRESS_REVIEW_29_ALL_ROW_STATES_20261206.tsv'
with snapshot.open('x') as f:f.write(buffer.getvalue())
oldby={r['row_id']:r for r in old};newby={r['row_id']:r for r in projection}
changes=[{'row_id':k,'old':oldby.get(k),'current':newby.get(k)} for k in sorted(oldby.keys()|newby.keys()) if oldby.get(k)!=newby.get(k)]
masters={}
for name in ['INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','LITERATURE.tsv']:
 p=root/name;d=ident(p);d.pop('path');d['rows']=len(read_tsv(p));masters[name]=d
receipt=records/'CH04_ROOT_FINAL_CLOSED_FACTOR_INDEPENDENT_ACCEPTANCE_RECEIPT_20261206.json'
accepted=json.loads(receipt.read_text())
assert prev['actual_review_utc']<accepted['accepted_utc']<now
assert accepted['qualifies_as_main_gate_reduction'] is True
movement=[{'actual_utc':accepted['accepted_utc'],'kind':'required_main_gate_strictly_reduced','scope':accepted['accepted'],'receipt':ident(receipt)}]
gates=dict(prev['current_required_gates'])
gates['chapter4_s2']='All-weight strict-later and strict-prefix/one-final-closed-factor classes are accepted. A complete arbitrary-boundary independent derivation was physically frozen at 18:12:05 UTC and has been read by root, but its final mathematical acceptance is still pending at this review. Public integration, exact source placement and dual-edition acceptance remain required.'
report={'review_number':29,'scheduled_utc':'2026-12-06T18:15:00+00:00','actual_review_utc':now,'current_filesystem_read':True,'current_baseline':'Actual checkpoint24 logical tree and later retained proofs, with restored checkpoint22 public/master baseline still current; no lost historical master state substituted.','original_index_rows':8436,'original_eids_preserved':8436,'current_inventory_rows':len(rows),'source_counts':dict(collections.Counter(r['source'] for r in rows)),'status_counts':dict(collections.Counter(r['status'] for r in rows)),'all_row_snapshot':ident(snapshot),'masters':masters,'comparison_to_actual_review28':{'changed_or_added_row_states':changes,'count':len(changes)},'preceding_review':{'number':28,'actual_utc':prev['actual_review_utc'],'decision':prev['decision'],'consecutive_no_movement':prev['consecutive_no_movement']},'qualifying_movement':movement,'current_required_gates':gates,'excluded_from_progress':['Packaging and durable checkpoint save','Restoration or reconstruction of already completed lost outputs','Supporting lemmas or draft production without a narrower main gate','Known literature checks and finite controls alone'],'decision':'MOVEMENT','consecutive_no_movement':0,'admitted_chapters':[1,2,3],'sole_active_chapter':4,'chapter4_admitted':False,'tome_status':'INCOMPLETE','next_review_scheduled_utc':'2026-12-06T19:15:00+00:00'}
out=records/'PROGRESS_REVIEW_29.json'
with out.open('x') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
para=f'''\n## Review 29 — scheduled 18:15 UTC; performed {now}\n\nMovement: yes. All {len(rows):,} actual inventory rows and all 8,436 original EIDs were read and compared with the actual review28 snapshot. Changed row states: {len(changes)}. The all-weight theorem for a strict-later prefix followed by one closed final factor was accepted at {accepted['accepted_utc']}; this strictly narrows the required boundary gate. The complete arbitrary-boundary independent candidate was frozen and fully read, but its acceptance is pending at this review. Supporting lemmas, packaging, reconstruction and draft production are not separately counted as movement. Exact current states and all remaining gates are retained in records/PROGRESS_REVIEW_29.json. Consecutive reviews without movement: 0. Next review: 19:15 UTC. Chapter4 remains the sole active, unadmitted chapter; the tome is INCOMPLETE.\n'''
for name in ['PROGRESS_LEDGER.md','REPORT.md']:
 with (root/name).open('a') as f:f.write(para)
assert (root/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
print(json.dumps({'actual_utc':now,'review':ident(out),'snapshot':ident(snapshot),'rows':len(rows),'original_eids':len(idx),'changed_states':len(changes),'master_counts':{k:v['rows'] for k,v in masters.items()},'decision':'MOVEMENT','consecutive_no_movement':0},indent=2))
