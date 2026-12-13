#!/usr/bin/env python3
"""Consolidate source occurrences without promoting their inherited verdicts.

This program makes an initial inventory, not a finished-tome certificate. It
preserves source identifiers and source records verbatim. Explicit source
associations and claimed merges are recorded as associations and claims; they
do not establish mathematical identity. Subsequent admitted inventory rows are
preserved when the program is rerun.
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
COLS = ["row_id", "source", "source_id", "kind", "statement", "place",
        "printed_label", "status", "checks", "credited_to", "reason"]
FORMAL = {"theorem", "proposition", "lemma", "corollary", "claim", "definition",
          "example", "remark", "counterexample", "construction", "computation",
          "maintheorem", "mainthm", "thm", "prop", "lem", "cor", "conjecture"}


def read_tsv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def read_jsonl(path):
    return [json.loads(s) for s in path.read_text(encoding="utf-8").splitlines() if s.strip()]


def write_tsv(path, rows, columns):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns, delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def sha256_text(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def explicit_eids(value, eids):
    """Find complete existing identifiers by literal delimiters, not fuzzy text."""
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    found = []
    for candidate in re.findall(r"E:[A-Za-z0-9_:+.\-/]+", text):
        candidate = candidate.rstrip(".,;:")
        if candidate in eids and candidate not in found:
            found.append(candidate)
    return found


def formal_statements(path):
    """Read formal environment boundaries; no proof is interpreted or checked."""
    raw = path.read_text(encoding="utf-8", errors="replace")
    environments = FORMAL | set(re.findall(r"\\newtheorem\*?\{([^}]+)\}", raw))
    # Preserve line offsets while masking TeX comments only for boundary finding.
    masked = re.sub(r"(?<!\\)%[^\n]*", lambda m: " " * len(m.group()), raw)
    begins = re.finditer(r"\\begin\{([^}]+)\}", masked)
    out = []
    for match in begins:
        env = match.group(1)
        if env.rstrip("*") not in environments:
            continue
        end = masked.find("\\end{" + env + "}", match.end())
        if end < 0:
            continue
        end += len("\\end{" + env + "}")
        body = raw[match.start():end]
        labels = re.findall(r"\\label\{([^}]+)\}", body)
        label = labels[0] if labels else ""
        title_m = re.match(r"\s*\[([^\]]*)\]", raw[match.end():])
        line = raw[:match.start()].count("\n") + 1
        out.append({"environment": env, "label": label, "all_labels": labels,
                    "title": title_m.group(1) if title_m else "",
                    "line": line, "end_line": raw[:end].count("\n") + 1,
                    "statement_tex": body, "statement_sha256": sha256_text(body)})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", type=pathlib.Path, required=True)
    ap.add_argument("--output", type=pathlib.Path, required=True)
    args = ap.parse_args()
    src, out = args.source.resolve(), args.output.resolve()
    rec = out / "records"
    rec.mkdir(parents=True, exist_ok=True)
    entries = read_tsv(src / "index/ENTRIES_TOME.tsv")
    units = read_jsonl(src / "index/LIBRARY_UNITS.jsonl")
    library = read_tsv(src / "index/LIBRARY.tsv")
    integrated = read_jsonl(src / "index/STACKS_INTEGRATION.jsonl")
    eids = {r["eid"] for r in entries}
    inv, by_source, sources, links = [], {}, [], []
    occurrence_map = collections.defaultdict(list)
    candidate_sources = collections.defaultdict(list)
    inherited_check_counts = collections.Counter()
    counters = collections.Counter()

    def row(source_id, source, kind, candidate="", origin=""):
        if source_id in by_source:
            return by_source[source_id]
        prefix = {"index": "I", "volume": "V", "paper": "P", "idea": "D"}.get(source, "S")
        counters[prefix] += 1
        r = {"row_id": f"IV-{prefix}-{counters[prefix]:05d}", "source": source,
             "source_id": source_id, "kind": kind, "statement": candidate,
             "place": "Awaiting mathematical placement", "printed_label": "not printed",
             "status": "undecided", "checks": "No new mathematical check recorded for " + source_id,
             "credited_to": "Attribution awaiting source inspection for " + source_id,
             "reason": "Source occurrence " + source_id + " awaits statement comparison, provenance, and admission."}
        inv.append(r)
        by_source[source_id] = r
        if candidate:
            candidate_sources[r["row_id"]].append(origin)
        return r

    def record(uid, typ, path, line, original, inventory_row=None):
        is_table_record = path.endswith(".tsv")
        r = {"source_uid": uid, "source_type": typ, "source_path": path,
             "source_line": None if is_table_record else line,
             "source_record_number": line if is_table_record else None,
             "source_locator": path + (f" record {line} (header is record 1)" if is_table_record else f":{line}"),
             "inventory_row_id": inventory_row["row_id"] if inventory_row else "",
             "source_record": original, "current_run_mathematical_verdict": "not assigned"}
        sources.append(r)
        if inventory_row:
            occurrence_map[inventory_row["row_id"]].append(uid)
        return r

    def link(start, end, relation, evidence, scope):
        links.append({"from": start, "to": end, "relation": relation,
                      "evidence": evidence, "scope": scope,
                      "current_run_identity_verdict": "not assigned"})

    for n, r in enumerate(entries, 2):
        ir = row(r["eid"], "index", r["kind"])
        record("entries:" + r["eid"], "index_entry", "index/ENTRIES_TOME.tsv", n, r, ir)

    for n, r in enumerate(units, 1):
        ir = row(r["id"], "index", r.get("kind", "source statement"))
        uid = "library_unit:" + r["id"]
        record(uid, "library_unit", "index/LIBRARY_UNITS.jsonl", n, r, ir)
        if r.get("statement"):
            ir["statement"] = r["statement"]
            candidate_sources[ir["row_id"]].append(uid)
        inherited_check_counts[ir["row_id"]] += len(r.get("checks") or [])
        if r.get("same_as"):
            link(r["id"], r["same_as"], "inherited_same_as_claim",
                 f"index/LIBRARY_UNITS.jsonl:{n}:same_as",
                 "The source explicitly asserts this merge. This run has not verified mathematical identity.")
        for assoc in r.get("links") or []:
            if isinstance(assoc, dict) and assoc.get("to"):
                link(r["id"], assoc["to"], "inherited_" + str(assoc.get("kind", "association")),
                     f"index/LIBRARY_UNITS.jsonl:{n}:links", "Original relation retained; no new verdict.")

    for n, r in enumerate(library, 2):
        ir = by_source.get(r["eid"])
        record("library_link:" + r["eid"], "library_number", "index/LIBRARY.tsv", n, r, ir)
        if r.get("survivor"):
            link(r["eid"], r["survivor"], "inherited_library_survivor",
                 f"index/LIBRARY.tsv record {n}, survivor", "Numbering table's explicit survivor; not a new equivalence proof.")

    stack_added = stack_joined = 0
    for n, r in enumerate(integrated, 1):
        uid = "integration:" + r["id"]
        if r.get("eid") in by_source:
            ir = by_source[r["eid"]]
            stack_joined += 1
            link(uid, r["eid"], "explicit_eid", f"index/STACKS_INTEGRATION.jsonl:{n}:eid",
                 "An explicit input identifier associates this occurrence with the index row; variants remain visible.")
        else:
            ir = row("AG:" + r["id"], "index", "background record" if r.get("action") == "background" else "integrated statement")
            stack_added += 1
        record(uid, "integration_row", "index/STACKS_INTEGRATION.jsonl", n, r, ir)
        if r.get("statement"):
            candidate_sources[ir["row_id"]].append(uid)
            if not ir["statement"]:
                ir["statement"] = r["statement"]
        for eid in explicit_eids(r.get("source", []), eids):
            link(uid, eid, "explicit_source_reference", f"index/STACKS_INTEGRATION.jsonl:{n}:source",
                 "A cited source identifier, with no assertion that the whole statements are equal.")
        if r.get("into"):
            link(uid, r["into"], "inherited_into", f"index/STACKS_INTEGRATION.jsonl:{n}:into",
                 "Source's placement or merge destination; its mathematical scope remains unreviewed.")

    vol = src / "volumes/VOL_IV_B_COMBINATORIAL"
    statement_path = vol / "VOL_IV_B_COMBINATORIAL_papers_STATEMENTS.tsv"
    volume_statements = read_tsv(statement_path)
    volume_rows = {}
    volume_direct = volume_added = 0
    for n, r in enumerate(volume_statements, 2):
        direct = "E:VOL_IV_B_COMBINATORIAL_papers:" + r["paper_label"]
        uid = "volume:" + r["paper"] + ":" + r["paper_label"]
        if direct in eids:
            ir = by_source[direct]
            volume_direct += 1
            link(uid, direct, "explicit_statement_identifier", r["source"],
                 "The current paper label has this exact namespaced index identifier; statements still require version comparison.")
        else:
            ir = row("VOLUME:" + r["paper"] + ":" + r["paper_label"], "volume", r["kind"])
            volume_added += 1
        if not ir["statement"] and r.get("statement_tex"):
            ir["statement"] = r["statement_tex"]
            candidate_sources[ir["row_id"]].append(uid)
        record(uid, "volume_statement_register", str(statement_path.relative_to(src)), n, r, ir)
        volume_rows[(r["paper"], r["paper_label"])] = ir

    crosswalk = read_tsv(vol / "CROSSWALK.tsv")
    for n, r in enumerate(crosswalk, 2):
        uid = "volume:" + r["paper"] + ":" + r["paper_label"]
        ir = volume_rows.get((r["paper"], r["paper_label"]))
        record("crosswalk:" + uid, "volume_crosswalk", str((vol / "CROSSWALK.tsv").relative_to(src)), n, r, ir)
        for eid in explicit_eids(r.get("ledger_ids", ""), eids):
            link(uid, eid, "explicit_ledger_association", f"volumes/VOL_IV_B_COMBINATORIAL/CROSSWALK.tsv record {n}",
                 r.get("ledger_mapping_scope", "Source association; no assertion of whole-statement identity."))

    volume_scan, unregistered_volume = [], []
    for folder in sorted((vol / "papers").iterdir()):
        if not folder.is_dir():
            continue
        for tex in sorted(folder.glob("*.tex")):
            for r in formal_statements(tex):
                label = r["label"] or f"unlabelled-{r['environment']}-{tex.stem}-{r['line']}"
                key = (folder.name, label)
                uid = "volume_tex:" + str(tex.relative_to(src)) + ":" + str(r["line"])
                ir = volume_rows.get(key)
                if ir is None:
                    ir = row("VOLUME:" + folder.name + ":" + label, "volume", r["environment"], r["statement_tex"], uid)
                    volume_rows[key] = ir
                    unregistered_volume.append({"paper": folder.name, "label": label, "source": str(tex.relative_to(src)), "line": r["line"]})
                r = dict(r, paper=folder.name)
                record(uid, "volume_tex_statement", str(tex.relative_to(src)), r["line"], r, ir)
                volume_scan.append(r)

    historical = read_tsv(vol / "CHECK_EVENTS.tsv")
    for n, r in enumerate(historical, 2):
        ir = volume_rows.get((r.get("paper"), r.get("paper_label")))
        if ir:
            inherited_check_counts[ir["row_id"]] += 1
        record("historical_check:" + str(n) + ":" + r.get("event_id", ""), "historical_check_event",
               "volumes/VOL_IV_B_COMBINATORIAL/CHECK_EVENTS.tsv", n, r, ir)

    ours_scan = []
    for tex in sorted((src / "ours").glob("*/src/paper.tex")):
        paper = tex.parents[1].name
        for r in formal_statements(tex):
            label = r["label"] or f"unlabelled-{r['environment']}-{r['line']}"
            uid = "paper:" + paper + ":" + label
            ir = row("PAPER:" + paper + ":" + label, "paper", r["environment"], r["statement_tex"], uid)
            record(uid, "current_ours_statement", str(tex.relative_to(src)), r["line"], dict(r, paper=paper), ir)
            ours_scan.append(dict(r, paper=paper, source_path=str(tex.relative_to(src))))
            # Same labels in separate papers remain separate occurrences: even
            # an exact shared label does not prove equality of versioned claims.
            for namespace in ("E:VOL_IV_B_COMBINATORIAL_papers:", "E:VOL_IV_B_COMBINATORIAL:"):
                candidate = namespace + label
                if candidate in eids:
                    link(uid, candidate, "shared_source_label", str(tex.relative_to(src)) + ":" + str(r["line"]),
                         "Exact label overlap is a comparison lead, not an accepted merge or scope identity.")

    ideas = collections.defaultdict(list)
    for path in sorted((src / "draft").rglob("*IDEAS.tsv")):
        for n, r in enumerate(read_tsv(path), 2):
            uid = "idea:" + str(path.relative_to(src)) + ":" + str(n)
            ir = row("IDEA:" + r["id"], "idea", "archive idea")
            record(uid, "draft_idea", str(path.relative_to(src)), n, r, ir)
            ideas[r["id"]].append((uid, r))
    idea_conflicts = []
    for ident, occurrences in ideas.items():
        for uid, r in occurrences[1:]:
            exact = r == occurrences[0][1]
            link(uid, occurrences[0][0], "repeated_identifier_equal_record" if exact else "repeated_identifier_conflict",
                 ident, "Every field was compared by exact string equality." if exact else "Same identifier with different source fields; manual adjudication required.")
            if not exact:
                idea_conflicts.append(ident)

    for r in inv:
        rid = r["row_id"]
        count = inherited_check_counts[rid]
        r["checks"] = (f"Source records preserve {count} inherited check entries for {r['source_id']}; "
                       "this run has recorded no new mathematical check.")
        candidates = candidate_sources.get(rid, [])
        r["reason"] = (f"Source {r['source_id']} has {len(occurrence_map[rid])} preserved occurrences. "
                       + (f"The candidate LaTeX is taken from {candidates[0]}; its scope and versions require review. " if candidates else "No self-contained candidate LaTeX statement has been selected. ")
                       + "No printed statement or final disposition is assigned.")

    old_path = out / "INVENTORY.tsv"
    preserved = 0
    if old_path.exists():
        old = {r["source_id"]: r for r in read_tsv(old_path)}
        for i, r in enumerate(inv):
            prior = old.get(r["source_id"])
            if prior and (prior.get("status") != "undecided" or prior.get("printed_label") != "not printed"):
                inv[i] = {k: prior.get(k, "") for k in COLS}
                preserved += 1
        # Preserve subsequent literature/result rows that were not generated.
        for sid, r in old.items():
            if sid not in by_source:
                inv.append({k: r.get(k, "") for k in COLS})
                preserved += 1
    write_tsv(old_path, inv, COLS)
    with (rec / "SOURCE_RECORDS.jsonl").open("w", encoding="utf-8") as f:
        for r in sources:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    write_tsv(rec / "SOURCE_LINKS.tsv", links,
              ["from", "to", "relation", "evidence", "scope", "current_run_identity_verdict"])
    with (rec / "SOURCE_OCCURRENCES.json").open("w", encoding="utf-8") as f:
        json.dump({"inventory_occurrences": occurrence_map, "candidate_statement_sources": candidate_sources}, f, ensure_ascii=False, indent=2)

    merge_edges = [(r["id"], r["same_as"]) for r in units if r.get("same_as")]
    merge_map = dict(merge_edges)
    cycles = []
    for start in merge_map:
        seen, cur = [], start
        while cur in merge_map:
            if cur in seen:
                cycles.append(seen[seen.index(cur):] + [cur])
                break
            seen.append(cur)
            cur = merge_map[cur]
    family = []
    for paper in sorted({r["paper"] for r in volume_statements}):
        rows = [r for r in volume_statements if r["paper"] == paper]
        family.append({"paper": paper, "formal_statements": len(rows),
                       "kinds": dict(collections.Counter(r["kind"] for r in rows)),
                       "main_theorems": sum(r["kind"] in ("maintheorem", "mainthm") for r in rows),
                       "explicit_ledger_ids": len({eid for r in crosswalk if r["paper"] == paper for eid in explicit_eids(r["ledger_ids"], eids)})})
    counts = {
        "inventory_total": len(inv), "inventory_by_source": dict(collections.Counter(r["source"] for r in inv)),
        "inventory_statuses": dict(collections.Counter(r["status"] for r in inv)),
        "inventory_candidate_statements": sum(bool(r["statement"]) for r in inv),
        "entries": len(entries), "entry_kinds": dict(collections.Counter(r["kind"] for r in entries)),
        "entry_namespaces": dict(collections.Counter(":".join(r["eid"].split(":")[:2]) for r in entries)),
        "library_units": len(units), "library_units_outside_entries": sum(r["id"] not in eids for r in units),
        "inherited_merge_claims": len(merge_edges),
        "merge_targets_inside_entries": sum(t in eids for s, t in merge_edges),
        "merge_targets_outside_entries": [{"source": s, "target": t} for s, t in merge_edges if t not in eids],
        "inherited_merge_cycles": cycles,
        "library_dropped_claims": sum(bool(r.get("dropped")) for r in units),
        "library_fault_notes": sum(bool(r.get("clean", {}).get("fault")) for r in units),
        "library_actions": dict(collections.Counter(str(r.get("clean", {}).get("action")) for r in units)),
        "integration_rows": len(integrated), "integration_explicit_eid_joins": stack_joined,
        "integration_separate_inventory_rows": stack_added,
        "integration_actions": dict(collections.Counter(r.get("action") for r in integrated)),
        "integration_origins": dict(collections.Counter(str(r.get("origin")) for r in integrated)),
        "volume_registered_statements": len(volume_statements), "volume_direct_index_identifiers": volume_direct,
        "volume_additional_registered_rows": volume_added, "volume_tex_occurrences": len(volume_scan),
        "volume_unregistered_tex_statements": unregistered_volume,
        "volume_root_inventory_exists": (vol / "INVENTORY.tsv").exists(),
        "volume_historical_check_events": len(historical),
        "ours_main_manuscripts": len(list((src / "ours").glob("*/src/paper.tex"))),
        "ours_statement_occurrences": len(ours_scan),
        "ideas_occurrences": sum(len(v) for v in ideas.values()), "ideas_unique_identifiers": len(ideas),
        "ideas_exact_repeated_rows": sum(max(0, len(v)-1) for v in ideas.values()) - len(idea_conflicts),
        "ideas_identifier_conflicts": idea_conflicts,
        "source_record_count": len(sources), "source_link_count": len(links),
        "source_link_types": dict(collections.Counter(r["relation"] for r in links)),
        "families": family, "previous_admitted_rows_preserved": preserved,
        "new_mathematical_checks": 0, "new_accepted_mathematical_merges": 0,
    }
    (rec / "INVENTORY_COUNTS.json").write_text(json.dumps(counts, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    candidates = []
    wanted = {"lem-poly-rigidity", "prop-poly-residue", "prop-poly-five-flags", "prop-poly-fold-group",
              "A4-two-flags", "A1-residues", "A1-faces", "lem-tri-family-flag-bound",
              "thm-flags-recognition", "lem-flags-coordinate", "prop-flags-two-darts"}
    for r in units:
        if r.get("label") in wanted:
            candidates.append({"source_id": r["id"], "title": r["title"], "label": r["label"],
                               "statement": r["statement"], "inherited_same_as": r.get("same_as", ""),
                               "source": "index/LIBRARY_UNITS.jsonl", "proof_excluded": True})
    (rec / "FINITE_FLAGS_STATEMENTS_ONLY.json").write_text(json.dumps(candidates, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: counts[k] for k in ["inventory_total", "inventory_by_source", "inventory_statuses", "entries",
          "library_units", "inherited_merge_claims", "integration_separate_inventory_rows", "volume_additional_registered_rows",
          "ours_statement_occurrences", "ideas_unique_identifiers", "source_record_count", "new_mathematical_checks"]}, indent=2))


if __name__ == "__main__":
    main()
