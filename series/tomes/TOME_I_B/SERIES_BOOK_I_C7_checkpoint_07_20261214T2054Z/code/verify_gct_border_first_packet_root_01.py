#!/usr/bin/env python3
"""Verify first BORDER seals, exact diffs, source bindings and completed replays."""
from pathlib import Path
from datetime import datetime, timezone
import difflib
import hashlib
import json
import re

B = Path(__file__).resolve().parents[1]
R = B/"records"
P = R/"independent/GCT_PADDED_MULTI_SECANT_REVIEW_14/TAIL_DETECTION_01/BORDER_K_2S_PLUS_2_01"
Q = P/"POST_COMPARISON_01"
O = R/"GCT_BORDER_FIRST_PACKET_ROOT_VERIFICATION_01.json"
assert not O.exists()
started = datetime.now(timezone.utc).isoformat()
bindings = {}
def bind(path, digest=None, size=None):
    p = Path(path).resolve()
    raw = p.read_bytes()
    info = {"path":str(p),"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()}
    assert digest is None or digest == info["sha256"], p
    assert size is None or size == info["bytes"], p
    assert str(p) not in bindings or bindings[str(p)] == info, p
    bindings[str(p)] = info
    return raw
def load(path,digest=None):
    return json.loads(bind(path,digest))
def walk(value):
    if isinstance(value,dict):
        if {"path","bytes","sha256"} <= value.keys():
            bind(value["path"],value["sha256"],value["bytes"])
        for v in value.values():
            walk(v)
    elif isinstance(value,list):
        for v in value:
            walk(v)
for p,h in [
    (P/"FINAL_MANIFEST.json","398ab3599bd6b00eb1d85c8711362777b7656a3aaaf696ba508e16bf129a8925"),
    (P/"FINAL.seal.json","5454629e36d6ad66c145be65f7a3b3ef3dc28146021ca60d02cfb8001ca9a3b4"),
    (Q/"POST_MANIFEST.json","1b00e63917ca7848041a781f2f1ac5489b5c2da2d249795ff9c15a78596b297d"),
    (Q/"POST.seal.json","b4bd679bd1dee6ea0f30bcd066357c00cfa9333072197bef855874f132287b7e"),
]:
    obj = load(p,h)
    walk(obj)
    for item in obj.get("files",[]):
        assert not Path(item["path"]).stat().st_mode & 0o222
for name in ["INITIAL.seal.json","IMPORTS.json","DIFF_VALIDATION.json",
             "POST_INITIAL_EXPOSURE.json","EXPOSURE_INITIAL.json"]:
    walk(load(P/name))
for name in ["OPENING_RECEIPT.json","HELPER_OPENING_RECEIPT.json",
             "BORDER_CONTROLS_OPENING_RECEIPT.json","FINAL_TEX_REPAIR_VALIDATION.json",
             "POST_TEXT_VALIDATION.json","EXPOSURE_POST.json"]:
    walk(load(Q/name))
replay = load(R/"GCT_BORDER_FIRST_PACKET_ROOT_REPLAY_01.json",
    "84e90d6e1a2648ef641ffc3ee9df224dc6e1e465f9ea6f476782d76afb30fa8b")
assert replay["status"] == "PASS" and len(replay["replays"]) == 6
walk(replay)
spacing = load(R/"derived/GCT_BORDER_POST_SPACING_ROOT_01/REPAIR_RECEIPT.json",
    "fe87d7b595796a2ad5e4164afcff8508b919a49ee351a90f52e3850dce91b493")
walk(spacing)
assert len(spacing["repairs"]) == 7 and not spacing["mathematical_change"]

def lines(text):
    pieces=text.split("\n")
    return [x+"\n" for x in pieces[:-1]]+([pieces[-1]] if pieces[-1] else [])
def check_diff(oldpath,newpath,diffpath,split_controls=False):
    old=bind(oldpath).decode()
    new=bind(newpath).decode()
    delta=bind(diffpath).decode()
    split=(lambda text:text.splitlines(True)) if split_controls else lines
    patch=split(delta)
    assert patch[0].startswith("--- ") and patch[1].startswith("+++ ")
    actual="".join(difflib.unified_diff(split(old),split(new),
        fromfile=patch[0][4:].rstrip("\n"),tofile=patch[1][4:].rstrip("\n"),n=3))
    assert actual==delta, diffpath
    original=split(old)
    i=2;cursor=0;output=[];hunks=0;added=0;removed=0
    while i<len(patch):
        m=re.match(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@",patch[i])
        assert m, patch[i]
        start=int(m.group(1))-1
        output.extend(original[cursor:start]);cursor=start
        old_count=0;new_count=0;hunks+=1;i+=1
        assert len(output)==int(m.group(3))-1
        while i<len(patch) and not patch[i].startswith("@@ "):
            row=patch[i];assert row[0] in " +-"
            if row[0] in " -":
                assert original[cursor]==row[1:]
                cursor+=1;old_count+=1
            if row[0] in " +":
                output.append(row[1:]);new_count+=1
            added+=row[0]=="+";removed+=row[0]=="-";i+=1
        assert old_count==int(m.group(2) or 1)
        assert new_count==int(m.group(4) or 1)
    output.extend(original[cursor:])
    assert "".join(output)==new
    return {"hunks":hunks,"added":added,"removed":removed,
            "line_method":"Python splitlines including formfeed" if split_controls else "newline-only",
            "regenerated_byte_exactly":True,"independent_parser_rebuild_byte_exact":True}
initial_diff=check_diff(P/"INITIAL.md",P/"FINAL.md",P/"INITIAL_TO_FINAL.diff",True)
assert (initial_diff["hunks"],initial_diff["added"],initial_diff["removed"])==(6,182,14)
repair_diff=check_diff(P/"FINAL.md",Q/"FINAL_TEX_CORRECTED.md",Q/"FINAL_TO_TEX_CORRECTED.diff")
assert (repair_diff["hunks"],repair_diff["added"],repair_diff["removed"])==(3,82,90)
spacing_diff=check_diff(Q/"POST_COMPARISON.md",
    R/"derived/GCT_BORDER_POST_SPACING_ROOT_01/POST_TEX_CORRECTED.md",
    R/"derived/GCT_BORDER_POST_SPACING_ROOT_01/POST_TO_TEX_CORRECTED.diff")
marker="## 11. Fermeture de l’audit mathématique après INITIAL"
old=bind(P/"FINAL.md").decode()
new=bind(Q/"FINAL_TEX_CORRECTED.md").decode()
head_old,tail_old=old.split(marker,1)
head_new,tail_new=new.split(marker,1)
assert head_old==head_new
corrupted=[];i=0;repairs=0
controls={"b":chr(8),"f":chr(12),"n":"\n","r":"\n","t":"\t","v":chr(11)}
while i<len(tail_new):
    if tail_new[i]!="\\":
        corrupted.append(tail_new[i]);i+=1
    else:
        c=tail_new[i+1]
        if c in "[]":
            corrupted.append("\\"+c)
        else:
            corrupted.append(controls.get(c,c));repairs+=1
        i+=2
assert "".join(corrupted)==tail_old and repairs==397
assert not any(ord(c)<32 and c not in "\n\t" for c in new)
assert new.count(r"\(")==new.count(r"\)")==395
assert new.count(r"\[")==new.count(r"\]")==65
own_pre=R/"GCT_BORDER_ROOT_PRECOMPARISON_01.md"
bind(own_pre,"8ec6753e633db12586ba8d4ef8f58e9d9af14d7ebd97061df040f80c0ec7f1c0")
bind(R/"GCT_BORDER_ROOT_CONTROLS_01.json","f59bbf7488b7964ca8a7e644129acdafc9d2094f1edabaa5af68e012a1cba963")
bind(R/"GCT_GATE_DECISION_RECEIPT_11.json","4e1bddced4c2b08e1b0643569d461e21aa9cd9cf46e70679f6d65b1e6973c81f")
bind(R/"GCT_ROOT_GATE_COMPARISON_11.md")
walk(load(R/"GCT_TAIL_ROOT_FINAL_VERIFICATION_11.json",
    "0d22138f4373a9c2e06de993ed3b0039fda1869bb8e743a9a956a16257f68ff2"))
bind(Path(__file__))
for item in list(bindings.values()):
    bind(item["path"],item["sha256"],item["bytes"])
record={"started_at_utc":started,"recorded_at_utc":datetime.now(timezone.utc).isoformat(),
    "credit":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B",
    "effort":"not exposed","status":"PASS of first BORDER packet; fresh second FINAL and POST still required",
    "distinct_verified_artifacts":len(bindings),
    "bindings":sorted(bindings.values(),key=lambda x:x["path"]),
    "actual_initial_final_diff":initial_diff,"actual_final_tex_repair_diff":repair_diff,
    "actual_post_spacing_diff":spacing_diff,
    "exact_inverse_of_final_escape_loss":True,"escape_repairs":397,
    "post_spacing_commands_restored_separately":7,
    "six_author_programs_replayed":True,
    "exact_counts":{"root_predicates":34,"author_predicates":39,"cycle_contributions":1344,
                    "complete_HW_spaces_compared":10,"raising_entries":1016,
                    "moment_normalization_profiles":129,"degree_one_ranks":[28,45]},
    "reading":"Full first FINAL and full initial-to-final diff read; corrected sections11-15 reread in full; all POST301 lines and six mathematics programs read. The typography diff was regenerated/applied and its endpoints read; raw diff is not separately claimed read line by line. Human imports retain the exact earlier root reading scopes.",
    "mathematical_comparison":"Block and moment proofs agree at the full multiplicity-space level. The kernel is quadratic for thresholds at least two, with the finite inner-degree cap and separate degree-one case checked. Root does not attribute a blind discovery to the shared witness or claim that finite controls prove the uniform statement.",
    "implementation_incident":"The first run used newline-only splitting for both diffs. The INITIAL-FINAL author generator instead used Python splitlines, which also splits the formfeed corruption. The assertion stopped before writing a receipt. The author generator was read, and each diff is now regenerated and independently applied with its actual recorded line convention; no author file changed.",
    "central_admission":False,"strict_movement_added":0}
serialized=json.dumps(record,ensure_ascii=False,indent=2)+"\n"
with O.open("x") as f:
    f.write(serialized)
O.chmod(0o444)
print(json.dumps({"status":record["status"],"bindings":len(bindings),
    "sha256":hashlib.sha256(O.read_bytes()).hexdigest()},indent=2))
