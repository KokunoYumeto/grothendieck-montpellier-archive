#!/usr/bin/env python3
"""Apply reviewed documentary ownership notes without mathematical promotion."""
from pathlib import Path
import csv,json,hashlib,datetime,copy
R=Path(__file__).resolve().parents[1]
receipt=R/'records/SOURCE002_ROOT_APPLICATION_RECEIPT.json'
if receipt.exists():raise SystemExit('Ownership application already recorded; refusing duplicate annotations.')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
files=['records/SOURCE002_OWNERSHIP_AMENDMENTS_PROPOSED.jsonl','records/SOURCE002_CURRENT_OWNERSHIP_AMENDMENTS_PROPOSED.jsonl']
p=[]
for f in files:p.extend(json.loads(s) for s in (R/f).read_text().splitlines())
assert len(p)==510 and len({x['row_id'] for x in p})==510
path=R/'INVENTORY.tsv'
with path.open(newline='') as f:
 reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames; rows=list(reader)
before=copy.deepcopy(rows);by={x['row_id']:x for x in rows}
hashes_before={n:sha(R/n) for n in ['INVENTORY.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv','LIBRARY_LINKS.tsv','records/INVENTORY_AMENDMENTS.jsonl']}
changes=[]
for a in p:
 row=by[a['row_id']]
 assert a['proposed_mathematical_status_change'] is None
 assert row['source_id']==a['eid']
 assert row['status']==a['original_status_unchanged']
 assert row['printed_label']==a['original_printed_label_unchanged']
 if 'original_statement_sha256' in a:assert hashlib.sha256(row['statement'].encode()).hexdigest()==a['original_statement_sha256']
 assert a['proposed_additional_reason'] not in row['reason']
 newreason=row['reason']+' | '+a['proposed_additional_reason']
 change={'reason':newreason}
 if row['row_id']=='IDX-05510':
  change['credited_to']=row['credited_to']+'; earlier same-project formulation: ResearchSa05Archive, Theorem 3.31, p. 112 (GPT-6 Astra/OpenAI project result); complete proof retained in this tome'
 changes.append({'row_id':row['row_id'],'set':change,'recorded_utc':now,'type':'documentary source-ownership clarification','basis':'Telegram002; exact 269 inherited and241 current-source ownership proposals reviewed; no mathematical status or check event changes','proposal_receipt':a['receipt']})
 row.update(change)
allowed={'reason','credited_to'}
changed=[]
for old,new in zip(before,rows):
 diff={k for k in fields if old[k]!=new[k]}
 if diff:
  assert diff<=allowed
  assert old['row_id'] in {a['row_id'] for a in p}
  changed.append({'row_id':old['row_id'],'fields':sorted(diff),'before_row_sha256':hashlib.sha256(json.dumps(old,sort_keys=True).encode()).hexdigest(),'after_row_sha256':hashlib.sha256(json.dumps(new,sort_keys=True).encode()).hexdigest()})
assert len(changed)==510
with (R/'records/INVENTORY_AMENDMENTS.jsonl').open('a') as f:
 for x in changes:f.write(json.dumps(x,ensure_ascii=False)+'\n')
tmp=path.with_suffix('.ownership.tmp')
with tmp.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
tmp.replace(path)
for n in ['CHECK_EVENTS.tsv','LITERATURE.tsv','LIBRARY_LINKS.tsv']:assert sha(R/n)==hashes_before[n]
out={'applied_utc':now,'reviewer':'GPT-6 Astra (OpenAI), TOME_II_B root; no human review','scope':'Read audit implementation, source-key ownership mapping, current-clause primary joins, all data invariants and exact SimplyConnected title attribution. Accepted per-row documentary audit; no fresh full-paper proof claim.','proposal_counts':{'inherited_known':269,'current_known_or_mixed':241},'changed_master_rows':510,'unchanged_master_rows':len(rows)-510,'master_rows':len(rows),'mathematical_status_changes':0,'new_check_events':0,'source002_known_flag_policy':'Prior project same-result citations do not make a theorem external known literature. Earlier proof/check/history retained. Four other-author same candidates remain pending scope match.','hashes_before':hashes_before,'hashes_after':{n:sha(R/n) for n in hashes_before},'proposal_hashes':{n:sha(R/n) for n in files},'changed_rows':changed}
receipt.write_text(json.dumps(out,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:f.write('\n## '+now+' — correction002 documentary application\n\nRoot applied269 inherited-source and241 current-source ownership annotations,510 unique rows. All mathematical statements, statuses, printed labels and check fields are preserved. No new proof event;411 current events remain. Only reasons and the printed bivariant theorem’s prior-project attribution changed. The exact raw source ownership for SimplyConnectedTate2026 is now resolved as ours from its title note. Four external same-result candidates remain unpromoted.\n')
print(json.dumps({k:v for k,v in out.items() if k not in ['changed_rows','hashes_before','hashes_after','proposal_hashes']}))
