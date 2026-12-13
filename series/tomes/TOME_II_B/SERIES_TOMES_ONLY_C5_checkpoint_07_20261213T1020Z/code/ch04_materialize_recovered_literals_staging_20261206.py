#!/usr/bin/env python3
"""Materialize exact recovered audit literals; never modify a master or chapter."""
from pathlib import Path
import datetime
import hashlib
import json
import sys

ROOT = Path("/workspace/scratch/5bf771930fc0/memory_recovery_20261206_1233/TOME_II_B")
RECEIPT_DIR = ROOT / "records/reproofs/CH04_EXACT_MEMORY_RECOVERY_20261206"

def digest(data):
    return hashlib.sha256(data).hexdigest()

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def write_exclusive_or_equal(path, data):
    if path.exists():
        observed = path.read_bytes()
        if observed != data:
            raise RuntimeError("Refusing to overwrite conflicting bytes: " + str(path))
        return "existing_exact_bytes"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(data)
        stream.flush()
        import os
        os.fsync(stream.fileno())
    if path.read_bytes() != data:
        raise RuntimeError("Readback mismatch: " + str(path))
    return "created_and_read_back"

def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: materializer RECOVERY_PACKET.json")
    if not ROOT.is_dir() or not (ROOT / "code").is_dir() or not (ROOT / "records").is_dir():
        raise RuntimeError("Verified TOME working baseline is absent; root must restore it.")
    packet_path = Path(sys.argv[1])
    packet_data = packet_path.read_bytes()
    packet = json.loads(packet_data)
    if packet["permitted_root"] != "/workspace/scratch/5bf771930fc0/TOME_II_B":
        raise RuntimeError("Root guard mismatch")
    prepared = []
    for item in packet["artifacts"]:
        rel = Path(item["path"])
        if rel.is_absolute() or ".." in rel.parts or rel.parts[0] not in ("code", "records"):
            raise RuntimeError("Forbidden write target: " + str(rel))
        data = item["content"].encode("utf-8")
        if len(data) != item["original_bytes"] or digest(data) != item["sha256"]:
            raise RuntimeError("Exact recovery digest/length mismatch: " + str(rel))
        target = ROOT / rel
        if target.exists() and target.read_bytes() != data:
            raise RuntimeError("Conflicting original bytes: " + str(target))
        prepared.append((item, target, data))
    for vector in packet["known_answer_checks"]:
        if digest(vector["input"].encode("utf-8")) != vector["expected"] or not vector["passed"]:
            raise RuntimeError("Known-answer receipt failed cross-runtime verification")
    started = now()
    results = []
    for item, target, data in prepared:
        action = write_exclusive_or_equal(target, data)
        readback = target.read_bytes()
        results.append({
            "path": str(target), "store_key": item["key"], "action": action,
            "bytes": len(readback), "sha256": digest(readback),
            "expected_memory_hash_matched": True,
            "physical_readback_utc": now(),
        })
    receipt = {
        "schema": "exact-literal-physical-readback-v1",
        "started_utc": started, "finished_utc": now(),
        "root": str(ROOT), "resolved_root": str(ROOT.resolve()),
        "packet_declared_root": packet["permitted_root"],
        "authorized_staging_override": True,
        "original_materializer_sha256": "011ec67fb5e41d390f50a4b3aac4f8fd6b7c8e54715437bbf05d6c50d742acfd",
        "packet_path": str(packet_path), "packet_sha256": digest(packet_data),
        "memory_assembly_utc": packet["assembled_utc"],
        "physical_persistence": True, "artifacts": results,
        "known_answer_checks_cross_verified_with_hashlib": len(packet["known_answer_checks"]),
        "production_mutated": False, "master_mutated": False,
        "check_events_added": 0, "proof_admission": False,
        "builder_historical_identity": {
            "bytes": 38349,
            "sha256": "795ce53270e6b2a16a036f612ed6147037f26fecfb93e87f94e031e636b8d3ac",
            "literal_recovered_by_this_packet": False,
        },
    }
    receipt_data = (json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    receipt_path = RECEIPT_DIR / ("PHYSICAL_READBACK_" + stamp + ".json")
    write_exclusive_or_equal(receipt_path, receipt_data)
    print(json.dumps({
        "receipt": str(receipt_path), "receipt_sha256": digest(receipt_data),
        "files_verified": len(results), "physical_persistence": True,
        "production_mutated": False, "master_mutated": False,
    }, ensure_ascii=False))

if __name__ == "__main__":
    main()
