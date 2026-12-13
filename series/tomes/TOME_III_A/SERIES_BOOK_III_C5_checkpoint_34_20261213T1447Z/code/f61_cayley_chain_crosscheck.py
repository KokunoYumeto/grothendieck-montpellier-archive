#!/usr/bin/env python3
"""Second definition-level route: Cayley graph chains and integer HNF.

GPT-6 Astra (OpenAI), ChatGPT Pro mode;
SERIES_BOOK_III_C5 / TOME_III_A / root.

This program does not import the first program. It uses all 42 directed
Cayley edges, a different seven-sheet spanning tree, and lattice membership
via Hermite normal form. It reads the first result only for exact comparisons.
"""
import collections
import datetime
import hashlib
import json
import pathlib
import sys

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form


states = [(a, b) for b in range(3) for a in range(7)]
edges = [(d, a) for d in states for a in (1, 2)]
edge_index = {e: i for i, e in enumerate(edges)}
small_edges = [(p, a) for p in range(7) for a in (1, 2)]
small_index = {e: i for i, e in enumerate(small_edges)}
gens = {1: (0, 1), 2: (1, 1), -1: (0, 2), -2: (3, 2)}


def product(a, b):
    return ((a[0] + (1, 2, 4)[a[1]] * b[0]) % 7,
            (a[1] + b[1]) % 3)


def kstep(p, a):
    g = gens[a]
    return ((1, 4, 2)[g[1]] * (p + g[0])) % 7


def reverse(w):
    return [-a for a in w[::-1]]


def reduced(w):
    r = []
    for a in w:
        if r and r[-1] == -a:
            r.pop()
        else:
            r.append(a)
    return r


def replace(w, images):
    r = []
    for a in w:
        z = images[abs(a)]
        r.extend(z if a > 0 else reverse(z))
    return r


def chain(word, start=(0, 0), small=False):
    v = [0] * (14 if small else 42)
    d = start
    for a in word:
        e = kstep(d, a) if small else product(d, gens[a])
        key = (d, a) if a > 0 else (e, -a)
        j = (small_index if small else edge_index)[key]
        v[j] += 1 if a > 0 else -1
        d = e
    return sp.Matrix(v), d


def subgroup_character():
    # Positive-edge breadth-first tree, with y before x: different from run1.
    paths = {0: []}
    todo = collections.deque([0])
    tree = []
    while todo:
        p = todo.popleft()
        for a in (2, 1):
            e = kstep(p, a)
            if e not in paths:
                paths[e] = paths[p] + [a]
                tree.append((p, a))
                todo.append(e)
    assert len(paths) == 7 and len(tree) == 6
    rows = []
    for edge in tree:
        row = [0] * 14
        row[small_index[edge]] = 1
        rows.append(row)
    for w in ([1], [2], [-2, -1]):
        unseen = set(range(7))
        while unseen:
            p = min(unseen)
            cyc, d = [], p
            while d not in cyc:
                cyc.append(d)
                _, d = chain(w, d, small=True)
            assert d == p
            unseen.difference_update(cyc)
            if len(cyc) == 3:
                loop = paths[p] + w * 3 + reverse(paths[p])
                v, end = chain(loop, 0, small=True)
                assert end == 0
                rows.append(list(v))
            else:
                assert len(cyc) == 1
    aa, ae = chain([1], 0, small=True)
    bb, be = chain([2, -1, 2, 1, -2], 0, small=True)
    assert ae == be == 0
    rows += [list(aa), list(bb)]
    m = sp.Matrix(rows)
    assert m.shape == (14, 14)
    weights = m.inv() * sp.Matrix([0] * 12 + [1, 0])
    assert all(v.q == 1 for v in weights)
    return list(map(int, weights)), int(m.det()), tree


def left_permutation(g):
    m = sp.zeros(42)
    for j, (d, a) in enumerate(edges):
        m[edge_index[product(g, d), a], j] = 1
    return m


def substitution_matrix(which):
    if which == "alpha":
        image = {1: [2], 2: [1]}
        scalar = -1
    else:
        image = {1: [2], 2: [-2, -1]}
        scalar = 2
    columns = []
    for d, a in edges:
        transformed = ((scalar * d[0] + (0, 1, 3)[d[1]]) % 7, d[1])
        v, _ = chain(image[a], transformed)
        columns.append(v)
    return sp.Matrix.hstack(*columns)


def hword(f):
    return [2, -1] + f + [1] + reverse(f) + [-2] + f


def main(source, output):
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    first = json.loads(pathlib.Path(source).read_text())
    weights, determinant, tree = subgroup_character()
    w = []
    for d, a in edges:
        p = ((1, 4, 2)[d[1]] * d[0]) % 7
        w.append(weights[small_index[p, a]])
    w = sp.Matrix([w])
    boundary = sp.zeros(21, 42)
    positions = {g: i for i, g in enumerate(states)}
    for j, (d, a) in enumerate(edges):
        boundary[positions[product(d, gens[a])], j] += 1
        boundary[positions[d], j] -= 1
    exponent = sp.Matrix([[int(a == i) for _, a in edges] for i in (1, 2)])
    alpha, beta = substitution_matrix("alpha"), substitution_matrix("beta")
    eye = sp.eye(42)
    assert alpha * alpha == eye
    assert beta ** 3 == eye
    functional = w * (left_permutation((1, 0))
                      - left_permutation((1, 1)) + eye)
    constraints = boundary.col_join(exponent).col_join(eye + alpha).col_join(
        eye + beta + beta ** 2)
    lattice = constraints.T.row_join(9 * eye)
    hnf = hermite_normal_form(lattice)
    coordinates = hnf.inv() * functional.T
    assert all(a.q == 1 for a in coordinates)

    cycle_columns = []
    for word in first["R_schreier_basis_words"]:
        v, d = chain(word)
        assert d == (0, 0)
        cycle_columns.append(v)
    v = sp.Matrix.hstack(*cycle_columns)
    assert boundary * v == sp.zeros(21, 22)
    assert v.rank() == 22
    assert alpha * v == v * sp.Matrix(first["alpha_matrix"])
    assert beta * v == v * sp.Matrix(first["beta_matrix"])
    assert exponent * v == sp.Matrix(first["exponent_sum_matrix"])
    assert list(functional * v) == first["functional_L"]

    def control(f):
        hh = hword(f)
        cc, endpoint = chain(hh)
        fchain, fend = chain(f)
        swapped = replace(f, {1: [2], 2: [1]})
        cycled = replace(f, {1: [2], 2: [-2, -1]})
        cycled2 = replace(f, {1: [-2, -1], 2: [1]})
        direct, kend = chain(hh, 0, small=True)
        winding = sum(a * b for a, b in zip(weights, direct))
        return {
            "f_word": f,
            "f_endpoint": list(fend),
            "f_exponent_sums": list(exponent * fchain),
            "two_cycle_reduced_word_length": len(reduced(swapped + f)),
            "three_cycle_reduced_word_length": len(reduced(cycled2 + cycled + f)),
            "h_endpoint": list(endpoint),
            "K_endpoint": kend,
            "direct_u_h": int(winding),
            "Cayley_u_h": int((w * cc)[0]),
            "linear_L_f": int((functional * fchain)[0]),
        }

    positive = control([])
    # w=x^{-2} y^{-3} x^{-1} lies in R.  The word
    # f=w alpha(w)^{-1} has zero exponent sums and exact two-cycle symmetry.
    # It was selected after the first attempted negative control had winding0;
    # that failed control and its original program are preserved in records.
    negative = control([-1, -1, -2, -2, -2, -1, 2, 1, 1, 1, 2, 2])
    assert positive["direct_u_h"] == 0
    assert negative["f_endpoint"] == [0, 0]
    assert negative["f_exponent_sums"] == [0, 0]
    assert negative["two_cycle_reduced_word_length"] == 0
    assert negative["three_cycle_reduced_word_length"] > 0
    assert negative["direct_u_h"] == negative["Cayley_u_h"] == negative["linear_L_f"]
    assert negative["direct_u_h"] % 9 != 0
    report = {
        "started_at_utc": started,
        "completed_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "identity": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root",
        "route": "42-edge Cayley chains; independently constructed 14-edge character; integer HNF lattice membership",
        "source_exposure": "No inherited target proof or program. First fresh result read only for exact comparisons.",
        "K_tree": tree,
        "K_edge_weights": weights,
        "K_system_determinant": determinant,
        "constraint_shape": list(constraints.shape),
        "HNF_diagonal": [int(hnf[i, i]) for i in range(42)],
        "HNF_membership_coordinates": list(map(int, coordinates)),
        "membership_passed": True,
        "all_22_basis_columns_and_transformation_matrices_match": True,
        "positive_control": positive,
        "negative_control": negative,
        "negative_control_scope": "A genuine free-group word satisfies the kernel, commutator and two-cycle conditions, violates the three-cycle identity, and fails the mod9 conclusion.",
        "prior_attempt": "COMPUTATION_02_ATTEMPT01_FAILURE.json preserves the inadequate commutator-power negative control and the original program.",
        "code_sha256": hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
        "first_result_sha256": hashlib.sha256(pathlib.Path(source).read_bytes()).hexdigest(),
    }
    out = pathlib.Path(output)
    assert not out.exists()
    out.write_text(json.dumps(report, indent=2, default=int) + "\n")
    print(json.dumps({k: report[k] for k in ("completed_at_utc", "membership_passed",
                     "K_system_determinant", "positive_control", "negative_control")}, default=int))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
