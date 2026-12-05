#!/usr/bin/env python3
"""Build a provenance-preserving *initial* inventory, not a proof certificate.

Rerunning preserves judgments in INVENTORY_DECISIONS.jsonl, and applies explicit
row routes from ARCHITECTURE_ROW_ROUTES.tsv.  Neither exact text matching nor a
previous check is represented as an independent proof check in the current run.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import json
import re
from pathlib import Path

csv.field_size_limit(10**9)
RESULT_KINDS = {"theorem", "lemma", "proposition", "corollary", "counterexample", "construction", "computation"}
COLS = ["row_id", "source", "source_id", "kind", "statement", "place", "printed_label", "status", "checks", "credited_to", "reason",
        "source_recorded_status", "current_run_status", "source_location", "proof_location", "source_run", "source_labels",
        "library_number", "library_url", "library_survivor", "library_clean_action", "library_fault", "library_proposed_statement",
        "library_prior_statement", "library_clean_record",
        "integration_origin", "integration_action", "integration_survivor", "integration_proposed_statement", "integration_gap",
        "integration_hypotheses_removed", "integration_literature", "integration_search", "statement_difference",
        "source_sha256", "chapter_key", "routing_status", "routing_reason",
        "recovered_statement", "recovered_his_statement", "recovered_source_kind", "recovered_source_status",
        "recovered_reconstruction", "recovered_statement_location", "recovered_record_hash",
        "recovered_manuscript_locations", "recovered_related_eids", "recovery_status", "recovery_gate",
        "current_proposed_statement", "current_qualification_source", "current_qualification_status"]


def read_tsv(p):
    if not p.exists():
        return []
    with p.open(encoding="utf-8", newline="") as h:
        return list(csv.DictReader(h, delimiter="\t"))


def read_jsonl(p):
    if not p.exists():
        return []
    return [json.loads(s) for s in p.read_text(encoding="utf-8").splitlines() if s.strip()]


def compact(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha(x):
    if isinstance(x, str):
        x = x.encode("utf-8")
    return hashlib.sha256(x).hexdigest()


def no_comments(s):
    # Preserve line positions for locators. An escaped percent is a literal.
    return re.sub(r"(?<!\\)%[^\n]*", lambda m: " " * len(m[0]), s)


def normalized_statement(s):
    s = no_comments(s)
    s = re.sub(r"\\label\{[^}]*\}", "", s)
    s = re.sub(r"\\(?:begin|end)\{(?:theorem|proposition|lemma|corollary|counterexample|claim|construction|computation|maintheorem|mainthm)\*?\}", "", s)
    return re.sub(r"\s+", " ", s).strip()


def labels(s):
    return re.findall(r"\\label\{([^}]+)\}", s)


def line_loc(s, pos):
    return 1 + s.count("\n", 0, pos)


def statement_records(path, root):
    text = path.read_text(encoding="utf-8", errors="replace")
    clean = no_comments(text)
    env_map = {"maintheorem": "theorem", "mainthm": "theorem", "thm": "theorem", "prop": "proposition", "lem": "lemma", "cor": "corollary"}
    envs = set(RESULT_KINDS) | {"claim"} | set(env_map)
    for m in re.finditer(r"\\newtheorem\*?\{([^}]+)\}(?:\[[^]]*\])?\{([^}]+)\}", clean):
        env, title = m.groups()
        kind = title.lower().strip()
        if kind in RESULT_KINDS | {"claim"}:
            envs.add(env)
            env_map[env] = kind
    rx = re.compile(r"\\begin\{(" + "|".join(sorted(map(re.escape, envs), key=len, reverse=True)) + r")(\*?)\}")
    for m in rx.finditer(clean):
        env, star = m.groups()
        end = clean.find("\\end{" + env + star + "}", m.end())
        if end < 0:
            yield {"parse_error": "unclosed environment", "source_path": path.relative_to(root).as_posix(), "start_line": line_loc(text, m.start()), "env": env}
            continue
        end += len("\\end{" + env + star + "}")
        statement = text[m.start():end]
        labs = labels(statement)
        if not labs:
            prior = clean[max(0, m.start()-150):m.start()]
            prev = re.search(r"\\label\{([^}]+)\}\s*$", prior)
            if prev:
                labs = [prev[1]]
        yield {"source_path": path.relative_to(root).as_posix(), "start_line": line_loc(text,m.start()),
               "end_line": line_loc(text,end), "kind": env_map.get(env, env), "env": env,
               "labels": labs, "statement": statement, "statement_hash": sha(normalized_statement(statement)),
               "file_sha256": sha(path.read_bytes())}


def write_tsv(path, rows, columns):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, fieldnames=columns, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as h:
        for r in rows:
            h.write(compact(r) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    src, out = args.source.resolve(), args.out.resolve()
    rec = out / "records"
    rec.mkdir(parents=True, exist_ok=True)
    entries = read_tsv(src / "index/ENTRIES_TOME.tsv")
    library = {x["eid"]: x for x in read_tsv(src / "index/LIBRARY.tsv")}
    units = {x["id"]: x for x in read_jsonl(src / "index/LIBRARY_UNITS.jsonl")}
    integrations = collections.defaultdict(list)
    for x in read_jsonl(src / "index/STACKS_INTEGRATION.jsonl"):
        integrations[x["eid"]].append(x)
    vol = src / "volumes/VOL_III_B_CRYSTALS"
    old_inventory = {x["item_id"]: x for x in read_tsv(vol / "INVENTORY.tsv")}
    crosswalk = read_tsv(vol / "CROSSWALK.tsv")
    crosswalk_by_eid = collections.defaultdict(list)
    crosswalk_by_label = collections.defaultdict(list)
    for c in crosswalk:
        crosswalk_by_label[c["paper_label"]].append(c)
        for eid in re.findall(r"E:[^;\s]+", c.get("ledger_ids", "")):
            crosswalk_by_eid[eid].append(c)

    # Preserve event records once with all observed file/line provenance.
    event_registry = {}
    event_by_statement = collections.defaultdict(set)
    event_by_check_id = collections.defaultdict(set)
    for base in [src / "volumes", src / "draft"]:
        # Audit, bounded, independent and provisional tables have meaningful
        # suffixes. Preserve their actual fields and paths; inclusion does not
        # silently promote a proposed event to an accepted proof check.
        event_files = [f for f in base.rglob("*.tsv")
                       if "check_events" in f.name.lower() or "historical_checks" in f.name.lower()]
        for f in sorted(event_files):
            for lineno, event in enumerate(read_tsv(f), 2):
                canonical = {k: v for k,v in event.items() if k not in {"record", "evidence"}}
                key = "H-" + sha(compact(canonical))[:16]
                obj = event_registry.setdefault(key, {"history_event_id": key, "event": event, "locations": []})
                obj["locations"].append(f.relative_to(src).as_posix() + ":" + str(lineno))
                sid = event.get("statement_id", "")
                if sid:
                    event_by_statement[sid].add(key)
                for idcol in ["check_id", "event_id"]:
                    if event.get(idcol):
                        event_by_check_id[event[idcol]].add(key)
    for eid, unit in units.items():
        for number, ev in enumerate(unit.get("checks", []), 1):
            key = "H-" + sha(compact({"eid": eid, "event": ev}))[:16]
            event_registry[key] = {"history_event_id": key, "event": ev,
                                   "locations": ["index/LIBRARY_UNITS.jsonl#" + eid + "/checks/" + str(number)]}
            event_by_statement[eid].add(key)
        clean = unit.get("clean")
        if clean:
            key = "H-" + sha(compact({"eid": eid, "source_cleanup_judgment": clean}))[:16]
            event_registry[key] = {
                "history_event_id": key,
                "event": {"statement_id": eid, "source_batch": clean.get("name", ""),
                          "type_and_scope_as_recorded": clean,
                          "date": "Per-event cleanup date is not present in this object; batch dates are in the supplied prompt",
                          "who": "Per-event cleanup model and effort are not exposed in this object",
                          "current_run": "Source cleanup judgment preserved; not automatically accepted"},
                "locations": ["index/LIBRARY_UNITS.jsonl#" + eid + "/clean"]}
            event_by_statement[eid].add(key)
    for eid, ints in integrations.items():
        for ins in ints:
            key = "H-" + sha(compact({"eid": eid, "integration": ins.get("check")}))[:16]
            event_registry[key] = {"history_event_id": key,
                                   "event": {"statement_id": eid, "date": "2026-12-04/2026-12-05 (batch dates in supplied prompt)",
                                             "who": "STACKS_INTEGRATION; per-event model/effort not exposed by this object",
                                             "type_and_scope_as_recorded": ins.get("check", []), "human_review": ins.get("human_review", "not stated in object")},
                                   "locations": ["index/STACKS_INTEGRATION.jsonl#" + eid]}
            event_by_statement[eid].add(key)

    # Source-recovery events retain their actual 2026-11-27 dates and scope.
    # They are not events of this run, even if their source wording says "current".
    for recovered_event in (read_jsonl(rec / "INVENTORY_RECOVERED_CHECK_EVENTS.jsonl")
                            + read_jsonl(rec / "INVENTORY_CHAPTER01_AUDIT_JUDGMENTS.jsonl")):
        key = recovered_event["history_event_id"]
        if key in event_registry:
            prior = event_registry[key]
            prior["locations"] = sorted(set(prior["locations"] + recovered_event["locations"]))
        else:
            event_registry[key] = recovered_event
        for eid in recovered_event.get("statement_source_ids", []):
            event_by_statement[eid].add(key)

    rows = []
    by_eid = {}
    by_statement_hash = collections.defaultdict(list)
    by_source_label = collections.defaultdict(list)
    comparison_rows = []
    for number, e in enumerate(entries, 1):
        eid = e["eid"]
        u, lib, ints, vi = units.get(eid, {}), library.get(eid, {}), integrations.get(eid, []), old_inventory.get(eid, {})
        cl = u.get("clean", {}) or {}
        labs = labels(e["text"])
        events = set(event_by_statement.get(eid, set()))
        cws = crosswalk_by_eid[eid]
        for cw in cws:
            events.update(event_by_statement.get(cw["paper_label"], set()))
            for checkid in cw.get("check", "").split(" ; "):
                events.update(event_by_check_id.get(checkid.strip(), set()))
        # A bare label is ambiguous across papers: include only qualified matches;
        # leave unqualified label candidates to the occurrence table.
        source_status = vi.get("status") or ("result-kind entry; source proof is recorded" if e["kind"] in RESULT_KINDS else "claim or conjecture recorded by source")
        check_summary = {"historical_event_ids": sorted(events),
                         "historical_event_registry": "records/INVENTORY_CHECK_PROVENANCE.jsonl",
                         "volume_inventory_check_record": vi.get("check_events", ""),
                         "current_run": "inventory extraction only; no new mathematical check asserted"}
        ins_st = [x.get("statement", "") for x in ints if x.get("statement")]
        diffs = []
        original = normalized_statement(e["text"])
        if u.get("statement") and normalized_statement(u["statement"]) != original:
            diffs.append("library statement differs from index record")
        if ins_st and any(normalized_statement(x) != normalized_statement(u.get("statement", e["text"])) for x in ins_st):
            diffs.append("integration statement differs from library/index record")
        if cl.get("fault"):
            diffs.append("library fault note requires item-specific settlement")
        if u.get("same_as"):
            diffs.append("library merge proposal requires survivor scope check")
        r = {c: "" for c in COLS}
        r.update(row_id=f"TA-I{number:05d}", source="index", source_id=eid, kind=e["kind"], statement=e["text"],
                 place="Mathematical placement pending statement-specific routing", printed_label="not printed",
                 status="Current tome placement and re-derivation pending; source status preserved separately",
                 checks=compact(check_summary), credited_to="Attribution comparison pending; no current novelty claim",
                 reason=f"The statement recorded as {eid} has not yet been written and checked in this tome; this row retains its own original text and all matched prior judgments.",
                 source_recorded_status=source_status, current_run_status="awaiting item-specific writing/check",
                 source_location=e["statement_at"], proof_location=e["proof_at"], source_run=e["source"], source_labels=" ; ".join(labs),
                 library_number=lib.get("library_number", ""), library_url=lib.get("url", ""), library_survivor=lib.get("survivor", "") or u.get("same_as", ""),
                 library_clean_action=cl.get("action", ""), library_fault=cl.get("fault", ""), library_proposed_statement=u.get("statement", ""),
                 library_prior_statement=u.get("statement_before_cleanup", ""), library_clean_record=compact(cl) if cl else "",
                 integration_origin=" ; ".join(x.get("origin", "not stated") for x in ints),
                 integration_action=" ; ".join(x.get("action", "") for x in ints),
                 integration_survivor=" ; ".join(x.get("into", "") for x in ints if x.get("into")),
                 integration_proposed_statement="\n\n".join(ins_st), integration_gap=compact([x["gap"] for x in ints if x.get("gap")]),
                 integration_hypotheses_removed=compact([x["hypotheses_removed"] for x in ints if x.get("hypotheses_removed")]),
                 integration_literature=compact([x.get("literature", []) for x in ints]),
                 integration_search=compact([x.get("searched", "") for x in ints]), statement_difference=" ; ".join(diffs),
                 source_sha256=sha(e["text"]), chapter_key="unrouted", routing_status="pending", routing_reason="Source metadata alone does not determine the subject.")
        rows.append(r); by_eid[eid] = r
        by_statement_hash[sha(original)].append(r)
        for lab in labs:
            by_source_label[lab].append(r)
        if diffs:
            comparison_rows.append({"source_id": eid, "row_id": r["row_id"], "differences": " ; ".join(diffs),
                                    "source_status": source_status, "library_action": cl.get("action", ""), "library_fault": cl.get("fault", ""),
                                    "integration_origin": r["integration_origin"], "integration_action": r["integration_action"],
                                    "decision": "No choice of mathematical form made by the inventory builder."})

    # Occurrence coverage includes physical copies, but unchanged statements do not
    # become extra mathematical results.  Wrappers contain the same statements.
    selected = list((src / "volumes").rglob("*.tex")) + list((src / "ours").rglob("*.tex"))
    for draft in (src / "draft").iterdir():
        if (draft / "work/book").exists():
            selected += list((draft / "work/book").glob("*.tex"))
        elif (draft / "POST.tex").exists():
            selected.append(draft / "POST.tex")
    selected = sorted(set(selected), key=lambda f: ("/workbench/staging/" in str(f), "WITH_HIS_TEXT" in f.name, str(f)))
    occurrences = []
    parser_errors = []
    new_statement_n = 0
    for file in selected:
        for occ in statement_records(file, src):
            if occ.get("parse_error"):
                parser_errors.append(occ); continue
            hh = occ["statement_hash"]
            exact = by_statement_hash.get(hh, [])
            if exact:
                occ["inventory_rows"] = [x["row_id"] for x in exact]
                occ["index_eids"] = [x["source_id"] for x in exact if x["source"] == "index"]
                occ["relation"] = "identical statement after whitespace, comments, environment delimiters and labels only"
            else:
                label_candidates = []
                for lab in occ["labels"]:
                    label_candidates.extend(by_source_label.get(lab, []))
                    for cw in crosswalk_by_label.get(lab, []):
                        label_candidates.extend(by_eid[eid] for eid in re.findall(r"E:[^;\s]+", cw.get("ledger_ids", "")) if eid in by_eid)
                cands = sorted({x["source_id"] for x in label_candidates})
                # Only a new statement text is added, never declared a stronger
                # or corrected result by the extraction process.
                new_statement_n += 1
                sid = "S:" + occ["source_path"] + ":" + (occ["labels"][0] if occ["labels"] else "L" + str(occ["start_line"]))
                r = {c: "" for c in COLS}
                path = occ["source_path"]
                source_kind = "volume" if path.startswith("volumes/") else "paper"
                r.update(row_id=f"TA-S{new_statement_n:05d}", source=source_kind, source_id=sid, kind=occ["kind"], statement=occ["statement"],
                         place="Mathematical placement pending statement-specific routing", printed_label="not printed",
                         status="Current tome placement and re-derivation pending; source statement retained",
                         checks=compact({"current_run": "statement extraction only; no mathematical check asserted", "source_check_candidates": sorted(set().union(*(event_by_statement.get(lab,set()) for lab in occ["labels"]))) if occ["labels"] else []}),
                         credited_to="Attribution comparison pending; no current novelty claim",
                         reason=f"The distinct statement {sid} has no exact statement-text match among the preceding inventory rows. Label or crosswalk candidates are retained for semantic comparison: " + (" ; ".join(cands) or "no explicit label candidate located") + ".",
                         source_recorded_status="Statement printed in source; detailed earlier checks require source-specific matching",
                         current_run_status="awaiting item-specific comparison/writing/check", source_location=path + ":" + str(occ["start_line"]) + "-" + str(occ["end_line"]),
                         source_run=path.split("/")[1], source_labels=" ; ".join(occ["labels"]), source_sha256=hh,
                         chapter_key="unrouted", routing_status="pending", routing_reason="Source statement retained before semantic deduplication.")
                rows.append(r); by_statement_hash[hh].append(r)
                occ["inventory_rows"]=[r["row_id"]]; occ["index_eids"]=[]
                occ["label_candidates"]=cands
                occ["relation"]="distinct source statement retained for semantic comparison"
            occurrences.append(occ)

    # Every physical idea row receives a provenance row. Exact duplicate records
    # have a precise mechanical duplicate reason, not an invented status verdict.
    idea_seen = {}
    idea_n = 0
    for file in sorted((src / "draft").rglob("IDEAS.tsv"), key=lambda f:(len(f.parts), str(f))):
        for number, idea in enumerate(read_tsv(file), 2):
            idea_n += 1
            path = file.relative_to(src).as_posix()
            sid = "IDEA:" + path + ":" + str(number) + ":" + idea.get("id", "unnamed")
            key = sha(compact(idea))
            prior = idea_seen.get(key)
            statement = idea.get("what_the_reader_learns", "") or compact(idea)
            if idea.get("example_and_what_it_computes"):
                statement += "\nExample and computed content: " + idea["example_and_what_it_computes"]
            r = {c: "" for c in COLS}
            r.update(row_id=f"TA-D{idea_n:05d}", source="idea", source_id=sid, kind="claim", statement=statement,
                     place=idea.get("section", "Mathematical placement pending") + "; previous placement only", printed_label="not printed",
                     status="Idea placement pending; no mathematical status inferred from the record",
                     checks="Physical idea record read and indexed by script; this is not a mathematical check.",
                     credited_to="Grothendieck manuscript attribution requires the cited pages and current status comparison",
                     reason=(f"The idea {idea.get('id','unnamed')} at {path}:{number} is character-for-character identical in all input columns to {prior}; its mathematical placement remains joined to that occurrence." if prior else f"The idea {idea.get('id','unnamed')} at {path}:{number} records {statement[:240]}; its manuscript locators and mathematical status remain to be checked."),
                     source_recorded_status="Idea and example recorded in previous draft", current_run_status="exact duplicate occurrence" if prior else "awaiting manuscript and status check",
                     source_location=path + ":" + str(number), proof_location=idea.get("cotes_scans", ""), source_run=path.split("/")[1], source_labels=idea.get("id", ""),
                     source_sha256=key, chapter_key="unrouted", routing_status="previous section only", routing_reason=idea.get("cotes_scans", ""))
            rows.append(r)
            if not prior:
                idea_seen[key]=r["row_id"]

    # Individually extracted inline findings and subsequent source additions.
    # They use stable source IDs; they are not proofs or automatic dispositions.
    additional_rows = read_jsonl(rec / "INVENTORY_ADDITIONAL_ROWS.jsonl")
    current_additions = read_jsonl(rec / "INVENTORY_CURRENT_ADDITIONS.jsonl")
    inline_body_rows = read_jsonl(rec / "INVENTORY_CHAPTER01_BODY_ROWS.jsonl")
    existing_ids = {r["source_id"] for r in rows}
    for extra in additional_rows + current_additions + inline_body_rows:
        if extra["source_id"] in existing_ids:
            raise ValueError("Duplicate additional source ID: " + extra["source_id"])
        r={c:"" for c in COLS}
        r.update(extra)
        rows.append(r)
        existing_ids.add(r["source_id"])

    routes = {x["eid"]:x for x in read_tsv(rec / "ARCHITECTURE_ROW_ROUTES.tsv")}
    for r in rows:
        if r["source_id"] in routes:
            route=routes[r["source_id"]]
            r["chapter_key"]=route.get("chapter_key", "")
            r["place"]=" / ".join(x for x in [route.get("chapter_title", ""),route.get("section_key", "")] if x)
            r["routing_status"]=route.get("routing_status", "provisional")
            r["routing_reason"]=route.get("rationale", "")

    # Malformed original excerpts remain unchanged in `statement`.  The unique
    # same-ID later final-dossier statement is visible in the adjoining recovery
    # columns.  Stable-ID recovery is not equality of two dated source versions.
    recoveries = read_jsonl(rec / "INVENTORY_RECOVERY_UPDATES.jsonl")
    recovery_map = {d["source_id"]: d for d in recoveries}
    for r in rows:
        recovery = recovery_map.get(r["source_id"])
        if not recovery:
            continue
        for key, value in recovery["set"].items():
            if key not in COLS:
                raise ValueError(f"Unknown recovery field {key}")
            r[key] = value
        r["status"] = recovery["status"]
        r["current_run_status"] = recovery["status"]
        r["reason"] = (f"The index excerpt for {r['source_id']} is truncated JSON transport text, not the mathematical statement. "
                       "The corresponding part of the final dossier dated 2026-11-27 07:07Z has exactly one record with the same stable ID; "
                       "its complete statement matches the consolidated final copy and is supplied in recovered_statement. "
                       "The 05:21Z checkpoint wording was not retrieved. The final source kind, manuscript scope, and prior checks are preserved separately; "
                       "neither a mathematical truth judgment nor a new proof check follows from this identity recovery.")
        r["statement_difference"] = " ; ".join(x for x in [r["statement_difference"], "Truncated original index excerpt; separate same-ID later final-dossier form recovered"] if x)
    for correction in read_jsonl(rec / "INVENTORY_ROUTE_CORRECTIONS.jsonl"):
        target = next((r for r in rows if r["source_id"] == correction["source_id"]), None)
        if target is None:
            raise ValueError("Route correction has no target: " + correction["source_id"])
        for key, value in correction["set"].items():
            if key not in COLS:
                raise ValueError(f"Unknown route-correction field {key}")
            target[key] = value
    qualifications = read_jsonl(rec / "INVENTORY_CURRENT_QUALIFICATIONS.jsonl")
    for qualification in qualifications:
        target = next((r for r in rows if r["source_id"] == qualification["source_id"]), None)
        if target is None:
            raise ValueError("Qualification has no inventory target: " + qualification["source_id"])
        for key, value in qualification["set"].items():
            if key not in COLS:
                raise ValueError(f"Unknown qualification field {key}")
            target[key] = value
    # Chapter 1 reconciliation changes documentary placement and exposes complete
    # statement-only forms. It never gives a new mathematical proof verdict.
    decisions = (read_jsonl(rec / "INVENTORY_CARTIER_ACCEPTED_DECISIONS.jsonl")
                 + read_jsonl(rec / "INVENTORY_CHAPTER01_RECONCILIATION_UPDATES.jsonl")
                 + read_jsonl(rec / "INVENTORY_CHAPTER01_ROUTE_CORRECTIONS.jsonl")
                 + read_jsonl(rec / "INVENTORY_CHAPTER01_ACCEPTED_DECISIONS.jsonl")
                 + read_jsonl(rec / "INVENTORY_DECISIONS.jsonl"))
    decision_map = collections.defaultdict(list)
    for decision in decisions:
        decision_map[decision.get("source_id", decision.get("row_id"))].append(decision)
    for r in rows:
        for decision in decision_map.get(r["source_id"], []) + decision_map.get(r["row_id"], []):
            for key, value in decision.get("set", {}).items():
                if key not in COLS:
                    raise ValueError(f"Unknown decision field {key}")
                r[key]=value

    write_tsv(out/"INVENTORY.tsv", rows, COLS)
    write_jsonl(rec/"INVENTORY_CHECK_PROVENANCE.jsonl", sorted(event_registry.values(),key=lambda x:x["history_event_id"]))
    write_jsonl(rec/"INVENTORY_STATEMENT_OCCURRENCES.jsonl", occurrences)
    write_tsv(rec/"INVENTORY_COMPARISONS.tsv", comparison_rows, ["source_id","row_id","differences","source_status","library_action","library_fault","integration_origin","integration_action","decision"])
    write_jsonl(rec/"INVENTORY_PARSE_ERRORS.jsonl", parser_errors)
    counts={"index_rows":len(entries),"index_kinds":dict(collections.Counter(e["kind"] for e in entries)),
            "library_units":len(units),"integration_entries":sum(map(len,integrations.values())),
            "integration_origins":dict(collections.Counter(i.get("origin","merge without origin") for ins in integrations.values() for i in ins)),
            "physical_statement_occurrences":len(occurrences),"additional_distinct_statement_rows":new_statement_n,
            "physical_idea_rows":idea_n,"distinct_exact_idea_records":len(idea_seen),
            "additional_inline_finding_rows":len(additional_rows),
            "new_current_correction_or_result_rows":len(current_additions),
            "additional_chapter01_inline_assertion_groups":len(inline_body_rows),
            "inventory_rows":len(rows),"preserved_historical_event_objects":len(event_registry),
            "source_files_with_statement_occurrences":len({x["source_path"] for x in occurrences}),
            "statement_comparison_rows":len(comparison_rows),"parser_errors":len(parser_errors),
            "current_status_counts":dict(collections.Counter(x["current_run_status"] for x in rows)),
            "judgments_applied":len(decisions),
            "same_id_later_source_statements_recovered":len(recoveries),
            "important_limit":"The builder's extraction and source recovery give coverage, identity evidence and competing forms, not mathematical verification or semantic deduplication. Any mathematical dispositions must come from explicit separately recorded decisions."}
    (rec/"SOURCE_COUNTS.json").write_text(json.dumps(counts,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(counts,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
