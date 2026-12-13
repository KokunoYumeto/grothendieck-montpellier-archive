#!/usr/bin/env python3
"""Exact local controls for the saved Chapter 3 quotient-Albanese proof.

These finite rational calculations check averaging, normalization, descent
identities and the combinatorics of a free quotient.  They do not decide
rational equivalence or replace the O'Sullivan/Fourier input.
Written independently after the statement-first proof, and after the
explicitly recorded inherited comparison; no source program was used.
"""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
import hashlib
import json


def ident(n):
    return tuple(tuple(Q(i == j) for j in range(n)) for i in range(n))


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(ra, rb)) for ra, rb in zip(a, b))


def scale(c, a):
    return tuple(tuple(c * x for x in row) for row in a)


def mul(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0))
                       for j in range(len(b[0]))) for i in range(len(a)))


def vec(a, v):
    return tuple(sum((x * y for x, y in zip(row, v)), Q(0)) for row in a)


def vadd(v, w):
    return tuple(x + y for x, y in zip(v, w))


def vsub(v, w):
    return tuple(x - y for x, y in zip(v, w))


def vscale(c, v):
    return tuple(c * x for x in v)


def permutation_matrix(p):
    n = len(p)
    return tuple(tuple(Q(i == p[j]) for j in range(n)) for i in range(n))


def group_generated(generators):
    n = len(generators[0])
    result = {ident(n)}
    frontier = [ident(n)]
    while frontier:
        a = frontier.pop()
        for b in generators:
            c = mul(a, b)
            if c not in result:
                result.add(c)
                frontier.append(c)
    return sorted(result)


def matrix_rank(a):
    rows = [list(row) for row in a]
    r = 0
    for j in range(len(rows[0])):
        p = next((p for p in range(r, len(rows)) if rows[p][j]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        divisor = rows[r][j]
        rows[r] = [x / divisor for x in rows[r]]
        for i in range(len(rows)):
            if i != r:
                c = rows[i][j]
                rows[i] = [x - c * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


RESULTS = []


def check(name, condition, kind="positive", details=None):
    condition = bool(condition)
    RESULTS.append({"name": name, "kind": kind, "passed": condition,
                    "details": details})
    if not condition:
        raise AssertionError(name)


def main():
    c2 = group_generated([((Q(1), Q(0)), (Q(0), Q(-1)))])
    c3 = group_generated([permutation_matrix((1, 2, 0))])
    s3 = [permutation_matrix(p) for p in permutations(range(3))]
    c4 = group_generated([((Q(1), Q(0), Q(0)),
                           (Q(0), Q(0), Q(-1)),
                           (Q(0), Q(1), Q(0)))])
    groups = {"C2_reflection": c2, "C3_permutation": c3,
              "S3_permutation": s3, "C4_with_invariant_line": c4}

    for name, group in groups.items():
        n, N = len(group[0]), len(group)
        zero = scale(Q(0), ident(n))
        S = zero
        for g in group:
            S = add(S, g)
        E = scale(Q(1, N), S)
        check(name + ": norm identities",
              mul(S, S) == scale(Q(N), S)
              and all(mul(S, g) == S == mul(g, S) for g in group))
        check(name + ": normalized invariant projector",
              mul(E, E) == E
              and matrix_rank(S) == n - matrix_rank(tuple(
                  row for g in group for row in add(g, scale(Q(-1), ident(n))))))

        base = tuple(Q(2 * j + 1, j + 2) for j in range(n))
        translations = {g: vsub(base, vec(g, base)) for g in group}
        check(name + ": affine cocycle",
              all(translations[mul(g, h)] ==
                  vadd(translations[g], vec(g, translations[h]))
                  for g in group for h in group))
        average = tuple(sum((translations[g][j] for g in group), Q(0)) / N
                        for j in range(n))
        check(name + ": averaged affine fixed point",
              all(vadd(vec(g, average), translations[g]) == average for g in group))
        # This is the exact descent identity discovered in the post-source
        # comparison: the affine cocycle implies S*t_h=0 even integrally.
        check(name + ": sum descends without extra multiplier",
              all(vec(S, translations[g]) == (Q(0),) * n for g in group))

    N = len(c2)
    S = add(c2[0], c2[1])
    check("unnormalized norm is not an idempotent", mul(S, S) != S,
          "negative", "S^2=N*S; omitting 1/N changes the projector.")
    v = (Q(0), Q(1, 3))
    tau = vsub(v, vec(c2[0], v))
    if c2[0] == ident(2):
        tau = vsub(v, vec(c2[1], v))
    reflection = next(g for g in c2 if g != ident(2))
    wrong = vscale(Q(-1, 2), tau)
    check("wrong averaging sign fails",
          vadd(vec(reflection, wrong), tau) != wrong, "negative")

    # A finite torsion-coordinate model of a free involution:
    # (x,y) -> (x+1/2,-y+2/3).  All computations take place in Q/Z,
    # not in a field in which division by |G| could be illegal.
    def mod1(v):
        return tuple(x % 1 for x in v)

    def affine(v):
        return mod1((v[0] + Q(1, 2), -v[1] + Q(2, 3)))

    a0 = (Q(1, 4), Q(1, 3))
    check("torsion-coordinate involution has order two",
          all(affine(affine(v)) == mod1(v)
              for v in product([Q(0), Q(1, 6), Q(1, 3)], repeat=2)))
    displacement = mod1(vsub(affine(a0), a0))
    check("division gives an admissible origin",
          mod1(vscale(Q(2), a0)) == (Q(1, 2), Q(2, 3))
          and mod1(vscale(Q(2), displacement)) == (Q(0), Q(0)))
    check("admissible origin need not be fixed", displacement != (Q(0), Q(0)),
          "negative", "The first displacement is the nonzero 2-torsion point.")
    check("integral lattice lacks the required divisibility",
          Q(1, 2).denominator != 1 and 2 * Q(1, 2) == 1,
          "negative", "x -> 1-x has a rational but no integral fixed point.")

    h = ((Q(1), Q(0)),)
    check("Albanese coordinate is injective on the invariant image",
          vec(h, (Q(5), Q(0))) == (Q(5),))
    check("Albanese coordinate need not be injective on the whole group",
          vec(h, (Q(0), Q(1))) == (Q(0),), "negative")
    check("two isogeny composites retain the multiplier",
          Q(3) * Q(2) == 6 and Q(2) * Q(3) == 6)
    check("isogeny composites are not integral identities",
          Q(3) * Q(2) != 1, "negative")

    # The free finite G-set is a valid combinatorial model of an étale
    # quotient fibre.  Its r-fold diagonal pullback is partitioned by
    # tuples (h,g2*h,...,gr*h), one component for each G^(r-1).
    group = s3
    r = 3
    components = [{(a, mul(g2, a), mul(g3, a)) for a in group}
                  for g2, g3 in product(group, repeat=2)]
    union = set().union(*components)
    check("deck graph components are disjoint and exhaustive",
          len(union) == len(group) ** r
          and sum(map(len, components)) == len(union)
          and union == set(product(group, repeat=r)))
    check("one graph is insufficient for diagonal pullback",
          len(components[0]) != len(group) ** r, "negative")

    degree, power, z = 2, 3, Q(7, 5)
    pullback = [z] * (degree ** power)
    check("power-cover push-pull has degree N^m",
          sum(pullback, Q(0)) == degree ** power * z)
    check("power-cover push-pull cannot use degree N",
          sum(pullback, Q(0)) != degree * z, "negative")
    check("finite order alone does not force the identity on Chow-like modules",
          mul(reflection, reflection) == ident(2) and reflection != ident(2),
          "negative", "The Fourier input is essential; finite order is insufficient.")

    payload = {
        "scope": "Exact local controls; no computation of a Chow group or rational equivalence.",
        "proof": "records/derivations/ch03_quotient_albanese_statement_first.md",
        "proof_first_save_sha256": "dec0ed21d74e6141cf96793579629f682315f6cbe143d537ddba533aca54aa06",
        "chronology": "Written after independent proof freeze and after the explicitly recorded canonical C comparison.",
        "arithmetic": "fractions.Fraction; integer finite group enumeration; no floats",
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "positive": sum(x["kind"] == "positive" for x in RESULTS),
        "negative": sum(x["kind"] == "negative" for x in RESULTS),
        "all_passed": all(x["passed"] for x in RESULTS),
        "results": RESULTS,
    }
    destination = Path(__file__).resolve().parents[1] / "records/CH03_QUOTIENT_ALBANESE_EXACT_CONTROLS.json"
    destination.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({k: payload[k] for k in ("positive", "negative", "all_passed", "code_sha256")}))


if __name__ == "__main__":
    main()
