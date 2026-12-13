#!/usr/bin/env python3
"""Persist one previously frozen surface artifact in authorized external staging.

Input: one JSON object on stdin with relative_path, data_base64, and sha256.
Existing different bytes are never overwritten. This program does not access
TOME_II_B, production files, or primary-source texts.
"""
import base64
import datetime
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys

STAGING = Path("/tmp/tome_ch04_post_checkpoint18/surface")
item = json.load(sys.stdin)
rel = PurePosixPath(item["relative_path"])
if rel.is_absolute() or ".." in rel.parts:
    raise ValueError("Unsafe relative path")
if not rel.name.startswith("ch04_surface_primaryonly_"):
    raise ValueError("Artifact prefix is required")
if rel.parts[0] not in ("code", "records"):
    raise ValueError("Unexpected staging subdirectory")
raw = base64.b64decode(item["data_base64"], validate=True)
digest = hashlib.sha256(raw).hexdigest()
if digest != item["sha256"]:
    raise ValueError("Frozen SHA256 mismatch before write")
dest = STAGING.joinpath(*rel.parts)
dest.parent.mkdir(parents=True, exist_ok=True)
if dest.exists():
    if dest.read_bytes() != raw:
        raise FileExistsError("Refusing to overwrite different bytes: " + str(dest))
    disposition = "already present with identical bytes"
else:
    with dest.open("xb") as stream:
        stream.write(raw)
    disposition = "created"
saved_digest = hashlib.sha256(dest.read_bytes()).hexdigest()
if saved_digest != digest:
    raise IOError("Saved SHA256 differs from frozen bytes")
receipt = {
    "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "path": str(dest),
    "bytes": len(raw),
    "sha256": saved_digest,
    "disposition": disposition,
}
log = STAGING / "records" / "derivations" / "ch04_surface_primaryonly_persistence_runs.jsonl"
log.parent.mkdir(parents=True, exist_ok=True)
with log.open("a", encoding="utf-8", newline="\n") as stream:
    stream.write(json.dumps(receipt, sort_keys=True) + "\n")
print(json.dumps(receipt, sort_keys=True))
