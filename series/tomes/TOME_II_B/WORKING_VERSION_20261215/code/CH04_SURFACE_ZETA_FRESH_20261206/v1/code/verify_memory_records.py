#!/usr/bin/env python3
"""Verify physical records against supplied original functions-memory objects.

The expected objects arrive on stdin and are not saved again. Only verification
results and hashes are persisted. Canonical hashes use UTF-8 JSON with sorted
keys, ensure_ascii=False and separators=(",", ":").
"""
import datetime
import hashlib
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
expected = json.load(sys.stdin)
started = datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(data):
    return hashlib.sha256(data).hexdigest()
def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
rows = []
by_name = {}
for item in expected:
    name = item["name"]
    value = item["value"]
    by_name[name] = value
    path = root / "records" / (name + ".json")
    physical = path.read_bytes()
    actual = json.loads(physical)
    if actual != value:
        raise AssertionError("Original-memory object mismatch: " + name)
    expected_hash = sha(canonical(value))
    actual_hash = sha(canonical(actual))
    if actual_hash != expected_hash:
        raise AssertionError("Canonical serialization mismatch: " + name)
    rows.append({
        "name": name,
        "originalMemoryKey": item["key"],
        "originalRecordedTime": item["originalRecordedTime"],
        "physicalRelativePath": path.relative_to(root).as_posix(),
        "physicalBytes": len(physical),
        "physicalFileSHA256": sha(physical),
        "canonicalOriginalMemorySHA256": expected_hash,
        "canonicalPhysicalObjectSHA256": actual_hash,
        "exactParsedObjectEquality": True
    })
copies = [
    ("pre_source_freeze", "derivation", "proofs/pre_source_attempt.md"),
    ("flag_supplement", "supplement", "proofs/flag_supplement.md"),
    ("corrected_sieve_transfer", "supplement", "proofs/corrected_sieve_transfer.md"),
    ("full_report", "report", "proofs/complete_reproof_225149.md"),
    ("hilbert_pg_alternative", "derivation", "proofs/independent_hilbert_pg_232007.md"),
    ("root_source_warning", "content", "audits/root_warning_224557.md"),
    ("bk_counterexample_assessment", "assessment", "audits/bk_counterexample_assessment.md"),
    ("bk_surface_regime_counterexample", "note", "audits/bk_surface_regime_counterexample.md"),
    ("stacks_input_audit", "addendum", "audits/stacks_pi1_inputs.md"),
    ("stacks_projective_space_addendum", "proof", "audits/stacks_projective_space.md"),
    ("remaining_classical_audit", "audit", "audits/classical_cohomology_hrr.md"),
    ("controls_source_freeze", "mathematicalNote", "controls/mathematical_note.md"),
    ("controls_source_freeze", "source", "controls/exact_controls_frozen.js"),
]
body_rows = []
for name, field, rel in copies:
    original = by_name[name][field]
    physical = (root / rel).read_text(encoding="utf-8")
    if not physical.startswith(original):
        raise AssertionError("Body prefix mismatch: " + rel)
    suffix = physical[len(original):]
    if any(ch != "\n" for ch in suffix):
        raise AssertionError("Non-newline body addition: " + rel)
    body_rows.append({
        "relativePath": rel,
        "originalMemoryKey": "ch04_surface_zeta_fresh_" + name,
        "field": field,
        "originalBodyUTF16CodeUnits": len(original.encode("utf-16-le")) // 2,
        "originalBodyUTF8Bytes": len(original.encode("utf-8")),
        "originalBodySHA256": sha(original.encode("utf-8")),
        "physicalBodyFileSHA256": sha(physical.encode("utf-8")),
        "onlyChangeToReadableCopy": "terminal newlines",
        "appendedNewlineCount": len(suffix)
    })
replay = json.loads((root / "controls/replay_execution_result.json").read_text())
if replay["result"] != by_name["controls_result"]["result"]:
    raise AssertionError("Replay result mismatch")
receipt = {
    "status": "PASS",
    "verificationStartUTC": started,
    "verificationEndUTC": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "recordCount": len(rows),
    "bodyCopyCount": len(body_rows),
    "canonicalization": "Python JSON: sorted keys, ensure_ascii=False, separators=(',', ':'), UTF-8; hashes actually computed during this physical verification",
    "originalRecordChecks": rows,
    "readableBodyChecks": body_rows,
    "controlReplayMathematicalResultMatchesOriginal": True,
    "scope": "Preservation verification and one exact-control replay, not an independent proof of the geometric theorem"
}
out = root / "receipts/memory_content_verification.json"
with out.open("x", encoding="utf-8") as handle:
    handle.write(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({
    "status": receipt["status"],
    "recordCount": len(rows),
    "bodyCopyCount": len(body_rows),
    "verificationStartUTC": started,
    "verificationEndUTC": receipt["verificationEndUTC"],
    "receipt": str(out),
    "receiptBytes": out.stat().st_size,
    "receiptSHA256": sha(out.read_bytes()),
}, indent=2))
