#!/usr/bin/env python3
"""Open only the exact Morrow arXiv API metadata already fetched from the primary endpoint."""
import datetime, hashlib, json
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path("/workspace/scratch/5bf771930fc0/TOME_II_B")
path=Path("/tmp/ch04_surface_primaryonly_sources/postfreeze_morrow_query.xml")
raw=path.read_bytes()
digest=hashlib.sha256(raw).hexdigest()
if digest!="03aeece5c4c2ac0002fddaf6995cc381880738c6d0b1b5fc586e433bf5aa5c11":
    raise ValueError("Primary metadata bytes differ")
ns={"a":"http://www.w3.org/2005/Atom"}
tree=ET.fromstring(raw)
entries=[]
for entry in tree.findall("a:entry",ns):
    entries.append({"id":entry.findtext("a:id",namespaces=ns),"title":" ".join(entry.findtext("a:title",namespaces=ns).split()),"authors":[x.findtext("a:name",namespaces=ns) for x in entry.findall("a:author",ns)],"updated":entry.findtext("a:updated",namespaces=ns)})
record={"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"phase":"POSTFREEZE_PRIMARY_METADATA_OPEN","path":str(path),"sha256":digest,"primary_host":"export.arxiv.org","entries":entries,"purpose":"Resolve the exact primary identifier of Morrow's named article; no general search engine"}
log=ROOT/"records"/"derivations"/"ch04_surface_primaryonly_postfreeze_exposure_log.jsonl"
with log.open("a") as stream: stream.write(json.dumps(record,sort_keys=True)+"\n")
out=ROOT/"records"/"derivations"/"ch04_surface_primaryonly_postfreeze_morrow_metadata_v1.json"
payload=(json.dumps(record,indent=2,sort_keys=True)+"\n").encode()
if out.exists() and out.read_bytes()!=payload: raise FileExistsError(str(out))
if not out.exists(): out.write_bytes(payload)
print(payload.decode(),end="")
