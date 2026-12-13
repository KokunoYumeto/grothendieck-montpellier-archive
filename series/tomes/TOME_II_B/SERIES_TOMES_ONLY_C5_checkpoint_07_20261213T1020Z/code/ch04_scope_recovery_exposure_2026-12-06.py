#!/usr/bin/env python3
"""Append the accurately bounded exposure receipt after the workspace outage."""
from pathlib import Path
import datetime
import hashlib
import json

B = Path(__file__).resolve().parents[1]
W = B.parent
P = B / "records/CH04_SCOPE_RECOVERY_PENDING_EXPOSURE_2026-12-06.json"
if P.exists():
    raise SystemExit("Preserve an existing receipt; do not overwrite")

sources = [
    {
        "path": "source/volumes/VOL_III_A_MOTIVES/continuation/axes_integration/full_geometry_referee/stage/VOL_III_A_MOTIVES_papers_axes.tex",
        "sha256": "fd9c7226956b94e9280fde3508c489e2279cdac3a8c15e0ceb24e378337714fa",
        "candidate_id": "STMT-bfdac1743e79b687",
        "lines_read_inclusive": [1102, 1103],
        "read_scope": "Example heading and full opening paragraph, including quartic field and S4 inline argument. Remaining example tail was not read in that call.",
    },
    {
        "path": "source/volumes/VOL_III_A_MOTIVES/papers/axes/VOL_III_A_MOTIVES_papers_axes.tex",
        "sha256": "b3be78fdb0437d3e4c1a57ec1cef12973d81e02935f73a217bc34ba47db09b44",
        "candidate_id": "STMT-635a1fdb3ac79c79",
        "lines_read_inclusive": [1051, 1052],
        "read_scope": "Corresponding heading and opening paragraph with inline argument. Remaining example tail was not read in that call.",
    },
    {
        "path": "source/volumes/VOL_III_A_MOTIVES/papers/letter/VOL_III_A_MOTIVES_papers_letter.tex",
        "sha256": "262526f7b6745f2389a5cffac56e9d6e45d2f45fcf3475f4628e23f2d6c8b7b3",
        "candidate_id": "STMT-38338e77ec700aa0",
        "lines_read_inclusive": [424, 426],
        "read_scope": "Complete codimension-three example, including formulas and inline explanatory consequence.",
    },
    {
        "path": "source/volumes/VOL_III_A_MOTIVES/papers/letter/VOL_III_A_MOTIVES_papers_letter.tex",
        "sha256": "262526f7b6745f2389a5cffac56e9d6e45d2f45fcf3475f4628e23f2d6c8b7b3",
        "candidate_id": "STMT-966f549fd8d7048a",
        "lines_read_inclusive": [585, 587],
        "read_scope": "Complete quintic-times-P1 example, including its inline argument; not a clean statement-only read.",
    },
    {
        "path": "source/volumes/VOL_III_A_MOTIVES/papers/weights/VOL_III_A_MOTIVES_papers_weights.tex",
        "sha256": "4d0d1fff4dabdc7a89c79be279f2b7e9429206aa4442b88ca7a3ee04e3f8c43e",
        "candidate_id": "STMT-77de62c6d9202110",
        "lines_read_inclusive": [695, 710],
        "read_scope": "Opening scope paragraph and Q5 isotropic-line counterexample. Remaining remark tail was not claimed read.",
    },
    {
        "path": "source/volumes/VOL_III_A_MOTIVES/papers/weights/VOL_III_A_MOTIVES_papers_weights.tex",
        "sha256": "4d0d1fff4dabdc7a89c79be279f2b7e9429206aa4442b88ca7a3ee04e3f8c43e",
        "candidate_id": "STMT-7e9df90f97d09450",
        "lines_read_inclusive": [1067, 1081],
        "read_scope": "Complete simple-spectrum scope remark, including Saito antecedent and methodological limitations.",
    },
]
for source in sources:
    source_path = W / source["path"]
    observed = hashlib.sha256(source_path.read_bytes()).hexdigest()
    if observed != source["sha256"]:
        raise SystemExit(f"Source changed: {source['path']}")
    source["hash_rechecked_after_recovery"] = True

checks = {
    "records/CH04_SCOPE_ADJUDICATION_STAGE1_2026-12-05/UNIT_REVIEW_07.json": "9df74162f39aafb3b3901405ac01fa250b5406d3d5fb89f3ba2e029a42c182a4",
    "records/CH04_SCOPE_ADJUDICATION_STATUS_CP17_2026-12-06.json": "c62cabb35604319e93b5da257f4e33494fb5028979b0042065b0d581f6c0ccd5",
    "records/CH04_S6_INCIDENCE_STANDALONE_TARGET_2026-12-05.md": "bb24339355799009dc364d4cfa5e587486f0d3ef545e487d95cd3550bfa84019",
    "records/CH04_S7_AXES_TRANSFER_STANDALONE_TARGET_2026-12-05.md": "1db17bdac5e6ba6e610abb8fb20bdc120542db345c91289b59d9cb54b72af744",
    "records/derivations/ch03_blind_surface_final_first_attempt.md": "86871f7c1764b23f300ba1e93ee76e274a4b76de13436ec82f7ff60400d2346c",
}
for rel, expected in checks.items():
    assert hashlib.sha256((B / rel).read_bytes()).hexdigest() == expected, rel

receipt = {
    "saved_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "actor": "/root/blind_surface_final",
    "model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
    "reasoning_effort": "not separately exposed",
    "human_check": False,
    "purpose": "Documentary exposure receipt for recovery of quarantined Chapter4 witnesses; not an independent proof or admission.",
    "exposure_time_limit": "The mixed read occurred before the recorded clock reading 2026-12-06 00:09:05 UTC. The exact read-call wall-clock time was not returned and is not invented.",
    "mixed_read_tool_chunk": "4f3c0a",
    "new_mixed_reads": sources,
    "metadata_read_tool_chunks": ["c6616b", "0239b2"],
    "additional_metadata_scope": "Four HUA audit records: exact hypotheses/conclusion strings and inherited scope receipt read; fourteen E:reference citation/locator/scope fields read, including previous-worker reading assertions. These are not this worker's primary-source readings. Short prefixes of ten other findings/scope records were also displayed in chunk0239b2, at most200 characters per prefix; those are not full source-statement reads.",
    "failed_operations": [
        "The call intended to read IDEA headers, Markdown headings and C44 first lines failed with disconnected exec-server transport and displayed no source content.",
        "A bounded pwd retry failed with502 before execution.",
        "An apply_patch attempt to this receipt path failed; no success was claimed. On recovery, exec chunk3c6444 verified that this path did not exist.",
    ],
    "recovery_check_tool_chunk": "3c6444",
    "verified_preserved_hashes": checks,
    "last_frozen_unit_count": 801,
    "fresh_worker_packets_changed": False,
    "main_statement_only_reproof_failure_unchanged": True,
    "proof_read_limit": "The newly displayed mixed examples/remarks include inline arguments. No omitted tail or additional proof environment is claimed read. This documentarian was already source-exposed; no clean reproof status is claimed or retroactively restored.",
    "masters_modified": False,
    "production_modified": False,
    "reproduction_script": {"path": str(Path(__file__).relative_to(B)), "sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
}
P.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"path": str(P), "sha256": hashlib.sha256(P.read_bytes()).hexdigest()}, indent=2))
