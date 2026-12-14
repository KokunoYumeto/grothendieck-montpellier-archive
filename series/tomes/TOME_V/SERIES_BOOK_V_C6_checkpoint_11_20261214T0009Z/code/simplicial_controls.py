#!/usr/bin/env python3
"""Definition-based finite controls for BV-E-003954--003955 / SA21-C09--C10.

The checks certify the stated finite examples, not the arbitrary-poset
theorem. Booleanity is checked by computing lattice operations from the
order, both distributive laws, and complements. Atom-set maps and global
meets are checked separately.
"""
from __future__ import annotations

from itertools import combinations, product
from pathlib import Path
import hashlib
import json


def label(value):
    if isinstance(value, frozenset):
        return "{" + ",".join(sorted(value)) + "}"
    return str(value)


def powerset(values):
    values = tuple(values)
    return {
        frozenset(choice)
        for size in range(len(values) + 1)
        for choice in combinations(values, size)
    }


def order_from_covers(elements, covers):
    relation = {(x, x) for x in elements} | set(covers)
    changed = True
    while changed:
        extra = {
            (x, z)
            for x, y in relation
            for y2, z in relation
            if y == y2
        } - relation
        changed = bool(extra)
        relation |= extra
    return relation


def analyse_order(elements, relation, zero):
    elements = tuple(elements)
    assert len(set(elements)) == len(elements)
    assert zero in elements
    le = lambda x, y: (x, y) in relation
    assert all(le(x, x) for x in elements)
    assert all(x == y for x, y in relation if le(y, x))
    assert all(le(x, z) for x, y in relation for y2, z in relation if y == y2)
    assert all(le(zero, x) for x in elements)

    def lower_bounds(x, y, domain):
        return [z for z in domain if le(z, x) and le(z, y)]

    def upper_bounds(x, y, domain):
        return [z for z in domain if le(x, z) and le(y, z)]

    def greatest(values):
        return [z for z in values if all(le(w, z) for w in values)]

    def least(values):
        return [z for z in values if all(le(z, w) for w in values)]

    atoms = [
        a for a in elements if a != zero
        and not any(z != zero and z != a and le(z, a) for z in elements)
    ]
    vertex_sets = {x: frozenset(a for a in atoms if le(a, x)) for x in elements}
    intervals = {}
    for top in elements:
        domain = [x for x in elements if le(x, top)]
        meets = {}
        joins = {}
        for x, y in product(domain, repeat=2):
            meet = greatest(lower_bounds(x, y, domain))
            join = least(upper_bounds(x, y, domain))
            assert len(meet) == 1, (top, x, y, "local meet")
            assert len(join) == 1, (top, x, y, "local join")
            meets[x, y] = meet[0]
            joins[x, y] = join[0]
        for x, y, z in product(domain, repeat=3):
            assert meets[x, joins[y, z]] == joins[meets[x, y], meets[x, z]]
            assert joins[x, meets[y, z]] == meets[joins[x, y], joins[x, z]]
        complements = {}
        for x in domain:
            choices = [
                y for y in domain
                if meets[x, y] == zero and joins[x, y] == top
            ]
            assert len(choices) == 1, (top, x, "complement")
            complements[x] = choices[0]
        local_atoms = [
            a for a in domain if a != zero
            and not any(z != zero and z != a and le(z, a) for z in domain)
        ]
        assert set(local_atoms) == set(vertex_sets[top])
        image = [vertex_sets[x] for x in domain]
        assert len(set(image)) == len(domain)
        assert set(image) == powerset(local_atoms)
        assert all(
            le(x, y) == (vertex_sets[x] <= vertex_sets[y])
            for x, y in product(domain, repeat=2)
        )
        intervals[label(top)] = {
            "elements": [label(x) for x in domain],
            "boolean_rank": len(local_atoms),
            "ordered_pairs_checked": len(domain) ** 2,
            "ordered_triples_checked_for_each_distributive_law": len(domain) ** 3,
            "complements": {label(x): label(y) for x, y in complements.items()},
            "atom_map_is_order_isomorphism_to_powerset": True,
        }

    failures = []
    meet_table = {}
    for x, y in product(elements, repeat=2):
        bounds = lower_bounds(x, y, elements)
        choices = greatest(bounds)
        if len(choices) != 1:
            maximal = [
                z for z in bounds
                if not any(z != w and le(z, w) for w in bounds)
            ]
            failures.append({
                "pair": [label(x), label(y)],
                "common_lower_bounds": [label(z) for z in bounds],
                "maximal_common_lower_bounds": [label(z) for z in maximal],
            })
        else:
            m = choices[0]
            assert vertex_sets[m] == vertex_sets[x] & vertex_sets[y]
            meet_table[label(x) + "|" + label(y)] = str(m)

    collisions = [
        [label(x), label(y)]
        for x, y in combinations(elements, 2)
        if vertex_sets[x] == vertex_sets[y]
    ]
    injective = not collisions
    assert (not failures) == injective
    reconstructed = set(vertex_sets.values())
    assert all(powerset(face) <= reconstructed for face in reconstructed)
    if injective:
        inverse = {face: x for x, face in vertex_sets.items()}
        assert all(inverse[vertex_sets[x]] == x for x in elements)
        assert all(vertex_sets[inverse[face]] == face for face in reconstructed)
        assert all(
            le(x, y) == (vertex_sets[x] <= vertex_sets[y])
            for x, y in product(elements, repeat=2)
        )
        assert all(
            inverse[vertex_sets[x] & vertex_sets[y]]
            == greatest(lower_bounds(x, y, elements))[0]
            for x, y in product(elements, repeat=2)
        )
    return {
        "element_count": len(elements),
        "order_relation_count": len(relation),
        "atoms": [label(a) for a in atoms],
        "vertex_sets": {
            label(x): sorted(label(a) for a in vertex_sets[x]) for x in elements
        },
        "principal_intervals": intervals,
        "global_meet_failures": failures,
        "atom_set_collisions": collisions,
        "global_meet_exists_for_all_pairs": not failures,
        "global_atom_map_injective": injective,
        "reconstructed_face_count": len(reconstructed),
    }


def complex_from_facets(facets):
    faces = {frozenset()}
    for facet in facets:
        faces |= powerset(facet)
    return faces


def analyse_complex(facets):
    faces = complex_from_facets(facets)
    elements = sorted(faces, key=lambda x: (len(x), sorted(x)))
    relation = {(x, y) for x in elements for y in elements if x <= y}
    result = analyse_order(elements, relation, frozenset())
    assert not result["global_meet_failures"]
    assert not result["atom_set_collisions"]
    assert result["reconstructed_face_count"] == len(faces)
    return result


def analyse_square():
    """Check the literal maquette axioms on the square's face order."""
    zero = "0"
    vertices = [f"v{i}" for i in range(4)]
    edges = [f"e{i}" for i in range(4)]
    elements = [zero, *vertices, *edges, "q"]
    covers = [(zero, vertex) for vertex in vertices]
    covers += [
        pair for i, edge in enumerate(edges)
        for pair in [(vertices[i], edge), (vertices[(i + 1) % 4], edge)]
    ]
    covers += [(edge, "q") for edge in edges]
    relation = order_from_covers(elements, covers)
    le = lambda x, y: (x, y) in relation
    assert all(x == y for x, y in relation if le(y, x))
    assert all(le(x, z) for x, y in relation for y2, z in relation if y == y2)
    meets, joins = {}, {}
    for x, y in product(elements, repeat=2):
        lower = [z for z in elements if le(z, x) and le(z, y)]
        upper = [z for z in elements if le(x, z) and le(y, z)]
        meet = [z for z in lower if all(le(w, z) for w in lower)]
        join = [z for z in upper if all(le(z, w) for w in upper)]
        assert len(meet) == len(join) == 1
        meets[x, y], joins[x, y] = meet[0], join[0]

    nonzero = elements[1:]
    predecessors = {}
    for x in nonzero:
        proper = [y for y in nonzero if y != x and le(y, x)]
        maximal = [
            y for y in proper
            if not any(y != z and le(y, z) for z in proper)
        ]
        assert not proper or len(maximal) >= 2, ("At simp 1", x)
        predecessors[x] = maximal
    for x, y in product(nonzero, repeat=2):
        lower = [z for z in nonzero if le(z, x) and le(z, y)]
        if lower:
            assert meets[x, y] != zero
            assert all(le(z, meets[x, y]) for z in lower)
        else:
            assert meets[x, y] == zero

    local_boolean = {}
    for top in elements:
        domain = [x for x in elements if le(x, top)]
        distributive = all(
            meets[x, joins[y, z]] == joins[meets[x, y], meets[x, z]]
            and joins[x, meets[y, z]] == meets[joins[x, y], joins[x, z]]
            for x, y, z in product(domain, repeat=3)
        )
        complemented = all(
            any(meets[x, y] == zero and joins[x, y] == top for y in domain)
            for x in domain
        )
        local_boolean[top] = distributive and complemented
    assert all(local_boolean[x] for x in elements if x != "q")
    assert not local_boolean["q"]
    x, y, z = "v0", "v1", "v3"
    left = meets[x, joins[y, z]]
    right = joins[meets[x, y], meets[x, z]]
    assert left == "v0" and right == zero
    return {
        "nonempty_cells": len(nonzero),
        "augmented_elements": len(elements),
        "cover_relations": covers,
        "all_ordered_pair_lattice_queries_checked": len(elements) ** 2,
        "universal_compatibility_is_the_maquette_convention": True,
        "At_pol_1": True,
        "At_simp_1": True,
        "maximal_proper_nonempty_faces": predecessors,
        "boolean_principal_intervals": local_boolean,
        "top_interval_cardinality": len(elements),
        "top_atom_count": len(vertices),
        "distributivity_failure": {
            "x": x, "y": y, "z": z,
            "x_meet_y_join_z": left,
            "x_meet_y_join_x_meet_z": right,
        },
        "abstract_simplicial_recognition_condition_fails": True,
    }


def main():
    elements = ("0", "a", "b", "e", "f")
    covers = [
        ("0", "a"), ("0", "b"),
        ("a", "e"), ("b", "e"), ("a", "f"), ("b", "f"),
    ]
    counterexample = analyse_order(
        elements, order_from_covers(elements, covers), "0"
    )
    assert counterexample["atom_set_collisions"] == [["e", "f"]]
    assert {
        tuple(row["pair"]) for row in counterexample["global_meet_failures"]
    } == {("e", "f"), ("f", "e")}
    assert all(
        row["maximal_common_lower_bounds"] == ["a", "b"]
        for row in counterexample["global_meet_failures"]
    )
    result = {
        "scope": "Exact exhaustive order checks on the explicitly listed finite examples.",
        "counterexample": counterexample,
        "positive_empty_complex": analyse_complex([]),
        "positive_nonpure_complex": analyse_complex([
            ("a", "b", "c"), ("c", "d"), ("e",)
        ]),
        "square_counterexample_to_polyhedral_plus_predecessor_criterion":
            analyse_square(),
        "all_assertions_passed": True,
        "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    destination = Path(__file__).with_name("simplicial_control_results.json")
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "output": str(destination),
        "counterexample_elements": counterexample["element_count"],
        "counterexample_principal_intervals_boolean": len(
            counterexample["principal_intervals"]
        ),
        "counterexample_missing_meet_pairs": len(
            counterexample["global_meet_failures"]
        ),
        "positive_nonpure_face_count": result[
            "positive_nonpure_complex"
        ]["element_count"],
        "square_augmented_elements": result[
            "square_counterexample_to_polyhedral_plus_predecessor_criterion"
        ]["augmented_elements"],
        "all_assertions_passed": True,
    }))


if __name__ == "__main__":
    main()
