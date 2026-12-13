"""Integrity check for the bounded Guletskii Case 1 audit.

No mathematical computation or verification of a Chow-group assertion is claimed.
Read scope: this worker's own records, the specifically authorized root comparison
note, and the specifically identified external primary PDFs/exposure log.
"""
import hashlib
import json
from pathlib import Path

BASE = Path("/workspace/scratch/5bf771930fc0")
REC = BASE / "TOME_II_B/records/derivations"
CODE = BASE / "TOME_II_B/code"
SEALED = {
    REC / "ch03_bloch_second_blind_guletskii_case1_precomparison.md": "c498b1ba88c87ce08e74a8b982c27252f86a3caeaca1cc10802f4361a38d610e",
    REC / "ch03_bloch_second_blind_guletskii_case1_exposure.json": "9871a1edb10f6dbfa11d1e43c3a435660115d2f0398be3ee3ab9f79e8d6415ca",
    REC / "ch03_guletskii_case1_root_reconstruction.md": "b78bad416428501e84709fb079149245aa2fd9669f3197fdac470740fd07ae1b",
    BASE / "tmp_sources/ch03_guletskii2512_12451v1.pdf": "6d17d3eff50d1d9062b669f9048d9a57e4837d5746b0590f9f5fbcbd17d5cb2e",
    BASE / "tmp_sources/mumford1969.pdf": "0e5f96853ad0a18a63cb9fd8f06b26ce5c01fff57d987a00d488a59f4345b322",
    BASE / "tmp_sources/ch03_bloch_second_gorchinskiy_guletskii_1009.1434v2.pdf": "caf0f59469080eb0e836a8eff05615ac7e8b36a0012919019d1bb83f848f3399",
}
paths = list(SEALED)
paths.extend([
    REC / "ch03_bloch_second_blind_guletskii_case1_precomparison_hashes.json",
    REC / "ch03_bloch_second_blind_guletskii_case1_audit.md",
    CODE / "ch03_bloch_second_blind_guletskii_case1_integrity.py",
    BASE / "tmp_sources/ch03_bloch_second_guletskii_case1_web_exposure.json",
])
manifest = {
    "audit_scope": "Guletskii arXiv2512.12451v1 p15 Case1 trace-to-single-point implication only",
    "status": "General local implication falsified; no counterexample to Bloch claimed",
    "model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed",
    "human_check": False,
    "files": {},
}
for path in paths:
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if path in SEALED:
        assert digest == SEALED[path], f"Previously recorded source changed: {path}"
    manifest["files"][str(path)] = {
        "bytes": len(data),
        "sha256": digest,
        "external_to_deliverable_tree": "TOME_II_B" not in path.parts,
    }
    if path.suffix == ".json":
        json.loads(data)
manifest["precomparison_records_unchanged"] = True
manifest["authorized_source_hashes_verified"] = True
output = REC / "ch03_bloch_second_blind_guletskii_case1_final_manifest.json"
output.write_text(json.dumps(manifest, indent=2) + "\n")
print(json.dumps(manifest, indent=2))

