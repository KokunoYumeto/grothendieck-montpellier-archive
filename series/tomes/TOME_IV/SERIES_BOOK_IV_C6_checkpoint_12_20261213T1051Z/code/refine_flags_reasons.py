"""Attach each admitted reason to its actual source assertion and occurrence.

This changes explanatory metadata only. The original admission receipt and
before/after status history remain immutable.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv,json,re,hashlib

ROOT=Path(__file__).resolve().parents[1]
def read(path):
    with path.open(newline='') as stream:return list(csv.DictReader(stream,delimiter='\t'))
path=ROOT/'INVENTORY.tsv'
rows=read(path)
decisions={r['row_id']:r for r in read(ROOT/'records/flags_admission_candidates.tsv')
           if r['coverage'] in ('full','refuted and corrected')}
formal={r['label']:r for r in json.loads((ROOT/'records/FLAGS_PRINTED_STATEMENTS.json').read_text())}
changes=[]
before=hashlib.sha256(path.read_bytes()).hexdigest()
for row in rows:
    if row['row_id'] not in decisions:continue
    decision=decisions[row['row_id']]
    occurrences=json.loads(decision['source_occurrences'])
    locator=occurrences[0]['locator']
    labels=decision['printed_labels'].split(';')
    names=[formal[label]['name'] if label in formal else label for label in labels]
    reason=('The source assertion '+row['source_id']+' at '+locator+' is compared with '+
            '; '.join(names)+'. '+decision['reason']+
            ' Its complete occurrence and attribution comparison is preserved in records/flags_admission_candidates.tsv at '+row['row_id']+'.')
    if row['reason']!=reason:
        changes.append({'row_id':row['row_id'],'before_reason':row['reason'],'after_reason':reason,
                        'status_unchanged':row['status'],'statement_unchanged_sha256':hashlib.sha256(row['statement'].encode()).hexdigest()})
        row['reason']=reason
if changes:
    with path.open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]),delimiter='\t')
        writer.writeheader();writer.writerows(rows)
    receipt={'changed_at':datetime.now(timezone.utc).isoformat(),'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
             'scope':'Source-specific explanatory metadata. No status, mathematical statement or printed placement changed.',
             'before_inventory_sha256':before,'after_inventory_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
             'changes':changes}
    (ROOT/'records/FLAGS_REASON_REFINEMENT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reason_metadata_rows_changed':len(changes),'status_changes':0}))
