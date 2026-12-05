#!/usr/bin/env python3
"""Recover transport-truncated index statements by unique, same-ID final records.

This program verifies identity, hashes and locators, not mathematical truth.
The fetched original source remains outside the deliverable.  The 05:21 source
checkpoint was not retrieved; the later 07:07 final is explicitly distinguished.
"""
from __future__ import annotations

import collections
import csv
import hashlib
import json
import re
from pathlib import Path

csv.field_size_limit(10**9)
ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "source"
OUT = ROOT / "deliverables/records"
RECOVERED = ROOT / "recovered_sources/de_rham_final"
PREFIX = "returns/DOSSIER_DE_RHAM_final_20261127T0707Z_unzipped/"


def compact(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha(x):
    return hashlib.sha256(x.encode() if isinstance(x, str) else x).hexdigest()


def tsv(p):
    with p.open(encoding="utf-8", newline="") as h:
        return list(csv.DictReader(h, delimiter="\t"))


def tsv_with_lines(p):
    with p.open(encoding="utf-8", newline="") as h:
        reader = csv.DictReader(h, delimiter="\t")
        _ = reader.fieldnames
        while True:
            start = reader.line_num + 1
            try:
                row = next(reader)
            except StopIteration:
                return
            yield start, reader.line_num, row


def write_tsv(p, rows, columns):
    with p.open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, fieldnames=columns, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def jsonl(p, rows):
    p.write_text("".join(compact(x) + "\n" for x in rows), encoding="utf-8")


def array_with_spans(path):
    text = path.read_text(encoding="utf-8")
    dec = json.JSONDecoder()
    pos = text.index("[") + 1
    result = []
    while True:
        while pos < len(text) and text[pos] in " \t\r\n,":
            pos += 1
        if text[pos] == "]":
            break
        start = pos
        obj, pos = dec.raw_decode(text, pos)
        result.append({"record": obj, "array_index": len(result),
                       "start_line": text.count("\n", 0, start) + 1,
                       "end_line": text.count("\n", 0, pos) + 1})
    assert [x["record"] for x in result] == json.loads(text)
    return result


def main():
    entries = tsv(SRC / "index/ENTRIES_TOME.tsv")
    malformed = [e for e in entries if re.fullmatch(r'\{|"id"\s*:\s*"[^"]+",?', e["text"].strip())]
    assert len(malformed) == 745
    inventory_ids = {e["eid"] for e in entries}
    needed_files = sorted({e["statement_at"].split("_unzipped/", 1)[1].rsplit(":", 1)[0] for e in malformed})
    file_records = {n: array_with_spans(RECOVERED / n) for n in needed_files}
    consolidated = {
        "items": array_with_spans(RECOVERED / "DOSSIER_DE_RHAM_items.json"),
        "claims": array_with_spans(RECOVERED / "DOSSIER_DE_RHAM_claims.json")}

    receipt = json.loads((ROOT / "recovered_sources/de_rham_receipt.json").read_text())
    archive_receipt = {k: v for k, v in receipt["archive"].items() if k != "dossier_matches"}
    supplement_manifest = {x["path"]: x for x in tsv(RECOVERED / "SUPPLEMENT_MANIFEST.tsv")}
    final_manifest = {x["path"]: x for x in json.loads((RECOVERED / "package_manifest.json").read_text())["files"]}
    verifications = []
    for selected in receipt["selected_files"]:
        p = Path(selected["local_path"])
        data = p.read_bytes()
        member = selected["member"]
        relative = member[len(PREFIX):] if member.startswith(PREFIX) else member
        sm = supplement_manifest.get(member)
        fm = final_manifest.get(relative)
        actual = sha(data)
        result = {"member": member, "size": len(data), "sha256": actual,
                  "supplement_manifest_match": (sm["sha256"] == actual and int(sm["size"]) == len(data)) if sm else "not listed",
                  "final_manifest_match": (fm["sha256"] == actual and int(fm["bytes"]) == len(data)) if fm else "not listed"}
        assert result["supplement_manifest_match"] is not False, result
        assert result["final_manifest_match"] is not False, result
        verifications.append(result)

    # Keep every historical event, including documentary and source-only checks.
    event_registry = {}
    for rel in ["CHECK_EVENTS.tsv", "parts/cote136_early/CHECK_EVENTS.tsv", "parts/cote137/CHECK_EVENTS.tsv", "parts/root/CHECK_EVENTS.tsv"]:
        for line, end_line, ev in tsv_with_lines(RECOVERED / rel):
            canonical = {k: v for k, v in ev.items() if k not in {"record", "evidence"}}
            key = "H-" + sha(compact(canonical))[:16]
            obj = event_registry.setdefault(key, {"history_event_id": key, "event": ev, "locations": [], "statement_source_ids": []})
            span = str(line) if line == end_line else f"{line}-{end_line}"
            obj["locations"].append("recovered-source:" + PREFIX + rel + ":" + span)
            sid = "E:DOSSIER_DE_RHAM:" + ev.get("statement_id", "")
            if sid in inventory_ids and sid not in obj["statement_source_ids"]:
                obj["statement_source_ids"].append(sid)
    events_by_eid = collections.defaultdict(list)
    for key, ev in event_registry.items():
        for eid in ev["statement_source_ids"]:
            events_by_eid[eid].append(key)

    volume_file = SRC / "volumes/VOL_III_B_CRYSTALS/INVENTORY.tsv"
    volume = {x["item_id"]: (line, x) for line, x in enumerate(tsv(volume_file), 2)}
    reader_file = next((SRC / "draft").rglob("137_ENTRIES_BOOK_II.tsv"))
    reader = {x["eid"]: (line, x) for line, x in enumerate(tsv(reader_file), 2)}
    previous_register = tsv(RECOVERED / "DOSSIER_DE_RHAM_previous_ids.tsv")
    comparisons = []
    updates = []
    exceptions = []
    kind_counts = collections.Counter()
    for e in malformed:
        eid = e["eid"]
        short_id = eid.rsplit(":", 1)[-1]
        rel = e["statement_at"].split("_unzipped/", 1)[1].rsplit(":", 1)[0]
        found = [x for x in file_records[rel] if x["record"].get("id") == short_id]
        if len(found) != 1:
            exceptions.append({"eid": eid, "path": rel, "matches": len(found)})
            continue
        span = found[0]
        obj = span["record"]
        assert isinstance(obj.get("statement"), str) and obj["statement"].strip(), eid
        family = "claims" if rel.endswith("claims.json") else "items"
        consolidated_matches = [x for x in consolidated[family] if x["record"].get("id") == short_id]
        assert len(consolidated_matches) == 1, (eid, "consolidated multiplicity")
        same_record = consolidated_matches[0]["record"] == obj
        same_statement = consolidated_matches[0]["record"].get("statement") == obj["statement"]
        assert same_statement, (eid, "part/consolidated statement disagreement")
        original_location = e["statement_at"]
        new_location = PREFIX + rel + f':{span["start_line"]}-{span["end_line"]}'
        statement_pointer = PREFIX + rel + f'#/{span["array_index"]}/statement'
        record_kind = obj.get("kind", "claim record")
        kind_counts[record_kind] += 1
        source_status = {k: obj[k] for k in ["check", "check_reason", "status_on_pages", "present_status", "class", "fate", "fate_date", "confidence", "verification_scope", "assessment_date"] if k in obj}
        related_eids = sorted(set(re.findall(r'E:[A-Za-z0-9_:./-]+', compact(obj.get("our_results", {})))))
        prior_note = volume.get(eid, (None, {}))[1].get("reason", "")
        mathematical_secondary = ""
        if "Attached item-level record: " in prior_note:
            q = prior_note.split("Attached item-level record: ", 1)[1].split("Historical proof or scan inspection", 1)[0].strip()
            if not q.startswith("matched JSON object"):
                mathematical_secondary = q
        evidence = {
            "same_id_part_record_unique": True,
            "part_and_consolidated_statement_identical": same_statement,
            "part_and_consolidated_entire_record_identical": same_record,
            "part_file_sha256": sha((RECOVERED / rel).read_bytes()),
            "same_id_previous_register_entries": [x for x in previous_register if short_id in {x["previous_id"], x["new_or_kept_id"]}],
            "original_checkpoint_wording": "unavailable; not asserted identical to the final dossier",
            "selection_basis": "Exact short ID in the corresponding same-named part JSON of the dated final; not a topic inference.",
        }
        recovery_status = "unique same-ID final-dossier statement recovered; earlier checkpoint wording not recovered"
        current = "source identity recovered; item-specific mathematical disposition and tome writing pending"
        gate = "No missing-statement gate remains for identifying the final-dossier record; mathematical verification and any historical version comparison remain separate."
        columns = {
            "recovered_statement": obj["statement"],
            "recovered_his_statement": obj.get("his_statement", obj.get("his_words", "")),
            "recovered_source_kind": record_kind,
            "recovered_source_status": compact(source_status),
            "recovered_reconstruction": obj.get("reconstruction", ""),
            "recovered_statement_location": new_location + " ; " + statement_pointer,
            "recovered_record_hash": sha(compact(obj)),
            "recovered_manuscript_locations": compact(obj.get("lines", [])),
            "recovered_related_eids": " ; ".join(related_eids),
            "recovery_status": recovery_status,
            "recovery_gate": gate,
        }
        updates.append({"source_id": eid, "set": columns, "historical_event_ids": sorted(events_by_eid[eid]),
                        "status": current, "evidence": evidence})
        comparisons.append({
            "eid": eid, "original_index_text": e["text"], "original_statement_at": original_location,
            "recovered_statement": obj["statement"], "recovered_source_kind": record_kind,
            "recovered_source_status": compact(source_status), "recovered_reconstruction": obj.get("reconstruction", ""),
            "recovered_statement_at": new_location, "statement_json_pointer": statement_pointer,
            "recovered_record_sha256": sha(compact(obj)), "source_file_sha256": evidence["part_file_sha256"],
            "consolidated_copy_same_statement": str(same_statement), "consolidated_copy_same_record": str(same_record),
            "historical_event_ids": " ; ".join(sorted(events_by_eid[eid])),
            "previous_secondary_mathematics": mathematical_secondary,
            "previous_volume_note": prior_note,
            "previous_volume_location": f'volumes/VOL_III_B_CRYSTALS/INVENTORY.tsv:{volume[eid][0]}' if eid in volume else "",
            "previous_reader_metadata_location": reader_file.relative_to(SRC).as_posix() + ":" + str(reader[eid][0]) if eid in reader else "",
            "previous_reader_page_locations": reader.get(eid, (None, {}))[1].get("also_at", ""),
            "recovery_class": recovery_status,
            "remaining_gate": gate,
        })
    assert not exceptions, exceptions
    assert len(updates) == 745
    jsonl(OUT / "INVENTORY_RECOVERY_UPDATES.jsonl", updates)
    jsonl(OUT / "INVENTORY_RECOVERED_CHECK_EVENTS.jsonl", sorted(event_registry.values(), key=lambda x: x["history_event_id"]))
    write_tsv(OUT / "INVENTORY_MISSING_STATEMENTS.tsv", comparisons, list(comparisons[0]))
    receipt_report = {
        "purpose": "Resolve 745 malformed index transport excerpts; no mathematical truth judgment.",
        "archive": archive_receipt,
        "source_version": "DOSSIER_DE_RHAM_final_20261127T0707Z; previous checkpoint 20261127T0521Z was not retrieved",
        "raw_sources_location": "scratch/recovered_sources/de_rham_final; excluded from deliverables",
        "selected_file_verifications": verifications,
        "index_rows_targeted": len(malformed), "unique_same_id_final_records": len(updates),
        "missing_or_ambiguous": exceptions,
        "source_record_kinds": dict(kind_counts),
        "historical_events_in_consolidated_file": len(tsv(RECOVERED / "CHECK_EVENTS.tsv")),
        "distinct_historical_event_objects": len(event_registry),
        "target_rows_with_direct_historical_events": sum(bool(events_by_eid[e["eid"]]) for e in malformed),
        "prior_volume_recovery_notes": sum(bool(r["previous_volume_note"]) for r in comparisons),
        "prior_volume_mathematical_summaries": sum(bool(r["previous_secondary_mathematics"]) for r in comparisons),
        "large_archive_failure": {"title": "VOL_III_B_CRYSTALS_papers__source_2026-12-01_1206UTC.zip", "size": 346836768,
                                  "outcome": "HTTP 413: connector download limit 268435456 bytes; not an approval rejection; no bypass attempted"},
        "math_check": "No proof, source theorem, computation, or historical judgment independently checked by this extraction.",
    }
    (OUT / "INVENTORY_RECOVERY_RECEIPT.json").write_text(json.dumps(receipt_report, ensure_ascii=False, indent=2) + "\n")
    source_counts = collections.Counter(e["statement_at"].rsplit(":", 1)[0] for e in malformed)
    request = """# Source recovery request — resolved by a later final\n\nThe five files below were the exact absent sources of the malformed index excerpts.\nA permitted 4,245,843-byte supplement retrieved from Drive supplied corresponding\nfiles in the final dossier of 27 November 2026, 07:07 UTC. Every targeted ID has\nexactly one record there, and every statement matches its consolidated copy.\nThe current record-identity gate is resolved; this does not assert that the\nearlier checkpoint wording was identical or that its mathematics has been checked.\nNo further source request is active for these 745 identities.\n\n| Absent checkpoint source | Target rows | Recovery |\n|---|---:|---|\n"""
    for path, number in sorted(source_counts.items()):
        request += f"| `{path}` | {number} | Same part path, same unique ID in `DOSSIER_DE_RHAM_final_20261127T0707Z_unzipped` |\n"
    request += "\nPer-row evidence: `INVENTORY_MISSING_STATEMENTS.tsv`. Checksums, version limitations and retrieval receipt: `INVENTORY_RECOVERY_RECEIPT.json`. Original retrieved files remain outside this deliverable.\n"
    (OUT / "INVENTORY_SOURCE_REQUEST.md").write_text(request, encoding="utf-8")
    print(json.dumps({k: receipt_report[k] for k in ["index_rows_targeted", "unique_same_id_final_records", "source_record_kinds", "historical_events_in_consolidated_file", "distinct_historical_event_objects", "target_rows_with_direct_historical_events", "prior_volume_recovery_notes", "prior_volume_mathematical_summaries"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
