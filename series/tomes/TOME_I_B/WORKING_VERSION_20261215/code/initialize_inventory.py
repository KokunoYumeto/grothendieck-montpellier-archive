#!/usr/bin/env python3
"""Build a conservative, reproducible inventory from the supplied Tome B package.

This program establishes coverage and source relationships, never mathematical
truth. Empty printed statements/statuses are intentional until the corresponding
text has been admitted. Earlier check events retain their original wording and
are segregated from checks performed by the present run.
"""
from __future__ import annotations

import argparse
import collections
import csv
import datetime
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
         "modulecriterion", "thm"}
EXCLUDED = re.compile(r"(?!)")  # No inherited Tome A exclusion applies to Tome B.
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
    """Keep identity metadata and hashes; source prose lives in the external cache.

    Unknown imported fields receive a digest and type, not a verbatim body.
    Historical check payloads are preserved separately by explicit user request.
    """
    direct = {
        "row_id", "row_ids", "source_id", "source_kind", "locators", "source_paths",
        "raw_text_sha256", "whole_file_sha256", "statement_sha256", "environment",
        "label", "other_labels", "line_start", "line_end", "relationship",
        "relation_to_row", "workflow_state", "excluded_by_prompt", "import_operation",
        "historical_check_ids", "classification", "automatic_merge_candidates",
        "input_kind", "input_source", "input_volume", "in_volume_inventory", "questions",
        "statement_at", "proof_at", "decoded_source_status", "id", "origin", "action",
        "tome", "assigned_by", "eid", "row_file", "proof_sha256", "proof_characters",
        "source_model", "source_run", "source_date", "same_as", "dropped",
        "library_number", "url", "survivor", "as_tag", "parse_error", "source_label"
    }
    containers = {"imported_assertions", "results_library", "library_variant", "clean"}
    if isinstance(value, dict):
        result, omitted = {}, {}
        for key, item in value.items():
            if key in direct:
                result[key] = item
            elif key in containers:
                result[key] = reference_only(item)
            else:
                omitted[key] = {"sha256_json": digest(item), "type": type(item).__name__,
                                "characters_if_string": len(item) if isinstance(item,str) else None}
        if omitted:
            result["source_fields_omitted"] = omitted
        return result
    if isinstance(value,list): return [reference_only(x) for x in value]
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
    declared = set(re.findall(r"\\newtheorem\*?\{([A-Za-z]+)\}", text))
    recognized = KINDS | declared
    starts = list(ENV_START.finditer(text))
    for start in starts:
        env = start.group(1)
        if env not in recognized:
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
    parser.add_argument("--cache", type=pathlib.Path, required=True, help="External B-only raw registration cache")
    args = parser.parse_args()
    registered_at = datetime.datetime.now(datetime.timezone.utc).isoformat()
    source, output = args.source.resolve(), args.output.resolve()
    if (source / "KEY.txt").read_text().strip() != "TOME_I_B":
        raise SystemExit("This importer is scoped to the supplied TOME_I_B package.")
    cache = args.cache.resolve()
    assert cache.name == "input_registration_cache_B", "Never overwrite the A cache."
    assert not cache.is_relative_to(output), "Raw source bodies must remain outside the deliverable tree."
    assert not cache.exists(), "Refusing to overwrite an existing source cache."
    cache.mkdir(parents=True)
    output.mkdir(parents=True, exist_ok=True)
    records_dir = output / "records"
    records_dir.mkdir(exist_ok=True)
    existing = {}
    if (output / "INVENTORY.tsv").exists():
        if not args.refresh:
            raise SystemExit("INVENTORY.tsv exists; pass --refresh to preserve its decisions and refresh source records.")
        existing = {r["row_id"]: r for r in read_tsv(output / "INVENTORY.tsv")}

    entries = read_tsv(source / "index/ENTRIES_TOME.tsv")
    assert len(entries) == 5942, "Required index count changed; inspect before proceeding."
    entry_by_id = {r["eid"]: r for r in entries}
    if len(entry_by_id) != len(entries):
        raise SystemExit("Duplicate entry IDs require manual resolution before import.")
    units = read_jsonl(source / "index/LIBRARY_UNITS.jsonl")
    unit_by_id = {r["id"]: r for r in units}
    integration = read_jsonl(source / "index/STACKS_INTEGRATION.jsonl")
    library = {r["eid"]: r for r in read_tsv(source / "index/LIBRARY.tsv")}
    inventory, source_records, merge_candidates, paper_records = [], [], [], []
    source_files, parse_errors, associations, checks = [], [], [], {}
    check_occurrences, check_file_register, crosswalk_rows = [], [], []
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
        check_occurrences.append({"occurrence_id":"INPUT_OCC:"+digest([locator,check])[:20],"input_check_id":event_id,"locator":locator,"recorded_event_sha256":fingerprint,"source_row_ids":sorted(targets)})
        return event_id

    # Required index rows remain present even when a prior pass merged/dropped them.
    embedded_count = 0
    embedded_unparsed = []
    for index, entry in enumerate(entries, 2):
        eid, raw = entry["eid"], entry["text"]
        embedded = extract_embedded_record(raw)
        embedded_count += embedded is not None
        if raw.lstrip().startswith('{') and embedded is None:
            embedded_unparsed.append({'row_id':eid,'locator':'index/ENTRIES_TOME.tsv:'+str(index),
                'raw_text_sha256':sha_bytes(raw.encode()),'characters':len(raw),
                'status':'embedded source record not decodable as a complete JSON object; no suffix reconstructed'})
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
            bundle = {key:item[key] for key in ("check","check_by","check_date") if key in item}
            bundle["source_id"] = item["id"]
            add_check(bundle, locator + "/check_fields", [row_id])
        for h_index, prior_check in enumerate(item.get("check_history",[]),1):
            add_check(prior_check,locator+"/check_history/"+str(h_index),[row_id])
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

    # All supplied B crosswalks are preserved as candidate relations. A label alone
    # does not determine a version; dependency/successor rows are not identities.
    crosswalk_map = collections.defaultdict(set)
    for crosswalk in sorted(source.rglob("CROSSWALK*.tsv")):
        relative = crosswalk.relative_to(source).as_posix()
        for line,row in enumerate(read_tsv(crosswalk),2):
            crosswalk_rows.append({"locator":relative+":"+str(line),"file_sha256":sha_bytes(crosswalk.read_bytes()),
                "record_sha256":digest(row),"paper":row.get("paper",""),"paper_label":row.get("paper_label",""),
                "statement_id":row.get("statement_id",""),"tag":row.get("tag",""),
                "ledger_ids":row.get("ledger_ids",""),"current_run_ledger_ids":row.get("current_run_ledger_ids",""),
                "related_ledger_ids":row.get("related_ledger_ids",""),"source_file_sha256":row.get("source_file_sha256",""),
                "statement_sha256":row.get("statement_sha256",""),
                "relation_status":"inherited relation; exact version and scope comparison pending",
                "raw_record":row})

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
            active_paths = [s for s in relative_aliases if "/PAPERS/" in s or "/papers/" in s]
            explicit = set()  # B crosswalks remain unadjudicated candidate relations.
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
                    input_to_rows["V3C:" + label].add(target)
                    input_to_rows["V3B2:" + label].add(target)

    # All dated check ledgers are imported separately, preserving unsupported types.
    # This file is historical evidence, not the current CHECK_EVENTS.tsv.
    for path in sorted(source.rglob("*.tsv")):
        if not re.search(r"check.*events|statement_checks|check_scope", path.name, re.I):
            continue
        if any(part in {"library", "latex_sources", "stacks", "field", "our_papers", "background"} for part in path.relative_to(source).parts):
            continue
        relative = path.relative_to(source).as_posix()
        event_rows = read_tsv(path)
        check_file_register.append({"path":relative,"sha256":sha_bytes(path.read_bytes()),"rows":len(event_rows),"columns":list(event_rows[0]) if event_rows else path.read_text().splitlines()[0].split("\t")})
        for index, event in enumerate(event_rows, 2):
            targets = set()
            for key in ("statement_id", "antecedent_id", "entry_id", "eid", "id", "printed_label", "subject_id", "tag", "main_statement_label", "statement_label", "claim_label", "target"):
                identifier = event.get(key, "")
                choices = input_to_rows.get(identifier, set())
                if len(choices) == 1:
                    targets.update(choices)
                elif choices:
                    associations.append({"event_locator":relative+":"+str(index),"source_field":key,"identifier":identifier,"candidate_rows":sorted(choices),"status":"ambiguous historical target; no automatic event-to-row assignment"})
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
    write_jsonl(cache / "SOURCE_RECORDS.jsonl", source_records)
    write_jsonl(cache / "PAPER_STATEMENTS.jsonl", paper_records)
    write_jsonl(cache / "CROSSWALK_RECORDS.jsonl", crosswalk_rows)
    write_tsv(output / "INVENTORY.tsv", INV_COLUMNS, inventory)
    write_jsonl(records_dir / "SOURCE_RECORDS.jsonl", map(reference_only, source_records))
    write_jsonl(records_dir / "PAPER_STATEMENTS.jsonl", map(reference_only, paper_records))
    write_jsonl(records_dir / "SOURCE_FILES.jsonl", source_files)
    write_tsv(records_dir / "MERGE_CANDIDATES.tsv", ["left_row", "right_row", "basis", "certified_in_this_run", "locator"], merge_candidates)
    check_rows = []
    for event in checks.values():
        raw = event["recorded_event"]
        def original_first(keys):
            return next((raw[k] for k in keys if raw.get(k) not in ('',None)), '')
        clocks=('date','date_utc','recorded_at_utc','recorded_utc','timestamp_utc','observed_utc','time_utc','completed_utc','check_date')
        actors=('who','actor','worker','reader','checker','reviewer','agent','check_by')
        modes=('effort','mode','model_mode','model','actual_runtime_actor','printed_model_convention')
        types=('type','kind','check_type','check_kind','event','action','stage')
        check_rows.append({**event, "date":original_first(clocks), "who":original_first(actors),
                           "type":original_first(types), "outcome":original_first(('outcome','result','verdict','status','scope')),
                           "statement_id":original_first(('statement_id','subject_id','tag','printed_label','main_statement_label','statement_label','target','source_id')),
                           "original_actor_fields":{k:raw[k] for k in actors if k in raw},
                           "original_effort_and_model_fields":{k:raw[k] for k in modes if k in raw},
                           "original_clock_fields":{k:raw[k] for k in clocks if k in raw},
                           "original_type_fields":{k:raw[k] for k in types if k in raw},
                           "display_column_rule":"first nonempty existing field; exact values retained, no model/effort/date inferred"})
    write_tsv(records_dir / "INPUT_CHECKS.tsv", ["input_check_id", "source_locators", "source_row_ids", "statement_id",
              "date", "who", "type", "outcome", "recorded_event", "event_sha256", "current_run_action",
              "original_actor_fields", "original_effort_and_model_fields", "original_clock_fields", "original_type_fields", "display_column_rule"], check_rows)
    write_tsv(records_dir / "WORK_STATE.tsv", ["row_id", "workflow_state", "mathematical_status", "provenance_tier",
              "human_expert_review", "current_run_mathematical_check"],
              [{"row_id": r["row_id"], "workflow_state": "excluded by scope" if r["reason"].startswith("The source item") else "not yet admitted",
                "mathematical_status": r["status"], "provenance_tier": "", "human_expert_review": "none recorded for this run",
                "current_run_mathematical_check": "none performed by importer"} for r in inventory])
    write_jsonl(records_dir/"CHECK_SOURCE_FILES.jsonl",check_file_register)
    write_jsonl(records_dir/"HISTORICAL_TARGET_CANDIDATES.jsonl",associations)
    write_jsonl(records_dir/"INPUT_CHECK_OCCURRENCES.jsonl",check_occurrences)
    write_jsonl(records_dir/"INPUT_CROSSWALKS.jsonl",[{k:v for k,v in x.items() if k!="raw_record"} for x in crosswalk_rows])
    counts.update(registered_at=registered_at, raw_cache=str(cache), check_source_files=len(check_file_register), historical_target_ambiguities=len(associations), input_crosswalk_rows=len(crosswalk_rows), unparsed_embedded_json=len(embedded_unparsed), historical_payload_distinctness="Payload hashes group identical data; original occurrences remain separate, not asserted to be one logical check.")
    (records_dir / "INPUT_CENSUS.json").write_text(json.dumps(counts, ensure_ascii=False, indent=2) + "\n")
    (records_dir / "INPUT_ANOMALIES.json").write_text(json.dumps({
        "excluded_paths": excluded_paths, "manifest_missing_paths": manifest_missing,
        "manifest_size_mismatches": manifest_size_mismatches, "unmanifested_paths": sorted(actual_paths - manifest_paths),
        "paper_parser_errors": parse_errors,
        "unparsed_embedded_json": embedded_unparsed,
        "missing_advertised_paths": [p for p in ["index/AG_OPEN_RECORDS.md", "next_stage/PROMPT_02f_VOL_III_B2_GROUPS_AND_LATTICES_papers_continuation_from_cp08.md"] if not (source/p).is_file()]
    }, ensure_ascii=False, indent=2) + "\n")
    paragraphs = [
        "# Tome B source census and inventory import\n",
        "Mechanical source registration by " + MODEL + "; TOME_I_B. Actual UTC: " + registered_at + ". "
        "No mathematical verdict, human-source tier, printed statement or chapter is admitted by this operation. "
        "The Tome A files and raw cache are untouched. No Tome A Mellin exclusion is transferred here.\n",
        "All required index identifiers remain rows. Explicit integration eids retain identity links, with scope comparison pending. "
        "All draft IDEAS rows remain obligations; the unsplit draft's subject placement is still pending. "
        "Every complete theorem-like environment from volumes/ and ours/ is registered, with exact whole-file aliases. "
        "The supplied crosswalks are recorded separately: no version merge is made on a label, dependency or succession relation alone.\n",
        "Original historical event dictionaries remain in INPUT_CHECKS.tsv. INPUT_CHECK_OCCURRENCES.jsonl retains each original locator; "
        "identical payloads are not asserted to be one logical check. Nonstandard actor, effort, clock and result fields stay in recorded_event. "
        "Ambiguous label-to-version associations are listed without assigning their checks to every candidate. "
        "Integration check_by/check_date/check_history are preserved. No historical event is promoted into a check performed now.\n",
        "Source bodies are confined to the external B-only cache. The deliverable SOURCE_RECORDS and PAPER_STATEMENTS files contain "
        "identities, locators, source hashes and selected nonmathematical metadata; omitted imported fields retain hashes. "
        "Blank mathematical and printing fields are intentional pending work, not an assertion that a mathematical question is open.\n",
        "## Counts\n\n```json\n" + json.dumps(counts,ensure_ascii=False,indent=2) + "\n```\n",
        "## Reproduction\n\nRun `python code/initialize_inventory.py /path/to/TOME_I_B /path/to/output/TOME_I_B "
        "--cache /path/to/work/input_registration_cache_B`. The cache must be outside the deliverable tree and must not exist. "
        "The code extracts unexpanded TeX; context, macros, scope, mathematical correctness and human provenance still require actual review.\n"
    ]
    (records_dir / "INVENTORY_CENSUS.md").write_text("\n".join(paragraphs), encoding="utf-8")
    print(json.dumps(counts, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
