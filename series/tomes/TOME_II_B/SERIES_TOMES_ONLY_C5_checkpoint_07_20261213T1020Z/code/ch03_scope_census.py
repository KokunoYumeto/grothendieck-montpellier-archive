#!/usr/bin/env python3
"""Documentary Chapter 3 census, preserving statement-only proof exposure.

This program reads source bytes but never emits inherited proof bodies.
It does not edit the inventory or assert semantic equivalence/admission.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import csv
import json
import re

BASE = Path(__file__).resolve().parents[2]
OUT = BASE / "TOME_II_B/records/research"
DRAFT = Path("source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book")
CANON = Path("source/volumes/VOL_III_A_MOTIVES/papers/chow_relations/VOL_III_A_MOTIVES_papers_chow_relations.tex")
UNITS = ["b_chow_relations", "b_chow_geometric_cases", "b_chow_surfaces_k3"]
FORMAL = {"mainthm", "theorem", "proposition", "lemma", "corollary", "definition"}
hashes = {}


def read(path):
    contents = (BASE / path).read_bytes()
    hashes[str(path)] = sha256(contents).hexdigest()
    return contents.decode()


def tsv(path):
    return list(csv.DictReader(read(path).splitlines(keepends=True), delimiter="\t"))


def write(name, rows, columns):
    with (OUT / name).open("w") as f:
        writer = csv.DictWriter(f, fieldnames=columns, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows({key: row.get(key, "") for key in columns} for row in rows)


def proof_trim(text):
    marker = re.search(r"\\+begin\{proof\}|(?:^|\n)\s*Proof\.", text)
    return (text[:marker.start()].rstrip(), "trimmed at explicit proof marker") if marker else (text, "no explicit proof marker in statement field")


def extract_formal(path):
    text = read(path)
    tokens = list(re.finditer(r"\\(begin|end)\{([^}]+)\}", text))
    stack = []
    rows = []
    boundaries = []
    for token in tokens:
        action, env = token.groups()
        if action == "begin":
            stack.append((env, token.start(), token.end(), "proof" in [v[0] for v in stack]))
            continue
        if not stack or stack[-1][0] != env:
            raise RuntimeError(f"Environment mismatch {path}:{text.count(chr(10),0,token.start())+1} {env}")
        _, start, body_start, in_proof = stack.pop()
        if env not in FORMAL | {"example", "remark"} or in_proof:
            continue
        raw = text[start:token.end()]
        labels = re.findall(r"\\label\{([^}]+)\}", raw)
        title_match = re.match(r"\s*\[([^\]]*)\]", text[body_start:])
        row = {
            "occurrence_id": "CH03-TEX-" + sha256((str(path) + ":" + str(start)).encode()).hexdigest()[:14],
            "source_file": str(path), "source_sha256": hashes[str(path)],
            "start_line": text.count("\n", 0, start) + 1,
            "end_line": text.count("\n", 0, token.end()) + 1,
            "environment": env, "label": labels[0] if labels else "",
            "title": title_match.group(1) if title_match else "",
            "statement": raw,
            "classification": "formal statement; current proof admission not inferred",
        }
        if env in {"example", "remark"}:
            row["statement"] = ""
            row["classification"] = "argument-bearing boundary/example; body deliberately not emitted by this statement-only extractor"
            boundaries.append(row)
        else:
            if re.search(r"\\begin\{proof\}", raw):
                raise RuntimeError(f"Nested proof in a purported statement {path} {row['label']}")
            rows.append(row)
    return rows, boundaries


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    declarations, boundaries = [], []
    for path in [CANON] + [DRAFT / (unit + ".tex") for unit in UNITS]:
        a, b = extract_formal(path)
        declarations.extend(a)
        boundaries.extend(b)
    columns = ["occurrence_id", "source_file", "source_sha256", "start_line", "end_line",
               "environment", "label", "title", "statement", "classification"]
    write("CH03_FORMAL_STATEMENTS_ONLY.tsv", declarations, columns)
    write("CH03_ARGUMENT_BOUNDARIES.tsv", boundaries, columns)

    results, ideas, literature = [], [], []
    selected_result_ids = set()
    for unit in UNITS:
        for i, row in enumerate(tsv(DRAFT / unit / "RESULTS_CITED.tsv"), 2):
            selected_result_ids.add(row["id"])
            statement, exposure = proof_trim(row["statement"])
            results.append({"occurrence_id": f"CH03-RESULT-{unit}-{i}",
                            "source_file": str(DRAFT / unit / "RESULTS_CITED.tsv"),
                            "source_line": i, "unit": unit,
                            **{k: row[k] for k in ["id", "status", "paper", "identifier", "theorem", "section"]},
                            "statement": statement, "exposure_filter": exposure})
        for i, row in enumerate(tsv(DRAFT / unit / "IDEAS.tsv"), 2):
            ideas.append({"occurrence_id": f"CH03-IDEA-{unit}-{i}",
                          "source_file": str(DRAFT / unit / "IDEAS.tsv"),
                          "source_line": i, "unit": unit, **row})
        for i, row in enumerate(tsv(DRAFT / unit / "LITERATURE.tsv"), 2):
            literature.append({"occurrence_id": f"CH03-LIT-{unit}-{i}",
                               "source_file": str(DRAFT / unit / "LITERATURE.tsv"),
                               "source_line": i, "unit": unit, **row,
                               "current_reading_status": "inherited claimed input; fresh exact-source receipt required unless separately joined"})
    write("CH03_RESULT_LEDGER_STATEMENTS.tsv", results,
          ["occurrence_id", "source_file", "source_line", "unit", "id", "statement", "status", "paper", "identifier", "theorem", "section", "exposure_filter"])
    write("CH03_IDEA_SCOPE_CENSUS.tsv", ideas,
          ["occurrence_id", "source_file", "source_line", "unit", "id", "cotes_scans", "section", "what_the_reader_learns", "example_and_what_it_computes"])
    write("CH03_KNOWN_INPUT_LEDGER.tsv", literature,
          ["occurrence_id", "source_file", "source_line", "unit", "work", "statement_used", "section", "where_read", "current_reading_status"])

    transfers = [r for r in tsv(Path("TOME_II_B/records/CH01_IDEA_AND_SUPPLEMENT_DECISIONS.tsv"))
                 if re.search(r"Chapter\s*3\b", r["target_destination"])]
    write("CH03_CH01_TRANSFER_OBLIGATIONS.tsv", transfers, list(transfers[0]))
    inventory = tsv(Path("TOME_II_B/INVENTORY.tsv"))
    inventory_by_id = {r["source_id"]: r for r in inventory}
    certain_ids = set(selected_result_ids)
    certain_rows = set()
    for row in transfers:
        certain_ids.add(row["source_id"])
        certain_rows.update(re.findall(r"(?:IDX-\d+|IDEA-[a-f0-9]+|ADD-[a-f0-9]+)",row["inventory_rows"]))
    library = {}
    for i, line in enumerate(read(Path("source/index/LIBRARY_UNITS.jsonl")).splitlines(), 1):
        row = json.loads(line)
        library[row["id"]] = (i,row)
        if "chow_relations" in row.get("chapter", ""):
            certain_ids.add(row["id"])
    selected_inventory = []
    for row in inventory:
        basis = []
        if re.search(r"Chapter\s*3\b", row["place"]): basis.append("current explicit Chapter3 placement")
        if row["source_id"] in certain_ids: basis.append("exact source ID in selected corpus/transfer")
        if row["row_id"] in certain_rows: basis.append("exact row ID in Chapter1 transfer")
        if not basis: continue
        statement, filter_note = proof_trim(row["statement"])
        if row["source_id"] in library:
            line, lib = library[row["source_id"]]
            statement, filter_note = proof_trim(lib.get("statement", statement))
            statement_locator = f"source/index/LIBRARY_UNITS.jsonl:{line}:statement"
        else:
            statement_locator = f"TOME_II_B/INVENTORY.tsv:{row['row_id']}:statement"
        selected_inventory.append({"row_id": row["row_id"], "source_id": row["source_id"],
                                   "kind": row["kind"], "statement": statement,
                                   "statement_locator": statement_locator,
                                   "current_place": row["place"], "current_printed_label": row["printed_label"],
                                   "inclusion_basis": "; ".join(basis), "exposure_filter": filter_note,
                                   "census_disposition": "retained exact occurrence; new chapter admission not inferred"})
    write("CH03_INDEX_SCOPE_CENSUS.tsv", selected_inventory,
          ["row_id", "source_id", "kind", "statement", "statement_locator", "current_place", "current_printed_label", "inclusion_basis", "exposure_filter", "census_disposition"])

    # Literal joins: preserve distinct occurrence identities and their strings.
    by_label = defaultdict(list)
    for row in selected_inventory:
        for statement in declarations:
            label = statement["label"]
            if label and (row["source_id"].endswith(":" + label) or label in row["statement"]):
                by_label[statement["occurrence_id"]].append(row)
    joins = []
    for statement in declarations:
        for row in by_label[statement["occurrence_id"]]:
            joins.append({"tex_occurrence_id": statement["occurrence_id"], "label": statement["label"],
                          "row_id": row["row_id"], "source_id": row["source_id"],
                          "join_type": "literal label documentary match; full-scope comparison still required"})
    write("CH03_LITERAL_STATEMENT_INDEX_JOINS.tsv", joins,
          ["tex_occurrence_id", "label", "row_id", "source_id", "join_type"])

    # Bibliographic occurrence keys and exact optional locators, not proof text.
    citations = []
    pattern = re.compile(r"\\cite\w*\*?(?:\s*\[[^\]]*\]){0,2}\s*\{([^}]+)\}")
    for path in [CANON] + [DRAFT / (unit + ".tex") for unit in UNITS]:
        text = read(path)
        for match in pattern.finditer(text):
            citations.append({"source_file": str(path), "source_line": text.count("\n",0,match.start())+1,
                              "citation_command": match.group(), "keys": match.group(1),
                              "exposure": "citation token only; surrounding proof body not emitted"})
    write("CH03_CITATION_OCCURRENCES.tsv", citations,
          ["source_file", "source_line", "citation_command", "keys", "exposure"])

    receipt = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "counts": {"formal_declarations": len(declarations), "argument_boundaries": len(boundaries),
                   "unit_result_occurrences": len(results), "unit_idea_occurrences": len(ideas),
                   "unit_known_input_occurrences": len(literature), "Chapter1_transfer_occurrences": len(transfers),
                   "selected_inventory_rows": len(selected_inventory), "literal_joins": len(joins),
                   "citation_occurrences": len(citations)},
        "not_distinct_theorem_counts": True,
        "scope_limit": "Complete mechanical census of named four-TeX/three-ledger corpus and exact transfers/current placements; semantic/index search and manuscript-leaf coverage remain separate tasks.",
        "proof_exposure": "Only formal declarations emitted; example/remark bodies withheld; result key_step and library proof/check bodies never emitted by this program.",
        "source_hashes": hashes,
    }
    (OUT / "CH03_SCOPE_CENSUS_RECEIPT.json").write_text(json.dumps(receipt,indent=2)+"\n")
    print(json.dumps(receipt["counts"]))


if __name__ == "__main__":
    main()
