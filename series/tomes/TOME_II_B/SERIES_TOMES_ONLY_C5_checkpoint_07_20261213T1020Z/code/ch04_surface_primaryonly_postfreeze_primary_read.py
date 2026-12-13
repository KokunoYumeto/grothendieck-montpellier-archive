#!/usr/bin/env python3
"""Open exact pages of host-verified primary PDFs, only in the postfreeze phase."""
import datetime, hashlib, json, os, subprocess, sys
from pathlib import Path
ROOT=Path("/workspace/scratch/5bf771930fc0/TOME_II_B")
CACHE=Path("/tmp/ch04_surface_primaryonly_sources")
LOG=ROOT/"records"/"derivations"/"ch04_surface_primaryonly_postfreeze_exposure_log.jsonl"
req=json.load(sys.stdin)
path=Path(req["path"]).resolve()
if not path.is_relative_to(CACHE):
    raise ValueError("Primary cache path required")
raw=path.read_bytes()
digest=hashlib.sha256(raw).hexdigest()
prior=[json.loads(line) for line in LOG.read_text().splitlines() if line.strip()]
matches=[r for r in prior if r.get("phase")=="POSTFREEZE_PRIMARY_SOURCE_RETRIEVAL" and r.get("path")==str(path) and r.get("sha256")==digest and r.get("status")=="retrieved"]
if not matches:
    raise ValueError("No matching host-verified primary retrieval receipt")
pages=req["pages"]
chunks=[]
for page in pages:
    text=subprocess.check_output(["pdftotext","-layout","-f",str(page),"-l",str(page),str(path),"-"],text=True)
    chunks.append("PDF PAGE "+str(page)+"\n"+text)
opened="\n".join(chunks)
name=path.stem+"_opened_p"+"-".join(map(str,pages))+".txt"
dest=CACHE/name
if dest.exists() and dest.read_text()!=opened:
    raise FileExistsError(str(dest))
if not dest.exists(): dest.write_text(opened)
record={"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"phase":"POSTFREEZE_PRIMARY_SOURCE_OPEN","path":str(path),"sha256":digest,"url":matches[-1]["url"],"verified_final_host":matches[-1]["final_host"],"pdf_pages":pages,"exact_locator":req["locator"],"purpose":req["purpose"],"captured_text":str(dest),"captured_text_sha256":hashlib.sha256(opened.encode()).hexdigest(),"independent_proof_v2_sha256":"decf37a0a91d986f34e9f08dd956a1e936290565998f84afe60dadb79f179dda"}
with LOG.open("a") as stream:
    stream.write(json.dumps(record,sort_keys=True)+"\n")
    stream.flush()
    os.fsync(stream.fileno())
print(json.dumps(record,sort_keys=True))
print(opened,end="")
