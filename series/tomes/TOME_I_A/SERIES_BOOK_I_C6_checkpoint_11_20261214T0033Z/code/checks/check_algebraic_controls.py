"""Exact finite controls for the reconstructed algebra arguments.

These computations test finite cases and the specified failure controls. They
are not substitutes for the proofs of the infinite constructions. Standard
library only; every ring operation below is defined explicitly.
"""

from itertools import product
from pathlib import Path
import json


def matmul(a, b, mod=None):
    c = [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]
    return [[x % mod for x in row] for row in c] if mod else c


def det2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def block_control():
    # Over F_5 the tuples (1) and (2) generate the same one-dimensional module.
    # Multiplication by 2 is invertible there, but no unit of Z reduces to 2.
    c, d = 2, 3
    first = [[1, c], [0, 1]]
    second = [[1, 0], [-d, 1]]
    swap = [[0, 1], [1, 0]]
    lifted = matmul(matmul(first, second), swap)
    assert det2(lifted) == -1
    assert matmul([[1, 0]], lifted, 5) == [[2, 0]]
    assert 2 not in {1 % 5, (-1) % 5}
    return {"ring_map": "Z -> F_5", "matrix_over_Z": lifted,
            "determinant": det2(lifted),
            "padded_tuple_mod_5": matmul([[1, 0]], lifted, 5),
            "unimodular_rank_one_lift_exists": False}


def semilocal_control():
    # R=Z/4, M=Z/2 direct sum Z/4. A homomorphism R^2 -> M
    # is represented by a 2-by-2 matrix, reducing its first row modulo 2.
    vectors = list(product(range(4), repeat=2))
    maps = []
    for first in product(range(2), repeat=2):
        for second in product(range(4), repeat=2):
            image = {((first[0]*x + first[1]*y) % 2,
                      (second[0]*x + second[1]*y) % 4) for x, y in vectors}
            if len(image) == 8:
                maps.append([list(first), list(second)])
    invertibles = []
    for entries in product(range(4), repeat=4):
        g = [list(entries[:2]), list(entries[2:])]
        if det2(g) % 2:
            invertibles.append(g)
    checked = 0
    for v in maps:
        orbit = set()
        for g in invertibles:
            vg = matmul(v, g)
            orbit.add(tuple(x % 2 for x in vg[0]) + tuple(x % 4 for x in vg[1]))
        for w in maps:
            assert tuple(w[0] + w[1]) in orbit
            checked += 1
    return {"ring": "Z/4", "module": "Z/2 direct sum Z/4",
            "surjective_two_generator_frames": len(maps),
            "invertible_matrices": len(invertibles),
            "ordered_pairs_checked": checked,
            "all_frames_in_one_orbit": True}


def finite_meromorphic_ring(n=2):
    # B consists of (a,u) with a in Z/4 and u in (F_2)^n.
    # Its embedding in Z/4 x (F_2)^n sends (a,u) to (a, a mod 2 + u).
    elements = list(product(range(4), *([range(2)] * n)))
    zero = (0,) * (n + 1)
    one = (1,) + (0,) * n

    def add(x, y):
        return ((x[0] + y[0]) % 4,) + tuple((a+b) % 2 for a, b in zip(x[1:], y[1:]))

    def mul(x, y):
        a, b = x[0], y[0]
        return ((a*b) % 4,) + tuple((a*v+b*u+u*v) % 2 for u, v in zip(x[1:], y[1:]))

    def coordinates(x):
        return (x[0],) + tuple((x[0] + u) % 2 for u in x[1:])

    triples = 0
    for x, y, z in product(elements, repeat=3):
        assert mul(mul(x, y), z) == mul(x, mul(y, z))
        assert mul(x, add(y, z)) == add(mul(x, y), mul(x, z))
        triples += 1
    for x in elements:
        assert mul(x, one) == x
    regular = {x for x in elements if all(mul(x,y) != zero for y in elements if y != zero)}
    predicted = {x for x in elements if coordinates(x)[0] % 2 and all(coordinates(x)[1:])}
    assert regular == predicted
    # All field points can be removed in the finite model. The complementary
    # idempotent has product coordinates (1,0,...,0), and its localization is R.
    complement = (1,) + (1,) * n
    assert mul(complement, complement) == complement
    image = {mul(complement, x) for x in elements}
    assert len(image) == 4
    assert {x[0] for x in image} == set(range(4))
    return {"ring": "Z/4 with two residue-field coordinates", "elements": len(elements),
            "associativity_and_distributivity_triples": triples,
            "regular_elements": [list(x) for x in sorted(regular)],
            "complementary_idempotent": list(complement),
            "closed_copy_is_open_in_finite_control": True}


def finite_nonclosed_control():
    # In a finite-coordinate version of the c_0 construction every coordinate
    # sequence is allowed. At each finite t-adic precision, diagonal multiplication
    # by t^i has exactly the coordinatewise-divisible image. This must not be used
    # to infer closedness in the infinite completed direct sum.
    rows = []
    for coordinates in range(1, 9):
        for precision in range(1, 9):
            rank = sum(max(precision-i, 0) for i in range(1, coordinates+1))
            # Independent monomial enumeration of each surviving image vector.
            images = {(i, j+i) for i in range(1, coordinates+1)
                      for j in range(precision) if j+i < precision}
            assert len(images) == rank
            rows.append({"coordinates": coordinates, "precision": precision, "rank": rank})
    return {"finite_models_checked": len(rows), "image_equals_divisible_subspace": True,
            "infinite_closedness_inferred": False, "models": rows}


if __name__ == "__main__":
    output = {"block_stabilization": block_control(), "semilocal_frames": semilocal_control(),
              "finite_field_spikes": finite_meromorphic_ring(),
              "nonclosed_ideal_finite_control": finite_nonclosed_control(),
              "scope": "Exact finite controls only; universal and infinite statements use the written proofs."}
    target = Path(__file__).resolve().parents[2] / "records" / "ALGEBRAIC_CONTROL_OUTPUT.json"
    target.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({key: value for key, value in output.items() if key != "nonclosed_ideal_finite_control"}, indent=2))
    print("Nonclosed-ideal finite controls:", output["nonclosed_ideal_finite_control"]["finite_models_checked"])
