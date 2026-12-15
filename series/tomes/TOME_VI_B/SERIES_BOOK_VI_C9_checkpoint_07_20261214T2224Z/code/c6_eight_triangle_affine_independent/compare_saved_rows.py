#!/usr/bin/env python3
"""Post-proof comparison of saved row data only; no arithmetic replay."""
from itertools import permutations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
TOME = HERE.parents[1]
independent = json.loads((HERE / "verification.json").read_text())
source = json.loads(
    (TOME / "code/c6_triangle_affine/source_case_coverage.json").read_text()
)
source_by_id = {f["source_index"]: f for f in source["families"]}


def conjugate(rows, p):
    inverse = [p.index(i) for i in range(3)]
    return tuple(
        tuple(p[f[inverse[i]]] for i in range(3)) for f in rows
    )


families = []
for record in independent["families"]:
    sid = record["source_index"]
    old = source_by_id[sid]
    own_rows = [
        tuple(map(tuple, item["rows"]))
        for item in record["row_cup_certificates"]
    ]
    source_rows = [tuple(map(tuple, row)) for row in old["row_actions"]]
    own_expanded = {
        conjugate(row, p) for row in own_rows
        for p in ((0, 1, 2), (1, 0, 2))
    }
    source_expanded = {
        conjugate(row, p) for row in source_rows
        for p in ((0, 1, 2), (1, 0, 2))
    }
    assert own_expanded == source_expanded
    assert len(own_expanded) == record["root_normalized_realizations"]
    correspondence = []
    for i, row in enumerate(own_rows):
        matches = [
            {"source_row_index": j, "permutation": list(p)}
            for j, candidate in enumerate(source_rows)
            for p in permutations(range(3))
            if conjugate(row, p) == candidate
        ]
        assert len(matches) == 1
        correspondence.append({
            "independent_certificate_index": i, **matches[0]
        })
    families.append({
        "source_index": sid,
        "root_normalized_rows": len(own_expanded),
        "independent_orbits": len(own_rows),
        "source_row_lifts": len(source_rows),
        "exact_expanded_set_equal": True,
        "correspondence": correspondence,
        "source_reported_column_orbits": old["column_orbits"],
        "source_reported_faithful_column_orbits":
            old["counts"]["faithful_column_orbits"],
        "source_reported_full_tables": old["counts"]["full_source_cases"],
    })

result = {
    "scope": "post-proof saved-data row comparison only; no column census "
             "or cup arithmetic rerun",
    "families": families,
    "total_root_normalized_rows":
        sum(f["root_normalized_rows"] for f in families),
    "total_orbits": sum(f["independent_orbits"] for f in families),
}
(HERE / "postproof_row_comparison.json").write_text(
    json.dumps(result, indent=2) + "\n"
)
print(json.dumps(result, indent=2))

