#!/usr/bin/env python3
"""Original statement-driven Schreier-module computation for F61.

GPT-6 Astra (OpenAI), ChatGPT Pro mode;
SERIES_BOOK_III_C5 / TOME_III_A / root.

No inherited target program or proof is imported. A returned modular
certificate is rechecked by integer multiplication, separately from
the elimination that finds it. This is a linear necessary-condition
calculation; no linear solution is advertised as a nonabelian solution.
"""
import collections
import datetime
import hashlib
import json
import pathlib
import sys

import sympy as sp


def inverse(word):
    return tuple(-a for a in word[::-1])


def reduce_word(word):
    out = []
    for a in word:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def substitute(word, images):
    out = []
    for a in word:
        w = images[abs(a)]
        out.extend(w if a > 0 else inverse(w))
    return reduce_word(out)


def mul(g, h):
    return ((g[0] + pow(2, g[1], 7) * h[0]) % 7,
            (g[1] + h[1]) % 3)


def inv(g):
    return ((-pow(pow(2, g[1], 7), -1, 7) * g[0]) % 7,
            (-g[1]) % 3)


generators = {1: (0, 1), 2: (1, 1)}
generators.update({-i: inv(g) for i, g in list(generators.items())})


def evaluate(word):
    g = (0, 0)
    for a in word:
        g = mul(g, generators[a])
    return g


class Schreier:
    def __init__(self, base, action, size):
        self.base, self.action = base, action
        self.words = {base: ()}
        todo = collections.deque([base])
        while todo:
            d = todo.popleft()
            for a in (1, 2, -1, -2):
                e = action(d, a)
                if e not in self.words:
                    self.words[e] = self.words[d] + (a,)
                    todo.append(e)
        assert len(self.words) == size
        self.states = list(self.words)
        self.edges, self.basis = {}, []
        for d in self.states:
            for a in (1, 2):
                e = action(d, a)
                w = reduce_word(self.words[d] + (a,) + inverse(self.words[e]))
                if w:
                    self.edges[d, a] = len(self.basis)
                    self.basis.append(w)
        assert len(self.basis) == size + 1
        for i, w in enumerate(self.basis):
            v = self.rewrite(w)
            assert v == [int(j == i) for j in range(len(self.basis))]

    def rewrite(self, word):
        v = [0] * len(self.basis)
        d = self.base
        for a in word:
            e = self.action(d, a)
            key = (d, a) if a > 0 else (e, -a)
            if key in self.edges:
                v[self.edges[key]] += 1 if a > 0 else -1
            d = e
        assert d == self.base, ("not a subgroup word", word, d)
        return v


def coset_action(p, a):
    b, k = generators[a]
    return (pow(pow(2, k, 7), -1, 7) * (p + b)) % 7


def act_word(p, word):
    for a in word:
        p = coset_action(p, a)
    return p


def modular_solve(a, b, modulus):
    """Solve A x=b modulo 3 or 9, with exact elementary operations.

    Unit pivots eliminate columns. The remaining matrix is divisible by 3
    and becomes a field problem. Column permutations, and only permutations,
    are used; elimination rows are retained for independent verification.
    """
    a = [[int(x) % modulus for x in row] for row in a]
    b = [int(x) % modulus for x in b]
    m, n = len(a), len(a[0])
    original_a, original_b = [row[:] for row in a], b[:]
    order = list(range(n))
    rank = 0
    while rank < min(m, n):
        pivot = next(((i, j) for i in range(rank, m)
                      for j in range(rank, n) if a[i][j] % 3), None)
        if pivot is None:
            break
        i, j = pivot
        a[rank], a[i] = a[i], a[rank]
        b[rank], b[i] = b[i], b[rank]
        for row in a:
            row[rank], row[j] = row[j], row[rank]
        order[rank], order[j] = order[j], order[rank]
        unit = pow(a[rank][rank], -1, modulus)
        a[rank] = [(x * unit) % modulus for x in a[rank]]
        b[rank] = (b[rank] * unit) % modulus
        for i in range(m):
            if i != rank:
                t = a[i][rank]
                a[i] = [(x - t * y) % modulus
                        for x, y in zip(a[i], a[rank])]
                b[i] = (b[i] - t * b[rank]) % modulus
        rank += 1
    if modulus == 3:
        if any(b[i] for i in range(rank, m)):
            return None
        tail = [0] * (n - rank)
    else:
        if any(b[i] % 3 for i in range(rank, m)):
            return None
        if rank == m:
            tail = [0] * (n - rank)
        elif rank == n:
            if any(b[i] for i in range(rank, m)):
                return None
            tail = []
        else:
            aa = [[a[i][j] // 3 for j in range(rank, n)]
                  for i in range(rank, m)]
            bb = [b[i] // 3 for i in range(rank, m)]
            tail = modular_solve(aa, bb, 3)
            if tail is None:
                return None
    current = [0] * rank + tail
    for i in range(rank):
        current[i] = (b[i] - sum(a[i][j] * current[j]
                                for j in range(rank, n))) % modulus
    answer = [0] * n
    for j, k in enumerate(order):
        answer[k] = current[j]
    assert all((sum(x * y for x, y in zip(row, answer)) - val) % modulus == 0
               for row, val in zip(original_a, original_b))
    return answer


def main(out):
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    r = Schreier((0, 0), lambda d, a: mul(d, generators[a]), 21)
    k = Schreier(0, coset_action, 7)
    peripheral = []
    for name, word in (("x", (1,)), ("y", (2,)), ("z", (-2, -1))):
        unseen = set(range(7))
        lengths = []
        while unseen:
            p = min(unseen)
            cyc, c = [], p
            while c not in cyc:
                cyc.append(c)
                c = act_word(c, word)
            assert c == p
            unseen.difference_update(cyc)
            lengths.append(len(cyc))
            if len(cyc) == 3:
                w = k.words[p] + word * 3 + inverse(k.words[p])
                peripheral.append((name, p, k.rewrite(w)))
        assert sorted(lengths) == [1, 3, 3]
    a_word = (1,)
    t_word = (1, -2)
    b_word = inverse(t_word) + (2,) + t_word
    uk_system = sp.Matrix([v for _, _, v in peripheral]
                          + [k.rewrite(a_word), k.rewrite(b_word)])
    rhs = sp.Matrix([0] * 6 + [1, 0])
    uk = uk_system.inv() * rhs
    assert all(v.q == 1 for v in uk)
    uk = [int(v) for v in uk]

    def u(word):
        return sum(a * b for a, b in zip(k.rewrite(word), uk))

    matrices = {}
    for name, images in (("alpha", {1: (2,), 2: (1,)}),
                         ("beta", {1: (2,), 2: (-2, -1)})):
        cols = []
        for w in r.basis:
            sw = substitute(w, images)
            assert evaluate(sw) == (0, 0)
            cols.append(r.rewrite(sw))
        matrices[name] = sp.Matrix.hstack(*map(sp.Matrix, cols))
    ident = sp.eye(22)
    alpha, beta = matrices["alpha"], matrices["beta"]
    assert alpha * alpha == ident
    assert beta * beta * beta == ident
    e = sp.Matrix([[sum((1 if a > 0 else -1) for a in w if abs(a) == i)
                    for w in r.basis] for i in (1, 2)])
    c = e.col_join(ident + alpha).col_join(ident + beta + beta * beta)
    ell = []
    for w in r.basis:
        h = (2, -1) + w + (1,) + inverse(w) + (-2,) + w
        assert evaluate(h) == (0, 0)
        ell.append(u(h))
    certificate = modular_solve(c.T.tolist(), ell, 9)
    report = {
        "started_at_utc": started,
        "identity": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root",
        "source_exposure": "Statement packet only for the target congruence; no inherited proof or target code.",
        "group": "C7 semidirect C3, action exponent2",
        "R_schreier_basis_words": [list(w) for w in r.basis],
        "K_schreier_basis_words": [list(w) for w in k.basis],
        "K_character_coefficients": uk,
        "K_character_system_determinant": int(uk_system.det()),
        "peripheral_rows": peripheral,
        "alpha_matrix": alpha.tolist(),
        "beta_matrix": beta.tolist(),
        "exponent_sum_matrix": e.tolist(),
        "constraint_matrix": c.tolist(),
        "functional_L": ell,
        "mod9_certificate": certificate,
        "certificate_found": certificate is not None,
    }
    if certificate is not None:
        exact = [sum(certificate[i] * int(c[i, j]) for i in range(c.rows))
                 for j in range(c.cols)]
        residual = [ell[j] - exact[j] for j in range(c.cols)]
        assert all(t % 9 == 0 for t in residual)
        report["exact_residual_divided_by9"] = [t // 9 for t in residual]
    report["completed_at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    report["code_sha256"] = hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    assert not out.exists()
    out.write_text(json.dumps(report, indent=2, default=int) + "\n")
    print(json.dumps({key: report[key] for key in
                     ("started_at_utc", "completed_at_utc", "certificate_found",
                      "K_character_system_determinant", "functional_L")}))


if __name__ == "__main__":
    main(sys.argv[1])
