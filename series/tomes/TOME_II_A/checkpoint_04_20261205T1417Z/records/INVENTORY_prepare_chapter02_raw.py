#!/usr/bin/env python3
"""Read-only source selection for the next chapter; no routes/statuses changed."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

D = Path(__file__).resolve().parents[1]
R = D / "records"
S = D.parent / "source"
rows = list(csv.DictReader((D / "INVENTORY.tsv").open(), delimiter="\t"))
unit = next(S.glob("draft/*/work/book/unit2"))
ledger = list(csv.DictReader((unit / "RESULTS_CITED.tsv").open(), delimiter="\t"))
ideas = list(csv.DictReader((unit / "IDEAS.tsv").open(), delimiter="\t"))
ledger_ids = {"DRAFT_RESULT:" + r["id"] for r in ledger}
idea_ids = {r.get("id", r.get("idea_id", "")) for r in ideas}
if "" in idea_ids:
    # Actual source schemas are preserved in the receipt. An identifier is
    # taken only from its existing named column, never guessed from prose.
    idea_ids.remove("")
selected = []
decoder = json.JSONDecoder()
manual_path=R/"INVENTORY_CHAPTER02_INLINE_IDENTITIES.json"
manual={r["source_id"]:r for r in json.loads(manual_path.read_text())["records"]} if manual_path.exists() else {}
def string_field(text, name):
    for m in re.finditer(r'"' + re.escape(name) + r'"\s*:\s*', text):
        try:
            value, _ = decoder.raw_decode(text[m.end():])
        except ValueError:
            continue
        if isinstance(value, str) and value.strip():
            return value
    return ""

def extract(row):
    if row["source_id"] in manual:
        return manual[row["source_id"]]["isolated_statement"], "Manually isolated exact hypotheses, formulas and scope in INVENTORY_CHAPTER02_INLINE_STATEMENTS.md; no source proof included"
    text = row["recovered_statement"] or row["statement"]
    if text.lstrip().startswith("{"):
        for field in ("statement", "as_he_states", "mathematical_statement", "his_statement"):
            value = string_field(text, field)
            if value:
                return value, "complete JSON string field: " + field
        return "", "No complete isolated statement field recovered from the index excerpt; open the exact source locator"
    if row["source_id"].startswith("FINDING:"):
        # Inline finding bodies may contain proofs with no proof environment.
        # The heading is an exact documentary target, not a reconstruction.
        title = row["source_id"].split("#", 1)[-1]
        return title, "Exact finding heading only; full theorem/assumptions require manual source isolation before a blind packet"
    if "\\begin{proof}" in text:
        text = text.split("\\begin{proof}", 1)[0].strip()
    return text, "Existing isolated statement/idea text; no proof environment included"

for row in rows:
    reasons = []
    if row["chapter_key"] == "02":
        reasons.append("current Chapter2 route; may still require statement-specific routing review")
    if "02_infinitesimal_sites.tex" in row["source_location"]:
        reasons.append("canonical Chapter2 body statement")
    if "/unit2/" in row["source_location"] or "/unit2/" in row["source_id"]:
        reasons.append("physical unit2 source record")
    if row["source_id"] in ledger_ids:
        reasons.append("exact unit2 RESULTS_CITED id")
    if row["source_id"].startswith("IDEA:") and row["source_id"].rsplit(":", 1)[-1] in idea_ids:
        reasons.append("same exact idea identifier also occurring in unit2; physical version preserved")
    if not reasons:
        continue
    statement, extraction = extract(row)
    try:
        checks=json.loads(row["checks"])
        history=checks.get("historical_event_ids",[]) if isinstance(checks,dict) else []
    except ValueError:
        history=[]
    if row["source_id"] in manual:
        history=manual[row["source_id"]]["historical_event_ids"].split(";")
    selected.append({"row_id":row["row_id"], "source_id":row["source_id"],
                     "current_chapter_key":row["chapter_key"], "selection_basis":"; ".join(reasons),
                     "statement_only":statement, "statement_extraction":extraction,
                     "source_location":row["source_location"], "recovered_statement_location":row["recovered_statement_location"],
                     "source_recorded_status":row["source_recorded_status"], "current_status":row["status"],
                     "historical_event_ids":";".join(history), "source_labels":row["source_labels"],
                     "library_number":row["library_number"], "source_sha256":row["source_sha256"],
                     "current_scope_boundary":"Raw selection only; no new mathematical acceptance or later-chapter route change"})

columns=list(selected[0])
with (R/"INVENTORY_CHAPTER02_RAW_SCOPE.tsv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=columns,delimiter="\t");w.writeheader();w.writerows(selected)
source_receipts=[]
for name in ("RESULTS_CITED.tsv","IDEAS.tsv","NEW_FINDINGS_UNIT2.md"):
    p=unit/name
    if p.exists():source_receipts.append({"path":str(p.relative_to(S)),"sha256":hashlib.sha256(p.read_bytes()).hexdigest()})
counts={"selected_rows":len(selected),"existing_chapter2_routes":sum(r["current_chapter_key"]=="02" for r in selected),
        "unit2_ledger_rows":len(ledger),"unit2_ledger_ids_matched":len(ledger_ids & {r["source_id"] for r in selected}),
        "unit2_idea_schema":list(ideas[0]),"unit2_idea_ids":sorted(idea_ids),
        "missing_isolated_statements":[r["source_id"] for r in selected if not r["statement_only"]],
        "heading_only_finding_rows":[r["source_id"] for r in selected if r["statement_extraction"].startswith("Exact finding")],
        "selection_is_exhaustive_for_tome":False,
        "boundary":"Includes all currently routed Chapter2 rows, exact unit2 ledger/physical idea/finding rows and five canonical body statements. Further relevant unrouted indexed/volume rows need item-specific reconciliation; no completion claim.",
        "source_receipts":source_receipts}
(R/"INVENTORY_CHAPTER02_RAW_COUNTS.json").write_text(json.dumps(counts,ensure_ascii=False,indent=2)+"\n")
readme=["# Chapter 2 raw scope handoff", "", counts["boundary"], "",
        "The raw table has " + str(len(selected)) + " rows. All34 mandatory Chapter1 carryovers remain separately enumerated in `INVENTORY_CHAPTER02_MANDATORY_STATEMENTS.md`. The frozen CI1-6 statement-only starter is in `BLIND_STATEMENTS_CHAPTER_01.md`.", "",
        "No Chapter2 theorem has been accepted or drafted by this extraction. Published/posted/expanded source identities remain separate. The canonical unit2 ledger includes ordinary comparison with coherent/flat targets, Frobenius-divided and singular examples, completed infinitesimal cohomology, and derived differential operators; some may need later-chapter placement after exact statement review.", "",
        "The TSV carries a complete isolated statement string where available. Finding headings are flagged when the source's inline proof cannot be separated mechanically; they must not be mistaken for a full frozen theorem statement. No proof text from such bodies is passed to the blind worker.", "",
        "Sources and source-version hashes are in `INVENTORY_CHAPTER02_RAW_COUNTS.json`. The table preserves source statuses and old check IDs and does not infer a new check from source extraction."]
(R/"INVENTORY_CHAPTER02_RAW_HANDOFF.md").write_text("\n".join(readme)+"\n")
print(json.dumps(counts,ensure_ascii=False,indent=2))
