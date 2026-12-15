#!/usr/bin/env python3
"""Build a conservative, reproducible inventory from the supplied Tome A package.

This program establishes coverage and source relationships, never mathematical
truth. Empty printed statements/statuses are intentional until the corresponding
text has been admitted. Earlier check events retain their original wording and
are segregated from checks performed by the present run.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import json
import pathlib
import re

csv.field_size_limit(10**9)
MODEL = "GPT-6 Astra (OpenAI), ChatGPT Pro mode"
INV_COLUMNS = ["row_id", "source", "source_id", "kind", "statement", "place",
               "printed_label", "status", "checks", "credited_to", "reason"]
KINDS = {"theorem", "lemma", "proposition", "corollary", "counterexample",
         "construction", "computation", "claim", "conjecture", "definition",
         "example", "remark", "question", "maintheorem", "mainthm", "main",
         "modulecriterion"}
EXCLUDED = re.compile(r"E_IIID_17_MELLIN|(?:^|/)17_mellin_quotients(?:/|$)")
LABEL = re.compile(r"\\label\{([^}]+)\}")
ENV_START = re.compile(r"\\begin\{([A-Za-z]+)\*?\}")


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def digest(value):
    return sha_bytes(json.dumps(value, ensure_ascii=False, sort_keys=True,
                               separators=(",", ":")).encode())


def read_tsv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def write_tsv(path, columns, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, delimiter="\t",
                                lineterminator="\n", extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: value if not isinstance(value, (list, dict))
                             else json.dumps(value, ensure_ascii=False, sort_keys=True)
                             for key, value in row.items()})


def write_jsonl(path, rows):
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


def reference_only(value):
    """Keep the new crosswalk and hashes, not a second copy of source prose.

    The source archives and exact locators remain the text of record. Historic
    check events are separately retained in INPUT_CHECKS as explicitly requested.
    """
    if isinstance(value, dict):
        excluded = {"raw_text", "raw_statement", "statement",
                    "statement_before_cleanup", "proof", "text"}
        return {key: reference_only(item) for key, item in value.items()
                if key not in excluded}
    if isinstance(value, list):
        return [reference_only(item) for item in value]
    return value


def normalize(text):
    """Whitespace normalization is a candidate key, not an equivalence test."""
    return " ".join(text.split())


def extract_embedded_record(text):
    text = text.strip()
    if not text.startswith("{"):
        return None
    try:
        result, offset = json.JSONDecoder().raw_decode(text)
        return result if isinstance(result, dict) else None
    except (ValueError, json.JSONDecodeError):
        return None


def latex_statements(text):
    """Extract complete theorem-like environments with source-line locators.

    TeX is not expanded: macro meanings and context must still be inspected.
    Comment-only starts are ignored. Nested same-named environments are balanced.
    """
    starts = list(ENV_START.finditer(text))
    for start in starts:
        env = start.group(1)
        if env not in KINDS:
            continue
        line_start = text.rfind("\n", 0, start.start()) + 1
        prefix = text[line_start:start.start()]
        if re.search(r"(?<!\\)%", prefix):
            continue
        token = re.compile(r"\\(begin|end)\{" + re.escape(env) + r"\*?\}")
        depth, end = 0, None
        for match in token.finditer(text, start.start()):
            depth += 1 if match.group(1) == "begin" else -1
            if depth == 0:
                end = match.end()
                break
        if end is None:
            yield {"parse_error": "unclosed environment", "environment": env,
                   "line_start": text.count("\n", 0, start.start()) + 1}
            continue
        raw = text[start.start():end]
        labs = LABEL.findall(raw)
        title = re.match(r"\s*\[([^\]]*)\]", text[start.end():])
        yield {"environment": env, "label": labs[0] if labs else "",
               "other_labels": labs[1:], "title": title.group(1) if title else "",
               "line_start": text.count("\n", 0, start.start()) + 1,
               "line_end": text.count("\n", 0, end) + 1,
               "raw_statement": raw, "statement_sha256": sha_bytes(raw.encode())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=pathlib.Path)
    parser.add_argument("output", type=pathlib.Path)
    parser.add_argument("--refresh", action="store_true",
                        help="Regenerate mechanical records, preserving previous inventory decisions by row_id")
    args = parser.parse_args()
    source, output = args.source.resolve(), args.output.resolve()
    if source.name != "TOME_I_A":
        raise SystemExit("This importer is scoped to the supplied TOME_I_A directory.")
    output.mkdir(parents=True, exist_ok=True)
    records_dir = output / "records"
    records_dir.mkdir(exist_ok=True)
    existing = {}
    if (output / "INVENTORY.tsv").exists():
        if not args.refresh:
            raise SystemExit("INVENTORY.tsv exists; pass --refresh to preserve its decisions and refresh source records.")
        existing = {r["row_id"]: r for r in read_tsv(output / "INVENTORY.tsv")}

    entries = read_tsv(source / "index/ENTRIES_TOME.tsv")
    entry_by_id = {r["eid"]: r for r in entries}
    if len(entry_by_id) != len(entries):
        raise SystemExit("Duplicate entry IDs require manual resolution before import.")
    units = read_jsonl(source / "index/LIBRARY_UNITS.jsonl")
    unit_by_id = {r["id"]: r for r in units}
    integration = read_jsonl(source / "index/STACKS_INTEGRATION.jsonl")
    library = {r["eid"]: r for r in read_tsv(source / "index/LIBRARY.tsv")}
    inventory, source_records, merge_candidates, paper_records = [], [], [], []
    source_files, parse_errors, associations, checks = [], [], [], {}
    row_by_id, checks_by_row = {}, collections.defaultdict(set)
    input_to_rows = collections.defaultdict(set)
    raw_to_rows = collections.defaultdict(set)
    label_to_rows = collections.defaultdict(set)

    def add_row(row_id, source_kind, source_id, kind, locators, raw_text,
                excluded=False, imported=None):
        row = dict.fromkeys(INV_COLUMNS, "")
        row.update(row_id=row_id, source=source_kind, source_id=source_id,
                   kind=kind, printed_label="not printed")
        if excluded:
            title = (imported or {}).get("title") or normalize(raw_text)[:180]
            row["reason"] = ("The source item " + source_id + " (" + title + ") is excluded by the "
                             "prompt's permanent E_IIID_17_MELLIN guardrail; no mathematical truth verdict is made.")
        if row_id in existing:
            for key in INV_COLUMNS:
                if key not in {"row_id", "source", "source_id", "kind"}:
                    row[key] = existing[row_id].get(key, "")
        inventory.append(row)
        row_by_id[row_id] = row
        record = {"row_id": row_id, "source_id": source_id, "source_kind": source_kind,
                  "locators": locators, "raw_text": raw_text, "raw_text_sha256": sha_bytes(raw_text.encode()),
                  "workflow_state": "excluded by scope" if excluded else "awaiting human-source and proof review",
                  "excluded_by_prompt": excluded, "imported_assertions": imported or {},
                  "import_operation": "source registration only; no mathematical check performed"}
        source_records.append(record)
        input_to_rows[source_id].add(row_id)
        if raw_text:
            raw_to_rows[normalize(raw_text)].add(row_id)
            for lab in LABEL.findall(raw_text):
                label_to_rows[lab].add(row_id)
        return record

    def add_check(check, locator, targets=()):
        if not isinstance(check, dict):
            check = {"recorded_assertion": check}
        fingerprint = digest(check)
        event_id = "INPUT:" + fingerprint[:20]
        if event_id not in checks:
            checks[event_id] = {"input_check_id": event_id, "event_sha256": fingerprint,
                                "source_locators": [], "source_row_ids": [],
                                "recorded_event": check,
                                "current_run_action": "imported historical record; not re-performed"}
        event = checks[event_id]
        if locator not in event["source_locators"]:
            event["source_locators"].append(locator)
        for target in targets:
            if target not in event["source_row_ids"]:
                event["source_row_ids"].append(target)
            checks_by_row[target].add(event_id)
        return event_id

    # Required index rows remain present even when a prior pass merged/dropped them.
    embedded_count = 0
    for index, entry in enumerate(entries, 2):
        eid, raw = entry["eid"], entry["text"]
        embedded = extract_embedded_record(raw)
        embedded_count += embedded is not None
        assertions = {"input_kind": entry["kind"], "input_source": entry["source"],
                      "input_volume": entry["volume"], "in_volume_inventory": entry["in_volume_inventory"],
                      "questions": entry["questions"], "statement_at": entry["statement_at"],
                      "proof_at": entry["proof_at"]}
        if embedded:
            assertions["decoded_statement"] = embedded.get("statement", "")
            assertions["decoded_source_status"] = embedded.get("present_status", embedded.get("fate", ""))
            assertions["decoded_human_source_leads"] = embedded.get("refs", [])
            assertions["decoded_current_lines"] = embedded.get("current_lines", embedded.get("lines", []))
            assertions["decoded_prior_review"] = embedded.get("current_review", {})
        record = add_row(eid, "index", eid, entry["kind"],
                         ["index/ENTRIES_TOME.tsv:" + str(index)], raw,
                         bool(EXCLUDED.search(eid + " " + entry["statement_at"])), assertions)
        if eid in library:
            record["results_library"] = library[eid]
        if eid in unit_by_id:
            unit = unit_by_id[eid]
            record["library_variant"] = {
                "title": unit.get("title", ""), "statement": unit.get("statement", ""),
                "statement_before_cleanup": unit.get("statement_before_cleanup", ""),
                "proof_sha256": sha_bytes(unit.get("proof", "").encode()),
                "proof_characters": len(unit.get("proof", "")), "clean": unit.get("clean", {}),
                "same_as": unit.get("same_as", ""), "dropped": unit.get("dropped", False),
                "source_model": unit.get("model", ""), "source_run": unit.get("run", ""),
                "source_date": unit.get("date", "")}
            for c_index, check in enumerate(unit.get("checks", []), 1):
                add_check(check, f"index/LIBRARY_UNITS.jsonl[id={eid}]/checks/{c_index}", [eid])
            if unit.get("same_as"):
                merge_candidates.append({"left_row": eid, "right_row": unit["same_as"],
                                         "basis": "historical library same_as", "certified_in_this_run": "no",
                                         "locator": "index/LIBRARY_UNITS.jsonl[id=" + eid + "]"})
        if embedded:
            # A source's 'completed' flag is preserved as an assertion, not a check by this run.
            for key in ("check_events", "checks", "events"):
                value = embedded.get(key, [])
                if isinstance(value, list):
                    for j, check in enumerate(value, 1):
                        add_check(check, f"index/ENTRIES_TOME.tsv:{index}/text/{key}/{j}", [eid])

    # An explicit eid supplies identity provenance, not acceptance of an integrated proof.
    integration_rows_added, integration_links = 0, 0
    for index, item in enumerate(integration, 1):
        eid = item.get("eid", "")
        linked = eid in entry_by_id
        row_id = eid if linked else "AG:" + item["id"]
        locator = "index/STACKS_INTEGRATION.jsonl:" + str(index)
        imported = {key: item.get(key) for key in ("id", "title", "origin", "action", "human_review", "literature",
                    "uses", "hypotheses_removed", "gap", "searched", "source", "tome", "assigned_by", "eid", "row_file") if key in item}
        imported.update(proof_sha256=sha_bytes(item.get("proof", "").encode()), proof_characters=len(item.get("proof", "")))
        if linked:
            integration_links += 1
            source_records.append({"row_id": row_id, "source_id": item["id"], "source_kind": "integration variant",
                                   "locators": [locator], "raw_text": item.get("statement", ""),
                                   "raw_text_sha256": sha_bytes(item.get("statement", "").encode()),
                                   "imported_assertions": imported,
                                   "relation_to_row": "explicit source eid; statement-scope comparison pending",
                                   "import_operation": "source registration only; no mathematical check performed"})
        else:
            integration_rows_added += 1
            kind = next((name for name in ("theorem", "proposition", "lemma", "corollary", "counterexample")
                         if "-" + name + "-" in item["id"]), "background" if item.get("action") == "background" else "statement")
            add_row(row_id, "index", item["id"], kind, [locator], item.get("statement", ""),
                    bool(EXCLUDED.search(json.dumps(item.get("source", [])))), imported)
        input_to_rows[item["id"]].add(row_id)
        if item.get("check"):
            add_check({"source_integration_check": item["check"], "source_id": item["id"]}, locator + "/check", [row_id])
        if not linked:
            mentioned = set()
            src = json.dumps(item.get("source", []), ensure_ascii=False)
            for candidate in re.findall(r"E:[A-Za-z0-9_:.@+/-]+", src):
                if candidate.rstrip(".") in entry_by_id:
                    mentioned.add(candidate.rstrip("."))
            for candidate in sorted(mentioned):
                merge_candidates.append({"left_row": row_id, "right_row": candidate,
                                         "basis": "entry identifier in integration source locator",
                                         "certified_in_this_run": "no", "locator": locator})

    idea_count = 0
    for path in sorted((source / "draft").rglob("IDEAS.tsv")):
        relative = path.relative_to(source).as_posix()
        for index, idea in enumerate(read_tsv(path), 2):
            idea_count += 1
            source_id = idea.get("id", str(index))
            row_id = "IDEA:" + source_id
            if row_id in row_by_id:
                row_id += ":" + digest(relative)[:10]
            text = idea.get("what_the_reader_learns", "")
            add_row(row_id, "idea", source_id, "idea", [relative + ":" + str(index)], text,
                    imported={"draft_record": idea, "scope_review": "Book I draft includes topics of both tomes; assignment pending"})

    # Crosswalks explicitly identify prior entries; they do not certify new scope.
    crosswalk = source / "volumes/VOL_III_D_SCHEMES/VOL_III_D_SCHEMES_papers_stage2/CROSSWALK.tsv"
    crosswalk_map = collections.defaultdict(set)
    if crosswalk.exists():
        for row in read_tsv(crosswalk):
            ids = [part.strip() for part in row.get("ledger_ids", "").split(";")]
            crosswalk_map[(row.get("paper", ""), row.get("paper_label", ""))].update(e for e in ids if e in entry_by_id)

    # Every theorem-like occurrence is catalogued, including superseded revisions.
    # Exact whole-file copies share one occurrence record with all source paths.
    files_by_hash = collections.defaultdict(list)
    excluded_paths = []
    for base in ("volumes", "ours"):
        for path in sorted((source / base).rglob("*.tex")):
            relative = path.relative_to(source).as_posix()
            data = path.read_bytes()
            hashed = sha_bytes(data)
            if EXCLUDED.search(relative):
                excluded_paths.append({"path": relative, "sha256": hashed, "bytes": len(data),
                                       "reason": "permanent E_IIID_17_MELLIN scope exclusion"})
                continue
            files_by_hash[hashed].append(path)

    paper_occurrences, paper_rows_added, paper_identity_links = 0, 0, 0
    for file_hash, aliases in sorted(files_by_hash.items(), key=lambda pair: str(pair[1][0])):
        # Prefer the active paper location over prepared/review/history copies.
        aliases.sort(key=lambda p: ("/workbench/" in p.as_posix(), "/research/" in p.as_posix(),
                                    p.name != "paper.tex", len(p.parts), p.as_posix()))
        path = aliases[0]
        relative = path.relative_to(source).as_posix()
        relative_aliases = [p.relative_to(source).as_posix() for p in aliases]
        text = path.read_text(encoding="utf-8", errors="replace")
        file_record = {"source_paths": relative_aliases, "sha256": file_hash,
                       "bytes": path.stat().st_size, "type": "own paper or work fragment",
                       "parse_mode": "unexpanded theorem-like TeX environments"}
        source_files.append(file_record)
        for occurrence in latex_statements(text):
            if "parse_error" in occurrence:
                parse_errors.append({"path": relative, **occurrence})
                continue
            paper_occurrences += 1
            label = occurrence["label"]
            locator = relative + ":" + str(occurrence["line_start"]) + "-" + str(occurrence["line_end"])
            paper_name = ""
            for alias in aliases:
                parts = alias.relative_to(source).parts
                if "papers" in parts:
                    ix = parts.index("papers")
                    if ix + 1 < len(parts):
                        paper_name = parts[ix + 1]
                        break
            explicit = crosswalk_map.get((paper_name, label), set())
            # Crosswalk identity is valid only for the current stage-2 /papers/ tree.
            active_paths = [s for s in relative_aliases if re.search(r"/VOL_III_D_SCHEMES_papers_stage2/papers/", s)]
            if not active_paths:
                explicit = set()
            if explicit:
                paper_identity_links += 1
                targets = sorted(explicit)
                row_id = targets[0]
                for target in targets:
                    source_records.append({"row_id": target, "source_id": label, "source_kind": "paper variant",
                                           "locators": [locator], "source_paths": relative_aliases,
                                           "raw_text": occurrence["raw_statement"], "raw_text_sha256": occurrence["statement_sha256"],
                                           "relation_to_row": "explicit stage-2 crosswalk; statement-scope comparison pending",
                                           "import_operation": "source registration only; no mathematical check performed"})
            else:
                paper_rows_added += 1
                suffix = label or occurrence["environment"] + "-line-" + str(occurrence["line_start"])
                row_id = "PAPER:" + file_hash[:12] + ":" + suffix
                if row_id in row_by_id:
                    row_id += ":line-" + str(occurrence["line_start"])
                targets = [row_id]
                candidates = sorted((raw_to_rows.get(normalize(occurrence["raw_statement"]), set()) |
                                     label_to_rows.get(label, set())) if label else raw_to_rows.get(normalize(occurrence["raw_statement"]), set()))
                for candidate in candidates:
                    merge_candidates.append({"left_row": row_id, "right_row": candidate,
                                             "basis": "matching source label or normalized raw statement; context unexpanded",
                                             "certified_in_this_run": "no", "locator": locator})
                add_row(row_id, "paper" if relative.startswith("ours/") else "volume", row_id,
                        occurrence["environment"], [locator], occurrence["raw_statement"],
                        imported={"title": occurrence["title"], "source_label": label,
                                  "source_paths": relative_aliases, "whole_file_sha256": file_hash,
                                  "classification": "current paper" if active_paths or relative.endswith("/src/paper.tex") else "historical version or work fragment",
                                  "automatic_merge_candidates": candidates})
            paper_records.append({"row_ids": targets, "source_paths": relative_aliases,
                                  "whole_file_sha256": file_hash, **occurrence,
                                  "relationship": "explicit input crosswalk" if explicit else "separate pending source statement"})
            for target in targets:
                if label:
                    input_to_rows[label].add(target)
                    input_to_rows["V3D:" + label].add(target)

    # All dated check ledgers are imported separately, preserving unsupported types.
    # This file is historical evidence, not the current CHECK_EVENTS.tsv.
    for path in sorted(source.rglob("CHECK_EVENTS.tsv")):
        if any(part in {"library", "latex_sources", "stacks", "field", "our_papers", "background"} for part in path.relative_to(source).parts):
            continue
        relative = path.relative_to(source).as_posix()
        for index, event in enumerate(read_tsv(path), 2):
            targets = set()
            for key in ("statement_id", "antecedent_id", "entry_id", "eid", "id"):
                identifier = event.get(key, "")
                targets.update(input_to_rows.get(identifier, set()))
            add_check(event, relative + ":" + str(index), sorted(targets))

    for row in inventory:
        event_ids = sorted(checks_by_row.get(row["row_id"], []))
        if not row["checks"]:
            row["checks"] = ("Imported historical event references in records/INPUT_CHECKS.tsv: " + "; ".join(event_ids)
                             if event_ids else "No historical event linked by exact identifier during import; manual reconciliation pending.")
    for record in source_records:
        record["historical_check_ids"] = sorted(checks_by_row.get(record["row_id"], []))

    # Record coverage and differences against the supplied, partly older manifest.
    manifest = read_tsv(source / "MANIFEST.tsv")
    manifest_paths = {row["path"] for row in manifest}
    manifest_missing, manifest_size_mismatches = [], []
    for row in manifest:
        path = source / row["path"]
        if not path.is_file():
            manifest_missing.append(row["path"])
        elif row.get("bytes", "").isdigit() and path.stat().st_size != int(row["bytes"]):
            manifest_size_mismatches.append({"path": row["path"], "declared_bytes": int(row["bytes"]), "actual_bytes": path.stat().st_size})
    actual_paths = {p.relative_to(source).as_posix() for p in source.rglob("*") if p.is_file()}
    normalization_groups = [sorted(rows) for rows in raw_to_rows.values() if len(rows) > 1]
    for group in normalization_groups:
        for other in group[1:]:
            merge_candidates.append({"left_row": other, "right_row": group[0],
                                     "basis": "identical whitespace-normalized imported text; context unexpanded",
                                     "certified_in_this_run": "no", "locator": "records/SOURCE_RECORDS.jsonl"})
    # Remove repeated candidate edges with identical evidence, without resolving them.
    merge_candidates = list({digest(row): row for row in merge_candidates}.values())

    counts = {
        "required_index_rows": len(entries), "unique_required_entry_ids": len(entry_by_id),
        "entry_kinds": dict(collections.Counter(e["kind"] for e in entries)),
        "entry_source_runs": dict(collections.Counter(e["source"] for e in entries)),
        "embedded_json_records": embedded_count, "library_units": len(units),
        "library_empty_proof_fields": sum(not r.get("proof") for r in units),
        "library_cleanup_actions": dict(collections.Counter(r.get("clean", {}).get("action", "not recorded") for r in units)),
        "integration_rows": len(integration), "integration_explicit_eid_links": integration_links,
        "integration_rows_added": integration_rows_added,
        "integration_origins": dict(collections.Counter(r.get("origin", "background") for r in integration)),
        "integration_actions": dict(collections.Counter(r.get("action", "not recorded") for r in integration)),
        "idea_rows": idea_count, "paper_unique_file_contents": len(files_by_hash),
        "paper_statement_occurrences": paper_occurrences, "paper_explicit_crosswalk_links": paper_identity_links,
        "paper_rows_added": paper_rows_added, "paper_parser_errors": len(parse_errors),
        "inventory_work_rows": len(inventory), "source_variant_records": len(source_records),
        "historical_event_records": len(checks), "historical_event_occurrences": sum(len(v["source_locators"]) for v in checks.values()),
        "unresolved_merge_candidates": len(merge_candidates), "normalized_text_groups": len(normalization_groups),
        "manifest_rows": len(manifest), "manifest_missing_paths": len(manifest_missing),
        "manifest_size_mismatches": len(manifest_size_mismatches), "actual_input_files": len(actual_paths),
        "files_not_in_manifest": len(actual_paths - manifest_paths), "excluded_paper_files": len(excluded_paths),
        "current_run_mathematical_checks": 0, "admitted_chapters": 0,
        "scope_notice": "Counts describe mechanical registration, not distinct theorems or completed mathematical work."
    }
    assert {r["source_id"] for r in inventory if r["source"] == "index"} >= set(entry_by_id)
    assert len({r["row_id"] for r in inventory}) == len(inventory)
    assert all(r["statement"] == "" for r in inventory if r["row_id"] not in existing)
    assert all(r["status"] == "" for r in inventory if r["row_id"] not in existing)
    write_tsv(output / "INVENTORY.tsv", INV_COLUMNS, inventory)
    write_jsonl(records_dir / "SOURCE_RECORDS.jsonl", map(reference_only, source_records))
    write_jsonl(records_dir / "PAPER_STATEMENTS.jsonl", map(reference_only, paper_records))
    write_jsonl(records_dir / "SOURCE_FILES.jsonl", source_files)
    write_tsv(records_dir / "MERGE_CANDIDATES.tsv", ["left_row", "right_row", "basis", "certified_in_this_run", "locator"], merge_candidates)
    check_rows = []
    for event in checks.values():
        raw = event["recorded_event"]
        check_rows.append({**event, "date": raw.get("date", ""), "who": raw.get("who", ""),
                           "type": raw.get("type", ""), "outcome": raw.get("outcome", raw.get("scope", "")),
                           "statement_id": raw.get("statement_id", raw.get("source_id", ""))})
    write_tsv(records_dir / "INPUT_CHECKS.tsv", ["input_check_id", "source_locators", "source_row_ids", "statement_id",
              "date", "who", "type", "outcome", "recorded_event", "event_sha256", "current_run_action"], check_rows)
    write_tsv(records_dir / "WORK_STATE.tsv", ["row_id", "workflow_state", "mathematical_status", "provenance_tier",
              "human_expert_review", "current_run_mathematical_check"],
              [{"row_id": r["row_id"], "workflow_state": "excluded by scope" if r["reason"].startswith("The source item") else "not yet admitted",
                "mathematical_status": r["status"], "provenance_tier": "", "human_expert_review": "none recorded for this run",
                "current_run_mathematical_check": "none performed by importer"} for r in inventory])
    (records_dir / "INPUT_CENSUS.json").write_text(json.dumps(counts, ensure_ascii=False, indent=2) + "\n")
    (records_dir / "INPUT_ANOMALIES.json").write_text(json.dumps({
        "excluded_paths": excluded_paths, "manifest_missing_paths": manifest_missing,
        "manifest_size_mismatches": manifest_size_mismatches, "unmanifested_paths": sorted(actual_paths - manifest_paths),
        "paper_parser_errors": parse_errors,
        "missing_advertised_paths": [p for p in ["index/AG_OPEN_RECORDS.md", "volumes/VOL_III_D_SCHEMES/VOL_III_D_SCHEMES_papers_stage2/INVENTORY.tsv"] if not (source/p).is_file()]
    }, ensure_ascii=False, indent=2) + "\n")
    paragraphs = [
        "# Tome A source census and inventory import\n",
        "This is a mechanical census by " + MODEL + ", SERIES_BOOK_I/TOME_I_A, 10 December 2026. "
        "It preserves every required index identifier and every supplied draft idea. It records source variants and historical checks. "
        "It certifies no proof and admits no chapter. Tome B was not opened.\n",
        "## What the row count means\n",
        "The inventory contains " + str(len(inventory)) + " work rows: " + str(len(entries)) + " required index rows, "
        + str(integration_rows_added) + " integration rows without a matching explicit entry identifier, " + str(idea_count)
        + " draft ideas, and " + str(paper_rows_added) + " paper/work-fragment statements without an explicit current crosswalk. "
        "These are coverage obligations, not a count of distinct results. Historical versions and duplicated labels remain candidates for reconciliation. "
        + str(integration_links) + " integration variants and " + str(paper_identity_links) + " paper statements are linked by explicit source identities; "
        "their scopes have not been adjudicated.\n",
        "## Deliberate incompleteness of mathematical fields\n",
        "The statement column is empty until a statement is actually printed; SOURCE_RECORDS.jsonl holds source locators, identities and hashes rather than copies of source prose. "
        "The status and credited_to fields are empty until mathematical and source review. Pending work is recorded in WORK_STATE.tsv, "
        "outside the allowed mathematical-status vocabulary. No item has been called open merely because it awaits work. "
        "The supplied tome_done.py must therefore report not complete. Empty fields must be filled from real text and real review, never from generic placeholders.\n",
        "## Earlier checks and duplication\n",
        "INPUT_CHECKS.tsv contains " + str(len(checks)) + " unique recorded events from "
        + str(counts["historical_event_occurrences"]) + " source occurrences. Original models, dates, types and scope remain in recorded_event. "
        "A historical check is not upgraded to a current check. Source types outside this run's six-event vocabulary remain historical data. "
        "Identical full-file contents have one extraction with all path aliases. Matching labels, normalized statements, source mentions and earlier same_as "
        "relations produce MERGE_CANDIDATES.tsv, and none is certified by this importer.\n",
        "## Source anomalies requiring attention\n",
        "The package includes the excluded E_IIID_17_MELLIN source. Its paper is omitted from extraction under the permanent guardrail; "
        "the manifest audit records it. The generic narrative's 942 integration rows is stale: the Tome A-specific count of 2,140 matches the input. "
        "The advertised AG_OPEN_RECORDS.md and stage-2 root INVENTORY.tsv are absent. Their absence is a packaging observation, not an open mathematical question. "
        "The draft's ideas cover the earlier unsplit Book I; their Tome A/Tome B subject assignment needs review, while every required idea row remains registered.\n",
        "## Counts\n",
        "```json\n" + json.dumps(counts, ensure_ascii=False, indent=2) + "\n```\n",
        "## Reproduction\n",
        "Run `python code/initialize_inventory.py /path/to/inputs/TOME_I_A /path/to/output/TOME_I_A`. "
        "The program refuses an existing inventory unless --refresh is given; refresh preserves existing decisions by row_id. "
        "TeX extraction does not expand macros, reconstruct theorem context, verify proofs or decide novelty. "
        "The source hashes, line locators, parse exceptions and explicit relationships make each registration inspectable.\n"
    ]
    (records_dir / "INVENTORY_CENSUS.md").write_text("\n".join(paragraphs), encoding="utf-8")
    print(json.dumps(counts, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
