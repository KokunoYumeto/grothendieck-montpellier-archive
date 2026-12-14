#!/usr/bin/env python3
"""Definition-based controls for the frozen fourteen-mark cubic proof.

This program verifies finite label/permutation claims and exact linear
arithmetic.  It does not prove any mapping-class, centralizer, completion,
conjugacy, or GT compatibility assertion.

The character is entered only on pairs involving a mobile point, from
cover monodromy.  Its three remaining values are solved from all six
abelian sphere relations.  Every one of the 6! label permutations is
then tested at both nonzero multipliers in F_3.
"""

from __future__ import annotations

from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path


LABELS = ("b0", "binf", "p", "m1", "m2", "m3")
MOBILES = frozenset(("m1", "m2", "m3"))
COMPLEMENT = frozenset(LABELS) - MOBILES
PAIRS = tuple(combinations(LABELS, 2))
ZERO = (0, 0, 0)
VECTORS = tuple(product(range(3), repeat=3))


def pair(a: str, b: str) -> tuple[str, str]:
    return tuple(sorted((a, b), key=LABELS.index))


def add(*vectors: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(entries) % 3 for entries in zip(*vectors))


def scale(scalar: int, vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(scalar * entry % 3 for entry in vector)


def matrix_multiply(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
              for j in range(len(b[0])))
        for i in range(len(a))
    )


def matrix_vector(a, v):
    return tuple(sum(row[j] * v[j] for j in range(len(v))) for row in a)


def format_vector(vector):
    return [str(entry) if isinstance(entry, Fraction) else entry for entry in vector]


def main() -> None:
    known = {}
    for j, mobile in enumerate(("m1", "m2", "m3")):
        basis = tuple(int(k == j) for k in range(3))
        known[pair("b0", mobile)] = basis
        known[pair("binf", mobile)] = scale(-1, basis)
        known[pair("p", mobile)] = ZERO
    for a, b in combinations(MOBILES, 2):
        known[pair(a, b)] = ZERO

    unknown_pairs = tuple(p for p in PAIRS if p not in known)
    solutions = []
    for values in product(VECTORS, repeat=len(unknown_pairs)):
        candidate = {**known, **dict(zip(unknown_pairs, values))}
        if all(add(*(candidate[pair(a, b)] for b in LABELS if b != a)) == ZERO
               for a in LABELS):
            solutions.append(candidate)
    assert len(solutions) == 1, "Sphere relations must determine one character."
    chi = solutions[0]
    zero_pairs = tuple(p for p in PAIRS if chi[p] == ZERO)
    expected_zero_pairs = {
        pair(a, b) for a, b in combinations(("p", "m1", "m2", "m3"), 2)
    } | {pair("b0", "binf")}
    assert set(zero_pairs) == expected_zero_pairs

    rows = []
    for images in permutations(LABELS):
        permutation = dict(zip(LABELS, images))
        image_mobiles = frozenset(permutation[m] for m in MOBILES)
        disk_partition = image_mobiles in (MOBILES, COMPLEMENT)
        zero_graph = all(
            (chi[p] == ZERO) == (chi[pair(permutation[p[0]], permutation[p[1]])] == ZERO)
            for p in PAIRS
        )
        row = {
            "images_in_label_order": list(images),
            "preserves_unordered_disk_partition": disk_partition,
            "preserves_zero_pair_graph": zero_graph,
            "weighted_character": {},
        }
        for multiplier in (1, 2):
            failures = [
                {
                    "pair": list(p),
                    "original_character": list(chi[p]),
                    "weighted_image_character": list(scale(
                        multiplier, chi[pair(permutation[p[0]], permutation[p[1]])]
                    )),
                }
                for p in PAIRS
                if scale(multiplier, chi[pair(permutation[p[0]], permutation[p[1]])]) != chi[p]
            ]
            row["weighted_character"][str(multiplier)] = {
                "preserves": not failures,
                "failure_count": len(failures),
                "first_failure": failures[0] if failures else None,
            }
        rows.append(row)

    assert len(rows) == 720
    assert len({tuple(row["images_in_label_order"]) for row in rows}) == 720
    zero_graph_count = sum(row["preserves_zero_pair_graph"] for row in rows)
    disk_count = sum(row["preserves_unordered_disk_partition"] for row in rows)
    intersection_count = sum(row["preserves_zero_pair_graph"]
                             and row["preserves_unordered_disk_partition"] for row in rows)
    assert (zero_graph_count, disk_count, intersection_count) == (48, 72, 12)

    survivors = {}
    for multiplier in (1, 2):
        survivors[str(multiplier)] = [
            row["images_in_label_order"] for row in rows
            if row["weighted_character"][str(multiplier)]["preserves"]
            and row["preserves_unordered_disk_partition"]
        ]
    identity = list(LABELS)
    branch_swap = ["binf", "b0", "p", "m1", "m2", "m3"]
    assert survivors["1"] == [identity]
    assert survivors["2"] == [branch_swap]
    exact_character_counts_without_disk = {
        str(multiplier): sum(row["weighted_character"][str(multiplier)]["preserves"]
                             for row in rows)
        for multiplier in (1, 2)
    }
    assert exact_character_counts_without_disk == {"1": 1, "2": 1}
    branch_swap_row = next(row for row in rows if row["images_in_label_order"] == branch_swap)
    assert not branch_swap_row["weighted_character"]["1"]["preserves"]
    assert branch_swap_row["weighted_character"]["2"]["preserves"]

    mobile_negative_rows = [row for row in rows
                            if row["images_in_label_order"][:3] == list(LABELS[:3])
                            and row["images_in_label_order"] != identity]
    assert len(mobile_negative_rows) == 5
    assert all(not row["weighted_character"][str(multiplier)]["preserves"]
               for row in mobile_negative_rows for multiplier in (1, 2))

    sigma = ((0, -1), (1, -1))
    identity_matrix = ((1, 0), (0, 1))
    sigma2 = matrix_multiply(sigma, sigma)
    sigma3 = matrix_multiply(sigma2, sigma)
    assert sigma3 == identity_matrix
    assert sigma != identity_matrix and sigma2 != identity_matrix
    difference = tuple(tuple(sigma[i][j] - identity_matrix[i][j] for j in range(2))
                       for i in range(2))
    determinant = difference[0][0] * difference[1][1] - difference[0][1] * difference[1][0]
    assert determinant == 3

    # Columns are X,Y0,Y1,Y2; rows are the filled x,y coordinates.
    filling_matrix = ((0, 1, 0, -1), (0, 0, 1, -1))
    rho_vector = (Fraction(0), Fraction(1), Fraction(-1, 2), Fraction(-1, 2))
    rho_image = matrix_vector(filling_matrix, rho_vector)
    assert rho_image == (Fraction(3, 2), Fraction(0))
    # h = rho_3/2 avoids any division by two in a finite coefficient ring.
    h_vector = (0, 2, -1, -1)
    h_image = matrix_vector(filling_matrix, h_vector)
    assert h_image == (3, 0)
    inverse_image = tuple(-entry for entry in h_image)
    assert inverse_image == (-3, 0)

    degree_a, degree_c = 2, 6
    degree_A = 0
    positive_word_degree_coefficient = 3 * degree_a + degree_A - degree_c
    inverse_word_degree_coefficient = degree_c - degree_A - 3 * degree_a
    wrong_central_sign_degree_coefficient = 3 * degree_a + degree_A + degree_c
    assert positive_word_degree_coefficient == inverse_word_degree_coefficient == 0
    assert wrong_central_sign_degree_coefficient == 12

    enumeration_digest = sha256(
        json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    report = {
        "scope": "Finite permutation controls and exact linear arithmetic only; no topological proof.",
        "labels": list(LABELS),
        "mobile_disk": sorted(MOBILES),
        "sphere_relation_solutions": len(solutions),
        "character": [{"pair": list(p), "value": list(chi[p])} for p in PAIRS],
        "zero_pair_graph_edges": [list(p) for p in zero_pairs],
        "permutation_count": len(rows),
        "weighted_candidates_checked": 2 * len(rows),
        "zero_pair_graph_stabilizer_order": zero_graph_count,
        "unordered_disk_partition_stabilizer_order": disk_count,
        "intersection_stabilizer_order": intersection_count,
        "exact_character_counts_without_disk": exact_character_counts_without_disk,
        "exact_weighted_character_and_disk_survivors": survivors,
        "branch_swap_control": branch_swap_row,
        "nonidentity_mobile_only_permutations": len(mobile_negative_rows),
        "mobile_negative_controls_at_two_weights": 2 * len(mobile_negative_rows),
        "sigma": sigma,
        "sigma_squared": sigma2,
        "sigma_cubed": sigma3,
        "sigma_minus_identity_determinant": determinant,
        "filling_matrix": filling_matrix,
        "schreier_coefficients_per_rho3": format_vector(rho_vector),
        "filled_coefficients_per_rho3": format_vector(rho_image),
        "schreier_coefficients_per_h_equals_rho3_over_2": h_vector,
        "filled_coefficients_per_h": h_image,
        "inverse_word_coefficients_per_h": inverse_image,
        "full_braid_degree_coefficients_per_h": {
            "a_cubed_A_c_inverse": positive_word_degree_coefficient,
            "c_A_inverse_a_minus_three": inverse_word_degree_coefficient,
            "wrong_positive_central_sign": wrong_central_sign_degree_coefficient,
        },
        "all_720_rows_sha256": enumeration_digest,
        "all_720_permutation_rows": rows,
        "all_assertions_passed": True,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(report, indent=2) + "\n")
    summary = {k: v for k, v in report.items()
               if k not in {"all_720_permutation_rows", "character", "branch_swap_control"}}
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
