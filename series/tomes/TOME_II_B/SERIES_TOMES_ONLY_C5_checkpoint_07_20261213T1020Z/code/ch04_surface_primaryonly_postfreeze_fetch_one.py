#!/usr/bin/env python3
"""Fetch one explicitly selected exact primary URL, with strict host checks."""
import datetime, hashlib, json, sys
from pathlib import Path
import urllib.parse, urllib.request
ROOT=Path("/workspace/scratch/5bf771930fc0/TOME_II_B")
CACHE=Path("/tmp/ch04_surface_primaryonly_sources")
req=json.load(sys.stdin)
url=req["url"]
parsed=urllib.parse.urlparse(url)
hosts={"arxiv.org","export.arxiv.org","www.numdam.org","math.mit.edu","faculty.bicmr.pku.edu.cn","www.jmilne.org"}
if parsed.scheme!="https" or parsed.hostname not in hosts:
    raise ValueError("Unselected primary host")
name=req["name"]
if "/" in name or not name.startswith("postfreeze_"):
    raise ValueError("Unsafe cache filename")
class Guard(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,r,fp,code,msg,headers,newurl):
        p=urllib.parse.urlparse(newurl)
        if p.scheme!="https" or p.hostname!=parsed.hostname:
            raise RuntimeError("Cross-host redirect rejected before reading")
        return super().redirect_request(r,fp,code,msg,headers,newurl)
record={"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"phase":"POSTFREEZE_PRIMARY_SOURCE_RETRIEVAL","url":url,"purpose":req["purpose"],"independent_proof_v2_sha256":"decf37a0a91d986f34e9f08dd956a1e936290565998f84afe60dadb79f179dda"}
try:
    with urllib.request.build_opener(Guard()).open(urllib.request.Request(url,headers={"User-Agent":"Primary-source verification"}),timeout=35) as response:
        final=response.geturl()
        if urllib.parse.urlparse(final).hostname!=parsed.hostname:
            raise RuntimeError("Final host rejected before reading")
        raw=response.read()
    path=CACHE/name
    if path.exists() and path.read_bytes()!=raw:
        raise FileExistsError("Differing cached bytes")
    if not path.exists(): path.write_bytes(raw)
    record.update({"status":"retrieved","final_url":final,"final_host":parsed.hostname,"path":str(path),"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),"text_opened_by_this_retrieval":False})
except Exception as exc:
    record.update({"status":"failed","error":repr(exc)})
log=ROOT/"records"/"derivations"/"ch04_surface_primaryonly_postfreeze_exposure_log.jsonl"
with log.open("a") as stream: stream.write(json.dumps(record,sort_keys=True)+"\n")
out=ROOT/"records"/"derivations"/("ch04_surface_primaryonly_"+name.replace(".","_")+"_retrieval.json")
payload=(json.dumps(record,indent=2,sort_keys=True)+"\n").encode()
if out.exists() and out.read_bytes()!=payload: raise FileExistsError(str(out))
if not out.exists(): out.write_bytes(payload)
print(payload.decode(),end="")
