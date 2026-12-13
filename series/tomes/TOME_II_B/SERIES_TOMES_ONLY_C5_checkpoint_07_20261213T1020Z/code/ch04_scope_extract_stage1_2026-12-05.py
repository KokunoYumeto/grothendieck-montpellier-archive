#!/usr/bin/env python3
"""Extract statement witnesses without displaying or copying proof fields."""
from pathlib import Path
import csv
import datetime
import hashlib
import json
import re
from collections import Counter

B = Path(__file__).resolve().parents[1]
W = B.parent
OLD = B / "records/CH04_STATEMENT_INTAKE_2026-12-05"
OUT = B / "records/CH04_SCOPE_ADJUDICATION_STAGE1_2026-12-05"
FORMAL = r"(?:theorem|lemma|proposition|corollary|definition|mainthm|conjecture|assumption|hypothesis)"
ARGUMENT = re.compile(r"\\begin\{proof\}|\\(?:textbf|textit|emph)\{Proof[.:]?\}|(?:^|\s)(?:Indeed[, ]|Proof[.:]|To prove\b|We prove\b)", re.I)
JSON_FIELD = re.compile(r'"(?P<key>statement|as_he_states|refined_statement|claim|his_words|exact_statement|corrected_statement|mathematical_statement)"\s*:\s*(?P<value>"(?:\\.|[^"\\])*")', re.S)

def sha(s):
    return hashlib.sha256(s.encode() if isinstance(s, str) else s).hexdigest()

def read_tsv(p):
    with p.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))

def write_tsv(p, rows, fields):
    with p.open("w") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

def metadata(p):
    return {"path": str(p), "sha256": sha(p.read_bytes()), "bytes": p.stat().st_size}

def safe_prefix(text):
    m = ARGUMENT.search(text)
    if not m:
        return text.strip(), ""
    return text[:m.start()].strip(), "Argument marker follows the retained prefix; remainder withheld."

def isolates(raw):
    """Every result carries its exact source character interval or JSON value."""
    out = []
    proofs = [(m.start(), m.end()) for m in re.finditer(r"\\begin\{proof\}.*?\\end\{proof\}", raw, re.S)]
    for m in re.finditer(r"\\begin\{(" + FORMAL[3:-1] + r")\}.*?\\end\{\1\}", raw, re.S):
        if any(a <= m.start() < b for a, b in proofs):
            continue
        text, limit = safe_prefix(m.group(0))
        if text:
            out.append((text, "complete formal environment" if not limit else "formal declaration prefix", f"chars {m.start()}:{m.end()}", limit))
    for m in JSON_FIELD.finditer(raw):
        try:
            decoded = json.loads(m.group("value"))
        except Exception:
            continue
        text, limit = safe_prefix(decoded)
        if text:
            out.append((text, "complete JSON string field " + m.group("key"), f"chars {m.start('value')}:{m.end('value')}", limit))
    if not out:
        # Explicit prose theorem heading; terminate before a proof label.
        m = re.search(r"\\(?:textbf|textit|emph)\{(?:Theorem|Proposition|Lemma|Corollary|Definition)[^}]*\}", raw)
        if m:
            end = len(raw)
            for cut in [ARGUMENT.search(raw, m.end()), re.search(r"\\(?:sub)*section\*?\{|\\paragraph\{", raw[m.end():])]:
                if cut:
                    pos = cut.start() if cut.re is ARGUMENT else m.end() + cut.start()
                    end = min(end, pos)
            text = raw[m.start():end].strip()
            if text:
                out.append((text, "explicit prose declaration", f"chars {m.start()}:{end}", "Available declaration prefix; original enclosing witness may be truncated."))
    if not out:
        # Only a heading is exposed here; never silently promote it to a full statement.
        m = re.search(r"\\(?:sub)*section\*?\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}|\\paragraph\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", raw)
        if m:
            out.append((m.group(0), "heading only", f"chars {m.start()}:{m.end()}", "No complete statement isolated; heading is a scope locator only."))
        else:
            m = re.search(r'"title"\s*:\s*("(?:\\.|[^"\\])*")', raw, re.S)
            if m:
                out.append((json.loads(m.group(1)), "title only", f"chars {m.start(1)}:{m.end(1)}", "No complete statement isolated; title is a scope locator only."))
    unique = []
    seen = set()
    for x in out:
        if x[0] not in seen:
            seen.add(x[0])
            unique.append(x)
    return unique

def main():
    if OUT.exists():
        raise SystemExit("Stage already exists; preserve it and create an append-only stage.")
    OUT.mkdir()
    master_path = B / "INVENTORY.tsv"
    master = {r["row_id"]: r for r in read_tsv(master_path)}
    boundary = read_tsv(OLD / "MASTER_BOUNDARY_SEARCH_QUEUE.tsv")
    candidates = read_tsv(OLD / "EXISTING_STATEMENT_CANDIDATE_OCCURRENCES.tsv")
    transfers = read_tsv(OLD / "TRANSFER_OCCURRENCES.tsv")
    atoms = []
    occurrences = []
    rows_out = []
    atom_lookup = {}

    def add(pool, occurrence, source_id, text, method, witness, limit, source_path, raw_sha):
        # Equality is exact literal text, never a shared label or family prefix.
        h = sha(text)
        if h not in atom_lookup:
            unit = f"U{len(atoms)+1:04d}"
            atom_lookup[h] = unit
            atoms.append({"unit_id": unit, "statement_sha256": h, "statement_characters": len(text), "statement_only": text, "first_pool": pool, "first_occurrence": occurrence, "first_source_id": source_id, "first_source_path": source_path, "isolation_method": method, "witness_limit": limit})
        unit = atom_lookup[h]
        occurrences.append({"pool": pool, "occurrence_id": occurrence, "source_id": source_id, "unit_id": unit, "statement_sha256": h, "isolation_method": method, "source_interval": witness, "witness_limit": limit, "source_path": source_path, "raw_source_statement_sha256": raw_sha})
        return unit

    for r in boundary:
        current = master[r["row_id"]]
        raw = current["statement"]
        assert sha(raw) == r["source_statement_sha256"]
        if r["statement_only"]:
            isolated = [(r["statement_only"], "frozen pure statement witness", "full frozen statement_only field", "")]
        else:
            isolated = isolates(raw)
        ids = []
        for text, method, interval, limit in isolated:
            if len(raw) >= 4000:
                limit = (limit + " Master witness is at least 4000 characters; complete original tail is not thereby available.").strip()
            ids.append(add("master_boundary", r["row_id"], r["source_id"], text, method, interval, limit, r["statement_paths"] or r["statement_locator"], sha(raw)))
        rows_out.append({**r, "unit_ids": json.dumps(ids), "raw_statement_unchanged": "yes", "isolation_status": "statement witness isolated" if ids else "NO PURE STATEMENT ISOLATED", "current_place": current["place"], "current_label": current["printed_label"], "current_status_sha256": sha(current["status"]), "current_checks_sha256": sha(current["checks"]), "scope_decision": "PENDING INDIVIDUAL CONTENT REVIEW"})

    candidate_rows = []
    for r in candidates:
        ids = []
        if r["statement_only"]:
            ids.append(add("structural", r["candidate_id"], r["mapped_eids"], r["statement_only"], "frozen complete formal statement", "full frozen statement_only field", "", r["source_file"] + ":" + r["source_line"], r["statement_sha256"]))
        candidate_rows.append({**r, "unit_ids": json.dumps(ids), "scope_decision": "PENDING INDIVIDUAL CONTENT REVIEW"})

    transfer_rows = []
    for r in transfers:
        ids = []
        if r["statement_only"]:
            ids.append(add("transfer_ch01_ch02", r["occurrence_id"], r["source_id"] or r["eid"], r["statement_only"], "frozen pure transfer witness", "full frozen statement_only field", r["witness_limit"] or r["scope_completeness"], r["source_table"] + ":" + r["logical_row"], r["source_statement_sha256"]))
        transfer_rows.append({**r, "unit_ids": json.dumps(ids), "scope_decision": "PENDING INDIVIDUAL CONTENT REVIEW"})

    write_tsv(OUT / "STATEMENT_UNITS.tsv", atoms, list(atoms[0]))
    write_tsv(OUT / "UNIT_OCCURRENCES.tsv", occurrences, list(occurrences[0]))
    write_tsv(OUT / "MASTER_BOUNDARY_OCCURRENCES.tsv", rows_out, list(rows_out[0]))
    write_tsv(OUT / "STRUCTURAL_OCCURRENCES.tsv", candidate_rows, list(candidate_rows[0]))
    write_tsv(OUT / "CH01_CH02_TRANSFER_OCCURRENCES.tsv", transfer_rows, list(transfer_rows[0]))
    receipt = {
        "at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "actor": "/root/blind_surface_final",
        "model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
        "reasoning_effort": "not separately exposed",
        "human_check": False,
        "stage": "Mechanical isolation of exact statement witnesses; not semantic review or admission.",
        "inputs": [metadata(master_path)] + [metadata(OLD / n) for n in ["MASTER_BOUNDARY_SEARCH_QUEUE.tsv", "EXISTING_STATEMENT_CANDIDATE_OCCURRENCES.tsv", "TRANSFER_OCCURRENCES.tsv"]],
        "counts": {"master_boundary": len(rows_out), "structural": len(candidate_rows), "ch01_ch02_transfers": len(transfer_rows), "exact_literal_statement_units": len(atoms), "unit_occurrences": len(occurrences), "boundary_without_isolated_witness": sum(not json.loads(x["unit_ids"]) for x in rows_out)},
        "isolation_methods": dict(Counter(x["isolation_method"] for x in occurrences)),
        "scope_limit": "Formal/prose/JSON statement isolation does not restore missing hypotheses or a truncated source tail. Title-only units are not mathematical statements. Every original row remains separate.",
        "source_exposure": "The script mechanically parses full retained master witness strings; proof fields and arguments beyond an explicit proof marker are not output to the worker or copied into statement units. Formal statement fields may themselves need content review.",
        "mathematical_admission": False,
        "masters_modified": False,
        "files": [metadata(p) for p in sorted(OUT.glob("*.tsv"))],
    }
    (OUT / "EXTRACTION_RECEIPT.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: receipt[k] for k in ["counts", "isolation_methods"]}, indent=2))

if __name__ == "__main__":
    main()
