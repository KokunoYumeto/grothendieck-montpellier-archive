"""Exact independent checks of the primitive-column Euclidean realizations.

Inputs are the definitions of H_n and X_n for n=4,5 and the vertex tables
derived in independent_iv102_geometry.tex. No inherited proof is read.
Arithmetic in Q(phi) is exact, with phi^2=phi+1.
"""
from datetime import datetime, timezone
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import json


checks = 0


def check(condition):
    global checks
    checks += 1
    if not condition:
        raise AssertionError("Exact geometry check failed")


def q(a=0, b=0):
    return (Fraction(a), Fraction(b))


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def neg(x):
    return (-x[0], -x[1])


def mul(x, y):
    a, b = x
    c, d = y
    return (a*c + b*d, a*d + b*c + b*d)


def total(xs):
    out = q()
    for x in xs:
        out = add(out, x)
    return out


def vneg(v):
    return tuple(neg(x) for x in v)


def dot(v, w):
    return total(mul(x, y) for x, y in zip(v, w))


def transpose(a):
    return tuple(zip(*a))


def mm(a, b):
    return tuple(tuple(dot(row, col) for col in transpose(b)) for row in a)


def mv(a, v):
    return tuple(dot(row, v) for row in a)


I3 = tuple(tuple(q(int(i == j)) for j in range(3)) for i in range(3))


def ccol(v, n):
    v = tuple(x % n for x in v)
    return min(v, tuple(-x % n for x in v))


def cmat(m, n):
    m = tuple(x % n for x in m)
    return min(m, tuple(-x % n for x in m))


def act(m, v, n):
    a, b, c, d = m
    x, y = v
    return ccol((a*x+b*y, c*x+d*y), n)


def mprod(m, k, n):
    a, b, c, d = m
    e, f, g, h = k
    return cmat((a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h), n)


def full_gram_group(gram, source_order):
    """Every permutation preserving every Gram entry, by complete backtracking."""
    size = len(gram)
    assigned = {}
    used = set()
    result = []

    def visit(depth):
        if depth == size:
            result.append(tuple(assigned[j] for j in range(size)))
            return
        s = source_order[depth]
        for t in range(size):
            if t in used or gram[s][s] != gram[t][t]:
                continue
            if any(gram[s][u] != gram[t][assigned[u]] for u in assigned):
                continue
            assigned[s] = t
            used.add(t)
            visit(depth+1)
            used.remove(t)
            del assigned[s]

    visit(0)
    return set(result)


def run(n):
    primitives = sorted((x, y) for x, y in product(range(n), repeat=2)
                        if gcd(x, y, n) == 1)
    classes = sorted({ccol(v, n) for v in primitives})
    position = {v: j for j, v in enumerate(classes)}
    vertices = {}
    if n == 4:
        rs = ((1, 0), (0, 1), (1, 1))
        ss = ((1, 2), (2, 1), (1, 3))
        for j, (r, s) in enumerate(zip(rs, ss)):
            e = tuple(q(int(i == j)) for i in range(3))
            vertices[ccol(r, n)] = e
            vertices[ccol(s, n)] = vneg(e)
        basis_inverse = I3
    else:
        phi = q(0, 1)
        rows = [
            ((0, 1), (q(0), q(1), phi)),
            ((1, 0), (q(0), q(-1), phi)),
            ((1, 1), (phi, q(0), q(1))),
            ((1, 2), (q(1), phi, q(0))),
            ((1, 3), (q(-1), phi, q(0))),
            ((1, 4), (neg(phi), q(0), q(1))),
        ]
        for w, p in rows:
            vertices[ccol(w, n)] = p
            vertices[ccol(tuple(2*x for x in w), n)] = vneg(p)
        half = Fraction(1, 2)
        basis_inverse = (
            (q(-1, half), q(-half), q(-half, half)),
            (q(-1, half), q(half), q(-half, half)),
            (q(-1, 1), q(0), q(0)),
        )
    check(set(vertices) == set(classes))
    check(len(set(vertices.values())) == len(classes))
    points = [vertices[v] for v in classes]
    gram = tuple(tuple(dot(v, w) for w in points) for v in points)
    bcols = ((1, 0), (0, 1), (1, 1))
    bidx = [position[ccol(v, n)] for v in bcols]
    basis = transpose(tuple(points[j] for j in bidx))
    check(mm(basis, basis_inverse) == I3)
    check(mm(basis_inverse, basis) == I3)

    # Check the complete claimed modular formula for every ordered vertex pair.
    for i, v in enumerate(classes):
        for j, w in enumerate(classes):
            if n == 4:
                expected = q(1 if i == j else
                             -1 if tuple(x % 2 for x in v)
                             == tuple(x % 2 for x in w) else 0)
            else:
                det2 = ((v[0]*w[1] - v[1]*w[0])**2) % 5
                if i == j:
                    expected = q(2, 1)
                elif ccol(tuple(2*x for x in v), n) == w:
                    expected = q(-2, -1)
                elif det2 == 1:
                    expected = q(0, 1)
                else:
                    check(det2 == 4)
                    expected = q(0, -1)
            check(gram[i][j] == expected)

    h = [m for m in product(range(n), repeat=4)
         if (m[0]*m[3]-m[1]*m[2]) % n in {1, n-1}]
    quotient = sorted({cmat(m, n) for m in h})
    permutations = {m: tuple(position[act(m, v, n)] for v in classes)
                    for m in quotient}
    check(len(h) == (96 if n == 4 else 240))
    check(len(quotient) == (48 if n == 4 else 120))
    check(len(set(permutations.values())) == len(quotient))

    orthogonal_matrices = {}
    for m, p in permutations.items():
        check(set(p) == set(range(len(classes))))
        for i in range(len(classes)):
            for j in range(len(classes)):
                check(gram[p[i]][p[j]] == gram[i][j])
        a = transpose(tuple(points[p[j]] for j in bidx))
        real_matrix = mm(a, basis_inverse)
        orthogonal_matrices[m] = real_matrix
        check(mm(transpose(real_matrix), real_matrix) == I3)
        for i, point in enumerate(points):
            check(mv(real_matrix, point) == points[p[i]])

    # Group law on every ordered pair, using the modular matrix multiplication.
    for m in quotient:
        for k in quotient:
            p, r = permutations[m], permutations[k]
            check(tuple(p[r[i]] for i in range(len(classes)))
                  == permutations[mprod(m, k, n)])

    source_order = bidx + [j for j in range(len(classes)) if j not in bidx]
    full_group = full_gram_group(gram, source_order)
    check(full_group == set(permutations.values()))

    def recover(p):
        u, v, w = (classes[p[j]] for j in bidx)
        signs = [eta for eta in (1, -1)
                 if ccol((u[0]+eta*v[0], u[1]+eta*v[1]), n) == w]
        check(len(signs) == 1)
        eta = signs[0]
        result = cmat((u[0], eta*v[0], u[1], eta*v[1]), n)
        check(result in permutations)
        check(permutations[result] == p)
        return result

    for p in full_group:
        recovered = recover(p)
        a = transpose(tuple(points[p[j]] for j in bidx))
        check(orthogonal_matrices[recovered] == mm(a, basis_inverse))
    for m, p in permutations.items():
        check(recover(p) == m)
    orbit = {p[0] for p in full_group}
    check(orbit == set(range(len(classes))))
    stabilizer = sum(p[0] == 0 for p in full_group)
    check(stabilizer == (8 if n == 4 else 10))
    check(tuple(total(p[j] for p in points) for j in range(3)) == (q(),)*3)
    return {
        "modulus": n,
        "primitive_columns": len(primitives),
        "column_classes": len(classes),
        "H_order": len(h),
        "Q_order": len(quotient),
        "all_Gram_preserving_permutations": len(full_group),
        "vertex_stabilizer_order": stabilizer,
        "matrix_orthogonality_and_all_vertex_actions": "PASS",
        "both_inverse_composites_on_every_group_element": "PASS",
        "group_law_on_every_ordered_pair": "PASS",
        "real_basis_inverse_both_composites": "PASS",
        "vertex_table": [
            {"column_class_representative": v,
             "coordinates_in_Q_phi": [[str(a), str(b)] for a, b in vertices[v]]}
            for v in classes
        ],
        "complete_group_action": [
            {"matrix_class_representative_row_major": m,
             "vertex_permutation": permutations[m]}
            for m in quotient
        ],
    }


if __name__ == "__main__":
    started = datetime.now(timezone.utc).isoformat()
    models = [run(4), run(5)]
    result = {
        "actor": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV; SERIES_BOOK_IV_C7; /root/newest_package_check",
        "started_at_utc": started,
        "completed_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "PASS exact geometric realization checks from definitions",
        "inputs": "Explicit task definitions and the independently derived vertex tables; no inherited Original102 proof read.",
        "arithmetic": "Q(phi), phi^2=phi+1; rational pairs using fractions.Fraction; no floating point",
        "assertions_executed": checks,
        "models": models,
    }
    out = Path(__file__).with_name("RESULT.json")
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "models"}))
    print(json.dumps({"orders": [m["all_Gram_preserving_permutations"] for m in models],
                      "stabilizers": [m["vertex_stabilizer_order"] for m in models],
                      "output": str(out)}))
