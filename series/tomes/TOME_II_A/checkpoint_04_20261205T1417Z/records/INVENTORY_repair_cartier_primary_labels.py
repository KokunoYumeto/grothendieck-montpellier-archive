#!/usr/bin/env python3
"""Normalize four accepted Cartier primary-label fields; change no statuses."""
import copy
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

D=Path(__file__).resolve().parents[1]
R=D/"records"
p=R/"INVENTORY_CARTIER_ACCEPTED_DECISIONS.jsonl"
rows=[json.loads(line) for line in p.read_text().splitlines() if line]
chapter=D/"chapters/01_cartier_pairing.tex"
labels=set(re.findall(r"\\label\{([^}]+)\}",chapter.read_text()))
targets={
    "DRAFT_RESULT:C-TR:BOUNDARY-SIGN-RANK":["eq:c-trace-boundary-sign","eq:c-trace-boundary-rank"],
    "DRAFT_RESULT:C-TR:FV":["eq:c-trace-fv","eq:c-trace-fv-kernels"],
    "DRAFT_RESULT:C-TR:Q-COHOMOLOGY":["eq:c-trace-q-functions","eq:c-trace-q-forms"],
    "DRAFT_RESULT:C-TR:PBASE-GEOMETRY":["subsec:c-trace-pfaffian","eq:c-trace-coordinate-polynomial"],
}
changes=[]
for row in rows:
    if row["source_id"] not in targets:continue
    before=copy.deepcopy(row)
    components=targets[row["source_id"]]
    assert all(label in labels for label in components)
    original_components=[x.strip() for x in row["set"]["printed_label"].split(";")]
    assert original_components==components
    row["all_component_labels"]=components
    row["set"]["printed_label"]=components[0]
    checks=json.loads(row["set"]["checks"])
    checks["printed_label_normalization"]={
        "primary_label":components[0],"all_component_labels":components,
        "reason":"The scalar printed_label field must name one declared TeX label. Its former semicolon-separated component list is retained here and in the row reason/place.",
        "authorization":"Root requested this four-row checker repair after checkpoint03; mathematical statuses and scopes unchanged.",
        "mathematical_status_unchanged":True}
    row["set"]["checks"]=json.dumps(checks,ensure_ascii=False,sort_keys=True)
    # Existing reason and place already retain every component, together
    # with the exact source statement; they are deliberately unchanged.
    assert all(label in row["set"]["reason"] for label in components)
    assert row["set"]["status"]==before["set"]["status"]
    changes.append({"source_id":row["source_id"],"before":before,"after":copy.deepcopy(row),
                    "preserved_status":row["set"]["status"],"component_labels":components})
assert len(changes)==4
p.write_text("".join(json.dumps(row,ensure_ascii=False,sort_keys=True)+"\n" for row in rows))
record={"recorded_at_utc":datetime.now(timezone.utc).isoformat(),
        "scope":"Four scalar primary-label repairs only; no mathematical recheck or status change",
        "chapter_sha256":hashlib.sha256(chapter.read_bytes()).hexdigest(),
        "changes":changes,
        "whole_tome_checker_boundary":"This repairs the reported combined-label issue group only. It does not assert that the unmodified whole-tome checker or the incomplete whole tome passes."}
(R/"INVENTORY_CARTIER_LABEL_REPAIR.json").write_text(json.dumps(record,ensure_ascii=False,indent=2)+"\n")
print("Repaired4 primary labels; all8 component labels retained; statuses unchanged.")
