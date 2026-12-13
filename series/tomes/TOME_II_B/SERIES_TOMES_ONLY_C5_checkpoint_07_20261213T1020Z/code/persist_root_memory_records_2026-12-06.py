#!/usr/bin/env python3
"""Persist retained in-memory records without altering their historical timestamps.

Input is a JSON file with `records` and `external_cache` lists. Each record has
`store_key`, `value`, and optionally `body_path` and `body_field`. Earlier files
are never replaced: identical existing bytes are accepted, discrepancies fail.
Raw external-source tool responses are written outside the deliverable tree.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def create_or_verify(path: Path, data: bytes) -> dict:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != data:
            raise RuntimeError(f"Refusing to overwrite differing file: {path}")
        state = "existing-identical"
    else:
        with path.open("xb") as out:
            out.write(data)
        state = "created"
    readback = path.read_bytes()
    if readback != data:
        raise RuntimeError(f"Readback mismatch: {path}")
    return {"path": str(path), "bytes": len(data), "sha256": sha(data), "state": state}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root = args.root.resolve()
    payload = json.loads(args.input.read_text())
    start = datetime.now(timezone.utc).isoformat()
    outputs = []
    for rec in payload["records"]:
        raw = (json.dumps(rec["value"], ensure_ascii=False, indent=2) + "\n").encode()
        outputs.append(create_or_verify(root / "records/memory_observations" / (rec["store_key"] + ".json"), raw))
        if rec.get("body_path"):
            body = rec["value"][rec["body_field"]]
            outputs.append(create_or_verify(root / rec["body_path"], body.encode()))
    external = []
    for rec in payload.get("external_cache", []):
        raw = (json.dumps(rec["value"], ensure_ascii=False, indent=2) + "\n").encode()
        path = root.parent / "external_source_cache/root_web_20261206" / (rec["store_key"] + ".json")
        external.append(create_or_verify(path, raw))
    receipt = {"physical_write_started_utc": start,
               "physical_readback_completed_utc": datetime.now(timezone.utc).isoformat(),
               "historical_memory_times_preserved_without_backdating": True,
               "records": outputs,
               "external_source_cache_not_for_delivery": external}
    receipt_path = root / "records/ROOT_MEMORY_PERSISTENCE_2026-12-06.json"
    create_or_verify(receipt_path, (json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode())
    print(json.dumps({"receipt": str(receipt_path), "records": len(outputs),
                      "external_cache_records": len(external), "completed_utc": receipt["physical_readback_completed_utc"]}))

if __name__ == "__main__":
    main()
