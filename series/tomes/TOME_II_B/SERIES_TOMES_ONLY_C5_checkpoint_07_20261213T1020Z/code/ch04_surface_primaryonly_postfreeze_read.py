#!/usr/bin/env python3
"""Logged, bounded project-source reads for the explicitly authorized postfreeze comparison."""
import datetime, hashlib, json, os, sys
from pathlib import Path
ROOT=Path("/workspace/scratch/5bf771930fc0")
LOG=ROOT/"TOME_II_B"/"records"/"derivations"/"ch04_surface_primaryonly_postfreeze_exposure_log.jsonl"
request=json.load(sys.stdin)
path=Path(request["path"]).resolve()
if not path.is_relative_to(ROOT):
    raise ValueError("Only workspace sources may be opened with this reader")
raw=path.read_bytes()
lines=raw.decode("utf-8").splitlines()
first=int(request.get("line_from",1))
last=int(request.get("line_to",min(len(lines),first+199)))
if first<1 or last<first or last-first>999:
    raise ValueError("Invalid or overly broad read range")
last=min(last,len(lines))
record={
 "utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "phase":"POSTFREEZE_SOURCE_COMPARISON",
 "authorization":"Root explicitly authorized comparison with incoming current001 lines 861-963, the inherited Hilbert-square alternative, previous surface derivations, and existing maps, after the complete independent proof had been frozen and reviewed.",
 "independent_proof_v2_sha256":"decf37a0a91d986f34e9f08dd956a1e936290565998f84afe60dadb79f179dda",
 "path":str(path),
 "sha256":hashlib.sha256(raw).hexdigest(),
 "bytes":len(raw),
 "line_from":first,
 "line_to":last,
 "total_lines":len(lines),
 "purpose":request["purpose"]
}
LOG.parent.mkdir(parents=True,exist_ok=True)
with LOG.open("a",encoding="utf-8") as stream:
    stream.write(json.dumps(record,sort_keys=True)+"\n")
    stream.flush()
    os.fsync(stream.fileno())
print(json.dumps(record,sort_keys=True))
for number in range(first,last+1):
    print(str(number)+": "+lines[number-1])
