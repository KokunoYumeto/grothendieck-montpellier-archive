#!/usr/bin/env python3
"""Extract findings outside theorem environments and their source ledgers.

This program makes no proof or mathematical equivalence judgment.  Administrative
sections remain in the occurrence register, but are not asserted to be results.
"""
import csv
import hashlib
import json
import re
from pathlib import Path

csv.field_size_limit(10**9)
SRC = Path(__file__).resolve().parents[2] / "source"
OUT = Path(__file__).resolve().parent


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


def compact(s):
    return json.dumps(s, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def save(name, rs):
    (OUT / name).write_text("".join(compact(r) + "\n" for r in rs), encoding="utf-8")


def base_row(sid, statement, source_location, kind, source_labels="", recorded_status="Source record retained"):
    return {"row_id": "TA-F" + sha(sid)[:12], "source": "paper", "source_id": sid, "kind": kind,
            "statement": statement, "place": "Source finding retained; exact mathematical placement pending",
            "printed_label": "not printed", "status": "Current tome integration pending; prior finding record retained",
            "checks": compact({"source_record": source_location, "current_run": "Finding extraction only; no new proof check",
                               "full_source_record": "records/INVENTORY_FINDINGS_COVERAGE.jsonl"}),
            "credited_to": "Attribution comparison pending; no current novelty claim",
            "reason": f"The source statement {sid} at {source_location} is retained for item-specific comparison with its inline arguments and formal statements.",
            "source_recorded_status": recorded_status, "current_run_status": "awaiting finding-specific statement reconciliation",
            "source_location": source_location, "proof_location": source_location, "source_run": "Prior draft",
            "source_labels": source_labels, "source_sha256": sha(statement), "chapter_key": "unrouted", "routing_status": "pending",
            "routing_reason": "A finding can include several distinct corrections; comparison must preserve each claim's scope."}


rows = []
occurrences = []
draft_records = []
for file in sorted((SRC / "draft").rglob("RESULTS_CITED.tsv")):
    for number, record in enumerate(csv.DictReader(file.open(), delimiter="\t"), 2):
        draft_records.append({"source": str(file.relative_to(SRC)), "line": number, "record": record,
                              "statement_sha256": sha(record.get("statement", ""))})
save("INVENTORY_DRAFT_RESULTS.jsonl", draft_records)

for file in sorted((SRC / "draft").rglob("NEW_FINDINGS*.md")):
    text = file.read_text()
    headings = list(re.finditer(r"^## (.+)$", text, re.M))
    if not headings:
        title = re.search(r"^# (.+)$", text, re.M)
        headings = [title] if title else []
    for index, match in enumerate(headings):
        title = match[1]
        end = headings[index+1].start() if index+1 < len(headings) else len(text)
        body = text[match.end():end].strip()
        location = str(file.relative_to(SRC)) + ":" + str(text.count("\n", 0, match.start()) + 1)
        sid = "FINDING:" + str(file.relative_to(SRC)) + "#" + title
        labels = sorted(set(re.findall(r"(?:thm|prop|lem|cor|eq|ex|sec|subsec):[A-Za-z0-9_:.-]+", body)))
        record = {"source_id": sid, "source_location": location, "title": title, "body": body,
                  "source_sha256": sha(body), "label_candidates": labels}
        administrative = bool(re.match(r"^(Verification|Status|Use and limits|Current-literature scope|Source-formula precision|Completion gates|Independent audit boundary|Dependency boundaries|Original-source and status|Scope decisions|Research status|Archival access|Source identity and actual reading|Subsequent independent review|Independent confirmation|Independent audit completed|C4 review status)", title, re.I))
        record["classification"] = "source/provenance section; no mathematical-result count asserted" if administrative else "finding section; individual claims require exact statement reconciliation"
        occurrences.append(record)
        if administrative:
            continue
        paras = re.split(r"\n\s*\n", body)
        first = next((p for p in paras if p.strip() and not p.startswith(("Source:", "Status:", "**Source"))), body[:600])
        r = base_row(sid, title + "\n" + first, location, "finding", " ; ".join(labels),
                     "Status as recorded in the complete finding block; not replaced by a current verdict")
        r["source_sha256"] = sha(body)
        rows.append(r)

# The first authored unit explicitly uses all of these 34 separately stated
# results.  Its inline claims have no theorem environment and would otherwise
# disappear from a purely syntactic TeX extraction.
for draft in (SRC / "draft").iterdir():
    file = draft / "work/book/c_cartier_trace_pairing/RESULTS_CITED.tsv"
    if not file.exists():
        continue
    for number, record in enumerate(csv.DictReader(file.open(), delimiter="\t"), 2):
        sid = "DRAFT_RESULT:" + record["id"]
        location = str(file.relative_to(SRC)) + ":" + str(number)
        r = base_row(sid, record["statement"], location, "claim", record["theorem"], record["status"])
        r["proof_location"] = str(draft.relative_to(SRC)) + "/work/book/c_cartier_trace_pairing.tex#" + record["theorem"]
        r["source_run"] = draft.name
        r["chapter_key"] = "12"
        r["place"] = "Cartier trace, exact-form duality and curve Frobenius / " + record["theorem"]
        r["routing_status"] = "source statement matched to authored unit"
        r["routing_reason"] = "Exact current unit source ledger: " + record["id"]
        rows.append(r)

save("INVENTORY_ADDITIONAL_ROWS.jsonl", rows)
save("INVENTORY_FINDINGS_COVERAGE.jsonl", occurrences)
print(compact({"finding_sections": len(occurrences), "additional_rows": len(rows), "physical_draft_results": len(draft_records)}))
