"""Seal the actual root reading/replay before inherited target-II comparison."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

A=Path(__file__).resolve().parents[1]
R=A/"records/C5_root/f61"
F=A/"records/C5_workers/a_fresh/f61"
def sha(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
expected={
    "fresh_f61_derivation.tex":"51285fbcc079c6ee821bf249df7f5fc0c55791a573683e0c255a39f6062384ca",
    "f61_certificate_tables.tex":"265bf2c1a92040152db37682f1a91037d86581fb84611f88eca1259001713b28",
    "f61_exact_controls.py":"055699928cb5ca3a15a005834069b67d7b278074e996e5abb0ff008f37cc92a7",
    "F61_FREEZE_MANIFEST.json":"e3180eeb0a0884fb4f77e0a3b0a906f15380d5a3cd310cecb4ea8faa0bf2f475",
}
for name,digest in expected.items():assert sha(F/name)==digest
src=Path("/workspace/library-files/SERIES_BOOK_III_C5_auxiliary/f61_root_control_replay.json")
dst=R/"ROOT_FRESH_WORKER_CONTROL_REPLAY.json"
assert not dst.exists()
shutil.copyfile(src,dst)
replay=json.loads(dst.read_text())
assert replay["passed"] and replay["assertions_executed_including_expected_negative_attempts"]==506424
assert replay["negative_control_count"]==10
report=R/"ROOT_FIRST_REVIEW_II.tex"
record={
    "recorded_at_utc":datetime.now(timezone.utc).isoformat(),
    "who":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root",
    "decision":"PASS I and II at the explicitly stated classical interfaces",
    "frozen_files_checked":expected,
    "actual_personal_read":{"fresh_f61_derivation.tex":"Complete 726 lines",
                           "f61_certificate_tables.tex":"Complete 81 lines",
                           "f61_exact_controls.py":"Complete 368 lines",
                           "original_result_and_freeze_manifest":"Complete displayed JSON",
                           "certificate_JSON":"Processed by replay, not separately claimed line-read"},
    "root_replay":{"path":str(dst.relative_to(A)),"sha256":sha(dst),
                   "started_at_utc":replay["started_utc"],"finished_at_utc":replay["finished_utc"],
                   "execution_operator":"root","embedded_identity":"Original program author retained unchanged"},
    "detailed_review":{"path":str(report.relative_to(A)),"sha256":sha(report)},
    "inherited_target_II_proof_opened_by_root":False,
    "current_review_is_source_aware":True,
    "new_independent_procedures":0,"new_theorems":0,
    "canonical_integration_claimed":False,"chapter_admission_claimed":False,
    "human_scope":"Actual page images 13 and 15 and complete text displays 12, 14 and 16 of Lochak–Schneps author PDF; exact formulas checked with the source worker's separately recorded complete reading. No whole article or upstream theorem rereading claimed.",
    "local_source_correction":"Braid-group abelianization parenthesis on author p.15; the explicit rank-one argument preserves the central-power conclusion."
}
p=R/"ROOT_FIRST_REVIEW_II.json"
with p.open("x") as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write("\n")
print(json.dumps({"path":str(p),"sha256":sha(p),"recorded_at_utc":record["recorded_at_utc"],"decision":record["decision"]},indent=2))
