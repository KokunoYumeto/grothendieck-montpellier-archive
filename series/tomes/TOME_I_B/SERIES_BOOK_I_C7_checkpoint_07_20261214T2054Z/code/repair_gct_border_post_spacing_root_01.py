#!/usr/bin/env python3
"""Restore seven missing spacing-command backslashes in a separate derived copy."""
from pathlib import Path
from datetime import datetime, timezone
import difflib
import hashlib
import json
import re

B = Path(__file__).resolve().parents[1]
R = B/"records"
source = R/"independent/GCT_PADDED_MULTI_SECANT_REVIEW_14/TAIL_DETECTION_01/BORDER_K_2S_PLUS_2_01/POST_COMPARISON_01/POST_COMPARISON.md"
expected = "3998aac977c8e8df0cf31c6d90b6bb8e7c493ee28f5986e47662cae895931f36"
raw = source.read_bytes()
assert hashlib.sha256(raw).hexdigest() == expected
old = raw.decode()
matches = list(re.finditer(r"(?<![\\A-Za-z])(qquad|quad)\b", old))
assert len(matches) == 7
assert [m.group() for m in matches] == ["qquad"]*3 + ["quad"]*4
positions = [{"character_offset": m.start(), "line": old[:m.start()].count("\n")+1,
              "old": m.group(), "new": "\\"+m.group()} for m in matches]
new = re.sub(r"(?<![\\A-Za-z])(qquad|quad)\b", lambda m: "\\"+m.group(), old)
assert len(new.encode()) == len(raw)+7
# Deleting precisely the inserted backslashes recovers every original byte.
rebuilt = new
for i, m in reversed(list(enumerate(matches))):
    offset = m.start()+i
    assert rebuilt[offset] == "\\"
    rebuilt = rebuilt[:offset]+rebuilt[offset+1:]
assert rebuilt.encode() == raw
assert new.count(r"\(") == new.count(r"\)")
assert new.count(r"\[") == new.count(r"\]")
assert not any(ord(c)<32 and c not in "\n\t" for c in new)
D = R/"derived/GCT_BORDER_POST_SPACING_ROOT_01"
D.mkdir(parents=True, exist_ok=False)
target = D/"POST_TEX_CORRECTED.md"
diff_path = D/"POST_TO_TEX_CORRECTED.diff"
target.write_text(new)
delta = "".join(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
    fromfile="POST_COMPARISON.md", tofile="POST_TEX_CORRECTED.md", n=3))
diff_path.write_text(delta)
def info(p):
    data=p.read_bytes()
    return {"path":str(p),"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()}
receipt = {"recorded_at_utc":datetime.now(timezone.utc).isoformat(),
    "credit":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B",
    "effort":"not exposed", "source":info(source),"derived_copy":info(target),
    "actual_diff":info(diff_path),"repairs":positions,"only_spacing_commands_restored":True,
    "source_unchanged":source.read_bytes()==raw,
    "all_other_bytes_unchanged":True,"mathematical_change":False,
    "strict_movement_added":0,"code":info(Path(__file__))}
rp = D/"REPAIR_RECEIPT.json"
rp.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+"\n")
for p in (target,diff_path,rp):
    p.chmod(0o444)
print(json.dumps({"repairs":positions,"receipt":info(rp)},ensure_ascii=False,indent=2))
