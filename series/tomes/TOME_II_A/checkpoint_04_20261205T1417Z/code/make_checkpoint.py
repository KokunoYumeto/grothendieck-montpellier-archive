#!/usr/bin/env python3
"""Create a complete non-overwriting checkpoint at the 45-minute gate.

Persistence is a separate Library tool call; creating this ZIP does not save it.
"""
import argparse
import csv
import hashlib
import io
import json
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("number", type=int)
    args = ap.parse_args()
    root = Path(__file__).resolve().parents[1]
    workspace = root.parent
    meta = json.loads((root / "records/RUN_METADATA.json").read_text())
    start = datetime.fromisoformat(meta["started_utc"])
    due = start + timedelta(minutes=45 * args.number)
    now = datetime.now(timezone.utc)
    if now < due:
        raise SystemExit(f"Checkpoint is not due until {due.isoformat()}")
    out = workspace / f"TOME_II_A_checkpoint_{args.number:02d}.zip"
    if out.exists():
        raise SystemExit("Refusing to overwrite an earlier checkpoint")
    original_hashes = {}
    for p in (workspace / "source").rglob("*"):
        if p.is_file():
            original_hashes.setdefault(hashlib.sha256(p.read_bytes()).hexdigest(), str(p))
    snapshot = []
    for p in sorted(root.rglob("*")):
        if not p.is_file() or "__pycache__" in p.parts or p.suffix in {".pyc", ".zip"}:
            continue
        data = p.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if digest in original_hashes and data:
            raise SystemExit(f"Unchanged source copy detected: {p} = {original_hashes[digest]}")
        snapshot.append((p.relative_to(root).as_posix(), data, digest))
    manifest = io.StringIO()
    w = csv.writer(manifest, delimiter="\t", lineterminator="\n")
    w.writerow(["path", "bytes", "sha256"])
    for name, data, digest in snapshot:
        w.writerow([name, len(data), digest])
    with zipfile.ZipFile(out, "x", compression=zipfile.ZIP_DEFLATED,
                         compresslevel=6) as z:
        for name, data, digest in snapshot:
            z.writestr(name, data)
        z.writestr("CHECKPOINT_MANIFEST.tsv", manifest.getvalue())
    with zipfile.ZipFile(out) as z:
        bad = z.testzip()
        if bad:
            raise SystemExit(f"ZIP integrity failure in {bad}")
    print(json.dumps({"path": str(out), "bytes": out.stat().st_size,
                      "sha256": hashlib.sha256(out.read_bytes()).hexdigest(),
                      "files": len(snapshot) + 1, "created_utc": now.isoformat(),
                      "due_utc": due.isoformat()}, indent=2))


if __name__ == "__main__":
    main()
