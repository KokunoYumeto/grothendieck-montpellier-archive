#!/usr/bin/env python3
"""Post-seal finite controls. Preparation alone performs no mathematical checks.

Actor credit: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV;
SERIES_BOOK_IV_C6; /root/iv102_cold_reproof.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import itertools
import json
from math import gcd
from pathlib import Path
import time


CHECKS = 0


def require(condition, description):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(description)


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def identity():
    return (1, 0, 0, 1)


def determinant(a, n):
    return (a[0] * a[3] - a[1] * a[2]) % n


def matrix_product(a, b, n):
    return (
        (a[0] * b[0] + a[1] * b[2]) % n,
        (a[0] * b[1] + a[1] * b[3]) % n,
        (a[2] * b[0] + a[3] * b[2]) % n,
        (a[2] * b[1] + a[3] * b[3]) % n,
    )


def scalar_product(k, a, n):
    return tuple(k * x % n for x in a)


def matrix_inverse(a, n):
    d = pow(determinant(a, n), -1, n)
    return scalar_product(d, (a[3], -a[1], -a[2], a[0]), n)


def matrix_power(a, k, n):
    if k < 0:
        a, k = matrix_inverse(a, n), -k
    result = identity()
    for _ in range(k):
        result = matrix_product(result, a, n)
    return result


def matrix_on_column(a, v, n):
    return ((a[0] * v[0] + a[1] * v[1]) % n,
            (a[2] * v[0] + a[3] * v[1]) % n)


def matrix_class(a, n):
    return min(a, scalar_product(-1, a, n))


def column_class(v, n):
    return min(v, tuple(-x % n for x in v))


def quotient_product(a, b, n):
    return matrix_class(matrix_product(a, b, n), n)


def permutation_product(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def permutation_inverse(a):
    inverse = [0] * len(a)
    for i, j in enumerate(a):
        inverse[j] = i
    return tuple(inverse)


def permutation_power(a, k):
    if k < 0:
        a, k = permutation_inverse(a), -k
    result = tuple(range(len(a)))
    for _ in range(k):
        result = permutation_product(result, a)
    return result


def permutation_parity(a):
    return sum(a[i] > a[j] for i in range(len(a))
               for j in range(i + 1, len(a))) % 2


def raw_group(n):
    return [a for a in itertools.product(range(n), repeat=4)
            if determinant(a, n) in (1, n - 1)]


def enumerate_common(n):
    group = raw_group(n)
    quotient = sorted({matrix_class(a, n) for a in group})
    primitive = [v for v in itertools.product(range(n), repeat=2)
                 if gcd(gcd(v[0], v[1]), n) == 1]
    points = sorted({column_class(v, n) for v in primitive})
    point_index = {v: i for i, v in enumerate(points)}
    actions = {
        a: tuple(point_index[column_class(matrix_on_column(a, v, n), n)]
                 for v in points)
        for a in group
    }
    expected = {4: (96, 48, 12, 6), 5: (240, 120, 24, 12)}[n]
    require((len(group), len(quotient), len(primitive), len(points)) == expected,
            "Raw orders and primitive-column class counts")
    point_identity = tuple(range(len(points)))
    kernel = {a for a in group if actions[a] == point_identity}
    signs = {identity(), scalar_product(-1, identity(), n)}
    require(kernel == signs, "Primitive-column action kernel")
    require(len({actions[a] for a in quotient}) == len(quotient),
            "Faithfulness after the scalar quotient")
    for a in quotient:
        for b in quotient:
            product = quotient_product(a, b, n)
            require(product in actions, "Quotient closure")
            require(actions[product] == permutation_product(actions[a], actions[b]),
                    "All quotient-action product identities")
    base = point_index[column_class((1, 0), n)]
    require({actions[a][base] for a in quotient} == set(range(len(points))),
            "Transitivity on primitive-column classes")
    stabilizer = {a for a in quotient if actions[a][base] == base}
    expected_stabilizer = {matrix_class((1, b, 0, d), n)
                           for b in range(n) for d in (1, n - 1)}
    require(stabilizer == expected_stabilizer, "Exact matrix stabilizer")
    require(len(stabilizer) == 2 * n, "Stabilizer order")
    raw_center = {a for a in group if all(
        matrix_product(a, b, n) == matrix_product(b, a, n) for b in group)}
    quotient_center = {a for a in quotient if all(
        quotient_product(a, b, n) == quotient_product(b, a, n) for b in quotient)}
    expected_raw_center = {scalar_product(k, identity(), n)
                           for k in range(n) if gcd(k, n) == 1}
    require(raw_center == expected_raw_center, "Exact raw matrix center")
    require(len(quotient_center) == 2, "Quotient center order")
    return {
        "n": n, "group": group, "quotient": quotient, "points": points,
        "actions": actions, "raw_center": raw_center,
        "quotient_center": quotient_center,
        "summary": {"group_order": len(group), "quotient_order": len(quotient),
                    "primitive_columns": len(primitive), "point_classes": len(points),
                    "action_kernel_order": len(kernel), "stabilizer_order": len(stabilizer),
                    "raw_center_order": len(raw_center),
                    "quotient_center_order": len(quotient_center),
                    "quotient_product_pairs": len(quotient) ** 2},
    }


def xor_vectors(a, b):
    return tuple(x ^ y for x, y in zip(a, b))


def permute_coordinates(pi, v):
    inverse = permutation_inverse(pi)
    return tuple(v[inverse[i]] for i in range(len(v)))


def control_four(common):
    n = 4
    group, quotient = common["group"], common["quotient"]
    labels = ((1, 0), (0, 1), (1, 1))
    label_index = {v: i for i, v in enumerate(labels)}
    table = (((1, 0), (1, 2)), ((0, 1), (2, 1)), ((1, 1), (1, 3)))
    table_index = {column_class(table[i][bit], n): (i, bit)
                   for i in range(3) for bit in range(2)}
    require(set(table_index) == set(common["points"]), "Six-column coordinate table")
    R, S = (0, 3, 1, 3), (0, 1, 1, 0)

    def reduced_permutation(a):
        reduced = tuple(x % 2 for x in a)
        return tuple(label_index[matrix_on_column(reduced, v, 2)] for v in labels)

    section = {}
    for i in range(3):
        for j in range(2):
            a = matrix_product(matrix_power(R, i, n), matrix_power(S, j, n), n)
            section[reduced_permutation(a)] = a
    require(len(section) == 6, "Reduction section size")
    for pi, a in section.items():
        for rho, b in section.items():
            require(matrix_product(a, b, n) == section[permutation_product(pi, rho)],
                    "Every section multiplication identity")

    def h_coordinates(a):
        pi = reduced_permutation(a)
        k = matrix_product(a, matrix_inverse(section[pi], n), n)
        difference = tuple((x - y) % n for x, y in zip(k, identity()))
        require(all(x % 2 == 0 for x in difference), "Reduction kernel form")
        return tuple(x // 2 for x in difference), pi

    def h_inverse(coordinates):
        a, pi = coordinates
        k = tuple((x + 2 * y) % n for x, y in zip(identity(), a))
        return matrix_product(k, section[pi], n)

    h_cache = {a: h_coordinates(a) for a in group}
    for a in group:
        require(h_inverse(h_cache[a]) == a, "Raw semidirect inverse")
    for a in group:
        A, pi = h_cache[a]
        pi_matrix = tuple(x % 2 for x in section[pi])
        pi_matrix_inverse = matrix_inverse(pi_matrix, 2)
        for b in group:
            B, rho = h_cache[b]
            conjugate = matrix_product(matrix_product(pi_matrix, B, 2),
                                       pi_matrix_inverse, 2)
            expected = (xor_vectors(A, conjugate), permutation_product(pi, rho))
            require(h_cache[matrix_product(a, b, n)] == expected,
                    "Every raw semidirect-product identity")

    def wreath_coordinates(a):
        pi, u = [], [0, 0, 0]
        for i in range(3):
            out_i, out_bit = table_index[column_class(matrix_on_column(a, table[i][0], n), n)]
            pi.append(out_i)
            u[out_i] = out_bit
        pi, u = tuple(pi), tuple(u)
        require(len(set(pi)) == 3, "Reduction fibers are permuted")
        for i in range(3):
            for bit in range(2):
                actual = table_index[column_class(matrix_on_column(a, table[i][bit], n), n)]
                require(actual == (pi[i], bit ^ u[pi[i]]), "Every six-point coordinate action")
        return u, pi

    def wreath_inverse(coordinates):
        u, pi = coordinates
        D = (1, 2 * u[1], 2 * u[0], 1 + 2 * (sum(u) % 2))
        return matrix_class(matrix_product(D, section[pi], n), n)

    E = tuple(v for v in itertools.product(range(2), repeat=3) if sum(v) % 2 == 0)
    E_index = {v: i for i, v in enumerate(E)}
    nonzero_labels = tuple(tuple(0 if i == j else 1 for j in range(3)) for i in range(3))
    nonzero_index = {v: i for i, v in enumerate(nonzero_labels)}

    def direct_coordinates(a):
        u, pi = wreath_coordinates(a)
        epsilon = sum(u) % 2
        e = tuple(x ^ epsilon for x in u)
        sigma = tuple(E_index[xor_vectors(e, permute_coordinates(pi, x))] for x in E)
        return sigma, epsilon

    def direct_inverse(coordinates):
        sigma, epsilon = coordinates
        e = E[sigma[E_index[(0, 0, 0)]]]
        linear = lambda x: xor_vectors(E[sigma[E_index[x]]], e)
        pi = tuple(nonzero_index[linear(x)] for x in nonzero_labels)
        u = tuple(x ^ epsilon for x in e)
        return wreath_inverse((u, pi))

    wreath_cache = {a: wreath_coordinates(a) for a in quotient}
    direct_cache = {a: direct_coordinates(a) for a in quotient}
    targets = {(sigma, epsilon) for sigma in itertools.permutations(range(4))
               for epsilon in range(2)}
    require(set(direct_cache.values()) == targets, "Full symmetric direct-product image")
    for a in quotient:
        require(wreath_inverse(wreath_cache[a]) == a, "Wreath inverse composite")
        require(direct_inverse(direct_cache[a]) == a, "Direct-product inverse composite")
        sigma, epsilon = direct_cache[a]
        expected_determinant = 1 if (permutation_parity(sigma) ^ epsilon) == 0 else 3
        require(determinant(a, n) == expected_determinant, "Determinant in direct coordinates")
    for target in targets:
        require(direct_cache[direct_inverse(target)] == target, "Reverse direct inverse composite")
    for a in quotient:
        u, pi = wreath_cache[a]
        sigma, epsilon = direct_cache[a]
        for b in quotient:
            v, rho = wreath_cache[b]
            tau, eta = direct_cache[b]
            product = quotient_product(a, b, n)
            require(wreath_cache[product] == (
                xor_vectors(u, permute_coordinates(pi, v)), permutation_product(pi, rho)),
                "Every wreath multiplication identity")
            require(direct_cache[product] == (permutation_product(sigma, tau), epsilon ^ eta),
                    "Every symmetric direct-product multiplication identity")
    expected_center = {matrix_class(identity(), n), matrix_class((1, 2, 2, 3), n)}
    require(common["quotient_center"] == expected_center, "Concrete quotient center")
    return {"raw_semidirect_elements": len(h_cache),
            "raw_semidirect_product_pairs": len(group) ** 2,
            "wreath_elements": len(wreath_cache), "direct_product_targets": len(targets),
            "quotient_product_pairs": len(quotient) ** 2}


def control_five(common):
    n = 5
    group, quotient = common["group"], common["quotient"]
    G = [a for a in group if determinant(a, n) == 1]
    P = sorted({matrix_class(a, n) for a in G})
    U, W, D, B = (1, 1, 0, 1), (0, 4, 1, 0), (2, 0, 0, 3), (0, 2, 2, 0)
    I_class = matrix_class(identity(), n)
    V0 = {I_class, matrix_class(D, n), matrix_class(W, n), matrix_class(B, n)}

    def conjugate(a, b):
        return matrix_class(matrix_product(matrix_product(a, b, n), matrix_inverse(a, n), n), n)

    Vs = tuple(frozenset(conjugate(matrix_power(U, i, n), b) for b in V0) for i in range(5))
    V_index = {v: i for i, v in enumerate(Vs)}
    require(len(V_index) == 5, "Five distinct subgroups")
    for v in Vs:
        require(len(v) == 4 and I_class in v, "Subgroup order and identity")
        for a in v:
            for b in v:
                require(quotient_product(a, b, n) in v, "Subgroup multiplication closure")
    involutions = {a for a in P if a != I_class and quotient_product(a, a, n) == I_class}
    listed = [a for v in Vs for a in v if a != I_class]
    require(len(involutions) == 15 and len(set(listed)) == len(listed) == 15,
            "Fifteen distinct listed involutions")
    require(set(listed) == involutions, "Involution partition is complete")
    for v in Vs:
        for a in v - {I_class}:
            centralizer = {b for b in P if quotient_product(a, b, n) == quotient_product(b, a, n)}
            require(centralizer == set(v), "Every involution centralizer")

    def phi(a):
        return tuple(V_index[frozenset(conjugate(a, b) for b in v)] for v in Vs)

    phi_cache = {a: phi(a) for a in G}
    A5 = set(sigma for sigma in itertools.permutations(range(5)) if permutation_parity(sigma) == 0)
    require(set(phi_cache.values()) == A5, "Conjugation image equals every even permutation")
    identity5 = tuple(range(5))
    require({a for a in G if phi_cache[a] == identity5} == {
        identity(), scalar_product(-1, identity(), n)}, "Exact conjugation kernel")
    c, d = (1, 2, 3, 4, 0), (0, 2, 1, 4, 3)
    require(phi_cache[U] == c and phi_cache[W] == d, "Stated generator permutations")
    t = permutation_product(c, d)
    p = permutation_product(permutation_product(c, t), permutation_inverse(c))
    q = permutation_product(permutation_product(permutation_power(c, 3), t), permutation_power(c, -3))
    r = {1: permutation_power(p, 2), 2: identity5,
         3: permutation_product(permutation_power(q, 2), p), 4: p}
    Pstar = matrix_product(matrix_product(matrix_power(U, 2, n), W, n), matrix_power(U, -1, n), n)
    Qstar = matrix_product(matrix_product(matrix_power(U, 4, n), W, n), matrix_power(U, -3, n), n)
    require(Pstar == (2, 2, 1, 4) and Qstar == (4, 2, 1, 2), "Fixed lift matrices")
    R = {1: matrix_power(Pstar, 2, n), 2: identity(),
         3: matrix_product(matrix_power(Qstar, 2, n), Pstar, n), 4: Pstar}

    def canonical_lift(sigma):
        i = sigma[0]
        h = permutation_product(permutation_power(c, -i), sigma)
        j = h[2]
        residual = permutation_product(permutation_inverse(r[j]), h)
        exponents = [k for k in range(3) if permutation_power(q, k) == residual]
        require(len(exponents) == 1, "Unique final exponent in inverse word")
        k = exponents[0]
        require(permutation_product(permutation_product(permutation_power(c, i), r[j]),
                                    permutation_power(q, k)) == sigma,
                "Exact permutation word reconstruction")
        return matrix_product(matrix_product(matrix_power(U, i, n), R[j], n),
                              matrix_power(Qstar, k, n), n)

    lifts = {sigma: canonical_lift(sigma) for sigma in A5}
    for sigma, a in lifts.items():
        require(a in phi_cache and phi_cache[a] == sigma, "Every inverse lift image")
    for a in G:
        require(matrix_class(lifts[phi_cache[a]], n) == matrix_class(a, n),
                "Reverse inverse lift composite")
    for a in G:
        for b in G:
            require(phi_cache[matrix_product(a, b, n)] ==
                    permutation_product(phi_cache[a], phi_cache[b]),
                    "Every conjugation-map product identity")

    def direct_coordinates(a):
        delta = 0 if determinant(a, n) == 1 else 1
        adjusted = scalar_product(1 if delta == 0 else 3, a, n)
        return phi_cache[adjusted], delta

    def direct_inverse(coordinates):
        sigma, delta = coordinates
        return matrix_class(scalar_product(2 ** delta, lifts[sigma], n), n)

    direct_cache = {a: direct_coordinates(a) for a in quotient}
    targets = {(sigma, delta) for sigma in A5 for delta in range(2)}
    require(set(direct_cache.values()) == targets, "Full alternating direct-product image")
    for a in quotient:
        require(direct_inverse(direct_cache[a]) == a, "Alternating direct inverse composite")
    for target in targets:
        require(direct_cache[direct_inverse(target)] == target, "Reverse alternating direct inverse")
    for a in quotient:
        sigma, delta = direct_cache[a]
        for b in quotient:
            tau, eta = direct_cache[b]
            require(direct_cache[quotient_product(a, b, n)] == (
                permutation_product(sigma, tau), delta ^ eta),
                "Every alternating direct-product multiplication identity")

    omega = {}
    for sigma in A5:
        for tau in A5:
            product_sigma = permutation_product(sigma, tau)
            product_matrix = matrix_product(lifts[sigma], lifts[tau], n)
            positive = lifts[product_sigma]
            negative = scalar_product(-1, positive, n)
            require(product_matrix in (positive, negative), "Every cocycle sign is defined")
            omega[sigma, tau] = 0 if product_matrix == positive else 1

    scalar_log = {1: 0, 2: 1, 4: 2, 3: 3}

    def raw_coordinates(a):
        sigma, _ = direct_coordinates(a)
        scalar_matrix = matrix_product(a, matrix_inverse(lifts[sigma], n), n)
        require(scalar_matrix[1] == scalar_matrix[2] == 0 and
                scalar_matrix[0] == scalar_matrix[3] and scalar_matrix[0] != 0,
                "Raw coordinate residual is a nonzero scalar")
        return sigma, scalar_log[scalar_matrix[0]]

    raw_cache = {a: raw_coordinates(a) for a in group}
    require(len(set(raw_cache.values())) == 240, "Raw central coordinate bijection")
    for a in group:
        sigma, k = raw_cache[a]
        require(scalar_product(pow(2, k, n), lifts[sigma], n) == a,
                "Raw coordinate inverse composite")
        for b in group:
            tau, ell = raw_cache[b]
            expected = (permutation_product(sigma, tau),
                        (k + ell + 2 * omega[sigma, tau]) % 4)
            require(raw_cache[matrix_product(a, b, n)] == expected,
                    "Every raw cocycle multiplication identity")

    line_labels = tuple(range(6))
    infinity = 5
    representatives = {t: (t, 1) for t in range(5)}
    representatives[infinity] = (1, 0)
    column_coordinates = {
        column_class(tuple((2 ** bit) * x % n for x in representatives[line]), n): (line, bit)
        for line in line_labels for bit in range(2)
    }
    require(set(column_coordinates) == set(common["points"]), "Twelve-point coordinate bijection")
    chi = {1: 0, 2: 1, 3: 1, 4: 0}

    def coordinate_action(a, line, bit):
        aa, bb, cc, dd = a
        if line != infinity:
            denominator = (cc * line + dd) % n
            numerator = (aa * line + bb) % n
            if denominator:
                target, beta = numerator * pow(denominator, -1, n) % n, denominator
            else:
                target, beta = infinity, numerator
        elif cc:
            target, beta = aa * pow(cc, -1, n) % n, cc
        else:
            target, beta = infinity, aa
        require(beta in chi, "Nonzero scalar in coordinate action")
        return target, bit ^ chi[beta]

    line_kernel = []
    for a in group:
        line_action = []
        for line in line_labels:
            for bit in range(2):
                vector = tuple((2 ** bit) * x % n for x in representatives[line])
                actual = column_coordinates[column_class(matrix_on_column(a, vector, n), n)]
                require(coordinate_action(a, line, bit) == actual,
                        "Every fractional-linear and bit formula")
            line_action.append(coordinate_action(a, line, 0)[0])
        if tuple(line_action) == line_labels:
            line_kernel.append(a)
    require(set(line_kernel) == common["raw_center"], "Exact line-action scalar kernel")
    scalar_two = scalar_product(2, identity(), n)
    for line in line_labels:
        for bit in range(2):
            require(coordinate_action(scalar_two, line, bit) == (line, bit ^ 1),
                    "Central scalar flips every bit")
    expected_center = {I_class, matrix_class(scalar_two, n)}
    require(common["quotient_center"] == expected_center, "Concrete field quotient center")
    return {"determinant_one_matrices": len(G), "determinant_one_classes": len(P),
            "five_subgroups": len(Vs), "involutions": len(involutions),
            "even_permutation_targets": len(A5), "canonical_lifts": len(lifts),
            "conjugation_product_pairs": len(G) ** 2,
            "direct_product_targets": len(targets),
            "quotient_product_pairs": len(quotient) ** 2,
            "raw_coordinate_targets": len(raw_cache),
            "raw_cocycle_product_pairs": len(group) ** 2,
            "cocycle_inputs": len(omega), "column_action_inputs": len(group) * 12,
            "line_action_kernel_order": len(line_kernel)}


def latex_numbers(value):
    if isinstance(value, bool):
        return value
    if isinstance(value, int):
        return "\\(" + str(value) + "\\)"
    if isinstance(value, dict):
        return {key: latex_numbers(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [latex_numbers(item) for item in value]
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute-after-parent-release", action="store_true")
    args = parser.parse_args()
    if not args.execute_after_parent_release:
        parser.error("Execution is paused until the parent releases the finite controls.")
    root = Path(__file__).resolve().parent
    started_utc = utc_now()
    started_clock = time.perf_counter()
    seal = json.loads((root / "seal.json").read_text(encoding="utf-8"))
    integrity = []
    for record in seal["files"]:
        actual = hashlib.sha256((root / record["file"]).read_bytes()).hexdigest()
        require(actual == record["sha256"], "Sealed payload byte integrity")
        integrity.append({"file": record["file"], "sha256": actual, "matched": True})
    stages = []

    def stage(name, function):
        start_utc, start_clock = utc_now(), time.perf_counter()
        before = CHECKS
        result = function()
        stages.append({"name": name, "started_actual_utc": start_utc,
                       "finished_actual_utc": utc_now(),
                       "elapsed": "\\(" + format(time.perf_counter() - start_clock, ".6f") + "\\text{ s}\\)",
                       "assertions_passed": CHECKS - before,
                       "summary": result.get("summary", result)})
        return result

    common_four = stage("Raw ring-case groups and actions", lambda: enumerate_common(4))
    common_five = stage("Raw field-case groups and actions", lambda: enumerate_common(5))
    stage("Ring-case explicit structural maps", lambda: control_four(common_four))
    stage("Field-case explicit structural maps and actions", lambda: control_five(common_five))
    report = {
        "actor_credit": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV; SERIES_BOOK_IV_C6; /root/iv102_cold_reproof",
        "execution_kind": "Post-seal exact finite controls; independent raw matrix and column enumeration.",
        "started_actual_utc": started_utc,
        "finished_actual_utc": utc_now(),
        "elapsed": "\\(" + format(time.perf_counter() - started_clock, ".6f") + "\\text{ s}\\)",
        "execution_gate_argument": "--execute-after-parent-release",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "passed": True,
        "assertions_passed": CHECKS,
        "sealed_payload_integrity": integrity,
        "stages": stages,
        "evidentiary_scope": "Complete finite domains stated in finite_control_plan.md; the sealed proof predates execution.",
        "historical_or_source_proofs_read_by_script": False,
    }
    report = latex_numbers(report)
    output = root / "finite_control_results.json"
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
