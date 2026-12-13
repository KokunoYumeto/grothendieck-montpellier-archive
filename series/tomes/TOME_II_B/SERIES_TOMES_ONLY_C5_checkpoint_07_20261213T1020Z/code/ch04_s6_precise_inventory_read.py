"""Freeze exact selected S6 inventory statements before their placement decisions."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json
R=Path(__file__).resolve().parents[1]
ids={'IDX-06628','IDX-07466','IDX-07170','IDX-07971','SOURCE001-8f0b4d3e07e12d01',
     'IDEA-fe4e831280782a06','IDX-07679','STMT-e36b94f17cec2d7a','STMT-91a5505d2a3dd7a0'}
raw=(R/'INVENTORY.tsv').read_bytes()
with (R/'INVENTORY.tsv').open(newline='') as f: rows=list(csv.DictReader(f,delimiter='\t'))
selected=[r for r in rows if r['row_id'] in ids or r['source_id'] in ids]
out={'utc':datetime.now(timezone.utc).isoformat(),'inventory_sha256':hashlib.sha256(raw).hexdigest(),
     'inventory_rows':len(rows),'requested_ids':sorted(ids),'selected':selected,
     'scope':'Read-only exact statement census. No mathematical status is changed.'}
dest=R/'records/CH04_S6_EXACT_INVENTORY_BEFORE_PLACEMENT.json'
assert not dest.exists()
dest.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
for row in selected:
    print(json.dumps({k:v for k,v in row.items() if k!='checks'},ensure_ascii=False))
print(json.dumps({'matched':len(selected),'missing':sorted(ids-{r['row_id'] for r in selected}-{r['source_id'] for r in selected})}))
