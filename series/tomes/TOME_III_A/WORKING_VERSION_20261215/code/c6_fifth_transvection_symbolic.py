#!/usr/bin/env python3
"""Exact definition-based control of the five-strand transvection algebra.

No modular sampling or external symbolic library is used.  A sparse integer
polynomial ring has independent vector coordinates v_i,w_i, independent
upper-triangular entries of an alternating J, and three independent sign
variables.  Matrix products are expanded from t_v = I + v v^t J.
The sign quotient is used only for the separate chain normalization check.
This certifies polynomial identities, not the GT action or human inputs.
"""
from itertools import permutations


NAMES = tuple(f"v{i}" for i in range(1, 5)) + tuple(
    f"w{i}" for i in range(1, 5)) + (
    "j12", "j13", "j14", "j23", "j24", "j34", "c1", "c2", "c3")
ZERO_POWER = (0,) * len(NAMES)


class P:
    def __init__(self, value=0):
        if isinstance(value, int):
            self.terms = {ZERO_POWER: value} if value else {}
        else:
            self.terms = {p: c for p, c in value.items() if c}

    def __add__(self, other):
        other = other if isinstance(other, P) else P(other)
        terms = dict(self.terms)
        for power, coefficient in other.terms.items():
            terms[power] = terms.get(power, 0) + coefficient
        return P(terms)

    __radd__ = __add__

    def __neg__(self):
        return P({p: -c for p, c in self.terms.items()})

    def __sub__(self, other):
        return self + -(other if isinstance(other, P) else P(other))

    def __rsub__(self, other):
        return P(other) + -self

    def __mul__(self, other):
        other = other if isinstance(other, P) else P(other)
        terms = {}
        for a, x in self.terms.items():
            for b, y in other.terms.items():
                power = tuple(i + j for i, j in zip(a, b))
                terms[power] = terms.get(power, 0) + x * y
        return P(terms)

    __rmul__ = __mul__

    def __eq__(self, other):
        other = other if isinstance(other, P) else P(other)
        return self.terms == other.terms

    def signs(self):
        """Canonical remainder modulo c1^2-1,c2^2-1,c3^2-1."""
        terms = {}
        for power, coefficient in self.terms.items():
            reduced = power[:14] + tuple(e % 2 for e in power[14:])
            terms[reduced] = terms.get(reduced, 0) + coefficient
        return P(terms)


def variable(i):
    power = list(ZERO_POWER)
    power[i] = 1
    return P({tuple(power): 1})


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(4)] for i in range(4)]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(4)] for i in range(4)]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4))
             for j in range(4)] for i in range(4)]


def trans(a):
    return [[a[j][i] for j in range(4)] for i in range(4)]


def outer(v, w):
    return [[v[i] * w[j] for j in range(4)] for i in range(4)]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def zero(a):
    return all(not x.terms for row in a for x in row)


def check(condition, message):
    if not condition:
        raise AssertionError(message)


I = [[P(int(i == j)) for j in range(4)] for i in range(4)]


def transvection(v, form):
    return add(I, mul(outer(v, v), form))


def main():
    v, w = [variable(i) for i in range(4)], [variable(i) for i in range(4, 8)]
    J = [[P() for _ in range(4)] for _ in range(4)]
    for k, (i, j) in enumerate((i, j) for i in range(4) for j in range(i + 1, 4)):
        J[i][j], J[j][i] = variable(8 + k), -variable(8 + k)
    c = sum(v[i] * J[i][j] * w[j] for i in range(4) for j in range(4))
    tv, tw = transvection(v, J), transvection(w, J)

    comm = sub(mul(tv, tw), mul(tw, tv))
    comm_rhs = scale(c, mul(add(outer(v, w), outer(w, v)), J))
    check(zero(sub(comm, comm_rhs)), "universal commutation identity")
    print("PASS: all coefficients vanish in t_v t_w - t_w t_v - c(v w^t + w v^t)J.")

    braid = sub(mul(mul(tv, tw), tv), mul(mul(tw, tv), tw))
    braid_rhs = scale(1 - c*c, mul(sub(outer(v, v), outer(w, w)), J))
    check(zero(sub(braid, braid_rhs)), "universal braid identity")
    print("PASS: all coefficients vanish in t_v t_w t_v - t_w t_v t_w - (1-c^2)(v v^t-w w^t)J.")
    check(zero(sub(mul(mul(trans(tv), J), tv), J)), "transvection preserves alternating form")
    check(zero(sub(mul(tv, sub(I, mul(outer(v, v), J))), I)), "transvection inverse")
    print("PASS: t_v^t J t_v = J and t_v^(-1) = I-v v^t J as integer polynomial identities.")

    wrong_comm = scale(c, mul(sub(outer(v, w), outer(w, v)), J))
    wrong_braid = scale(1 + c*c, mul(sub(outer(v, v), outer(w, w)), J))
    check(not zero(sub(comm, wrong_comm)), "adverse commutator sign must fail")
    check(not zero(sub(braid, wrong_braid)), "adverse braid sign must fail")
    print("ADVERSE: changing either the commutator plus sign or 1-c^2 to 1+c^2 leaves nonzero exact coefficients.")

    chain = [[P(int(j == i + 1) - int(i == j + 1)) for j in range(4)] for i in range(4)]
    basis = [[P(int(i == j)) for i in range(4)] for j in range(4)]
    ts = [transvection(e, chain) for e in basis]
    determinant = P()
    for p in permutations(range(4)):
        sign = (-1) ** sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
        term = P(sign)
        for i in range(4):
            term = term * chain[i][p[i]]
        determinant = determinant + term
    check(determinant == 1, "unimodular chain form")
    for i in range(4):
        for j in range(i + 1, 4):
            if j == i + 1:
                check(zero(sub(mul(mul(ts[i], ts[j]), ts[i]),
                               mul(mul(ts[j], ts[i]), ts[j]))), "adjacent chain braid")
            else:
                check(zero(sub(mul(ts[i], ts[j]), mul(ts[j], ts[i]))), "distant chain commute")
    check(sub(mul(ts[0], ts[1]), mul(ts[1], ts[0]))[0][0] == -1,
          "fixed chain is genuinely noncommutative over every Z_l")
    print("PASS: the fixed chain has det(J)=1, all braid relations, and (t1 t2-t2 t1)[1,1]=-1.")

    signs = [variable(i) for i in range(14, 17)]
    eps = [P(1)]
    for s in signs:
        eps.append(eps[-1] * s)
    check(all((e*e).signs() == 1 for e in eps), "normalization signs square to one")
    check(all((eps[i]*eps[i+1]*signs[i]).signs() == 1 for i in range(3)),
          "normalized adjacent pairings")
    print("PASS: epsilon_i^2=1 and epsilon_i epsilon_(i+1)c_i=1 in Z[c1,c2,c3]/(c1^2-1,c2^2-1,c3^2-1).")
    print("ALL CHECKS PASS. Generic integer polynomial identities; no modular sampling and no arithmetic/GT existence claim.")


if __name__ == "__main__":
    main()
