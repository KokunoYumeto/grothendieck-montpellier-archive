from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
R=Path(__file__).resolve().parents[1]
names=['records/derivations/ch04_root_s2_strict_four_and_frame_review_2026-12-06.md',
       'records/derivations/ch04_root_codim2_trace_before_source_comparison_2026-12-06.md']
record={'utc':datetime.now(timezone.utc).isoformat(),'actor':'/root','files':[]}
for name in names:
    p=R/name; b=p.read_bytes()
    record['files'].append({'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
p=R/'records/CH04_ROOT_S2_REVIEW_AND_CODIM2_INITIAL_FREEZE_2026-12-06.json'
assert not p.exists()
p.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
