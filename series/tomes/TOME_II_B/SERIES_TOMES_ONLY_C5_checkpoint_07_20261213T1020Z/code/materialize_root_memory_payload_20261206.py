#!/usr/bin/env python3
"""Materialize retained memory bytes without executing recovered programs.

All payload and per-record receipts are checked before any entry is created.
Existing conflicting bytes, symlinks, and nonregular files are refused.
Entries and the copied executed-control source are made read-only (0444).
The output manifest reports actual physical readback, not in-memory hashes only.
"""
from __future__ import annotations

import collections
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import stat

EXPECTED_PAYLOAD_SHA256 = "677d3dfc974cfb0b3a6547a46ce08e1c0b03ae2829b0b2a5caf2726f6c08930e"
EXPECTED_RECORD_COUNT = 78
EXPECTED_CONTROL_BYTES = 3395
EXPECTED_CONTROL_SHA256 = "7f022bf53d91c23f77485616f09823417f226fa76fb88326be646cc39849070d"

TREE = Path(__file__).resolve().parent.parent
RECORD_DIRECTORY = TREE / "records/derivations/ROOT_SECOND_OUTAGE_MEMORY_RETAINED_20261206"
PAYLOAD_PATH = RECORD_DIRECTORY / "MEMORY_PAYLOAD.json"
ENTRIES_DIRECTORY = RECORD_DIRECTORY / "entries"
CONTROL_SOURCE = TREE / "independent_worker_ch04_locus_sixdim_fresh/postfreeze_B_control.js"
CONTROL_DESTINATION = TREE / "code/ch04_locus_sixdim_postfreeze_B_control.js"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def require_regular_input(path: Path) -> bytes:
    if path.is_symlink() or not path.is_file():
        raise RuntimeError(f"Expected a regular nonsymlink input: {path}")
    return path.read_bytes()


def refuse_conflict(path: Path, expected: bytes) -> None:
    if path.is_symlink():
        raise RuntimeError(f"Refusing a symlink destination: {path}")
    if path.exists():
        if not path.is_file():
            raise RuntimeError(f"Refusing a nonregular destination: {path}")
        if path.read_bytes() != expected:
            raise RuntimeError(f"Refusing conflicting existing bytes: {path}")


def create_or_verify(path: Path, expected: bytes) -> dict:
    refuse_conflict(path, expected)
    status = "existing_identical"
    if not path.exists():
        try:
            with path.open("xb") as output:
                output.write(expected)
                output.flush()
                os.fsync(output.fileno())
            status = "created"
        except FileExistsError:
            refuse_conflict(path, expected)
    observed = path.read_bytes()
    if observed != expected:
        raise RuntimeError(f"Physical readback mismatch: {path}")
    path.chmod(0o444)
    mode = stat.S_IMODE(path.stat().st_mode)
    if mode != 0o444:
        raise RuntimeError(f"Read-only mode verification failed: {path}")
    return {
        "path": str(path),
        "relative_path": str(path.relative_to(TREE)),
        "utf8_bytes": len(observed),
        "sha256": sha256(observed),
        "physical_readback_verified": True,
        "mode": format(mode, "04o"),
        "write_status": status,
    }


def main() -> None:
    started = dt.datetime.now(dt.timezone.utc).isoformat()
    raw_payload = require_regular_input(PAYLOAD_PATH)
    observed_payload_sha = sha256(raw_payload)
    if observed_payload_sha != EXPECTED_PAYLOAD_SHA256:
        raise RuntimeError("Payload SHA-256 does not match the authorized receipt")
    payload = json.loads(raw_payload)
    if not isinstance(payload, dict) or not isinstance(payload.get("records"), list):
        raise RuntimeError("Unexpected payload envelope")
    records = payload["records"]
    if len(records) != EXPECTED_RECORD_COUNT:
        raise RuntimeError("Unexpected record count")

    jobs = []
    type_counts = collections.Counter()
    for number, record in enumerate(records, 1):
        if not isinstance(record, dict):
            raise RuntimeError(f"Record {number} is not an object")
        key = record.get("key")
        memory_type = record.get("memory_type")
        contents = record.get("contents")
        declared_bytes = record.get("utf8_bytes")
        declared_sha = record.get("sha256")
        if not isinstance(key, str) or not isinstance(contents, str):
            raise RuntimeError(f"Record {number} lacks literal string contents or key")
        if memory_type not in {"string", "object"}:
            raise RuntimeError(f"Record {number} has an unsupported memory type")
        if type(declared_bytes) is not int or declared_bytes < 0:
            raise RuntimeError(f"Record {number} has an invalid declared UTF-8 length")
        if not isinstance(declared_sha, str) or not re.fullmatch(r"[0-9a-f]{64}", declared_sha):
            raise RuntimeError(f"Record {number} has an invalid declared SHA-256")
        data = contents.encode("utf-8")
        if len(data) != declared_bytes or sha256(data) != declared_sha:
            raise RuntimeError(f"Record {number} fails its declared byte receipt")
        # Never parse, import, evaluate, or execute recovered record contents.
        suffix = ".txt" if memory_type == "string" else ".json"
        slug = re.sub(r"[^A-Za-z0-9._-]+", "_", key).strip("._-")[:120] or "record"
        destination = ENTRIES_DIRECTORY / f"{number:03d}_{slug}{suffix}"
        jobs.append({
            "number": number,
            "key": key,
            "memory_type": memory_type,
            "declared_bytes": declared_bytes,
            "declared_sha": declared_sha,
            "data": data,
            "destination": destination,
        })
        type_counts[memory_type] += 1

    control = require_regular_input(CONTROL_SOURCE)
    if len(control) != EXPECTED_CONTROL_BYTES or sha256(control) != EXPECTED_CONTROL_SHA256:
        raise RuntimeError("Executed control source fails its established receipt")

    # Preflight every preexisting destination before beginning materialization.
    for directory in (ENTRIES_DIRECTORY, CONTROL_DESTINATION.parent):
        if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
            raise RuntimeError(f"Refusing an unsafe output directory: {directory}")
    for job in jobs:
        refuse_conflict(job["destination"], job["data"])
    refuse_conflict(CONTROL_DESTINATION, control)

    ENTRIES_DIRECTORY.mkdir(parents=True, exist_ok=True)
    CONTROL_DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    materialized = []
    for job in jobs:
        observed = create_or_verify(job["destination"], job["data"])
        if observed["utf8_bytes"] != job["declared_bytes"] or observed["sha256"] != job["declared_sha"]:
            raise RuntimeError(f"Readback no longer matches record {job['number']}")
        materialized.append({
            "record_number": job["number"],
            "key": job["key"],
            "memory_type": job["memory_type"],
            "declared_utf8_bytes": job["declared_bytes"],
            "declared_sha256": job["declared_sha"],
            **observed,
        })
    control_receipt = create_or_verify(CONTROL_DESTINATION, control)

    # Re-read the unchanged input after all output writes.
    payload_after = require_regular_input(PAYLOAD_PATH)
    if payload_after != raw_payload:
        raise RuntimeError("Payload changed during materialization")
    source_path = Path(__file__).resolve()
    source_bytes = require_regular_input(source_path)
    finished = dt.datetime.now(dt.timezone.utc)
    manifest = {
        "schema": "retained-memory-physical-byte-materialization-v1",
        "started_actual_utc": started,
        "physical_readback_completed_actual_utc": finished.isoformat(),
        "payload_path": str(PAYLOAD_PATH),
        "payload_utf8_bytes": len(payload_after),
        "payload_sha256": sha256(payload_after),
        "expected_payload_sha256": EXPECTED_PAYLOAD_SHA256,
        "record_count": len(materialized),
        "record_type_counts": dict(sorted(type_counts.items())),
        "entry_bytes_total": sum(item["utf8_bytes"] for item in materialized),
        "authored_extractor": {
            "path": str(source_path),
            "bytes": len(source_bytes),
            "sha256": sha256(source_bytes),
        },
        "entries": materialized,
        "executed_control_source_copy": control_receipt,
        "recovered_programs_executed": False,
        "mathematical_controls_rerun": False,
        "unrelated_proof_contents_inspected": False,
        "production_or_master_paths_accessed": False,
        "immutable_entry_policy": "Create exclusively, accept only identical existing bytes, refuse conflicts, and set mode 0444.",
    }
    manifest_path = RECORD_DIRECTORY / (
        "PHYSICAL_READBACK_MANIFEST_" + finished.strftime("%Y%m%dT%H%M%S%fZ") + ".json"
    )
    manifest_bytes = (json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
    manifest_receipt = create_or_verify(manifest_path, manifest_bytes)
    print(json.dumps({
        "record_count": len(materialized),
        "record_type_counts": manifest["record_type_counts"],
        "entry_bytes_total": manifest["entry_bytes_total"],
        "payload_sha256": manifest["payload_sha256"],
        "all_declared_receipts_verified_by_physical_readback": True,
        "manifest": manifest_receipt,
        "authored_extractor": manifest["authored_extractor"],
        "executed_control_source_copy": control_receipt,
        "recovered_programs_executed": False,
        "mathematical_controls_rerun": False,
    }, sort_keys=True))


if __name__ == "__main__":
    main()
