"""Preserve actual interrupted outputs before the corrected serial two-edition build."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil
root=Path(__file__).resolve().parents[1]
out=root/'records/history/ch04_axes_interrupted_build_20261206_0408'
assert not out.exists()
out.mkdir(parents=True)
paths=['TOME.pdf','TOME_WITH_HIS_TEXT.pdf','TOME.log','TOME_WITH_HIS_TEXT.log','TOME.aux','TOME_WITH_HIS_TEXT.aux','records/BUILD_REPORT.json']
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'Unaccepted interrupted build outputs, preserved without claiming a valid reader PDF.','files':[]}
for name in paths:
    p=root/name
    if not p.exists():
        receipt['files'].append({'path':name,'missing':True});continue
    q=out/name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
    receipt['files'].append({'path':name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(out/'RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
