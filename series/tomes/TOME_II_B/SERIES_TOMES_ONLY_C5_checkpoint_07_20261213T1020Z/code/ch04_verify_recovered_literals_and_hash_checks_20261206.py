#!/usr/bin/env python3
"""Verify the recovery staging packet and execute the retained SHA256 known-answer checks."""
from pathlib import Path
import datetime
import hashlib
import json
import os
import shutil
import subprocess

ROOT = Path("/workspace/scratch/5bf771930fc0/memory_recovery_20261206_1233/TOME_II_B")
OUT = ROOT / "records/reproofs/CH04_EXACT_MEMORY_RECOVERY_20261206"
EXPECTED_PACKET = "69680842bfd787f6d9eb2d3215f7b436be60332c4621f098b25e782a888fec78"

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write_new(path, data):
    with path.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    assert path.read_bytes() == data

packet_path = OUT / "RECOVERY_PACKET_V3.json"
raw = packet_path.read_bytes()
assert len(raw) == 97530 and sha(raw) == EXPECTED_PACKET
packet = json.loads(raw)
files = []
for item in packet["artifacts"]:
    path = ROOT / item["path"]
    data = path.read_bytes()
    assert len(data) == item["original_bytes"] and sha(data) == item["sha256"], str(path)
    files.append({"path": str(path), "bytes": len(data), "sha256": sha(data)})
for name, expected in [
    ("ch04_materialize_recovered_literals_v2_20261206.py", "011ec67fb5e41d390f50a4b3aac4f8fd6b7c8e54715437bbf05d6c50d742acfd"),
    ("ch04_materialize_recovered_literals_staging_20261206.py", "31751c3a0e839dd0a93b5ed13df5f0d8e4fb1cb2c68a0e181bc82a19ffdc91ad"),
]:
    path = ROOT / "code" / name
    data = path.read_bytes()
    assert sha(data) == expected
    files.append({"path": str(path), "bytes": len(data), "sha256": sha(data)})
node = shutil.which("node") or os.environ.get("CODEX_PRIMARY_RUNTIME_NODE")
if not node:
    raise RuntimeError("Node executable is unavailable; do not claim a standalone checker execution.")
stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
checker = ROOT / "code/ch04_memory_hash_known_answer_checks_20261206.js"
proc = subprocess.run([node, str(checker)], check=False, capture_output=True)
stdout_path = OUT / ("HASH_KAT_STDOUT_" + stamp + ".json")
stderr_path = OUT / ("HASH_KAT_STDERR_" + stamp + ".txt")
write_new(stdout_path, proc.stdout)
write_new(stderr_path, proc.stderr)
assert proc.returncode == 0, proc.stderr.decode("utf-8", errors="replace")
checks = json.loads(proc.stdout)
assert checks["all_passed"] and len(checks["checks"]) == 3
assert all(x["passed"] for x in checks["checks"])
receipt = {
    "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "packet_sha256": EXPECTED_PACKET,
    "physically_verified_files": files,
    "known_answer_execution": {
        "command": [node, str(checker)],
        "exit_code": proc.returncode,
        "stdout": str(stdout_path),
        "stdout_sha256": sha(proc.stdout),
        "stderr": str(stderr_path),
        "stderr_sha256": sha(proc.stderr),
        "checks": 3,
        "all_passed": True,
    },
    "new_proof_checks": 0,
    "production_mutated_by_this_program": False,
    "master_mutated_by_this_program": False,
    "unknown_builder_bytes_not_invented": True,
}
encoded = (json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
path = OUT / ("COMPLETE_RECOVERY_VERIFICATION_" + stamp + ".json")
write_new(path, encoded)
print(json.dumps({"receipt": str(path), "sha256": sha(encoded), "verified_files": len(files), "known_answer_checks": 3}))
