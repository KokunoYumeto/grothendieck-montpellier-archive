#!/usr/bin/env python3
"""Create a source census and an explicitly unfinished statement inventory.

This program checks coverage and source availability. It does not check proofs,
assign mathematical truth, or turn inherited reviews into new check events.
Run with the extracted Tome B package and the output folder as arguments.
"""
import argparse
import collections
import csv
import hashlib
import json
import re
from pathlib import Path

csv.field_size_limit(10**9)


def table(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def jsonlines(path):
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def write_table(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def source_title(entry, unit, integrated):
    if integrated:
        return integrated[0].get("title", "")
    if unit:
        return unit.get("title", "")
    text = entry.get("text", "")
    match = re.search(r"\\begin\{claim\}\{[^}]*\}\{[^}]*\}\{([^}]*)\}", text)
    if match:
        return match.group(1)
    if text.lstrip().startswith("{"):
        try:
            data = json.loads(text.rstrip().rstrip(","))
            return data.get("statement", data.get("title", ""))
        except json.JSONDecodeError:
            pass
    return ""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("package", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    package, output = args.package, args.output
    output.mkdir(parents=True, exist_ok=True)
    entries = table(package / "index/ENTRIES_TOME.tsv")
    units = {row["id"]: row for row in jsonlines(package / "index/LIBRARY_UNITS.jsonl")}
    integrated = jsonlines(package / "index/STACKS_INTEGRATION.jsonl")
    by_eid = collections.defaultdict(list)
    for row in integrated:
        by_eid[row.get("eid", "")].append(row)
    libraries = {row["eid"]: row for row in table(package / "index/LIBRARY.tsv")}
    census, inherited, inventory = [], [], []
    for index, entry in enumerate(entries, 1):
        eid = entry["eid"]
        unit = units.get(eid, {})
        rows = by_eid.get(eid, [])
        title = source_title(entry, unit, rows)
        statement_path = re.sub(r":\d+(?:-\d+)?$", "", entry["statement_at"])
        proof_path = re.sub(r":\d+(?:-\d+)?$", "", entry["proof_at"])
        row = dict(
            source_id=eid,
            kind=entry["kind"],
            source_group=eid.split(":")[1],
            source_title=title,
            statement_at=entry["statement_at"],
            proof_at=entry["proof_at"],
            direct_statement_file_present=str(bool(statement_path and (package / "runs" / statement_path).is_file())),
            direct_proof_file_present=str(bool(proof_path and (package / "runs" / proof_path).is_file())),
            cleaned_statement_present=str(bool(unit.get("statement"))),
            cleaned_proof_present=str(bool(unit.get("proof"))),
            integration_ids=";".join(row["id"] for row in rows),
            integration_proof_present=str(any(bool(row.get("proof")) for row in rows)),
            library_number=libraries.get(eid, {}).get("library_number", ""),
            inherited_survivor=unit.get("same_as", "") or libraries.get(eid, {}).get("survivor", ""),
            inherited_check_count=len(unit.get("checks", [])),
            inherited_fault_note=unit.get("clean", {}).get("fault", ""),
            input_record_sha256=hashlib.sha256(entry["text"].encode()).hexdigest(),
        )
        census.append(row)
        for n, check in enumerate(unit.get("checks", []), 1):
            inherited.append(dict(source_id=eid, source="index/LIBRARY_UNITS.jsonl",
                                  ordinal=n, date=check.get("date", ""),
                                  who=check.get("who", ""), type=check.get("type", ""),
                                  scope=check.get("scope", ""),
                                  status="inherited record; not a new check in this run"))
        inventory.append(dict(row_id=f"B-{index:05d}", source="index", source_id=eid,
                              kind=entry["kind"], statement="", place="", printed_label="not printed",
                              status="", checks="", credited_to="", reason="",
                              processing_state="awaiting statement-level adjudication",
                              source_title=title))
    idea_decisions = []
    for file in sorted((package / "draft").rglob("IDEAS.tsv")):
        for idea in table(file):
            selected = bool(re.search(r"(?:^|;)\s*(?:157-[1-5]|158)(?=/|\s+\d)", idea.get("cotes_scans", "")))
            idea_decisions.append(dict(source_file=str(file.relative_to(package)), id=idea.get("id", ""),
                                       cotes_scans=idea.get("cotes_scans", ""),
                                       assigned_tome="TOME_VI_B" if selected else "outside this tome's source cotes",
                                       basis="TOME_CHAPTERS.tsv: cotes 157-1 through 157-5 and 158"))
            if selected:
                inventory.append(dict(row_id=f"B-IDEA-{idea['id']}", source="idea", source_id=idea["id"],
                                      kind="idea", statement="", place="", printed_label="not printed",
                                      status="", checks="", credited_to="", reason="",
                                      processing_state="awaiting placement against original pages",
                                      source_title=idea.get("what_the_reader_learns", "")))
    write_table(output / "SOURCE_CENSUS.tsv", list(census[0]), census)
    write_table(output / "INHERITED_CHECK_EVENTS.tsv", list(inherited[0]), inherited)
    write_table(output / "DRAFT_IDEA_ASSIGNMENTS.tsv", list(idea_decisions[0]), idea_decisions)
    # Never overwrite the editor's subsequent mathematical decisions.
    if not (output / "INVENTORY.tsv").exists():
        write_table(output / "INVENTORY.tsv", list(inventory[0]), inventory)
    result_entries = [r for r in entries if r["kind"] not in ("claim", "conjecture")]
    summary = dict(entries=len(entries), source_eids=len({r["eid"] for r in entries}),
                   kinds=dict(collections.Counter(r["kind"] for r in entries)),
                   source_groups=dict(collections.Counter(r["eid"].split(":")[1] for r in entries)),
                   library_rows=len(units), integration_rows=len(integrated),
                   integration_origins=dict(collections.Counter(r.get("origin") for r in integrated)),
                   inherited_check_records=len(inherited),
                   inherited_merge_pointers=sum(bool(r.get("same_as")) for r in units.values()),
                   inherited_fault_notes=sum(bool(r.get("clean", {}).get("fault")) for r in units.values()),
                   result_entries=len(result_entries),
                   result_entries_with_cleaned_proofs=sum(bool(units.get(r["eid"], {}).get("proof")) for r in result_entries),
                   tome_b_draft_ideas=sum(r["assigned_tome"] == "TOME_VI_B" for r in idea_decisions),
                   initial_inventory_rows=len(inventory),
                   scope="source census only; no mathematical completion is inferred")
    (output / "SOURCE_CENSUS.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False)+"\n")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
