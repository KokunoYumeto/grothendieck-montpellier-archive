#!/usr/bin/env python3
"""Exact, definition-based finite controls for two full Clifford arguments.

No numerical linear algebra, external source, project theorem, or cached answer
is used. Clifford products are defined by the basis relations. Covariant and
centralizer dimensions are computed independently from their linear equations.
All ranks use rational Gaussian elimination. These finite controls check proof
mechanisms and detect the stated mutants; they do not prove the all-rank results.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import time


def rank(vectors):
    pivots = {}
    for raw in vectors:
        v = {k: Fraction(c) for k, c in raw.items() if c}
        while v:
            p = min(v)
            if p not in pivots:
                t = v[p]
                pivots[p] = {k: c / t for k, c in v.items()}
                break
            t = v[p]
            for k, c in pivots[p].items():
                v[k] = v.get(k, 0) - t * c
                if not v[k]:
                    v.pop(k, None)
    return len(pivots)


class Signs:
    """Solve equations x_i = +/- x_j and x_i = 0 over Q."""

    def __init__(self, n):
        self.parent = list(range(n))
        self.sign = [1] * n
        self.zero = [False] * n
        self.size = [1] * n

    def find(self, x):
        if self.parent[x] != x:
            p = self.parent[x]
            root, s = self.find(p)
            self.sign[x] *= s
            self.parent[x] = root
        return self.parent[x], self.sign[x]

    def kill(self, x):
        self.zero[self.find(x)[0]] = True

    def equal(self, x, y, relation):
        rx, sx = self.find(x)
        ry, sy = self.find(y)
        if rx == ry:
            if sx != relation * sy:
                self.zero[rx] = True
            return
        if self.size[rx] > self.size[ry]:
            rx, ry = ry, rx
            sx, sy = sy, sx
        self.parent[rx] = ry
        self.sign[rx] = relation * sy * sx
        self.zero[ry] = self.zero[rx] or self.zero[ry]
        self.size[ry] += self.size[rx]

    def row(self, terms):
        terms = {k: c for k, c in terms.items() if c}
        if not terms:
            return
        if len(terms) == 1:
            self.kill(next(iter(terms)))
            return
        assert len(terms) == 2
        (x, a), (y, b) = terms.items()
        assert a in (-1, 1) and b in (-1, 1)
        self.equal(x, y, -b * a)

    def dimension(self):
        roots = {self.find(i)[0] for i in range(len(self.parent))}
        return sum(not self.zero[r] for r in roots)


class Clifford:
    def __init__(self, diagonal):
        self.q = tuple(Fraction(t) for t in diagonal)
        self.n = len(self.q)
        self.dimension = 1 << self.n

    def mul(self, a, b):
        inversions = sum((b & ((1 << i) - 1)).bit_count()
                         for i in range(self.n) if a & (1 << i))
        c = Fraction((-1) ** inversions)
        common = a & b
        for i in range(self.n):
            if common & (1 << i):
                c *= self.q[i]
        return a ^ b, c

    def sandwich(self, a, x, b):
        t, c = self.mul(a, x)
        u, d = self.mul(t, b)
        return u, c * d

    def operator(self, a, b, basis):
        lookup = {v: i for i, v in enumerate(basis)}
        result = []
        for x in basis:
            y, c = self.sandwich(a, x, b)
            assert y in lookup
            result.append((lookup[y], c))
        return tuple(result)


def compose(a, b):
    return tuple((a[k][0], c * a[k][1]) for k, c in b)


def scaled(a, t):
    return tuple((k, c * t) for k, c in a)


def identity(n):
    return tuple((i, Fraction(1)) for i in range(n))


def op_vector(a):
    n = len(a)
    return {r * n + c: t for c, (r, t) in enumerate(a) if t}


def canonical(a):
    t = a[0][1]
    assert t in (-1, 1)
    return scaled(a, t), t


def commuting(a, b):
    return compose(a, b) == compose(b, a)


def anticommuting(a, b):
    return compose(a, b) == scaled(compose(b, a), -1)


def volume_mask(start, m):
    return ((1 << m) - 1) << start


def lie_generators(m, e):
    return [(s * m + i, s * m + j)
            for s in range(e) for i in range(m) for j in range(i + 1, m)]


def rotation(mask, i, j):
    """The derivation e_i -> -e_j, e_j -> e_i on Clifford blades."""
    bi, bj = (mask >> i) & 1, (mask >> j) & 1
    if bi == bj:
        return None
    between = ((1 << j) - 1) ^ ((1 << (i + 1)) - 1)
    coefficient = (-1 if bi else 1) * (-1) ** ((mask & between).bit_count())
    return mask ^ (1 << i) ^ (1 << j), coefficient


def covariant_dimension(m, e, auxiliary=False, orthogonal=False):
    n = m * e
    dimension = 1 << (n + int(auxiliary))
    equations = Signs(n * dimension)
    for i, j in lie_generators(m, e):
        for k in range(n):
            input_rotation = (j, -1) if k == i else ((i, 1) if k == j else None)
            for out in range(dimension):
                terms = {}
                rotated = rotation(out, i, j)
                if rotated:
                    previous, coefficient = rotated
                    terms[k * dimension + previous] = -coefficient
                if input_rotation:
                    other, coefficient = input_rotation
                    index = other * dimension + out
                    terms[index] = terms.get(index, 0) - coefficient
                equations.row(terms)
    if orthogonal:
        for s in range(e):
            reflected = s * m
            for k in range(n):
                input_sign = -1 if k == reflected else 1
                for out in range(dimension):
                    output_sign = -1 if out & (1 << reflected) else 1
                    if input_sign != output_sign:
                        equations.kill(k * dimension + out)
    return equations.dimension()


def invariant_masks(m, e, auxiliary=False, orthogonal=False):
    n = m * e
    generators = lie_generators(m, e)
    return [a for a in range(1 << (n + int(auxiliary)))
            if all(rotation(a, i, j) is None for i, j in generators)
            and (not orthogonal or
                 all(not (a & (1 << (s * m))) for s in range(e)))]


def covariant_vector(cl, n, a, b):
    result = {}
    for k in range(n):
        out, coefficient = cl.sandwich(a, 1 << k, b)
        result[k * cl.dimension + out] = coefficient
    return result


def is_covariant(vector, cl, m, e, orthogonal=False):
    n, dimension = m * e, cl.dimension
    columns = [dict() for _ in range(n)]
    for index, coefficient in vector.items():
        columns[index // dimension][index % dimension] = coefficient
    for i, j in lie_generators(m, e):
        for k in range(n):
            difference = {}
            for mask, coefficient in columns[k].items():
                rotated = rotation(mask, i, j)
                if rotated:
                    out, sign = rotated
                    difference[out] = difference.get(out, 0) + sign * coefficient
            if k in (i, j):
                other, sign = (j, -1) if k == i else (i, 1)
                for out, coefficient in columns[other].items():
                    difference[out] = difference.get(out, 0) - sign * coefficient
            if any(difference.values()):
                return False
    if orthogonal:
        for s in range(e):
            reflected = s * m
            for k, column in enumerate(columns):
                input_sign = -1 if k == reflected else 1
                for out, coefficient in column.items():
                    output_sign = -1 if out & (1 << reflected) else 1
                    if coefficient and input_sign != output_sign:
                        return False
    return True


def centralizer_dimension(generators):
    n = len(generators[0])
    equations = Signs(n * n)
    for op in generators:
        inverse = [None] * n
        for column, (row, sign) in enumerate(op):
            inverse[row] = (column, sign)
        for row in range(n):
            previous, left_sign = inverse[row]
            for column in range(n):
                other, right_sign = op[column]
                terms = {previous * n + column: left_sign}
                index = row * n + other
                terms[index] = terms.get(index, 0) - right_sign
                equations.row(terms)
    return equations.dimension()


def coefficient_orbit_rank(basis, coefficients, right=True):
    lookup = {op: i for i, op in enumerate(basis)}
    n = len(basis)
    right_basis = basis if right else [identity(len(basis[0]))]
    vectors = []
    for a in basis:
        for b in right_basis:
            vector = {}
            for s, coefficient in enumerate(coefficients):
                op = compose(compose(a, coefficient), b)
                key, sign = canonical(op)
                vector[s * n + lookup[key]] = sign
            vectors.append(vector)
    return rank(vectors)


def odd_coefficient_controls():
    results = []
    for e in (1, 2, 3):
        m, n = 3, 3 * e
        cl = Clifford([1] * n)
        even = [a for a in range(1 << n) if a.bit_count() % 2 == 0]
        z = 1
        volumes = [volume_mask(s * m, m) for s in range(e)]
        coefficients = [cl.operator(w, z, even) for w in volumes]
        unit = identity(len(even))
        squares = all(compose(a, a) == scaled(unit, -1) for a in coefficients)
        anti = all(anticommuting(coefficients[i], coefficients[j])
                   for i in range(e) for j in range(i + 1, e))
        coefficient_rank = rank(op_vector(a) for a in coefficients)
        local_generators = [cl.operator((1 << i) | (1 << j), 0, even)
                            for i, j in lie_generators(m, e)]
        centralizes = all(commuting(a, g) for a in coefficients for g in local_generators)
        factorization = True
        for s, w in enumerate(volumes):
            for k in range(s * m, (s + 1) * m):
                mask, scalar = cl.mul(1 << k, w)
                local = scaled(cl.operator(mask, 0, even), scalar)
                actual = cl.operator(1 << k, z, even)
                factorization &= compose(local, coefficients[s]) == scaled(actual, -1)
        assert squares and anti and centralizes and factorization and coefficient_rank == e
        results.append({"case": f"real odd m=3, e={e}", "kind": "positive",
                        "full_even_dimension": len(even),
                        "definition": "N_s=L_(volume_s) R_z; normalized M_s=i N_s",
                        "N_squares_minus_identity": squares, "pairwise_anticommutation": anti,
                        "commutes_with_local_spin_generators": centralizes,
                        "factorization_gamma_equals_i_local_times_i_N": factorization,
                        "coefficient_rank": coefficient_rank, "expected_rank": e})
        if e == 2:
            invariant_operators = []
            seen = set()
            for subset in range(1 << e):
                a = 0
                for s in range(e):
                    if subset & (1 << s):
                        a ^= volumes[s]
                for b in range(1 << n):
                    if (a.bit_count() - b.bit_count()) % 2:
                        continue
                    op, _ = canonical(cl.operator(a, b, even))
                    if op not in seen:
                        seen.add(op)
                        invariant_operators.append(op)
            exact_centralizer_dimension = centralizer_dimension(local_generators)
            centralizer_rank = rank(op_vector(a) for a in invariant_operators)
            assert exact_centralizer_dimension == centralizer_rank == 64
            assert all(commuting(a, g) for a in invariant_operators for g in local_generators)
            positive_rank = coefficient_orbit_rank(invariant_operators, coefficients)
            repeated_rank = coefficient_orbit_rank(invariant_operators, [coefficients[0]] * 2)
            one_sided_rank = coefficient_orbit_rank(invariant_operators, coefficients, right=False)
            assert positive_rank == 128 and repeated_rank == one_sided_rank == 64
            results.extend([
                {"case": "independent assignment on two real-odd coefficient matrices", "kind": "positive",
                 "centralizer_dimension_from_equations": exact_centralizer_dimension,
                 "constructed_centralizer_rank": centralizer_rank,
                 "two_sided_orbit_rank": positive_rank, "target_dimension": 128},
                {"case": "replace the second coefficient by the first", "kind": "negative",
                 "both_coefficients_nonzero_and_square_minus_identity": True,
                 "anticommutation_fails": not anticommuting(coefficients[0], coefficients[0]),
                 "two_sided_orbit_rank": repeated_rank, "required_dimension": 128,
                 "detected": repeated_rank < 128},
                {"case": "remove all nonidentity right actions", "kind": "negative",
                 "one_sided_orbit_rank": one_sided_rank, "required_dimension": 128,
                 "detected": one_sided_rank < 128}
            ])
    return results


def invariant_volume_controls():
    results = []
    for m, e in ((3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (5, 1)):
        n = m * e
        auxiliary = bool(n % 2)
        cl = Clifford([1] * n + ([-1] if auxiliary else []))
        invariants = invariant_masks(m, e, auxiliary)
        candidates = [covariant_vector(cl, n, a, b) for a in invariants for b in invariants]
        assert all(is_covariant(v, cl, m, e) for v in candidates)
        orbit_rank = rank(candidates)
        exact_hom_dimension = covariant_dimension(m, e, auxiliary)
        expected = e * (1 << e) * (2 if auxiliary else 1)
        assert orbit_rank == exact_hom_dimension == expected
        projection_checks = 0
        wrong_sign_failures = 0
        for s in range(e):
            omega = volume_mask(s * m, m)
            _, square = cl.mul(omega, omega)
            for k in range(n):
                x = 1 << k
                left, left_c = cl.mul(omega, x)
                right, right_c = cl.mul(x, omega)
                assert left == right
                out, inverse_c = cl.mul(omega, left)
                correct = inverse_c * (left_c - (-1) ** m * right_c) / (2 * square)
                wrong = inverse_c * (left_c - (-1) ** (m - 1) * right_c) / (2 * square)
                expected_c = 1 if s * m <= k < (s + 1) * m else 0
                assert out == x and correct == expected_c
                projection_checks += 1
                wrong_sign_failures += (wrong != expected_c)
        results.append({"case": f"invariant volumes m={m}, e={e}", "kind": "positive",
                        "auxiliary_negative_vector": auxiliary,
                        "full_clifford_dimension": cl.dimension,
                        "invariant_dimension_from_equations": len(invariants),
                        "covariant_dimension_from_equations": exact_hom_dimension,
                        "two_sided_invariant_orbit_rank": orbit_rank,
                        "projection_identity_checks": projection_checks})
        if e == 2:
            one_sided_rank = rank(covariant_vector(cl, n, a, 0) for a in invariants)
            assert one_sided_rank < exact_hom_dimension and wrong_sign_failures > 0
            results.extend([
                {"case": f"volume argument m={m}, e=2 with only left invariants", "kind": "negative",
                 "orbit_rank": one_sided_rank, "required_dimension": exact_hom_dimension,
                 "detected": True},
                {"case": f"projection formula m={m}, e=2 with opposite parity sign", "kind": "negative",
                 "failed_basis_identities": wrong_sign_failures,
                 "total_basis_identities": projection_checks, "detected": True}
            ])
    m, e, n = 3, 2, 6
    cl = Clifford([1] * n)
    invariants = invariant_masks(m, e, orthogonal=True)
    candidates = [covariant_vector(cl, n, a, b) for a in invariants for b in invariants]
    assert all(is_covariant(v, cl, m, e, orthogonal=True) for v in candidates)
    orbit_rank = rank(candidates)
    exact_hom_dimension = covariant_dimension(m, e, orthogonal=True)
    assert len(invariants) == 1 and orbit_rank == 1 and exact_hom_dimension == 2
    results.append({"case": "replace both SO(3) factors by O(3)", "kind": "negative",
                    "invariant_dimension": len(invariants), "orbit_rank": orbit_rank,
                    "covariant_dimension_from_equations": exact_hom_dimension,
                    "detected": orbit_rank < exact_hom_dimension})
    return results


def finite_amplification_controls():
    results = []
    for n in (3, 4):
        q = [-2, 1, 1] + ([-1] if n == 4 else [])
        auxiliary = bool(n % 2)
        cl = Clifford(q + ([-1] if auxiliary else []))
        even = [a for a in range(1 << n) if a.bit_count() % 2 == 0]
        z, c = 1, Fraction(-2)
        images = {}
        for t in range(2 if auxiliary else 1):
            for b in range(2):
                for w in even:
                    a, coefficient = cl.mul(w, z if b else 0)
                    if t:
                        a, extra = cl.mul(a, 1 << n)
                        coefficient *= extra
                    images[(t, b, w)] = (a, coefficient)
        inverse = {a: (key, coefficient) for key, (a, coefficient) in images.items()}
        assert len(inverse) == cl.dimension
        checked = 0
        for key, (a, coefficient) in images.items():
            t, b, w = key
            for k in range(n):
                out, scalar = cl.mul(1 << k, a)
                out_key, out_basis_scalar = inverse[out]
                actual_scalar = coefficient * scalar / out_basis_scalar
                gamma_mask, gamma_scalar = cl.sandwich(1 << k, w, z)
                expected_key = (t, 1 - b, gamma_mask)
                expected_scalar = gamma_scalar if b else gamma_scalar / c
                assert out_key == expected_key and actual_scalar == expected_scalar
                checked += 1
            # J=e_1 e_2 is the real period-plane complex structure.
            out, scalar = cl.mul(6, a)
            out_key, out_basis_scalar = inverse[out]
            period_mask, period_scalar = cl.mul(6, w)
            assert out_key == (t, b, period_mask)
            assert coefficient * scalar / out_basis_scalar == period_scalar
        results.append({"case": f"finite amplification from T dimension {n}", "kind": "positive",
                        "quadratic_diagonal_on_T": q, "c": -2,
                        "auxiliary_negative_vector": auxiliary,
                        "amplification_factor": cl.dimension // len(even),
                        "basis_isomorphism_bijective": True,
                        "left_vector_matrix_identity_checks": checked,
                        "period_complex_structure_intertwined": True})
    for n, expected in ((4, 256), (3, 32)):
        cl = Clifford([1] * n)
        basis = list(range(cl.dimension))
        actual = rank(op_vector(cl.operator(a, b, basis))
                      for a in basis for b in basis)
        assert actual == expected
        results.append({"case": f"left-right map for full Clifford algebra dimension parameter {n}",
                        "kind": "positive" if n == 4 else "negative",
                        "image_rank": actual, "endomorphism_dimension": cl.dimension ** 2,
                        "detected": actual != cl.dimension ** 2 if n == 3 else None})
    return results


def matrix_unit(n, i, j):
    return tuple(tuple(int(r == i and c == j) for c in range(n)) for r in range(n))


def matrix_product(a, b):
    n = len(a)
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(n))
                       for j in range(n)) for i in range(n))


def matrix_orbit_rank(coefficients):
    n = len(coefficients[0])
    units = [matrix_unit(n, i, j) for i in range(n) for j in range(n)]
    vectors = []
    for a in units:
        for b in units:
            vector = {}
            for s, coefficient in enumerate(coefficients):
                transformed = matrix_product(matrix_product(a, coefficient), b)
                for i in range(n):
                    for j in range(n):
                        if transformed[i][j]:
                            vector[s * n * n + i * n + j] = transformed[i][j]
            vectors.append(vector)
    return rank(vectors)


def tensor(a, b):
    return tuple(tuple(a[i][j] * b[k][l]
                       for j in range(len(a)) for l in range(len(b)))
                 for i in range(len(a)) for k in range(len(b)))


def abstract_matrix_controls():
    m1, m2 = matrix_unit(2, 0, 0), matrix_unit(2, 1, 1)
    base_rank = matrix_orbit_rank([m1, m2])
    assert base_rank == 8
    results = [{"case": "two independent coefficient matrices before amplification", "kind": "positive",
                "orbit_rank": base_rank, "target_dimension": 8}]
    choices = [("invertible factor", ((0, 1), (1, 0)), 32),
               ("rank-one nonzero factor", matrix_unit(2, 0, 1), 32),
               ("zero factor", ((0, 0), (0, 0)), 0)]
    for name, k, expected in choices:
        actual = matrix_orbit_rank([tensor(m1, k), tensor(m2, k)])
        assert actual == expected
        results.append({"case": f"amplification with {name}",
                        "kind": "negative" if name == "zero factor" else "positive",
                        "orbit_rank": actual, "target_dimension": 32,
                        "detected": actual < 32 if name == "zero factor" else None})
    repeated = matrix_orbit_rank([tensor(m1, choices[0][1])] * 2)
    assert repeated == 16
    results.append({"case": "amplification of repeated coefficients", "kind": "negative",
                    "orbit_rank": repeated, "required_dimension": 32, "detected": True})
    nilpotent = matrix_unit(2, 0, 1)
    assert matrix_product(nilpotent, nilpotent) == ((0, 0), (0, 0))
    nilpotent_rank = matrix_orbit_rank([nilpotent, nilpotent])
    assert nilpotent_rank == 4
    results.append({"case": "zero square constant with repeated nilpotent coefficients", "kind": "negative",
                    "square_and_all_anticommutators_zero": True,
                    "coefficient_rank": 1, "orbit_rank": nilpotent_rank,
                    "required_dimension": 8, "detected": True})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    groups = {
        "real_odd_anticommutator": odd_coefficient_controls(),
        "invariant_volume": invariant_volume_controls(),
        "finite_clifford_amplification": finite_amplification_controls(),
        "abstract_amplification_and_zero_square": abstract_matrix_controls(),
    }
    controls = [entry for group in groups.values() for entry in group]
    positive = sum(entry["kind"] == "positive" for entry in controls)
    negative = sum(entry["kind"] == "negative" for entry in controls)
    assert all(entry["detected"] for entry in controls if entry["kind"] == "negative")
    receipt = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "program": str(Path(__file__).resolve()),
        "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "arithmetic": "Exact rational arithmetic; signed-equation solvers and rational Gaussian elimination",
        "external_inputs": [],
        "scope": "Finite definition-based controls of new proof mechanisms, not a proof of all dimensions",
        "counts": {"positive": positive, "negative": negative, "total": len(controls)},
        "all_expected_outcomes_verified": True,
        "elapsed_seconds": round(time.monotonic() - start, 3),
        "groups": groups,
    }
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(receipt, indent=2) + "\n")
    lines = ["# Exact controls for the additional Clifford saturation methods", "",
             f"Generated {receipt['created_utc']}. All {positive} positive controls and {negative} negative controls had their specified exact outcomes.", "",
             "These controls use the defining Clifford relations, explicit Lie-algebra equivariance equations, and rational matrix arithmetic. They are independent finite checks of the mechanisms; the proofs of the general statements remain the written mathematical arguments.", "",
             "## What is computed", "",
             "The real-odd coefficient operators are extracted from the full regular even Clifford module: Nσ = Lωσ Rz and Mσ = iNσ in relative dimension three. The centralizer is independently computed by solving its commutation equations. The two-sided orbit is then ranked inside a product of the full computed centralizer spaces.", "",
             "The volume method computes the full covariant space as the solution of equivariance equations for every local orthogonal Lie generator. It separately ranks all maps x ↦ axb for invariant Clifford elements a and b. Disconnected orthogonal groups are checked by adding reflection equations. No expected dimension formula is used to construct either space.", "",
             "The amplification controls verify the actual Clifford basis isomorphism, the nonunit square constant, the period-plane complex structure, and the complete left/right multiplication map. Matrix-unit controls independently test the saturation equivalence for invertible, rank-one, and zero amplification factors.", "",
             "## Outcomes", "", "| Group | Case | Kind | Exact result |", "|---|---|---|---|"]
    for group, entries in groups.items():
        for entry in entries:
            data = {k: v for k, v in entry.items() if k not in ("case", "kind", "definition")}
            lines.append(f"| {group.replace('_', ' ')} | {entry['case']} | {entry['kind']} | {json.dumps(data, sort_keys=True)} |")
    lines.extend(["", "## Limits", "",
                  "The controls cover real relative dimensions three, four, and five and up to three real embeddings. They do not sample actual K3 periods, prove Zarhin's classification, or establish the all-dimensional statements by computation. The real-even and CM arguments are proved in the mathematical supplement; the present controls focus on the newly introduced real-odd, invariant-volume, and finite-amplification mechanisms.", ""])
    args.report.write_text("\n".join(lines))
    print(json.dumps({"json": str(args.json), "report": str(args.report),
                      "counts": receipt["counts"], "elapsed_seconds": receipt["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
