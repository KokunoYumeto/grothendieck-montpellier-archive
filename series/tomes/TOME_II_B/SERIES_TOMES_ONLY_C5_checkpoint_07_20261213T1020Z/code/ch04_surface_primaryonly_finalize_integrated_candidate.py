#!/usr/bin/env python3
"""Preserve the first integrated candidate and make its finite-field scope explicit."""
import datetime
import hashlib
import json
from pathlib import Path
ROOT=Path("/workspace/scratch/5bf771930fc0/TOME_II_B")
path=ROOT/"chapters"/"04_surface_reduction.tex"
rec=ROOT/"records"/"derivations"
old=path.read_bytes()
old_hash=hashlib.sha256(old).hexdigest()
if old_hash!="7fdde041f176f87041ca4f48bf7b5568ece5fce5046592111704e7501f96a8c9":
    raise ValueError("Own candidate changed; refusing to overwrite")
backup=rec/"ch04_surface_primaryonly_integrated_candidate_v1.tex"
if backup.exists():
    if backup.read_bytes()!=old:
        raise FileExistsError(str(backup))
else:
    backup.write_bytes(old)
text=old.decode()
changes=[
 (r"Let \(F\) be a finite field and let \(X\in\mathcal D(F)\).",
  r"Let \(F/k\) be a finite extension and let \(X\in\mathcal D(F)\)."),
 (r"Let \(F\) be a finite field, put \(K=F(t)\), and let \(A/K\) be a",
  r"Let \(F/k\) be a finite extension, put \(K=F(t)\), and let \(A/K\) be a"),
]
for before,after in changes:
    if text.count(before)!=1:
        raise ValueError("Scope replacement did not match exactly once")
    text=text.replace(before,after)
raw=text.encode()
path.write_bytes(raw)
receipt=json.loads((rec/"ch04_surface_primaryonly_integrated_candidate_receipt_v1.json").read_text())
receipt.update({
 "utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "bytes":len(raw),
 "sha256":hashlib.sha256(raw).hexdigest(),
 "previous_integrated_candidate":str(backup),
 "previous_integrated_sha256":old_hash,
 "scope_clarification":"The amplification and model lemmas explicitly quantify over finite extensions F/k, so the fixed characteristic p, fixed ell, and D(F) notation have exactly the declared common scope. These are precisely the fields used in the proof.",
 "compiled":False
})
receipt["changes"].append("Explicit finite-extension scope F/k in the amplification and model lemma statements")
out=rec/"ch04_surface_primaryonly_integrated_candidate_receipt_v2.json"
payload=(json.dumps(receipt,indent=2,sort_keys=True)+"\n").encode()
if out.exists():
    raise FileExistsError(str(out))
out.write_bytes(payload)
print(payload.decode(),end="")
