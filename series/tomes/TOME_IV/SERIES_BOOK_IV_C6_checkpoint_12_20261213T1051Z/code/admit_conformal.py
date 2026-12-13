"""Admit Chapter 8 only after root's independent review and both PDF gates.

Prepared separately from execution.  The script binds the exact final source,
contexts, occurrence map, verdicts, page numbers and complete visual evidence.
Every validation runs before the authoritative tables are replaced.  Original
source records and historical checks are never rewritten.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv
import hashlib
import io
import json
import os
import re
import shutil

csv.field_size_limit(10 ** 9)

R = Path(__file__).resolve().parents[1]
W = R.parent / "work_analysis/conformal_chapter"
A = R.parent / "work_analysis/conformal_root_final"
C = R / "chapters/08_conformal.tex"
WHO = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def read(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def tsv(rows):
    assert rows
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def encoded(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def clean(text):
    return "".join(line for line in text.splitlines(keepends=True)
                   if not line.lstrip().startswith(r"\resultid{"))


def main():
    now = datetime.now(timezone.utc).isoformat()
    receipt_path = R / "records/CONFORMAL_ADMISSION_RECEIPT.json"
    assert not receipt_path.exists(), "Admission receipts are immutable."
    previous_path = R / "records/PROFINITE_ADMISSION_RECEIPT.json"
    previous = json.loads(previous_path.read_text())
    audit_path = A / "CONFORMAL_AUDIT_RECEIPT.json"
    audit = json.loads(audit_path.read_text())
    candidate_path = W / "CHAPTER_CANDIDATE_RECEIPT.json"
    candidate = json.loads(candidate_path.read_text())
    binding_path = R / "records/CONFORMAL_FINAL_PAGE_BINDING.json"
    binding = json.loads(binding_path.read_text())
    assert audit["approved_for_admission"] is True
    assert audit["independent_preassembly_review_sha256"] == sha(R.parent / "work_analysis/conformal_root_independent/ALL_94_COMPARISON_COVERAGE.json")
    assert audit["chapter_sha256"] == candidate["chapter_sha256"] == sha(C)
    assert audit["mathematical_text_sha256"] == digest(clean(C.read_text()))
    assert candidate["chapter_mathematical_sha256"] == audit["mathematical_text_sha256"]
    assert (R / "records/GATES_CONFORMAL.md").is_file()
    assert binding["approved"] is True
    assert binding["frozen_mathematical_audit_sha256"] == sha(audit_path)
    assert binding["candidate_receipt_sha256"] == sha(candidate_path)
    assert binding["aux_sha256"] == sha(R / "TOME.aux")
    for name, expected_hash in audit["candidate_files"].items():
        assert sha(W / name) == expected_hash, name
    for name, expected_hash in candidate["files"].items():
        assert sha(W / name) == expected_hash, name
    history = json.loads((W / "CHAPTER_HISTORICAL_CHECK_PRESERVATION.json").read_text())
    assert sha(R.parent / history["historical_file"]) == history["historical_file_sha256"]
    assert history["historical_events"] == 282
    assert sha(R.parent / "work_analysis/conformal_independent_belyi/SELECTED_SOURCE_RECORDS.json") == history["source_records_sha256"]

    candidates = read(W / "CHAPTER_ROW_CANDIDATES.tsv")
    chosen = [row for row in candidates if row["coverage"] == "full"]
    existing = json.loads((W / "CHAPTER_CANDIDATE_EXISTING_DISPOSITIONS.json").read_text())
    assert len(candidates) == candidate["candidate_row_count"] == 339
    assert len(chosen) == 338
    assert {row["row_id"] for row in candidates if row["coverage"] != "full"} == set(candidate["held_inventory_row_ids"])
    assert existing == []
    assert {row["row_id"] for row in chosen} == set(audit["eligible_inventory_row_ids"])
    assert all(row["proposed_status"] == audit["eligible_row_statuses"][row["row_id"]] for row in chosen)
    row_verdicts = {row["row_id"]: row for row in read(A / "ROW_VERDICTS.tsv")}
    assert set(row_verdicts) == {row["row_id"] for row in candidates}
    assert all(row_verdicts[row["row_id"]]["review_decision"] == "approved for exact new admission"
               for row in chosen)
    verdicts = {row["label"]: row for row in read(A / "FORMAL_VERDICTS.tsv")}
    formal = {row["label"]: row for row in json.loads((W / "CHAPTER_PRINTED_STATEMENTS.json").read_text())}
    contexts = json.loads((W / "CHAPTER_STATEMENT_CONTEXTS.json").read_text())
    assert len(verdicts) == candidate["formal_count"] == 94
    assert set(verdicts) == set(formal) == set(contexts)
    assert all(row["access_tier"] in {"a", "b", "c", "d", "definition"} for row in verdicts.values())
    assert audit["contexts_approved"] is True
    assert audit["context_sha256"] == sha(W / "CHAPTER_STATEMENT_CONTEXTS.json")
    assert audit["inventory_context_review"]["all_94_contexts_read"] is True
    empty_contexts = {label for label, context in contexts.items() if not context.strip()}
    assert empty_contexts == set(audit["inventory_context_review"]["empty_contexts_approved_as_self_contained"])
    for label, item in formal.items():
        statement = clean(item["statement_tex"])
        assert digest(statement) == verdicts[label]["statement_sha256"], label
        assert statement in clean(C.read_text()), label
        assert digest(contexts[label]) == verdicts[label]["context_sha256"], label
        assert item["environment"] == "definition" or item["proof_labels"], label
        assert (item["environment"] == "definition") == (verdicts[label]["access_tier"] == "definition"), label

    build = json.loads((R / "records/build/BUILD_CHECK.json").read_text())
    bounds = json.loads((R / "records/build/PAGE_BOUNDS.json").read_text())
    visual = json.loads((R / "records/build/VISUAL_REVIEW.json").read_text())
    assert set(build) == {"TOME", "TOME_WITH_HIS_TEXT"}
    for stem, item in build.items():
        assert not item["log_problems"] and not item["overfull_above_2pt"]
        assert sha(R / (stem + ".pdf")) == sha(R / "records/build" / (stem + ".pdf")) == item["pdf_sha256"]
        assert sha(R / (stem + ".log")) == sha(R / "records/build" / (stem + ".log")) == item["log_sha256"]
        assert bounds[stem]["pdf_sha256"] == item["pdf_sha256"]
        assert not bounds[stem]["text_right_edge_above_4pt"]
        assert visual["pdfs"][stem]["sha256"] == item["pdf_sha256"]
        assert visual["pdfs"][stem]["log_sha256"] == item["log_sha256"]
        assert visual["pdfs"][stem]["inspected_pdf_pages"] == list(range(1, bounds[stem]["pages"] + 1))
    quotes = read(R / "QUOTE_CANDIDATES.tsv")
    decided = {" ".join(row["passage_start"].lower().split())
               for row in read(R / "QUOTE_REVIEW.tsv") if row["decision"] and row["why"]}
    assert all(" ".join(row["passage_start"].lower().split()) in decided for row in quotes)
    aux = (R / "TOME.aux").read_text()
    pages = {match[1]: (match[2], match[3]) for match in re.finditer(
        r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]+)\}", aux)}
    assert all(label in pages for label in formal)
    assert candidate["numbers_final"] is True and candidate["aux_sha256"] == sha(R / "TOME.aux")
    assert all((item["number"], item["page"]) == pages[label] for label, item in formal.items())

    authoritative_names = ["INVENTORY.tsv", "LIBRARY_LINKS.tsv", "PROVENANCE.tsv", "CHECK_EVENTS.tsv",
                           "records/STATEMENT_STATUS.tsv", "records/INTEGRATION_LINKS.tsv"]
    before_hashes = {name: sha(R / name) for name in authoritative_names}
    inventory = read(R / "INVENTORY.tsv")
    by_id = {row["row_id"]: row for row in inventory}
    page_updates = []
    for chapter_number, filename in [(1, "FLAGS_ADMISSION_CHANGES.json"), (2, "TRI_ADMISSION_CHANGES.json"),
                                    (3, "REGULAR_ADMISSION_CHANGES.json"), (4, "BASIS_ADMISSION_CHANGES.json"),
                                    (5, "INCIDENCE_ADMISSION_CHANGES.json"), (6, "CONVOLUTION_ADMISSION_CHANGES.json"), (7, "PROFINITE_ADMISSION_CHANGES.json")]:
        for prior in json.loads((R / "records" / filename).read_text()):
            row = by_id[prior["row_id"]]
            labels = prior["reviewed_labels"]
            assert all(label in pages for label in labels)
            updated = "Chapter " + str(chapter_number) + ", " + ", ".join(
                pages[label][0] + " (page " + pages[label][1] + ")" for label in labels)
            if row["place"] != updated:
                page_updates.append({"row_id": row["row_id"], "before": row["place"], "after": updated})
                row["place"] = updated
    changes = []
    supplements = json.loads((W / "CHAPTER_ROW_SUPPLEMENTS.json").read_text())
    for decision in chosen:
        row = by_id[decision["row_id"]]
        assert row["status"] == "undecided"
        old = row.copy()
        labels = decision["printed_labels"].split(";")
        assert all(label in formal for label in labels)
        parts = []
        for label in labels:
            context = contexts[label]
            if context.strip() and context not in parts:
                parts.append(context)
            parts.append(clean(formal[label]["statement_tex"]))
        if row["row_id"] in supplements:
            parts.append(supplements[row["row_id"]]["statement_tex"])
        row["statement"] = r" \par ".join(parts)
        row["printed_label"] = labels[0]
        row["place"] = "Chapter 8, " + ", ".join(pages[label][0] + " (page " + pages[label][1] + ")" for label in labels)
        row["status"] = audit["eligible_row_statuses"][row["row_id"]]
        occurrences = json.loads(decision["source_occurrences"])
        locators = "; ".join(item["locator"] for item in occurrences)
        row["reason"] = ("Source " + decision["source_id"] + "; " + locators + ". Printed assertions: "
                         + ", ".join(formal[label]["printed_name"] for label in labels) + ". "
                         + row_verdicts[row["row_id"]]["individual_source_scope_reason"])
        row["checks"] = ("Exact independently reviewed whole-row scope in records/CONFORMAL_AUDIT_RECEIPT.json; "
                         "individual formal reasons in records/conformal_statement_verdicts.tsv; actual writer and root "
                         "checks in CHECK_EVENTS.tsv. Original occurrences and the 282 inherited check events retain their "
                         "records and dates in the source register and preserved conformal packet.")
        row["credited_to"] = ("Human sources and exact inspected scopes: PROVENANCE.tsv. Earlier AI contribution and "
                              "historical fields: SOURCE_RECORDS.jsonl and records/conformal/CHAPTER_ROW_CANDIDATES.tsv. "
                              "Current writer and separate root reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV, "
                              "at the actual dates and exposure boundaries in the admission evidence.")
        changes.append({"row_id": row["row_id"], "before": old, "after": row.copy(),
                        "reviewed_labels": labels, "source_occurrences": occurrences})

    links = read(R / "LIBRARY_LINKS.tsv")
    before_library = len(links)
    new_links = read(W / "CHAPTER_LIBRARY_LINK_CANDIDATES.tsv")
    assert len(new_links) == candidate["library_links"]
    for row in new_links:
        assert not any(old["eid"] == row["eid"] and old["label"] == row["label"] for old in links)
        links.append({key: row[key] for key in ["eid", "library_number", "tome", "label", "theorem_number", "page"]})
    for row in links:
        row["theorem_number"], row["page"] = pages[row["label"]]
    library_index = {item["eid"]: item for item in read(R.parent / "source_tome/index/LIBRARY.tsv")}
    for item in new_links:
        assert item["library_number"] == library_index[item["eid"]]["library_number"]
        assert item["url"] == library_index[item["eid"]]["url"]
    expected_eids = {by_id[item["row_id"]]["source_id"] for item in chosen
                     if by_id[item["row_id"]]["source_id"] in library_index}
    assert expected_eids <= {item["eid"] for item in new_links}
    assert expected_eids == set(json.loads((W / "CHAPTER_LIBRARY_EID_COVERAGE.json").read_text())["expected_authoritative_eids"])
    assert all(by_id[rid]["status"] == "undecided" for rid in candidate["held_inventory_row_ids"])
    integrations = read(R / "records/INTEGRATION_LINKS.tsv")
    before_integration = len(integrations)
    for row in read(W / "CHAPTER_INTEGRATION_LINK_CANDIDATES.tsv"):
        for label in row["printed_labels"].split(";"):
            assert not any(old["label"] == label and old["integration_id"] == row["integration_id"] for old in integrations)
            integrations.append({"chapter": C.name, "label": label, "integration_id": row["integration_id"],
                                 "source_uid": row["source_uid"], "inventory_row_id": row["inventory_row_id"],
                                 "crosswalk": "TOME_IV/records/conformal/CHAPTER_INTEGRATION_LINK_CANDIDATES.tsv"})
    assert len(integrations) - before_integration == candidate["integration_label_links"]
    statuses = read(R / "records/STATEMENT_STATUS.tsv")
    assert len(statuses) == previous["all_formal_statements"]
    assert not set(verdicts).intersection(row["label"] for row in statuses)
    for label, row in verdicts.items():
        statuses.append({"label": label, "origin": row["origin"], "statement_faithfulness": row["statement_faithfulness"],
                         "formal_or_ai_check": row["formal_or_ai_check"], "human_expert_review": row["human_expert_review"],
                         "access_tier": row["access_tier"], "tier_reason": row["reason"], "mathematical_status": row["status"]})
    provenance = read(R / "PROVENANCE.tsv")
    provenance_repair_path = W / "CHAPTER_EXISTING_PROVENANCE_SCHEMA_REPAIR.json"
    provenance_repair = json.loads(provenance_repair_path.read_text())
    assert audit["existing_provenance_schema_repair_approved"] is True
    assert audit["existing_provenance_schema_repair_sha256"] == sha(provenance_repair_path)
    assert provenance_repair["schema"] == "tome-provenance-role-repair-v1"
    assert provenance_repair["authoritative_before_sha256"] == sha(R / "PROVENANCE.tsv")
    assert len(provenance) == provenance_repair["before_row_count"]
    assert len(provenance_repair["changes"]) == provenance_repair["repair_count"] == 37
    repaired_indices = set()
    for repair in provenance_repair["changes"]:
        index = repair["row_index"]
        assert index not in repaired_indices
        repaired_indices.add(index)
        before, after = repair["before"], repair["after"]
        assert provenance[index] == before
        assert set(before) == set(after)
        assert before["role"] in {"question", "rests_on"} and before["statement"] != "paper"
        assert {key for key in before if before[key] != after[key]} == set(repair["changed_fields"])
        assert set(repair["changed_fields"]) <= {"statement", "role", "new_and_whose"}
        for key in ("names", "sources", "locators", "read", "checked_by", "checked_at"):
            assert before[key] == after[key]
        if before["statement"].lower().startswith("chapter "):
            assert after["statement"] == "paper" and after["role"] == before["role"]
            assert after["new_and_whose"] == before["new_and_whose"]
        else:
            assert after["statement"] == before["statement"] and after["role"] == "uses"
            assert after["new_and_whose"].endswith(before["new_and_whose"])
        provenance[index] = after
    reviewed_provenance = read(A / "REVIEW_PROVENANCE.tsv")
    assert len(reviewed_provenance) == candidate["provenance_rows"]
    assert audit["reviewed_provenance_sha256"] == sha(A / "REVIEW_PROVENANCE.tsv")
    # Actual primary-read dates and scopes remain in read; the earlier writer
    # checks remain in WRITER_PROVENANCE_HISTORY.  checked_by and checked_at
    # identify the actual separate root final checks in reviewed_provenance.
    provenance.extend(reviewed_provenance)
    assert all(row["statement"] == "paper" for row in provenance
               if row["role"] in {"question", "rests_on"})
    events = read(R / "CHECK_EVENTS.tsv")
    allowed = {"targeted proof check", "independent re-proof", "computation or formal certificate",
               "used and rechecked in this run", "carried as background without fault found"}
    new_events = read(W / "CHAPTER_CURRENT_EVENT_CANDIDATES.tsv")
    assert len(new_events) == candidate["current_event_rows"] == 94
    assert all(row["type"] in allowed or row["type"].startswith("refuted,") for row in new_events)
    assert all("TOME_IV" in row["who"] for row in new_events)
    assert {row["date"] for row in new_events} == set(candidate["current_event_date_set"])

    for label, row in verdicts.items():
        new_events.append({"statement_id": label, "date": row["checked_at"], "who": row["checked_by"] + "; TOME_IV",
                           "type": "targeted proof check", "outcome": row["reason"]
                           + " Exact independent source, context and prior-exposure scope: records/CONFORMAL_AUDIT_RECEIPT.json."})
    old_event_keys = {(row["statement_id"], row["date"], row["who"], row["type"], row["outcome"]) for row in events}
    assert all((row["statement_id"], row["date"], row["who"], row["type"], row["outcome"]) not in old_event_keys for row in new_events)
    events.extend(new_events)
    receipt = {
        "admitted_at": now, "admitted_by": WHO, "chapter_sha256": sha(C),
        "mathematical_text_sha256": audit["mathematical_text_sha256"], "independent_audit_sha256": sha(audit_path),
        "rows_changed": len(changes), "held_inventory_row_ids": candidate["held_inventory_row_ids"], "admitted_statuses": dict(Counter(row["after"]["status"] for row in changes)),
        "eligible_row_statuses": audit["eligible_row_statuses"], "previous_decisions_preserved": existing,
        "earlier_row_page_updates": page_updates, "whole_inventory_statuses": dict(Counter(row["status"] for row in inventory)),
        "formal_statements": len(formal), "all_formal_statements": len(statuses),
        "formal_access_tiers": dict(Counter(row["access_tier"] for row in verdicts.values())),
        "all_access_tiers": dict(Counter(row["access_tier"] for row in statuses)),
        "library_link_rows_added": len(links) - before_library, "library_link_rows_total": len(links),
        "integration_link_rows_added": len(integrations) - before_integration, "integration_link_rows_total": len(integrations),
        "provenance_rows_added": len(reviewed_provenance), "provenance_rows_total": len(provenance),
        "existing_provenance_rows_schema_repaired": len(repaired_indices),
        "existing_provenance_schema_repair_sha256": sha(provenance_repair_path),
        "current_events_added": len(new_events), "current_events_total": len(events),
        "historical_check_events_preserved": history["historical_events"],
        "historical_check_file_sha256": history["historical_file_sha256"],
        "pdfs": build, "page_bounds": bounds, "rendered_page_review": visual,
        "scope": "All338 eligible whole-row assertions approved separately; the original connectedness-dependent row remains undecided;1199 unique source occurrences and282 original checking events retain their exact scopes and dates.",
        "contexts_sha256": sha(W / "CHAPTER_STATEMENT_CONTEXTS.json"),
        "independent_preassembly_review_sha256": audit["independent_preassembly_review_sha256"],
        "final_page_binding_sha256": sha(binding_path), "authoritative_before_sha256": before_hashes,
        "historical_receipts": "Earlier admissions, source records, attribution, and first actual check dates are preserved."}

    # Prepare every authoritative replacement in memory before touching its file.
    replacements = {"INVENTORY.tsv": tsv(inventory), "LIBRARY_LINKS.tsv": tsv(links),
                    "records/INTEGRATION_LINKS.tsv": tsv(integrations), "PROVENANCE.tsv": tsv(provenance),
                    "records/STATEMENT_STATUS.tsv": tsv(statuses), "CHECK_EVENTS.tsv": tsv(events)}
    assert set(replacements) == set(authoritative_names)
    stage = R / "records/conformal_admission_transaction"
    assert not stage.exists(), "Do not overwrite an earlier transaction snapshot."
    for name, expected_hash in before_hashes.items():
        assert sha(R / name) == expected_hash, "Concurrent authoritative edit: " + name
    stage.mkdir()
    for name, text in replacements.items():
        backup = stage / "before" / name
        backup.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(R / name, backup)
        prepared = stage / "after" / name
        prepared.parent.mkdir(parents=True, exist_ok=True)
        prepared.write_text(text)
    destination = R / "records/conformal"
    destination.mkdir(exist_ok=True)
    for path in W.glob("CHAPTER_*"):
        if path.is_file() and path.suffix in {".tsv", ".json", ".md", ".bib"}:
            shutil.copyfile(path, destination / path.name)
    shutil.copyfile(audit_path, R / "records/CONFORMAL_AUDIT_RECEIPT.json")
    shutil.copyfile(A / "FORMAL_VERDICTS.tsv", R / "records/conformal_statement_verdicts.tsv")
    shutil.copyfile(A / "ROW_VERDICTS.tsv", R / "records/conformal_row_verdicts.tsv")
    (R / "records/conformal_provenance_review.tsv").write_text(tsv(reviewed_provenance))
    (R / "records/CONFORMAL_ADMISSION_CHANGES.json").write_text(encoded(changes))
    try:
        for name in replacements:
            os.replace(stage / "after" / name, R / name)
        receipt["authoritative_after_sha256"] = {name: sha(R / name) for name in before_hashes}
        receipt_path.write_text(encoded(receipt))
    except Exception:
        for name in replacements:
            shutil.copyfile(stage / "before" / name, R / name)
        raise
    print(encoded({key: value for key, value in receipt.items() if key not in {
        "pdfs", "page_bounds", "rendered_page_review", "earlier_row_page_updates", "eligible_row_statuses"}}))


if __name__ == "__main__":
    main()
