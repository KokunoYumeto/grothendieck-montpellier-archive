#!/usr/bin/env python3
"""Inventory this worker's physical recovery files, without changing production or masters."""
from pathlib import Path
import datetime
import hashlib
import json

ROOT = Path("/workspace/scratch/5bf771930fc0/memory_recovery_20261206_1233/TOME_II_B")
OUT = ROOT / "records/reproofs/CH04_EXACT_MEMORY_RECOVERY_20261206"
names = [
    "code/ch04_s345_master_review_v3_decisions_20261206.py",
    "code/ch04_s345_master_review_v3_decisions_postreview_20261206.py",
    "code/ch04_review_memory_sha256_20261206.js",
    "code/ch04_memory_hash_known_answer_checks_20261206.js",
    "code/ch04_materialize_recovered_literals_v2_20261206.py",
    "code/ch04_materialize_recovered_literals_staging_20261206.py",
    "code/ch04_recovery_initial_inline_readback_program_20261206.py",
    "code/ch04_verify_recovered_literals_and_hash_checks_20261206.py",
    "code/ch04_build_exact_recovery_delivery_manifest_20261206.py",
    "records/reproofs/ch04_localization_closed_inverse_scalar_check_20261206.md",
]
files = [ROOT / x for x in names]
files += sorted(p for p in OUT.iterdir() if p.is_file() and p.name != "RECOVERY_DELIVERY_MANIFEST.json")
rows = []
for path in files:
    data = path.read_bytes()
    rows.append({"relative_path": str(path.relative_to(ROOT)), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
assert len({r["relative_path"] for r in rows}) == len(rows)
result = {
    "schema": "ch04-exact-memory-recovery-delivery-v1",
    "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "authorized_staging_root": str(ROOT),
    "immutable_original_packet_sha256": "69680842bfd787f6d9eb2d3215f7b436be60332c4621f098b25e782a888fec78",
    "files": rows,
    "historical_literals_exactly_recovered_and_physically_verified": {
        "original_decisions": {"bytes": 38536, "sha256": "babe0a9d27317ea34e0d1dca09ba7be61ef19c4112267d29a50a84d2a6e53cf3"},
        "revised_decisions": {"bytes": 38539, "sha256": "3ae752aa1d2eadd660050d0f478fdf3bd54cf8f0d938a36bfe5b3090dc85f3be"},
        "closed_coefficient_note": {"bytes": 4352, "sha256": "9691819c3cf0ca9456689fa8bb1e854462ad3e88f6ee3779f2f3414e9a49ad52"},
        "memory_hash_helper": {"bytes": 2023, "sha256": "fdd685dcfbb35095ddfc9cdf605739f3777c884a37e74650e7a1fce2fcdf0729"},
    },
    "historical_identities_not_recovered": [
        {"name": "original_builder", "bytes": 38349, "sha256": "795ce53270e6b2a16a036f612ed6147037f26fecfb93e87f94e031e636b8d3ac", "status": "No surviving literal; historical identity only; no fabricated reconstruction."},
        {"name": "revised_builder", "bytes": 39853, "sha256": "a6553c5c3d666cc97c91a3e10a2995d23674349d44422a97da5579337ca11158", "status": "No surviving literal; historical identity only; no fabricated reconstruction."},
    ],
    "standalone_hash_known_answer_checks": 3,
    "new_proof_events": 0,
    "master_mutations": 0,
    "production_mutations": 0,
    "scope": "Physical preservation of previously accepted audit decisions and independent scalar note; no new placement application or proof admission.",
    "source_statement_boundary": "Only retained decision summaries were sent for IDX-00967/U0163 and U0159/U0161/U0162. Their original literal witnesses were unavailable in live memory; no original hypotheses or missing tails were invented.",
    "remaining": [
        "Root may merge these nonconflicting staging paths after verified baseline restoration.",
        "A new guarded builder may be regenerated from accepted decisions if no exact old builder survives; any regeneration must receive a new identity.",
        "Original witness rereads and all production/master placement applications remain separate work."
    ]
}
encoded = (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
path = OUT / "RECOVERY_DELIVERY_MANIFEST.json"
with path.open("xb") as stream:
    stream.write(encoded)
assert path.read_bytes() == encoded
print(json.dumps({"manifest": str(path), "sha256": hashlib.sha256(encoded).hexdigest(), "files": len(rows)}))
