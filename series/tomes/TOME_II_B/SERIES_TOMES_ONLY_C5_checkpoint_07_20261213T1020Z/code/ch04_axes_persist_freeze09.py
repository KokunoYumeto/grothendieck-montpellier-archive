#!/usr/bin/env python3
"""Persist declared immutable UTF-8 memory artifacts and cross-check SHA256."""
from pathlib import Path,PurePosixPath
import hashlib,json,sys
ROOT=Path("/tmp/tome_ch04_post_checkpoint18/axes")
records=[]
for artifact in json.load(sys.stdin):
    data=artifact["content"].encode("utf-8")
    actual=hashlib.sha256(data).hexdigest()
    if actual!=artifact["sha256"]:
        raise RuntimeError("memory/hashlib mismatch: "+artifact["store_key"])
    for name in artifact["paths"]:
        rel=PurePosixPath(name)
        if rel.is_absolute() or ".." in rel.parts:
            raise RuntimeError("invalid relative artifact path")
        path=ROOT/name
        path.parent.mkdir(parents=True,exist_ok=True)
        if path.exists():
            if path.read_bytes()!=data:
                raise RuntimeError("refusing to alter an existing freeze: "+str(path))
        else:
            with path.open("xb") as stream:
                stream.write(data)
        persisted=path.read_bytes()
        if persisted!=data:
            raise RuntimeError("byte mismatch after persistence")
        records.append({"path":name,"store_key":artifact["store_key"],"memory_freeze_utc":artifact.get("freeze_utc"),"characters":len(artifact["content"]),"bytes":len(persisted),"sha256":hashlib.sha256(persisted).hexdigest()})
print(json.dumps(records,indent=2))
