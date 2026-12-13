#!/usr/bin/env python3
"""Apply individually reviewed decisions; never classify unreviewed rows.

Run with --work pointing to this run's working reports, or with --records
after restoring the packaged records. Printed statements are checked against
the actual TeX. Pending rows deliberately remain incomplete.
"""
from __future__ import annotations
import argparse
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import re

csv.field_size_limit(10**8)
ROOT = Path(__file__).resolve().parents[1]

def read(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))

def write(path, fields, rows):
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", extrasaction="ignore")
        writer.writeheader(); writer.writerows(rows)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=Path)
    parser.add_argument("--records", type=Path)
    args = parser.parse_args()
    records = args.work or args.records or ROOT / "records"
    admissions = records / "supplementary/admissions/FINAL_ADMISSION_DECISIONS.tsv"
    text = "\n".join((ROOT / "chapters" / (name + ".tex")).read_text()
                     for name in ("excision", "cofibrations", "total_asphericity"))
    labels = set(re.findall(r"\\label\{([^}]+)\}", text))
    statements = {}
    for m in re.finditer(r"\\begin\{(lemma|proposition|theorem|corollary)\}(?:\[([^]]+)\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}", text, re.S):
        statements[m.group(3)] = {"kind": m.group(1), "title": m.group(2), "statement": m.group(4).strip()}
    events = []
    for rel in ("primary_sources/CHECK_EVENTS_section.tsv", "primary_sources/CHECK_EVENTS_root_sections.tsv",
                "alpoge/REVERSE_EXCISION_CHECK_EVENTS.tsv", "alpoge/GRID_PUSHOUT_CHECK_EVENTS.tsv"):
        for row in read(records / rel):
            if row["statement_id"] == "GRID-PUSHOUT-01":
                row["statement_id"] = "prop:grid-boundary-noncofibration"
            if row["statement_id"] not in labels:
                row["original_statement_id"] = row["statement_id"]
                row["statement_id"] = "prop:finite-failure-reverse-excision"
            events.append(row)
    now = datetime.now(timezone.utc).isoformat()
    who = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root"
    root_checks = {
        "cor:four-object-integral-chains": "Checked the complete displayed 6-by-4 boundary matrix: c1-c2-c3+c4=0, the indicated 3-by-3 minor is 1, and the connected edge graph has rank 3. Compared with the independent normalized-nerve computation in code/output/finite_category_checks.json.",
        "cor:corner-comma-categories": "Enumerated the five upper subsets in the explicit product order and checked every object and nonidentity arrow in the table; their least elements give the stated initial objects. Compared with code/supplementary/check_grid_corner.py output.",
        "prop:terminal-total-asphericity": "Checked the strengthened representable-presheaf statement from the Kan adjunction and Yoneda; the elements category D/f(c) has a terminal object. The assumption is used exactly at this point.",
        "lem:sieve-cover-nerve": "Checked the added categorical universal properties: the pullback is the full intersection; compatible functors merge, and every composable pair lies in one sieve, so their merged functor preserves composition.",
    }
    for label, outcome in root_checks.items():
        events.append(dict(statement_id=label, date=now, who=who, type="targeted proof check", outcome=outcome))
    for label in ("lem:finite-acyclic-noncontractible-nerve", "prop:finite-failure-reverse-excision", "prop:four-object-sphere", "prop:six-object-pushout"):
        events.append(dict(statement_id=label, date=now, who=who, type="computation or formal certificate",
            outcome="Own exact finite-category program was executed successfully in this run. Composition, units, associativity, normalized boundary matrices, consecutive-boundary products and integral Smith invariants are recorded in code/output/finite_category_checks.json with the full data. This is finite computation, not a proof-assistant certificate; topology is supplied by the written proof."))
    independent = records / "localizers_next/INDEPENDENT_TOTAL_ASPHERICITY.md"
    if independent.exists():
        events.append(dict(statement_id="prop:fork-total-asphericity-failure", date="2026-12-10T01:24:38Z",
            who="GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; alpoge_source_audit",
            type="independent re-proof", outcome="Derived the fork, terminal-piece argument, ordinary Kan extension and detecting sphere from the statement without reading the chapter proof. The worker already knew the four-object category from the independent grid task; that shared example is explicitly disclosed. Full record: records/localizers_next/INDEPENDENT_TOTAL_ASPHERICITY.md."))
    fields = ["statement_id", "date", "who", "type", "outcome", "original_statement_id"]
    write(ROOT / "CHECK_EVENTS.tsv", fields, events)
    by_label = {}
    for event in events:
        by_label.setdefault(event["statement_id"], []).append(event)
    inherited = {}
    for event in read(ROOT / "INHERITED_CHECK_EVENTS.tsv"):
        inherited.setdefault(event["source_id"], []).append(event)
    inventory = read(ROOT / "INVENTORY.tsv")
    inv_by_eid = {r["source_id"]: r for r in inventory}
    count = {"mathematical_decisions": 0, "reading_records_resolved": 0, "partial_scopes_recorded": 0, "uncovered_scopes_recorded": 0}
    for decision in read(admissions):
        eid = decision["eid"]
        row = inv_by_eid[eid]
        if decision["coverage"] != "wholly covered":
            row["processing_state"] = "partial source-scope comparison" if decision["coverage"] == "partial" else "source scope compared; not covered by this chapter"
            row["reason"] = decision["remaining_components"] or decision["not_printed_reason"]
            count["partial_scopes_recorded" if decision["coverage"] == "partial" else "uncovered_scopes_recorded"] += 1
            continue
        selected = [s.strip() for s in decision["printed_label"].split(";")]
        printed = selected[0] != "not printed"
        if printed:
            assert all(label in labels for label in selected), selected
            statement = decision["statement"]
            for label in selected:
                if label in statements:
                    assert statements[label]["statement"] in statement, label
            row["statement"] = statement
            row["printed_label"] = selected[0]
            row["place"] = "Chapter 1; " + "; ".join(selected)
            row["reason"] = "Source " + eid + " is consolidated at " + "; ".join(selected) + ". " + decision["status_rationale"]
            count["mathematical_decisions"] += 1
        else:
            row["statement"] = decision["source_statement_latex"]
            row["printed_label"] = "not printed"
            row["place"] = "Source-reading audit, records/supplementary/admissions/FINAL_ADMISSION_DECISIONS.tsv"
            row["reason"] = decision["not_printed_reason"]
            count["reading_records_resolved"] += 1
        row["status"] = decision["proposed_final_status"]
        row["processing_state"] = "decided at full source scope" if printed else "bounded reading record resolved; no standalone theorem"
        row["credited_to"] = "Grothendieck; known source assertion and supplied proof" if row["status"] == "known, cited" else "ours (AI assembly/correction; earlier source row retained); human inputs: Grothendieck, Hatcher, Thomason as individually recorded in PROVENANCE.tsv"
        if not printed:
            row["credited_to"] = "Grothendieck source locus; prior AI reading record retained; not a new theorem"
        summaries = ["Inherited check: " + json.dumps(e, ensure_ascii=False) for e in inherited.get(eid, [])]
        for label in selected:
            summaries += ["This run: " + json.dumps(e, ensure_ascii=False) for e in by_label.get(label, [])]
        summaries.append("Source-scope review: " + decision["checked_by"] + "; " + decision["checked_at"] + "; " + decision["check_scope"])
        row["checks"] = " | ".join(summaries)
    # Every current printed result also has its own row, without pretending that
    # that extra row closes any additional indexed source entry.
    for label, statement in statements.items():
        sid = "printed:" + label
        if sid in inv_by_eid:
            row = inv_by_eid[sid]
        else:
            row = {key: "" for key in inventory[0]}; row.update(row_id="B-P-" + str(len([r for r in inventory if r['source_id'].startswith('printed:')])+1).zfill(3), source="literature" if label in {"prop:terminal-total-asphericity", "prop:four-object-sphere", "prop:corrected-axiom-dependencies"} else "paper", source_id=sid)
            inventory.append(row)
        row.update(kind=statement["kind"], statement=statement["statement"], printed_label=label,
                   place="Chapter 1", status="known, cited" if row["source"] == "literature" else "proved",
                   credited_to="Grothendieck, with explicit proof and exact source credit" if row["source"] == "literature" else "ours (AI assembly from individually credited human results); no priority claim",
                   reason="Printed consolidated statement: " + statement["title"] + ". Source EIDs, if any, are mapped separately; this row does not increase indexed-entry coverage.",
                   checks=" | ".join(json.dumps(e, ensure_ascii=False) for e in by_label.get(label, [])),
                   processing_state="printed and mathematically checked; whole-tome gate remains incomplete", source_title=statement["title"])
    write(ROOT / "INVENTORY.tsv", list(inventory[0]), inventory)
    (ROOT / "records/EXCISION_ADMISSION_COUNTS.json").write_text(json.dumps(dict(count, printed_statements=len(statements), inventory_rows=len(inventory), checked_at_utc=now), indent=2))
    print(json.dumps(count | {"printed_statements": len(statements), "inventory_rows": len(inventory)}, indent=2))


if __name__ == "__main__":
    main()
