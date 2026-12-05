#!/usr/bin/env python3
"""Reconcile every physical IDEA row without equating versions mathematically."""
import collections
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "source"
OUT = ROOT / "deliverables/records"


def sig(row):
    text = json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode()).hexdigest()


def main():
    rows = []
    seen = {}
    versions = collections.defaultdict(dict)
    roots = {}
    for path in sorted((SRC / "draft").rglob("IDEAS.tsv"), key=lambda f: (len(f.parts), str(f))):
        for line, idea in enumerate(csv.DictReader(path.open(), delimiter="\t"), 2):
            relative = path.relative_to(SRC).as_posix()
            number = len(rows) + 1
            loc = relative + ":" + str(line)
            h = sig(idea)
            idea_id = idea["id"]
            root = len(path.relative_to(SRC).parts) == 3
            if root:
                roots[idea_id] = (h, loc, idea)
            first = seen.get(h)
            versions[idea_id].setdefault(h, (loc, idea))
            row = {"inventory_row_id": f"TA-D{number:05d}", "idea_id": idea_id, "source_location": loc,
                   "record_sha256": h, "first_identical_occurrence": first or loc,
                   "exact_duplicate": "yes" if first else "no", "root_idea_present": "",
                   "root_record_sha256": "", "fields_changed_from_root": "", "version_relation": "",
                   "source_specific_reason": "", "mathematical_status": "No status judgment follows from documentary deduplication."}
            rows.append(row)
            if not first:
                seen[h] = loc
    extensions = {
        "C-GM-06": "The later root/unit version adds the interpretation of radicial localization on perfect tests while retaining the ordinary fppf infinitesimal kernel. The reviewed-input version omits that sentence.",
        "C-GM-07": "The later root/unit version adds the logarithmic-square intermediate quotient, path quotient, real-analytic tangent comparison and Weil–Petersson obstruction to holomorphic Fuchsian variation, with corresponding examples. The before-root-audit snapshot stops before these additions.",
        "C-GM-08": "The later root/unit version adds the Azumaya/divided-square/symmetric-square descriptions, perfect Killing form after inverting 2, additive jet pushforward, full connection, Killing determinant and cubic identities. The before-root-audit snapshot omits those additions.",
    }
    for row in rows:
        idea_id, h = row["idea_id"], row["record_sha256"]
        _, idea = versions[idea_id][h]
        root = roots.get(idea_id)
        row["root_idea_present"] = "yes" if root else "no"
        if root:
            row["root_record_sha256"] = root[0]
            changed = [key for key in sorted(set(idea) | set(root[2])) if idea.get(key) != root[2].get(key)]
            row["fields_changed_from_root"] = " ; ".join(changed)
        else:
            changed = []
        if row["exact_duplicate"] == "yes":
            row["version_relation"] = "exact physical duplicate"
            row["source_specific_reason"] = (f"Every input column at {row['source_location']} equals {row['first_identical_occurrence']}; the latter is the documentary representative. "
                                              "This is the same stored record, not a second result or an independent check.")
        elif root and changed:
            row["version_relation"] = "distinct older text version retained"
            row["source_specific_reason"] = extensions.get(idea_id, "Different input fields require item-specific comparison.") + " No part of this version is discarded by a text-only equivalence claim."
        elif not root:
            row["version_relation"] = "unit-only record absent from root IDEAS"
            row["source_specific_reason"] = (f"The {idea_id} record occurs in b_lefschetz_algebras/IDEAS.tsv and has no same-ID root row; it remains a separate physical and substantive idea record. Its cycle/Lefschetz placement belongs to the Tome B scope comparison.")
        else:
            row["version_relation"] = "current root representative"
            row["source_specific_reason"] = "The complete root record is the first occurrence of this exact text; unit and assembly copies are listed separately where identical."
            if len(versions[idea_id]) > 1:
                row["source_specific_reason"] += " " + extensions[idea_id]
    assert len(rows) == 337 and len(seen) == 162 and len(versions) == 159
    with (OUT / "INVENTORY_IDEA_VERSIONS.tsv").open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, fieldnames=list(rows[0]), delimiter="\t")
        w.writeheader(); w.writerows(rows)
    report = {"physical_rows": len(rows), "exact_distinct_records": len(seen), "exact_duplicate_occurrences": len(rows)-len(seen),
              "distinct_idea_ids": len(versions), "root_idea_ids": len(roots),
              "ids_missing_from_root": sorted(set(versions)-set(roots)),
              "multiple_text_versions": {k: len(v) for k, v in versions.items() if len(v) > 1},
              "independent_mathematical_checks": 0}
    (OUT / "INVENTORY_IDEA_COUNTS.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
