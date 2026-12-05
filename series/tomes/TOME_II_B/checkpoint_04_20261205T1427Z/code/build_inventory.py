#!/usr/bin/env python3
"""Build the initial, explicitly non-adjudicated inventory for TOME_II_B.

This program records documentary evidence. It does not check a mathematical
proof, decide priority, promote a claim to a theorem, or certify completeness.
It uses exact record keys, exact provenance paths and exact normalized text
equality. Potential semantic duplicates remain separate pending review.

Usage: python code/build_inventory.py SOURCE_DIRECTORY OUTPUT_DIRECTORY
Regeneration compares the previous generated baseline with the edited inventory
and preserves edited fields and newly added rows. Explicit updates can also be
recorded as JSON lines in records/INVENTORY_AMENDMENTS.jsonl using
{"source_id": "...", "set": {"printed_label": "...", "status": "..."}}.
Use row_id instead of source_id when the latter is ambiguous.
"""
from __future__ import annotations

import collections
import csv
import hashlib
import json
import pathlib
import re
import sys
from datetime import datetime, timezone

csv.field_size_limit(10**9)
SOURCE = pathlib.Path(sys.argv[1]).resolve()
OUT = pathlib.Path(sys.argv[2]).resolve()
RECORDS = OUT / "records"
SR = RECORDS / "SOURCE_RECORDS"
SR.mkdir(parents=True, exist_ok=True)
COLS = ["row_id", "source", "source_id", "kind", "statement", "place",
        "printed_label", "status", "checks", "credited_to", "reason"]
PROVED_KINDS = {"theorem", "proposition", "lemma", "corollary", "counterexample",
                "construction", "computation"}


def read_tsv(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def read_jsonl(p):
    with p.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_tsv(p, rows, cols):
    with p.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows({k: r.get(k, "") for k in cols} for r in rows)


def write_jsonl(p, rows):
    with p.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")


def serial(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def short(s, n=180):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[:n] + "…"


def remove_comments(t):
    # Preserve offsets and line numbers, including escaped percent signs.
    return re.sub(r"(?<!\\)%[^\n]*", lambda m: " " * len(m[0]), t)


def statement_normal(t):
    t = remove_comments(t)
    t = re.sub(r"\\label\{[^}]*\}", "", t)
    t = re.sub(r"^\s*\\begin\{[^}]+\}(?:\[[^\]]*\])?", "", t)
    t = re.sub(r"\\end\{[^}]+\}\s*$", "", t)
    return " ".join(t.split())


entries = read_tsv(SOURCE / "index/ENTRIES_TOME.tsv")
entry_by_id = {r["eid"]: r for r in entries}
if len(entry_by_id) != len(entries):
    raise ValueError("Duplicate eids in the source index")
units = {r["id"]: r for r in read_jsonl(SOURCE / "index/LIBRARY_UNITS.jsonl")}
stacks = {r["eid"]: r for r in read_jsonl(SOURCE / "index/STACKS_INTEGRATION.jsonl")}
library = {r["eid"]: r for r in read_tsv(SOURCE / "index/LIBRARY.tsv")}
manifest = read_tsv(SOURCE / "MANIFEST.tsv")
old_generated = {r["row_id"]: r for r in read_tsv(RECORDS / "INVENTORY_GENERATED.tsv")} if (RECORDS / "INVENTORY_GENERATED.tsv").exists() else {}
old_inventory = {r["row_id"]: r for r in read_tsv(OUT / "INVENTORY.tsv")} if (OUT / "INVENTORY.tsv").exists() else {}
origin_paths = collections.defaultdict(list)
for r in manifest:
    origin_paths[r["origin"]].append(r["path"])

# Canonical volume crosswalks are distinct from source snapshots.
crosswalks = []
cross_by_key = collections.defaultdict(list)
cross_by_label = collections.defaultdict(set)
cross_by_volume_label = collections.defaultdict(set)
volume_rows = collections.defaultdict(list)
for p in sorted((SOURCE / "volumes").glob("*/CROSSWALK.tsv")):
    volume = p.parent.name
    for row_number, r in enumerate(read_tsv(p), 2):
        ids = [s.strip() for s in r.get("ledger_ids", "").split(";")
               if s.strip() in entry_by_id]
        rr = {"source_file": p.relative_to(SOURCE).as_posix(),
              "source_row": row_number, "record": r, "mapped_eids": ids}
        crosswalks.append(rr)
        cross_by_key[(r.get("paper", ""), r.get("paper_label", ""))].extend(ids)
        cross_by_label[r.get("paper_label", "")].update(ids)
        cross_by_volume_label[(volume, r.get("paper_label", ""))].update(ids)
for p in sorted((SOURCE / "volumes").glob("*/INVENTORY.tsv")):
    for row_number, r in enumerate(read_tsv(p), 2):
        if r.get("item") in entry_by_id:
            volume_rows[r["item"]].append({
                "source_file": p.relative_to(SOURCE).as_posix(),
                "source_row": row_number, "record": r})

# Preserve all historical events, without turning a documentary join into a
# new proof check. Exact repeated rows are represented once, with occurrences.
events = {}
events_for_eid = collections.defaultdict(set)
unmapped_events = []


def add_event(raw, occurrence, mapped, mapping_method):
    key = digest(serial(raw))
    event_id = "INHERITED-" + key[:20]
    if key not in events:
        events[key] = {"event_id": event_id, "raw_record": raw,
                       "occurrences": [], "mapped_eids": [], "mapping_methods": []}
    ev = events[key]
    ev["occurrences"].append(occurrence)
    ev["mapped_eids"] = sorted(set(ev["mapped_eids"]) | set(mapped))
    if mapping_method not in ev["mapping_methods"]:
        ev["mapping_methods"].append(mapping_method)
    for eid in mapped:
        events_for_eid[eid].add(event_id)
    return event_id


for eid, u in units.items():
    for i, ev in enumerate(u.get("checks") or [], 1):
        raw = ev if isinstance(ev, dict) else {"source_record": ev}
        add_event(raw, {"source_file": "index/LIBRARY_UNITS.jsonl", "eid": eid,
                        "check_index": i}, [eid], "direct Library-unit key")

check_files = sorted(p for base in ("volumes", "draft", "runs", "ours")
                     for p in (SOURCE / base).rglob("CHECK_EVENTS.tsv"))
for p in check_files:
    rel = p.relative_to(SOURCE).as_posix()
    volume = p.relative_to(SOURCE).parts[1] if rel.startswith("volumes/") else ""
    for row_number, r in enumerate(read_tsv(p), 2):
        direct = {s.strip() for s in re.split(r"\s*;\s*|\s*\|\s*", r.get("ledger_ids", ""))
                  if s.strip() in entry_by_id}
        for field in ("statement_id", "eid", "item", "target"):
            if r.get(field) in entry_by_id:
                direct.add(r[field])
        method = "exact eid in historical record"
        mapped = direct
        if not mapped:
            lab = r.get("paper_label") or r.get("statement_id") or r.get("target") or ""
            paper = r.get("paper", "")
            if (paper, lab) in cross_by_key:
                mapped = set(cross_by_key[(paper, lab)])
                method = "canonical paper-and-label crosswalk"
            elif volume and (volume, lab) in cross_by_volume_label:
                mapped = cross_by_volume_label[(volume, lab)]
                method = "volume-scoped label crosswalk"
        if not mapped:
            method = "no certain index-key join; historical record retained"
        eid_event = add_event(r, {"source_file": rel, "source_row": row_number},
                             mapped, method)
        if not mapped:
            unmapped_events.append({"event_id": eid_event, "source_file": rel,
                                    "source_row": row_number})

events_by_id = {r["event_id"]: r for r in events.values()}
for eid, s in stacks.items():
    # The Stacks integration's check field often gives no model/date. Preserve
    # that fact, rather than borrowing a model setting from another record.
    raw = {"type": "inherited Stacks-integration check record", "check": s.get("check"),
           "who": "not stated in this integration object",
           "date": "not stated in this integration object",
           "origin": s.get("origin"), "gap": s.get("gap"),
           "human_review": s.get("human_review")}
    add_event(raw, {"source_file": "index/STACKS_INTEGRATION.jsonl", "eid": eid},
              [eid], "direct Stacks-integration key")
events_by_id = {r["event_id"]: r for r in events.values()}


def check_field(eid):
    matched = []
    for event_id in sorted(events_for_eid[eid]):
        ev = events_by_id[event_id]
        matched.append({"event_id": event_id, "record": ev["raw_record"]})
    if not matched:
        return ("No check event joined by a certain documentary key in this census; "
                "this is not a finding that the result has never been checked. "
                "Current-run mathematical review is pending.")
    return serial({"current_run": "pending mathematical re-derivation; no new proof check claimed",
                   "inherited_events": matched})


def placement(entry, unit=None):
    tags = entry.get("questions", "")
    if not tags and unit:
        tags = unit.get("area", "")
    return "Pending chapter and section assignment; source subject tags: " + (tags or "not supplied")


def resolve_locator(locator):
    if not locator:
        return {"locator": "", "resolution": "no locator supplied", "paths": []}
    m = re.fullmatch(r"(.*):(\d+)(?:-(\d+))?", locator)
    origin = m[1] if m else locator
    a = int(m[2]) if m else None
    b = int(m[3] or m[2]) if m else None
    paths = origin_paths.get(origin, [])[:]
    method = "exact MANIFEST origin"
    if (SOURCE / origin).is_file() and origin not in paths:
        paths.append(origin)
        method = "package-relative path"
    available = [p for p in paths if (SOURCE / p).is_file()]
    return {"locator": locator, "resolution": method if available else "original path not supplied under this exact origin",
            "paths": available, "first_line": a, "last_line": b}


inventory = []
reconciliation = []
locations = []
merge_rows = []
fault_rows = []
index_row_for_eid = {}
for position, e in enumerate(entries, 1):
    eid = e["eid"]
    u, s, lib = units.get(eid, {}), stacks.get(eid, {}), library.get(eid, {})
    row_id = f"IDX-{position:05d}"
    index_row_for_eid[eid] = row_id
    parts = ["pending current-run review"]
    if e["kind"] in PROVED_KINDS:
        parts.append("source index classifies this as a result")
    else:
        parts.append("source index records a " + e["kind"])
    if u.get("proof"):
        parts.append("inherited proof text supplied")
    if events_for_eid[eid]:
        parts.append(f"{len(events_for_eid[eid])} inherited check records retained")
    if u.get("same_as"):
        parts.append("inherited merge into " + u["same_as"])
    if u.get("clean", {}).get("fault"):
        parts.append("inherited fault note requires settlement")
    if u.get("dropped"):
        parts.append("inherited exclusion as a non-result requires confirmation")
    if s:
        parts.append("Stacks integration records origin " + s["origin"])
    credit = "Unsettled in current run; source attribution retained in reconciliation record"
    if s:
        credit += "; Stacks integration: " + s["origin"] + "; " + serial(s.get("literature", []))
    quote = short(e["text"])
    reason = (f"{eid}: the record beginning {quote!r} has not yet been placed or adjudicated "
              "in this tome. This initial census is not a final exclusion, a duplicate decision, "
              "a proof check, or a completeness claim.")
    inventory.append({"row_id": row_id, "source": "index", "source_id": eid,
                      "kind": e["kind"], "statement": e["text"],
                      "place": placement(e, u), "printed_label": "not printed",
                      "status": "; ".join(parts), "checks": check_field(eid),
                      "credited_to": credit, "reason": reason})
    sl, pl = resolve_locator(e["statement_at"]), resolve_locator(e["proof_at"])
    locations.append({"row_id": row_id, "eid": eid, "kind": e["kind"],
                      "statement_locator": e["statement_at"], "statement_resolution": sl["resolution"],
                      "statement_paths": " ; ".join(sl["paths"]),
                      "proof_locator": e["proof_at"], "proof_resolution": pl["resolution"],
                      "proof_paths": " ; ".join(pl["paths"]),
                      "library_proof_available": "yes" if u.get("proof") else "no",
                      "stacks_proof_available": "yes" if s.get("proof") else "no"})
    variants = {"index_text": e["text"]}
    if u:
        variants["library_statement"] = u.get("statement")
        if "statement_before_cleanup" in u:
            variants["statement_before_cleanup"] = u["statement_before_cleanup"]
    if s:
        variants["stacks_statement"] = s.get("statement")
    reconciliation.append({
        "row_id": row_id, "eid": eid, "source_run": e["source"],
        "source_index_kind": e["kind"], "source_index_volume": e["volume"],
        "source_index_in_volume_inventory": e["in_volume_inventory"],
        "statements_as_supplied": variants,
        "statement_locator_resolution": sl, "proof_locator_resolution": pl,
        "library_number_record": lib,
        "library_proof_sha256": digest(u["proof"]) if u.get("proof") else "",
        "library_proof_length": len(u.get("proof", "")),
        "library_same_as": u.get("same_as"), "library_clean": u.get("clean"),
        "library_dropped": u.get("dropped"), "library_model": u.get("model"),
        "library_date": u.get("date"), "library_links": u.get("links"),
        "stacks_integration": {k: v for k, v in s.items() if k not in {"proof", "statement"}},
        "stacks_proof_sha256": digest(s["proof"]) if s.get("proof") else "",
        "stacks_proof_length": len(s.get("proof", "")),
        "inherited_check_event_ids": sorted(events_for_eid[eid]),
        "inherited_volume_rows": volume_rows[eid],
        "current_run_mathematical_review": "pending"})
    if u.get("same_as") or lib.get("survivor"):
        target = u.get("same_as") or lib.get("survivor")
        chain = [eid]
        seen = {eid}
        while target and target not in seen:
            chain.append(target)
            seen.add(target)
            target = units.get(target, {}).get("same_as")
        merge_rows.append({"eid": eid, "same_as": u.get("same_as", ""),
                           "library_survivor": lib.get("survivor", ""),
                           "chain": " -> ".join(chain),
                           "cycle": "yes" if target in seen else "no",
                           "terminal_eid": chain[-1],
                           "terminal_library_number": library.get(chain[-1], {}).get("library_number", ""),
                           "documentary_discrepancy": "same_as recorded but survivor column blank" if u.get("same_as") and not lib.get("survivor") else "no discrepancy of this form",
                           "current_run_decision": "pending statement comparison; no merge applied by this program"})
    if u.get("clean", {}).get("fault"):
        fault_rows.append({"row_id": row_id, "eid": eid, "fault_note": u["clean"]["fault"],
                           "inherited_clean_action": u["clean"].get("action", ""),
                           "current_run_settlement": "not yet settled"})

# Each IDEA occurrence is retained, including historical copies. Exact equality
# is a documentary relation, not permission to remove a changed mathematical row.
idea_rows = []
idea_fingerprints = {}
idea_files = sorted((SOURCE / "draft").rglob("IDEAS.tsv"), key=lambda p: (len(p.parts), str(p)))
for p in idea_files:
    rel = p.relative_to(SOURCE).as_posix()
    for row_number, r in enumerate(read_tsv(p), 2):
        source_id = f"{rel}:{row_number}:{r.get('id', '')}"
        row_id = "IDEA-" + digest(source_id)[:16]
        fp = digest(serial(r))
        exact = idea_fingerprints.get(fp)
        if not exact:
            idea_fingerprints[fp] = row_id
        statement = r.get("what_the_reader_learns") or r.get("statement") or serial(r)
        # The examples and manuscript locators are not discarded.
        if r.get("example_and_what_it_computes"):
            statement += "\nExample recorded: " + r["example_and_what_it_computes"]
        loc = r.get("cotes_scans") or r.get("cote") or "not supplied"
        statement += "\nManuscript locator recorded: " + loc
        reason = (f"Idea {r.get('id', 'without id')} at {rel}:{row_number}, beginning {short(statement)!r}, "
                  + (f"is an exact record duplicate of {exact}; " if exact else "has no earlier exact record match; ")
                  + "its mathematical status and Tome B placement remain pending. A documentary equality is not a mathematical recheck.")
        inventory.append({"row_id": row_id, "source": "idea", "source_id": source_id,
                          "kind": "idea", "statement": statement,
                          "place": "Pending Tome A/Tome B scope and chapter assignment; inherited section: " + r.get("section", "not supplied"),
                          "printed_label": "not printed", "status": "pending current-run placement and status check",
                          "checks": "Source occurrence and exact-duplicate comparison recorded; mathematical review pending; inherited unit audits remain at their recorded source locations.",
                          "credited_to": "Grothendieck manuscript idea or draft commentary; exact attribution pending source reading",
                          "reason": reason})
        idea_rows.append({"row_id": row_id, "source_file": rel, "source_row": row_number,
                          "source_idea_id": r.get("id", ""), "exact_record_duplicate_of": exact or "",
                          "source_record": r})

# Canonical, current paper files. Retain a census of every other TeX occurrence
# as well, but do not inflate the main inventory with known snapshots.
canonical = set((SOURCE / "volumes").glob("*/papers/**/*.tex"))
canonical.update((SOURCE / "ours").glob("*/src/paper.tex"))
all_paper_tex = sorted(p for base in ("volumes", "ours") for p in (SOURCE / base).rglob("*.tex"))
known_norm = collections.defaultdict(set)
for eid, e in entry_by_id.items():
    known_norm[statement_normal(e["text"])].add(eid)
for eid, u in units.items():
    known_norm[statement_normal(u.get("statement", ""))].add(eid)
for eid, s in stacks.items():
    known_norm[statement_normal(s.get("statement", ""))].add(eid)

candidates = []
additional_fingerprints = {}
env_base = {"theorem": "theorem", "mainthm": "theorem", "thm": "theorem",
            "proposition": "proposition", "prop": "proposition", "lemma": "lemma", "lem": "lemma",
            "corollary": "corollary", "cor": "corollary", "maincor": "corollary",
            "claim": "claim", "counterexample": "counterexample", "construction": "construction",
            "computation": "computation", "conjecture": "conjecture", "definition": "definition",
            "remark": "remark", "example": "example", "question": "question"}
for p in all_paper_tex:
    original = p.read_text(encoding="utf-8", errors="replace")
    text = remove_comments(original)
    rel = p.relative_to(SOURCE).as_posix()
    envs = dict(env_base)
    for m in re.finditer(r"\\newtheorem\*?\{([^}]+)\}(?:\[[^\]]+\])?\{([^}]+)\}", text):
        title = m[2].lower().split()[0]
        envs[m[1]] = title if title in env_base else m[1]
    for m in re.finditer(r"\\begin\{([^}]+)\}", text):
        env = m[1]
        if env.rstrip("*") not in envs:
            continue
        end = re.search(r"\\end\{" + re.escape(env) + r"\}", text[m.end():])
        if not end:
            continue
        stop = m.end() + end.end()
        statement = original[m.start():stop]
        labs = re.findall(r"\\label\{([^}]+)\}", text[m.start():stop])
        label = labs[0] if labs else ""
        line = text.count("\n", 0, m.start()) + 1
        source_id = rel + ("#" + label if label else f":{line}")
        candidate_id = "STMT-" + digest(source_id)[:16]
        norm = statement_normal(statement)
        mapped = set(cross_by_key.get((p.stem, label), []))
        method = "canonical paper-and-label crosswalk" if mapped else ""
        if not mapped and known_norm.get(norm):
            mapped = set(known_norm[norm])
            method = "exact normalized statement equality (labels and whitespace ignored)"
        canonical_flag = p in canonical
        inv_id = " ; ".join(index_row_for_eid[eid] for eid in sorted(mapped))
        duplicate = ""
        if canonical_flag and not mapped:
            fp = digest(norm)
            duplicate = additional_fingerprints.get(fp, "")
            if duplicate:
                inv_id = duplicate
            else:
                row_id = "ADD-" + digest(source_id)[:16]
                additional_fingerprints[fp] = row_id
                inv_id = row_id
                kind = envs[env.rstrip("*")]
                inventory.append({"row_id": row_id,
                    "source": "volume" if rel.startswith("volumes/") else "paper",
                    "source_id": source_id, "kind": kind, "statement": statement,
                    "place": "Pending chapter and section assignment; source paper: " + p.stem,
                    "printed_label": "not printed",
                    "status": "pending current-run review; canonical paper statement not joined to an index eid by exact keys or exact normalized text",
                    "checks": "Historical paper checks preserved in records/SOURCE_RECORDS/inherited_checks.jsonl; statement-specific attribution and current-run proof reconstruction remain pending.",
                    "credited_to": "Unsettled in current run; source paper attribution and literature comparison pending",
                    "reason": f"The {kind} at {source_id}, beginning {short(statement)!r}, has no certain index-key match. It is included as an additional statement candidate pending mathematical comparison and placement; it is not omitted."})
        candidates.append({"candidate_id": candidate_id, "source_file": rel,
                           "source_line": line, "source_label": label, "kind": envs[env.rstrip("*")],
                           "canonical_paper": "yes" if canonical_flag else "no; snapshot or auxiliary source",
                           "mapped_eids": " ; ".join(sorted(mapped)), "mapping_method": method,
                           "inventory_row": inv_id, "exact_additional_duplicate_of": duplicate,
                           "statement_sha256": digest(statement), "statement": statement})

# Each mathematical source block is an obligation candidate, not an assertion
# that it is new, correct, or independent of an already indexed result.
findings = []
finding_candidates = []
finding_fingerprints = {}
metadata_heading = re.compile(r"(?i)^(research status|archival access|status(?:$| and)|"
    r"independent audit|independent confirmation|subsequent independent|verification|"
    r"source identity|dependency boundaries|original-source|use and limits|"
    r"completion gates|current-literature scope|c4 review status|scope decisions)")
for p in sorted((SOURCE / "draft").rglob("NEW_FINDINGS*.md")):
    text = p.read_text(encoding="utf-8", errors="replace")
    headings = [(i, s) for i, s in enumerate(text.splitlines(), 1) if re.match(r"^#{1,6}\s", s)]
    findings.append({"source_file": p.relative_to(SOURCE).as_posix(),
                     "sha256": digest(text), "headings": headings,
                     "state": "discovered; result extraction and mathematical reconciliation pending"})
    rel = p.relative_to(SOURCE).as_posix()
    lines = text.splitlines()
    sections = [(i, s.lstrip("# ")) for i, s in headings if s.startswith("## ")]
    if not sections:
        sections = [(1, headings[0][1].lstrip("# ") if headings else p.stem)]
    for j, (first, heading) in enumerate(sections):
        last = sections[j + 1][0] - 1 if j + 1 < len(sections) else len(lines)
        block = "\n".join(lines[first - 1:last]).strip()
        metadata = bool(metadata_heading.match(heading))
        source_id = f"{rel}:{first}-{last}"
        candidate_id = "FIND-" + digest(source_id)[:16]
        norm = " ".join(block.split())
        exact = finding_fingerprints.get(norm, "")
        if not metadata and not exact:
            finding_fingerprints[norm] = candidate_id
            inventory.append({"row_id": candidate_id, "source": "paper", "source_id": source_id,
                "kind": "finding candidate", "statement": block,
                "place": "Pending Tome A/Tome B scope, identity and chapter assignment",
                "printed_label": "not printed",
                "status": "pending current-run mathematical review; inherited finding, correction or dependency qualification retained exactly",
                "checks": "Inherited check descriptions in this source block are retained verbatim; source-specific check-event join and current-run re-derivation remain pending. No new proof check is asserted.",
                "credited_to": "Attribution and novelty unresolved; preserve all source credits and explicit limits in the finding block",
                "reason": f"The finding headed {heading!r} at {source_id} is included as an obligation candidate. Its identity relative to index results and its Tome B scope have not yet been adjudicated; no novelty or proof-status promotion is made."})
        finding_candidates.append({"candidate_id": candidate_id, "source_file": rel,
            "first_line": first, "last_line": last, "heading": heading,
            "classification": "documentary status or provenance section" if metadata else "mathematical finding or correction candidate; identity unresolved",
            "inventory_row": "" if metadata else exact or candidate_id,
            "exact_block_duplicate_of": exact,
            "statement_or_source_block": block,
            "source_block_sha256": digest(block)})

# The first correspondences chapter has mathematical assertions in prose as
# well as theorem environments. Its 17 explicit result records are all routed.
correspondence_records = []
correspondence_kinds = {"exchange-scope": "counterexample", "partition-scope": "counterexample",
    "stable-subtheories": "proposition", "rational-image-scope": "correction",
    "seed-extension": "construction", "finite-structural-closure": "proposition"}
for p in sorted((SOURCE / "draft").glob("*/work/book/b_correspondences/RESULTS_CITED.tsv")):
    for row_number, r in enumerate(read_tsv(p), 2):
        source_id = r["id"]
        row_id = "DRAFT-" + digest(source_id)[:16]
        rel = p.relative_to(SOURCE).as_posix()
        mapped = sorted(known_norm.get(statement_normal(r["statement"]), []))
        if mapped:
            destination = " ; ".join(index_row_for_eid[eid] for eid in mapped)
        else:
            destination = row_id
            known = r.get("status", "").startswith("classical")
            inventory.append({"row_id": row_id, "source": "literature" if known else "paper",
                "source_id": source_id, "kind": correspondence_kinds.get(source_id.split(":", 1)[-1], "known result candidate"),
                "statement": r["statement"],
                "place": "Correspondences; inherited section " + r.get("section", "not supplied"),
                "printed_label": "not printed",
                "status": "pending current-run review; inherited status: " + r.get("status", "not supplied"),
                "checks": serial({"source_file": rel, "source_row": row_number,
                    "inherited_status_and_checks": r.get("status"), "current_run": "mathematical re-derivation pending"}),
                "credited_to": "Inherited attribution: " + r.get("paper", "not supplied") + "; " + r.get("identifier", "") + "; " + r.get("theorem", "") + "; exact current-run source comparison pending",
                "reason": f"The explicit correspondence result {source_id}, {r['statement']!r}, is included because a theorem-environment scan alone does not capture it. Its inherited checks remain recorded; current-run proof and source review are pending."})
        correspondence_records.append({"source_file": rel, "source_row": row_number,
            "source_record": r, "mapped_eids": mapped, "inventory_destination": destination})

# Initial-generation assertions concern documentary integrity, not proofs.
assert len({r["row_id"] for r in inventory}) == len(inventory)
assert {r["source_id"] for r in inventory if r["source"] == "index"} == set(entry_by_id)
assert all(r["statement"] == entry_by_id[r["source_id"]]["text"] for r in inventory if r["source"] == "index")
assert all(all(str(r.get(c, "")).strip() for c in COLS) for r in inventory)
assert not any(r["status"].startswith("proved") for r in inventory)
assert all(r["printed_label"] == "not printed" for r in inventory)
assert max(collections.Counter(r["reason"] for r in inventory).values()) <= 3

write_tsv(RECORDS / "INVENTORY_GENERATED.tsv", inventory, COLS)
final_inventory = []
preserved_fields = 0
for r in inventory:
    updated = dict(r)
    previous, baseline = old_inventory.get(r["row_id"]), old_generated.get(r["row_id"])
    if previous:
        for field in COLS:
            if baseline and previous.get(field) != baseline.get(field):
                updated[field] = previous.get(field, "")
                preserved_fields += 1
            elif not baseline and previous.get(field) != r.get(field):
                updated[field] = previous.get(field, "")
                preserved_fields += 1
    final_inventory.append(updated)
generated_ids = {r["row_id"] for r in inventory}
final_inventory.extend(r for k, r in old_inventory.items() if k not in generated_ids)
amendments_path = RECORDS / "INVENTORY_AMENDMENTS.jsonl"
amendments_applied = 0
if amendments_path.exists():
    for amendment in read_jsonl(amendments_path):
        key = "row_id" if "row_id" in amendment else "source_id"
        matches = [r for r in final_inventory if r[key] == amendment[key]]
        if len(matches) != 1:
            raise ValueError(f"Amendment {key}={amendment[key]!r} has {len(matches)} matches")
        for field, value in amendment["set"].items():
            if field not in COLS:
                raise ValueError("Unknown inventory field: " + field)
            matches[0][field] = value
        amendments_applied += 1
write_tsv(OUT / "INVENTORY.tsv", final_inventory, COLS)
write_jsonl(SR / "index_reconciliation.jsonl", reconciliation)
write_jsonl(SR / "inherited_checks.jsonl", sorted(events.values(), key=lambda r: r["event_id"]))
write_jsonl(SR / "crosswalks.jsonl", crosswalks)
write_jsonl(SR / "ideas.jsonl", idea_rows)
write_jsonl(SR / "new_findings_discovery.jsonl", findings)
write_jsonl(SR / "correspondence_result_records.jsonl", correspondence_records)
write_tsv(RECORDS / "INVENTORY_NEW_FINDINGS_CANDIDATES.tsv", finding_candidates,
          ["candidate_id", "source_file", "first_line", "last_line", "heading", "classification",
           "inventory_row", "exact_block_duplicate_of", "statement_or_source_block", "source_block_sha256"])
write_tsv(RECORDS / "INVENTORY_LOCATORS.tsv", locations,
          ["row_id", "eid", "kind", "statement_locator", "statement_resolution", "statement_paths",
           "proof_locator", "proof_resolution", "proof_paths", "library_proof_available", "stacks_proof_available"])
write_tsv(RECORDS / "INVENTORY_MERGES.tsv", merge_rows,
          ["eid", "same_as", "library_survivor", "chain", "cycle", "terminal_eid", "terminal_library_number",
           "documentary_discrepancy", "current_run_decision"])
write_tsv(RECORDS / "INVENTORY_FAULTS.tsv", fault_rows,
          ["row_id", "eid", "fault_note", "inherited_clean_action", "current_run_settlement"])
write_tsv(RECORDS / "INVENTORY_STATEMENT_CANDIDATES.tsv", candidates,
          ["candidate_id", "source_file", "source_line", "source_label", "kind", "canonical_paper",
           "mapped_eids", "mapping_method", "inventory_row", "exact_additional_duplicate_of", "statement_sha256", "statement"])
write_tsv(RECORDS / "INVENTORY_UNMAPPED_CHECKS.tsv", unmapped_events,
          ["event_id", "source_file", "source_row"])

missing_statement = [r for r in locations if not r["statement_paths"]]
missing_proof = [r for r in locations if r["proof_locator"] and not r["proof_paths"]]
unavailable_results = [r for r in locations if r["kind"] in PROVED_KINDS and not r["proof_paths"]
                       and r["library_proof_available"] == "no" and r["stacks_proof_available"] == "no"]
summary = {
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "program": "code/build_inventory.py", "mathematical_checks_performed_by_this_program": 0,
    "source_index_rows": len(entries), "source_index_unique_eids": len(entry_by_id),
    "source_index_kinds": dict(collections.Counter(r["kind"] for r in entries)),
    "library_units": len(units), "library_units_with_proof_text": sum(bool(u.get("proof")) for u in units.values()),
    "library_original_statement_preserved": sum("statement_before_cleanup" in u for u in units.values()),
    "library_same_as_relations": sum(bool(u.get("same_as")) for u in units.values()),
    "library_number_survivor_nonempty": sum(bool(r.get("survivor")) for r in library.values()),
    "library_merge_column_discrepancies": sum(r["documentary_discrepancy"].startswith("same_as") for r in merge_rows),
    "library_merge_cycles": sum(r["cycle"] == "yes" for r in merge_rows),
    "library_clean_action_counts": dict(collections.Counter(u.get("clean", {}).get("action", "not recorded") for u in units.values())),
    "library_fault_notes": len(fault_rows), "library_dropped_records": sum(bool(u.get("dropped")) for u in units.values()),
    "stacks_integration_rows": len(stacks), "stacks_origin_counts": dict(collections.Counter(r["origin"] for r in stacks.values())),
    "stacks_gap_fields": sum("gap" in r for r in stacks.values()),
    "stacks_hypotheses_removed_fields": sum("hypotheses_removed" in r for r in stacks.values()),
    "historical_check_files": len(check_files), "historical_distinct_event_records": len(events),
    "historical_event_occurrences": sum(len(e["occurrences"]) for e in events.values()),
    "index_entries_with_certain_inherited_check_joins": sum(bool(events_for_eid[eid]) for eid in entry_by_id),
    "unmapped_historical_check_occurrences": len(unmapped_events),
    "idea_files": len(idea_files), "idea_occurrences": len(idea_rows), "distinct_exact_idea_records": len(idea_fingerprints),
    "canonical_paper_tex_files": len(canonical), "all_paper_tex_files": len(all_paper_tex),
    "statement_candidate_occurrences": len(candidates),
    "canonical_statement_occurrences": sum(r["canonical_paper"] == "yes" for r in candidates),
    "canonical_statement_occurrences_joined_to_index": sum(r["canonical_paper"] == "yes" and bool(r["mapped_eids"]) for r in candidates),
    "additional_distinct_canonical_statement_candidates": len(additional_fingerprints),
    "new_findings_files": len(findings), "inventory_rows": len(inventory),
    "new_findings_section_candidates": len(finding_candidates),
    "new_findings_distinct_math_obligation_blocks": len(finding_fingerprints),
    "correspondence_explicit_result_records_routed": len(correspondence_records),
    "manual_fields_preserved": preserved_fields, "explicit_amendments_applied": amendments_applied,
    "current_inventory_rows": len(final_inventory),
    "inventory_sources": dict(collections.Counter(r["source"] for r in inventory)),
    "index_statement_locators_without_exact_origin_resolution": len(missing_statement),
    "nonempty_index_proof_locators_without_exact_origin_resolution": len(missing_proof),
    "result_rows_without_direct_or_library_or_stacks_proof_text": len(unavailable_results),
    "completeness": "INCOMPLETE: initial documentary census, not a row-by-row mathematical adjudication"}
(RECORDS / "INVENTORY_SUMMARY.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

assert len({r["row_id"] for r in final_inventory}) == len(final_inventory)
assert {r["source_id"] for r in final_inventory if r["source"] == "index"} >= set(entry_by_id)
print(json.dumps(summary, ensure_ascii=False, indent=2))
