#!/usr/bin/env python3
"""Bind the completed root readings and replays, without reopening research."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import zipfile

B = Path(__file__).resolve().parents[1]
R = B / "records"
W = B.parents[1]
P = R / "independent/PICARD_QFACTORIAL_SECOND_REVIEW_04/POST_COMPARISON_01"
OUT = R / "PICARD_QFACTORIAL_ROOT_FINAL_VERIFICATION_01.json"
started = datetime.now(timezone.utc).isoformat()
assert not OUT.exists(), "Never overwrite a completed verification"
bindings = {}

def bind(path, expected=None, size=None, readonly=False):
    p = Path(path)
    if not p.is_absolute():
        p = W / p
    p = p.resolve()
    data = p.read_bytes()
    h = hashlib.sha256(data).hexdigest()
    assert expected is None or h == expected, (p, h, expected)
    assert size is None or len(data) == size, p
    assert not readonly or not (p.stat().st_mode & 0o222), p
    item = {"path": str(p), "bytes": len(data), "sha256": h}
    assert str(p) not in bindings or bindings[str(p)] == item, p
    bindings[str(p)] = item
    return data

def obj(path, expected=None, readonly=False):
    return json.loads(bind(path, expected=expected, readonly=readonly))

first = obj(R/"PICARD_QFACTORIAL_FIRST_PACKET_ROOT_VERIFICATION_01.json",
    "8f6f9a44ef636b38becc5ae6ffe5285df1a79d8ef6c410dd5e7d24a7765d651f")
assert first["status"] == "PASS of first packet audit; second independent FINAL and POST still required for admission"
assert len(first["bindings"]) == 65
for path, item in first["bindings"].items():
    bind(path, item["sha256"], item["bytes"])
second = obj(R/"PICARD_QFACTORIAL_SECOND_PACKET_ROOT_VERIFICATION_01.json",
    "ac96426163e7d0f997fb31f55cd1ec2fad79d4945532653d2672053c879d1197")
assert second["status"] == "PASS" and len(second["bindings"]) == 60
for item in second["bindings"]:
    bind(item["path"], item["sha256"], item["bytes"])

manifest = obj(P/"POST_MANIFEST.json",
    "091615fe94892ec46fa7b06d48c97c94f46823a45b74ad86c301f2b67a72b04e", True)
receipt = obj(P/"POST_FREEZE_RECEIPT.json",
    "3f526d22ad97816365ce9daee4d095d883f4d52b0958e01a1096685b1c2166e5", True)
assert receipt["frozen_utc"] == manifest["frozen_utc"]
assert receipt["payload_files"] == len(manifest["files"]) == 11
for item in manifest["files"]:
    bind(P/item["path"], item["sha256"], item["bytes"], True)
archive = Path(receipt["archive_path"])
bind(archive, receipt["archive_sha256"], receipt["archive_bytes"], True)
prefix = "PICARD_QFACTORIAL_SECOND_REVIEW_04/POST_COMPARISON_01/"
with zipfile.ZipFile(archive) as z:
    expected = {prefix + x["path"] for x in manifest["files"]}
    expected.add(prefix + "POST_MANIFEST.json")
    assert set(z.namelist()) == expected and len(z.namelist()) == 12
    for name in z.namelist():
        local = P / name.removeprefix(prefix)
        assert z.read(name) == bind(local), name
opening = obj(P/"OPENING_RECEIPT.json")
assert len(opening["files"]) == 23
for item in opening["files"]:
    bind(item["original_path"], item["sha256"], item["bytes"])
    bind(item["snapshot_path"], item["sha256"], item["bytes"])
sources = obj(P/"POST_SOURCE_RECEIPTS.json")
assert len(sources["all_new_raw_material"]) == 44
assert len(sources["first_human_edition_hashes_verified"]) == 13
for item in sources["all_new_raw_material"] + sources["first_human_edition_hashes_verified"]:
    bind(item["path"], item["sha256"], item["bytes"])
for item in sources["local_primary_excerpts"]:
    bind(item["source_path"], item["source_sha256"], item["source_bytes"])
    bind(item["retained_excerpt"], item["excerpt_sha256"], item["excerpt_bytes"])

vpost = obj(P/"POST_VERIFICATION.json")
assert vpost["status"] == "PASS" and vpost["post_controls_replayed"] == 113
published = obj(P/"POST_CONTROLS.json")
replay = obj(W/"work/root_picard04_post_01/POST_REPLAY_STDOUT.json",
    "1d28aada2072060c0b7c7cda9280786725a559bc28d86669441274215368749f")
rr = obj(W/"work/root_picard04_post_01/POST_REPLAY_RECEIPT.json")
assert rr["returncode"] == 0 and rr["checks"] == 113 and rr["all_non_time_fields_identical"]
def strip_clocks(x):
    if isinstance(x, dict):
        return {k: strip_clocks(v) for k, v in x.items()
                if k not in {"started_utc", "finished_utc"}}
    if isinstance(x, list):
        return [strip_clocks(v) for v in x]
    return x
assert strip_clocks(published) == strip_clocks(replay)
assert replay["passed"] == 113 and replay["failed"] == 0
assert all(x["passed"] for x in replay["checks"])
assert rr["program_sha256"] == replay["code_sha256"] == bindings[str(P/"post_controls.py")]["sha256"]

for name, digest in [
    ("PICARD_QFACTORIAL_ROOT_PRECOMPARISON_01.md", "db3dfffe7164b74043ae34d1229060552a4a732e47851d11a214cada510c1234"),
    ("PICARD_QFACTORIAL_ROOT_CONTROLS_01.json", "b64d7b3b1d54b6d252b100d0c55ad3d8528218cc0373df3c470d078aefda330a"),
    ("PICARD_QFACTORIAL_ROOT_PRIMARY_READING_01.json", "cecca036bda7a0466f790e9a773713a5e11f8f8c24e4eb660df44f250e425626"),
    ("PICARD_QFACTORIAL_ROOT_PRIMARY_READING_02.json", "c94489f0a8df187318c3ddb909ae4780302ac63d661e588562d0e8d537ace1e2"),
    ("PICARD_QFACTORIAL_ROOT_COMPARISON_01.md", "193266cd229286f81bbac4b2a1342dd17f9d5d044cd30076a0fb1c3c9cee8b84"),
]:
    bind(R/name, digest)
bind(R/"PICARD_QFACTORIAL_ROOT_PRECOMPARISON_01.seal.json")
bind(R/"PICARD_QFACTORIAL_ROOT_COMPARISON_01.seal.json")
approval = obj(R/"PICARD_QFACTORIAL_HUMAN_PLACEMENT_APPROVAL_01.json", readonly=True)
assert approval["root_approval"] and approval["newly_counted_human_occurrences"] == 0

def collect_explicit_bindings(x):
    if isinstance(x, dict):
        if {"path", "bytes", "sha256"} <= x.keys():
            bind(x["path"], x["sha256"], x["bytes"])
        for value in x.values():
            collect_explicit_bindings(value)
    elif isinstance(x, list):
        for value in x:
            collect_explicit_bindings(value)
for name in ["PICARD_QFACTORIAL_ROOT_PRIMARY_READING_01.json",
             "PICARD_QFACTORIAL_ROOT_PRIMARY_READING_02.json"]:
    collect_explicit_bindings(obj(R/name))
collect_explicit_bindings(approval)
bind(B/"code/verify_picard_qfactorial_root_controls_01.py")
bind(B/"code/verify_picard_qfactorial_second_packet_root_01.py")
bind(Path(__file__))

text = (R/"PICARD_QFACTORIAL_ROOT_COMPARISON_01.md").read_text()
assert not any(ord(c) < 32 and c not in "\n\t" for c in text)
assert text.count(r"\(") == text.count(r"\)")
assert text.count(r"\[") == text.count(r"\]")
assert "$" not in text
for item in bindings.values():
    data = Path(item["path"]).read_bytes()
    assert len(data) == item["bytes"] and hashlib.sha256(data).hexdigest() == item["sha256"]
record = {
    "started_at_utc": started,
    "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
    "credit": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B",
    "effort": "not exposed",
    "status": "PASS",
    "distinct_verified_artifacts": len(bindings),
    "bindings": sorted(bindings.values(), key=lambda x: x["path"]),
    "prior_first_packet_bindings": 65,
    "prior_second_packet_bindings": 60,
    "post_payloads": 11,
    "post_archive_members": 12,
    "post_opened_original_and_snapshot_pairs": 23,
    "post_new_raw_sources": 44,
    "post_human_edition_bindings": 13,
    "post_root_replay": rr,
    "all_bindings_unchanged": True,
    "reading_scope": "Root read first FINAL, own precomparison, all fresh FINAL, actual INITIAL-FINAL diffs, both mathematics programs, all POST mathematics and post_controls.py. Primary scope is limited to the explicit reading receipts; no entire-book or recursive-import claim.",
    "comparison": "Proper vertical certificate and projective converse agree. Two independent proof routes establish a nonextendible diagonal multiple; full rational extension fails. Cech proves the special cohomology equality. Nonempty fibres are explicit. Curve corollary is within this single gate; product applications stay in the older domain.",
    "limits": "Finite exact computations and hash verification do not formally certify uniform geometry. Root precomparison is source-aware, not blind. The fresh reader received the statements and witness; POST has no separate independence credit.",
    "strict_movement_added_by_this_verification": 0,
    "central_registers_modified": False,
    "implementation_incident": "First invocation expected the first-packet status to be the bare word PASS. Its actual qualified PASS string expressly retained the second FINAL and POST requirement. The assertion stopped before output or central mutation; this verifier now checks that exact qualified string and independently verifies the later packets.",
}
with OUT.open("x") as f:
    json.dump(record, f, ensure_ascii=False, indent=2)
    f.write("\n")
OUT.chmod(0o444)
print(json.dumps({"status": record["status"], "distinct_verified_artifacts": len(bindings),
                  "sha256": hashlib.sha256(OUT.read_bytes()).hexdigest()}, indent=2))
