#!/usr/bin/env python3
"""Persist frozen S1 audit and C.4b control artifacts without changing bytes."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import argparse
import json
import os

ENTRIES = [
    (
        "/tmp/ch04_surface_primaryonly_checkpoint20_stage/audit_063729/ch04_surface_primaryonly_s1_full_occurrence_concordance_v2.json",
        "records/derivations/ch04_surface_primaryonly_s1_full_occurrence_concordance_v2.json",
        "8e095175b6cedd5edd3f6223e35f47fc539d4920961a7b88d91a69f6b7df5490",
    ),
    (
        "/tmp/ch04_surface_primaryonly_checkpoint20_stage/audit_063729/ch04_surface_primaryonly_s1_full_occurrence_concordance_v2.tsv",
        "records/derivations/ch04_surface_primaryonly_s1_full_occurrence_concordance_v2.tsv",
        "13d8785c36e398033abfbfd66642fa538c1a5dcc0bfd89153caf007a6359dc82",
    ),
    (
        "/tmp/ch04_surface_primaryonly_checkpoint20_stage/audit_063729/ch04_surface_primaryonly_s1_historical_checks_v2.json",
        "records/derivations/ch04_surface_primaryonly_s1_historical_checks_v2.json",
        "6e04ff7fa5acde7c874a4c6a04188efcfaced8f44d65294bd4533ce5fce7a7a1",
    ),
    (
        "/tmp/ch04_surface_primaryonly_checkpoint20_stage/audit_063729/ch04_surface_primaryonly_s1_full_audit_v2_memory_freeze.json",
        "records/derivations/ch04_surface_primaryonly_s1_full_audit_v2_memory_freeze.json",
        "d239146a2dffbc243801d00955bdd6de9562f4b63b1bca933aa44b167e9ca097",
    ),
    (
        "/tmp/ch04_surface_primaryonly_checkpoint20_stage/audit_063729/ch04_surface_primaryonly_s1_full_audit_v2_external_stage_manifest.json",
        "records/derivations/ch04_surface_primaryonly_s1_full_audit_v2_external_stage_manifest.json",
        "36603918ed7f8dccf376493ef0bea9813cc8037cc9e0be1bb9dffe2423b53954",
    ),
    (
        "/tmp/ch04_surface_primaryonly_c4b_controls/ch04_surface_primaryonly_picalb_exact_controls_v1.py",
        "code/ch04_surface_primaryonly_picalb_exact_controls_v1.py",
        "939e360a4fce4376fd39c90ff9ed3f9d7d6fab57523b395b2ec8341ab7a36b4d",
    ),
    (
        "/tmp/ch04_surface_primaryonly_c4b_controls/run1/ch04_surface_primaryonly_picalb_exact_controls_v1_results.json",
        "records/derivations/ch04_surface_primaryonly_picalb_exact_controls_v1_results.json",
        "a9271fd69fa04d3a27d2fad3e03f719984ffe5e01650c3682212771e936495e8",
    ),
    (
        "/tmp/ch04_surface_primaryonly_c4b_controls/run1/ch04_surface_primaryonly_picalb_exact_controls_v1_receipt.json",
        "records/derivations/ch04_surface_primaryonly_picalb_exact_controls_v1_receipt.json",
        "1f0cc483b47d50168d1f79e2631861e978c54dc7bae33518ed0c0f2b53cfe84b",
    ),
    (
        "/tmp/ch04_surface_primaryonly_c4b_controls/root_rerun/ch04_surface_primaryonly_picalb_exact_controls_v1_results.json",
        "records/derivations/ch04_surface_primaryonly_picalb_exact_controls_v1_root_rerun_results.json",
        "a9271fd69fa04d3a27d2fad3e03f719984ffe5e01650c3682212771e936495e8",
    ),
    (
        "/tmp/ch04_surface_primaryonly_c4b_controls/root_rerun/ch04_surface_primaryonly_picalb_exact_controls_v1_receipt.json",
        "records/derivations/ch04_surface_primaryonly_picalb_exact_controls_v1_root_rerun_receipt.json",
        None,
    ),
]


def now():
    return datetime.now(timezone.utc).isoformat()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tome-root", required=True)
    args = parser.parse_args()
    tome = Path(args.tome_root).resolve()
    started = now()
    rows = []
    for source_name, target_name, expected in ENTRIES:
        source = Path(source_name)
        target = tome / target_name
        data = source.read_bytes()
        digest = sha256(data).hexdigest()
        if expected is not None:
            assert digest == expected, (source, digest, expected)
        target.parent.mkdir(parents=True, exist_ok=True)
        writing = now()
        if target.exists():
            assert target.read_bytes() == data, ("different preexisting target", target)
            action = "verified_identical_existing_file"
        else:
            with target.open("xb") as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
            action = "new_byte_identical_copy"
        actual = target.read_bytes()
        assert actual == data
        rows.append({
            "source_path": str(source),
            "destination_path": str(target),
            "destination_relative_to_TOME": target_name,
            "bytes": len(data),
            "source_sha256": digest,
            "destination_sha256": sha256(actual).hexdigest(),
            "write_started_utc": writing,
            "readback_verified_utc": now(),
            "action": action,
        })
    first = json.loads((tome / ENTRIES[6][1]).read_text())
    second = json.loads((tome / ENTRIES[8][1]).read_text())
    assert first == second
    root_receipt = json.loads((tome / ENTRIES[9][1]).read_text())
    assert root_receipt["program_sha256"] == ENTRIES[5][2]
    assert root_receipt["result_sha256"] == ENTRIES[8][2]
    program_path = Path(__file__).resolve()
    program_data = program_path.read_bytes()
    manifest = {
        "phase": "POST_CHECKPOINT20_BYTE_PRESERVING_PERSISTENCE",
        "write_hold_release_reported_by_root": "2026-12-06T06:45:11Z final archive posthash; release message received before this program",
        "persistence_started_utc": started,
        "persistence_verified_utc": now(),
        "memory_freeze_utc_of_35_row_audit": "2026-12-06 06:37:29 UTC",
        "copied_file_count": len(rows),
        "copied_bytes": sum(r["bytes"] for r in rows),
        "all_source_and_destination_bytes_identical": True,
        "raw_primary_sources_or_project_source_excerpts_added": False,
        "shared_production_or_bibliography_edited": False,
        "historical_30_row_concordance_modified": False,
        "previous_frozen_derivations_modified": False,
        "historical_status_note": "Earlier memory-only or external-stage status fields remain unchanged as historical text; this manifest records the later actual in-tree persistence.",
        "root_rerun_result_matches_first_run": True,
        "root_rerun_receipt": {
            "started_utc": root_receipt.get("started_utc"),
            "finished_utc": root_receipt.get("finished_utc"),
            "program_sha256": root_receipt["program_sha256"],
            "result_sha256": root_receipt["result_sha256"],
        },
        "relocation_program": {
            "path": str(program_path),
            "bytes": len(program_data),
            "sha256": sha256(program_data).hexdigest(),
        },
        "files": rows,
    }
    destination = tome / "records/derivations/ch04_surface_primaryonly_post_checkpoint20_relocation_manifest_v1.json"
    payload = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode()
    with destination.open("xb") as f:
        f.write(payload)
        f.flush()
        os.fsync(f.fileno())
    assert destination.read_bytes() == payload
    print(json.dumps({
        "manifest_path": str(destination),
        "manifest_bytes": len(payload),
        "manifest_sha256": sha256(payload).hexdigest(),
        "persistence_verified_utc": manifest["persistence_verified_utc"],
        "copied_file_count": len(rows),
        "copied_bytes": manifest["copied_bytes"],
        "root_rerun_receipt": manifest["root_rerun_receipt"],
        "relocation_program": manifest["relocation_program"],
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
