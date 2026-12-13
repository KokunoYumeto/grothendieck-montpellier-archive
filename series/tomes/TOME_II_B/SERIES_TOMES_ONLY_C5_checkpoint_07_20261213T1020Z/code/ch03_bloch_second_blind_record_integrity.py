"""Reproduce integrity hashes for this worker's own records only.

This is record-integrity code, not a mathematical control or a proof program.
It does not read any project chapter, candidate proof, or other worker file.
"""
import hashlib
import json
from pathlib import Path

BASE = Path("/workspace/scratch/5bf771930fc0")
REC = BASE / "TOME_II_B/records/derivations"
CODE = BASE / "TOME_II_B/code"
SEALED = {
    "ch03_bloch_second_blind_first_derivation.md": "a9a6997333b76d82f7a10838e6d95eb3bfb7ec3541ffa3b77f88d9c7da8bc10a",
    "ch03_bloch_second_blind_exposure_receipt.json": "6a0206148665f03dcbdf85e6dc368425f1a34f5fbacbc223d46f5a1c75168ec8",
}
NAMES = [
    "ch03_bloch_second_blind_first_derivation.md",
    "ch03_bloch_second_blind_exposure_receipt.json",
    "ch03_bloch_second_blind_first_snapshot_manifest.json",
    "ch03_bloch_second_blind_postseal_exposure_addendum.json",
    "ch03_bloch_second_blind_postseal_verification.md",
]
paths = [REC / name for name in NAMES]
paths.extend([
    CODE / "ch03_bloch_second_blind_record_integrity.py",
    BASE / "ch03_bloch_second_external_exposure_log.json",
])
manifest = {"status": "A and B remain unproved by this worker", "files": {}}
for path in paths:
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if path.name in SEALED:
        assert digest == SEALED[path.name], f"Sealed record changed: {path.name}"
    manifest["files"][str(path)] = {"bytes": len(data), "sha256": digest}
    if path.suffix == ".json":
        json.loads(data)
manifest["sealed_first_records_unchanged"] = True
out = REC / "ch03_bloch_second_blind_final_manifest.json"
out.write_text(json.dumps(manifest, indent=2) + "\n")
print(json.dumps(manifest, indent=2))

