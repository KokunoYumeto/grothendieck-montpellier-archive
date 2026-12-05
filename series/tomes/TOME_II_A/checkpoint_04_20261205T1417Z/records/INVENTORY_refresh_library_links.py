#!/usr/bin/env python3
"""Refresh only the four root-approved exact library identities from real aux."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

D = Path(__file__).resolve().parents[1]
R = D / "records"
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def aux(path):
    return {m.group(1): (m.group(2), m.group(3)) for m in re.finditer(
        r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}", path.read_text())}

main = aux(D / "TOME.aux")
reader = aux(D / "TOME_WITH_HIS_TEXT.aux")
inv = {r["source_id"]: r for r in csv.DictReader((D / "INVENTORY.tsv").open(), delimiter="\t")}
with (D / "LIBRARY_LINKS.tsv").open() as f:
    rdr=csv.DictReader(f, delimiter="\t"); columns=rdr.fieldnames; rows=list(rdr)
approved = {"229.66", "699.224", "699.233", "252.2"}
assert {r["library_number"] for r in rows} == approved
receipt_rows = []
manifest_rows = []
scopes = {
    "229.66": "Exact classical ideal-level p-operation criterion",
    "699.224": "Exact strengthened same-eid integration statement: arbitrary p-local coefficient algebra, optimal exact-weight cutoff; original complete-ring form retained",
    "699.233": "Every-prime finite PD algebra and detector inequality only; no subsequent Dieudonne application",
    "252.2": "Every-prime finite PD algebra with exact full generating polynomial and uniform total-weight nilpotence; no subsequent Dieudonne/crystalline application",
}
for row in rows:
    assert inv[row["eid"]]["library_number"] == row["library_number"]
    label=row["label"]
    assert label in main and label in reader
    row["theorem_number"],row["page"] = main[label]
    receipt_rows.append({"eid":row["eid"], "library_number":row["library_number"], "label":label,
                         "main_number":main[label][0], "main_page":main[label][1],
                         "reader_number":reader[label][0], "reader_page":reader[label][1],
                         "source_url":inv[row["eid"]]["library_url"], "scope":scopes[row["library_number"]]})
    manifest_rows.append({"source_id":row["eid"], "library_number":row["library_number"],
                          "library_url":inv[row["eid"]]["library_url"], "printed_label":label,
                          "printed_number":main[label][0], "printed_page":main[label][1],
                          "scope_match":scopes[row["library_number"]],
                          "link_eligibility":"Root approved exact identity routing and successor mathematics; actual aux-derived numbers/pages now refreshed",
                          "source_location":inv[row["eid"]]["source_location"]})
with (D / "LIBRARY_LINKS.tsv").open("w",newline="") as f:
    w=csv.DictWriter(f, fieldnames=columns, delimiter="\t");w.writeheader();w.writerows(rows)

old_path = R / "INVENTORY_CHAPTER01_AUX_LINK_RECEIPT.json"
old = json.loads(old_path.read_text()) if old_path.exists() else {}
history = R / "INVENTORY_CHAPTER01_AUX_LINK_HISTORY.jsonl"
if old:
    existing = history.read_text() if history.exists() else ""
    encoded=json.dumps(old,ensure_ascii=False,sort_keys=True)
    if encoded not in existing.splitlines():
        history.write_text(existing+encoded+"\n")
receipt = {"acceptance":"Root authorized all four identity routes and this aux refresh; current successor mathematical acceptance is separately recorded",
           "recorded_at_utc":datetime.now(timezone.utc).isoformat(),
           "chapter_referee_sha256":sha(D/"chapters/02_divided_powers_transport.tex"),
           "successor_referee_record":"records/CHAPTER01_REFEREE_SUCCESSOR.md",
           "successor_referee_sha256":sha(R/"CHAPTER01_REFEREE_SUCCESSOR.md"),
           "aux_sha256":sha(D/"TOME.aux"), "reader_aux_sha256":sha(D/"TOME_WITH_HIS_TEXT.aux"),
           "main_pdf_sha256":sha(D/"TOME.pdf"), "reader_pdf_sha256":sha(D/"TOME_WITH_HIS_TEXT.pdf"),
           "rows":receipt_rows, "excluded_partial_matches":[],
           "previous_receipts":"records/INVENTORY_CHAPTER01_AUX_LINK_HISTORY.jsonl",
           "application_boundary":"The detector rows cover the exact algebraic lemmas, not later Dieudonne/crystalline applications."}
old_path.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+"\n")
manifest_path=R/"INVENTORY_CHAPTER01_LIBRARY_LINK_MANIFEST.json"
previous=json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
manifest_path.write_text(json.dumps({"state":"Four exact root-approved identity routes with current aux-derived values", "exact_matches":manifest_rows,
                                    "partial_matches_excluded":[], "previous_stage_manifest":previous if len(previous.get('exact_matches',[]))==2 else previous.get('previous_stage_manifest',{}),
                                    "identity_receipt":"records/INVENTORY_CHAPTER01_D1_LINK_IDENTITIES.json",
                                    "current_aux_receipt":"records/INVENTORY_CHAPTER01_AUX_LINK_RECEIPT.json"},ensure_ascii=False,indent=2)+"\n")
print(json.dumps(receipt_rows,indent=2))
