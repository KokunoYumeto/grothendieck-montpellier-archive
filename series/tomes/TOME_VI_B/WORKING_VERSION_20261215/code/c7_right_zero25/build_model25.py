#!/usr/bin/env python3
"""Build the right-zero-corner 25-arrow model and its actual retraction.

The CP2 homotopy type of the input 22-arrow category is the established
input theorem. This checks the new finite category, its two functors,
and the natural transformation proving their homotopy equivalence.
"""

from pathlib import Path
import hashlib
import itertools
import json


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "code/c6_cp2_category22_independent/category22_definition.json"
OUTPUT = Path(__file__).resolve().parent
raw = INPUT.read_bytes()
old = json.loads(raw)
assert old["objects"] == [0, 1]
assert old["identities"] == [0, 1]
assert len(old["arrow_names"]) == 22
old_table = old["multiplication_table"]


def category_check(source, target, identities, table):
    n = len(source)
    assert len(target) == n and len(table) == n
    pair_count = 0
    for g, f in itertools.product(range(n), repeat=2):
        composed = table[g][f]
        if source[g] != target[f]:
            assert composed == -1, ("untyped product", g, f, composed)
            continue
        pair_count += 1
        assert 0 <= composed < n
        assert source[composed] == source[f]
        assert target[composed] == target[g]
    for f in range(n):
        assert table[identities[target[f]]][f] == f
        assert table[f][identities[source[f]]] == f
    triples = 0
    for h, g, f in itertools.product(range(n), repeat=3):
        if source[h] == target[g] and source[g] == target[f]:
            triples += 1
            assert table[h][table[g][f]] == table[table[h][g]][f], (
                "associativity", h, g, f
            )
    return {"composable_pairs": pair_count, "composable_triples": triples}


old_checks = category_check(
    old["source"], old["target"], old["identities"], old_table
)
assert old_checks == {"composable_pairs": 382, "composable_triples": 6862}

source = old["source"] + [1, 1, 1]
target = old["target"] + [1, 1, 1]
names = old["arrow_names"] + ["p_0", "p_1", "p_2"]
table = [[-1] * 25 for _ in range(25)]
for g, f in itertools.product(range(22), repeat=2):
    table[g][f] = old_table[g][f]

right_zero = [22, 23, 24]
sink_corner = [1] + right_zero
states = [i for i in range(22) if source[i] == 0 and target[i] == 1]
assert states == [19, 20, 21]
for p in right_zero:
    table[1][p] = table[p][1] = p
    for q in right_zero:
        table[p][q] = q
    for s in states:
        table[p][s] = s
new_checks = category_check(source, target, [0, 1], table)
assert new_checks == {"composable_pairs": 406, "composable_triples": 7132}

# F collapses the sink monoid to its identity; J includes the old category.
F = list(range(22)) + [1, 1, 1]
J = list(range(22))


def functor_check(domain_source, domain_target, domain_table,
                  codomain_source, codomain_target, codomain_table, arrow_map):
    for f in range(len(arrow_map)):
        assert codomain_source[arrow_map[f]] == domain_source[f]
        assert codomain_target[arrow_map[f]] == domain_target[f]
    count = 0
    for g, f in itertools.product(range(len(arrow_map)), repeat=2):
        gf = domain_table[g][f]
        if gf >= 0:
            count += 1
            assert arrow_map[gf] == codomain_table[arrow_map[g]][arrow_map[f]]
    return count


F_checks = functor_check(
    source, target, table, old["source"], old["target"], old_table, F
)
J_checks = functor_check(
    old["source"], old["target"], old_table, source, target, table, J
)
assert all(F[J[f]] == f for f in range(22))
JF = [J[F[f]] for f in range(25)]
eta = [0, 22]  # eta: J F => identity; its target component is p_0.
for f in range(25):
    assert table[f][eta[source[f]]] == table[eta[target[f]]][JF[f]]

# Negative controls for the finite verification and the comparison functor.
bad_product = [row[:] for row in table]
bad_product[22][23] = 22
associativity_witness = None
for h, g, f in itertools.product(sink_corner, repeat=3):
    if bad_product[h][bad_product[g][f]] != bad_product[bad_product[h][g]][f]:
        associativity_witness = [h, g, f]
        break
assert associativity_witness is not None
bad_action = [row[:] for row in table]
bad_action[23][19] = 20
assert F[bad_action[23][19]] != old_table[F[23]][F[19]]

model = {
    "attribution": "GPT-6 Astra Pro; SERIES_BOOK_VI_C7; TOME_VI_B",
    "construction": "Trivial left action of the identity-adjoined three-element right-zero band on the established three-state ordinary CP2 model.",
    "objects": [0, 1],
    "identities": [0, 1],
    "arrow_names": names,
    "source": source,
    "target": target,
    "composition_convention": "table[g][f] = g after f; -1 means not composable",
    "multiplication_table": table,
    "source_corner_labels": [i for i in range(25) if source[i] == target[i] == 0],
    "sink_corner_labels": sink_corner,
    "cross_arrow_labels": states,
    "collapse_functor_to_category22": {"object_map": [0, 1], "arrow_map": F},
    "section_functor_from_category22": {"object_map": [0, 1], "arrow_map": J},
    "natural_transformation_section_collapse_to_identity": eta,
    "input_category_relative_path": str(INPUT.relative_to(ROOT)),
    "input_category_sha256": hashlib.sha256(raw).hexdigest(),
}
summary = {
    "verdict": "The literal 25-arrow category, the two functors, FJ=identity, and eta:JF=>identity all verify. The CP2 type of the input category is an established theorem, not recomputed here.",
    "source_corner_size": 18,
    "sink_corner_size": 4,
    "cross_states": 3,
    "total_arrows": 25,
    "category_checks": new_checks,
    "collapse_composition_checks": F_checks,
    "section_composition_checks": J_checks,
    "naturality_equations": 25,
    "negative_controls": {
        "changed_right_zero_product_associativity_witness": associativity_witness,
        "changed_left_action_functor_failure": [23, 19],
    },
    "scope": "One explicit upper-bound model; no lower-bound census or coverage claim.",
}
OUTPUT.mkdir(parents=True, exist_ok=True)
(OUTPUT / "category25_definition.json").write_text(json.dumps(model, indent=2) + "\n")
(OUTPUT / "construction_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary, indent=2))
