"""Fetch the precise equivariant-Chow primary outside the deliverable tree."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import urllib.request
R=Path(__file__).resolve().parents[1]
url='https://arxiv.org/pdf/alg-geom/9508001v2'
path=R.parent/'tmp_sources/ch03_edidin_graham9508001v2.pdf'
if not path.exists():
    with urllib.request.urlopen(url,timeout=60) as response:
        data=response.read()
    assert data.startswith(b'%PDF')
    path.write_bytes(data)
result={'fetched_utc':datetime.now(timezone.utc).isoformat(),'url':url,
        'path_outside_deliverable':str(path.relative_to(R.parent)),
        'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
        'reading_claim':False,'scope':'Fetch metadata only; exact openings recorded separately.'}
receipt=R/'records/CH03_EDIDIN_GRAHAM_FETCH.json'
assert not receipt.exists()
receipt.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
