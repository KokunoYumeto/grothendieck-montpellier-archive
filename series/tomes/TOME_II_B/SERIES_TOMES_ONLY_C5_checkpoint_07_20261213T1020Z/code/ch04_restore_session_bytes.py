"""Verify exact memory freezes; remove only a proved patch-transport extra LF."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'ROOT_MEMORY_MANIFEST.json').read_text())
out=[]
for item in manifest:
    path=root/item['path']
    receipt=root/'records'/(path.stem+'_memory_receipt.json')
    expected=json.loads(receipt.read_text())
    target=expected.get('sha256',expected.get('program_sha256'))
    raw=path.read_bytes()
    before=hashlib.sha256(raw).hexdigest()
    repaired=False
    if before!=target:
        assert raw.endswith(b'\n\n')
        assert hashlib.sha256(raw[:-1]).hexdigest()==target
        path.write_bytes(raw[:-1])
        repaired=True
    actual=hashlib.sha256(path.read_bytes()).hexdigest()
    assert actual==target
    out.append({'path':item['path'],'bytes':path.stat().st_size,
                'sha256':actual,'transport_sha256_before':before,
                'removed_exactly_one_transport_added_final_lf':repaired})
result={'at_utc':datetime.now(timezone.utc).isoformat(),
        'status':'all exact memory bytes verified by Python hashlib',
        'files':out,
        'earlier_checks':['First helper had a receipt-suffix construction error; no verification was claimed.',
                          'Second helper correctly detected the added final LF; original frozen memory bytes were unchanged.']}
destination=root/'HASHLIB_VERIFICATION.json'
with destination.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps(result,indent=2))
