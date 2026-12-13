#!/usr/bin/env python3
"""Stage exact current-known documentary amendments. No master mutations."""
import csv,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[2]
BOOK=ROOT/'TOME_II_B';STAGE=BOOK/'records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
inp=BOOK/'records/SOURCE002_CURRENT_KNOWN_OWNERSHIP.tsv'
rows=list(csv.DictReader(inp.open(),delimiter='\t'))
master={r['row_id']:r for r in csv.DictReader((BOOK/'INVENTORY.tsv').open(),delimiter='\t')}
out=[]
for r in rows:
 m=master[r['row_id']]
 assert m['status']==r['status_unchanged']and m['printed_label']==r['printed_label']
 assert hashlib.sha256(m['statement'].encode()).hexdigest()==r['statement_sha256']
 note=('[Telegram002 current-source ownership review] '+r['unique_reason']+
  ' Exact other-author primary match: '+r['actual_external_primary_match']+
  ' Source ownership and original opening limits: records/SOURCE002_CURRENT_KNOWN_OWNERSHIP.tsv#'+r['row_id']+
  '. This annotation adds no proof check, changes no mathematical scope, and retains all own deductions, corrections, gaps, later transfers and editorial-only witness limits.')
 out.append(dict(kind='proposed documentary current-source ownership amendment',
  row_id=r['row_id'],eid=r['source_id'],original_status_unchanged=m['status'],
  original_printed_label_unchanged=m['printed_label'],
  original_statement_sha256=r['statement_sha256'],
  exact_atom_matches=r['exact_atom_matches'],
  other_author_credit=r['actual_other_author_credit'],
  proposed_additional_reason=note,proposed_mathematical_status_change=None,
  receipt='records/SOURCE002_CURRENT_KNOWN_OWNERSHIP.tsv',
  approval='NOT APPLIED; requires root review'))
p=STAGE/'SOURCE002_CURRENT_OWNERSHIP_AMENDMENTS_PROPOSED.jsonl'
p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n'for x in out))
receipt={'staged_utc':datetime.now(timezone.utc).isoformat(),'rows':len(out),
 'input_audit_sha256':sha(inp),'proposed_sha256':sha(p),
 'master_inventory_sha256':sha(BOOK/'INVENTORY.tsv'),
 'check_events_sha256':sha(BOOK/'CHECK_EVENTS.tsv'),
 'original_amendments_sha256':sha(BOOK/'records/INVENTORY_AMENDMENTS.jsonl'),
 'master_mutations':False,'mathematical_status_changes':0,'events_added':0,
 'scope':'241 current known-prefix/mixed rows only; four pending-word cases remain separate.'}
(STAGE/'SOURCE002_CURRENT_OWNERSHIP_PROPOSAL_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt))
