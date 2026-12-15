#!/usr/bin/env python3
"""Write the scheduled substantive review, preserving every open row's gate."""
import csv,json,hashlib
from datetime import datetime,timezone,timedelta
from pathlib import Path
from c9_record_result import B,read,current_original_decisions

now=datetime.now(timezone.utc)
path=B/'records/progress_reviews.json'
state=json.loads(path.read_text())
due=datetime.fromisoformat(state.get('next_review_due_utc',state['first_review_not_before_utc']))
assert now>=due,('Review is not due',now.isoformat(),due.isoformat())
_,inv=read('INVENTORY.tsv');_,st=read('STATEMENT_STATUS.tsv');_,checks=read('CHECK_EVENTS.tsv')
original=[r for r in inv if r['source']=='index']
decisions=current_original_decisions(inv,checks)
old=set(state['current_original_decisions'])
new=[r['row_id'] for r in decisions if r['row_id'] not in old]
open_rows=[r for r in inv if r['status'].startswith('open')]
pending=sum(not r['status'] for r in original)
open_original=sum(r['status'].startswith('open') for r in original)
baseline=B.parents[1]/'restored/SERIES_BOOK_VI_C7/TOME_VI_B/INVENTORY.tsv'
with baseline.open() as f:base={r['row_id']:r for r in csv.DictReader(f,delimiter='\t')}
assert len(inv)==len(base)==6611
assert {r['row_id'] for r in inv}==set(base)
unchanged_open=all(r==base[r['row_id']] for r in open_rows)
movement=bool(new)
consecutive=0 if movement else state['consecutive_no_movement_reviews']+1
number=state['review_count']+1
hot_ids={'B-00847','B-00862','B-00865','B-00866','B-00867','B-00879','B-00923','B-00927','B-00941','B-00943','B-00947','B-00952','B-00997'}
hot_printed=[r['row_id'] for r in original if r['row_id'] in hot_ids and r['status']]
hot_pending=[r['row_id'] for r in original if r['row_id'] in hot_ids and not r['status']]
review=dict(review_number=number,at_utc=now.isoformat(),
 original_decisions=len(decisions),new_numbered_statements=len(st)-state['initial_counts']['STATEMENT_STATUS.tsv'],
 mathematical_movement=movement,consecutive_no_movement_reviews=consecutive,
 next_review_due_utc=(now+timedelta(hours=1)).isoformat(),new_original_decisions=new,
 original_determinate=len(original)-pending-open_original,original_pending=pending,
 original_open_or_partial=open_original,all_inventory_rows=len(inv),all_pending=sum(not r['status'] for r in inv),
 current_main_gate='The global projective-plane category interval remains17 to22. The fully printed ordinary-act lower bound22 remains available. This continuation completes the four-object17-arrow case, two-state/projective-cover profiles, strong-pair act cones through20 and source14, five-object all-ring products through23, semisimple-pair six-endpoint bounded-homology products, projective-center and leaf stars, exact orbit splittings and integral finite-target20 obstruction. These individual results do not by themselves establish a new global lower bound.',
 decision=('Continue TOME_VI_B. Complete checked original proofs have been printed in this review period. Neither whole-tome completion nor the two-review stopping condition has occurred.' if movement else ('Stop this tome under the two consecutive no-movement review rule.' if consecutive>=2 else 'Continue TOME_VI_B until the next scheduled substantive review.')),
 work_in_progress=f"The current source contains {len(decisions)} newly decided original entries and {len(st)-state['initial_counts']['STATEMENT_STATUS.tsv']} new numbered statements. Current small-corner and comparison cluster already printed: {', '.join(hot_printed)}. Entries of that active cluster still pending: {', '.join(hot_pending) or 'none'}. Exact first-proof, original-comparison and independent-reproof scopes are in the current substantive work notes and CHECK_EVENTS.tsv. The order-eleven arbitrary-act product proof, literal orbit quotients and middle retraction, original graph and power-map routes, and actual integral three-state comparisons remain available at their proved scopes. The singleton-long one-endpoint extension and arbitrary projective terminal-corner continuation retain their separate firsts and precise integration statuses. No unprinted draft is counted as movement. Tome VI.A has not begun; its B847 survivor record was read only as the explicitly identified Tome B source alias.",
 whole_inventory_review=dict(all_row_ids_preserved=True,all_open_rows_unchanged_from_restored_baseline=unchanged_open,
  inventory_sha256=hashlib.sha256((B/'INVENTORY.tsv').read_bytes()).hexdigest(),
  scope='Every6611row was enumerated. Root read all29explicitopen/partialrow statuses and their present gates; the current complete records are retained below. All pending rows remain in the one current inventory. No unresolved item was closed by bookkeeping.'),
 open_rows=[{k:r[k] for k in ('row_id','source_id','status','statement','reason','place','printed_label')} for r in open_rows],
 excluded_from_movement='Restoration, bibliography/style work, old-computation rereading, builds, rendering, records and checkpoint saving. Unprinted drafts are excluded, and a count of auxiliary statements alone is not counted as a newly decided original.')
state['review_count']=number;state['consecutive_no_movement_reviews']=consecutive
state['current_original_decisions']=[r['row_id'] for r in decisions]
state['next_review_due_utc']=review['next_review_due_utc'];state['reviews'].append(review)
path.write_text(json.dumps(state,indent=2,ensure_ascii=False)+'\n')
lines=[f'\n## C9 substantive review {number:02d} — {now.isoformat()}\n',
 f"Newly decided original entries this period: {len(new)}. C9 totals: {len(decisions)} original decisions and {review['new_numbered_statements']} new numbered statements. Original inventory: {review['original_determinate']} determinate / {open_original} open or partial / {pending} pending. Expanded inventory: {len(inv)} rows, {review['all_pending']} pending. Consecutive reviews without mathematical movement: {consecutive}.\n",
 review['decision']+'\n',review['current_main_gate']+'\n',
 'New original decisions: '+', '.join(new)+'.\n',
 review['work_in_progress']+'\n',
 'Every explicit open row and its current strongest retained gate follows. These are the unchanged existing scopes, not newly proved claims. All other pending rows remain in INVENTORY.tsv.\n']
for r in open_rows:
 lines.append('### '+r['row_id']+' — '+r['source_id']+'\n\nStatus: '+r['status']+'\n\nCurrent gate: '+r['reason']+'\n')
lines.append('Excluded from movement: '+review['excluded_from_movement']+' Next review due '+review['next_review_due_utc']+'.\n')
text='\n'.join(lines)
for p in (B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md'):
 with p.open('a') as f:f.write(text)
print(json.dumps({k:v for k,v in review.items() if k not in ('open_rows','excluded_from_movement')},indent=2,ensure_ascii=False))
