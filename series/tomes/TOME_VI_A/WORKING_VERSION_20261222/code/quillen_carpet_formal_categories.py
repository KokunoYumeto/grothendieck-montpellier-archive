"""Chapter 2, Quillen's theorem on formal categories: the rings C_n in examples.

For a de Rham complex on a free module Omega of rank d over a finite commutative F_p-algebra R the program computes, by linear
algebra over F_p, the submodule C_n of P^(x)n, P = R e + Omega, that is cut out by the quadratic relations, and tests
  (1) dim C_n = dim R * (number of monomials of degree <= n in d variables), which is the exactness statement of the proof;
  (2) C_n is closed under the product of P^(x)n;
  (3) C_n is contained in C_m (x) C_(n-m), and epsilon maps C_n onto C_(n-1);
  (4) for a derivation delta with delta delta != 0 the dimension is smaller, so the condition is used.
Exact arithmetic, no input. Running time: some seconds.
"""
import itertools, random
from math import comb

class Alg:
    """R = F_p[x]/(x^m); elements are tuples of length m."""
    def __init__(self, p, m): self.p, self.m = p, m; self.one = tuple([1] + [0]*(m-1)); self.zero = tuple([0]*m)
    def add(self, a, b): return tuple((x+y) % self.p for x, y in zip(a, b))
    def scal(self, c, a): return tuple(c*x % self.p for x in a)
    def mul(self, a, b):
        r = [0]*self.m
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if i+j < self.m: r[i+j] = (r[i+j]+x*y) % self.p
        return tuple(r)
    def basis(self): return [tuple(int(i == j) for j in range(self.m)) for i in range(self.m)]

class DeRham:
    """delta on R: list of d functions R -> R (coefficients of delta r); delta on Omega: dict (k) -> {(a,b): coefficient}, a < b."""
    def __init__(self, R, d, d0, d1): self.R, self.d, self.d0, self.d1 = R, d, d0, d1

def add_to(v, key, c, R):
    s = R.add(v.get(key, R.zero), c)
    if any(s): v[key] = s
    else: v.pop(key, None)

def right_mult(X, word, r):
    """(b_1 (x) ... (x) b_n) . r as a combination of words with coefficients on the left; letters: 0 = e, k >= 1 = w_k, (a,b) = w_a w_b, ('e',k) = w_k e."""
    R = X.R
    if not word: return {(): r}
    u, b = word[:-1], word[-1]; out = {}
    for w, c in right_mult(X, u, r).items(): add_to(out, w+(b,), c, R)
    if b == 0:
        for k in range(1, X.d+1):
            rk = X.d0[k-1](r)
            if any(rk):
                for w, c in right_mult(X, u, rk).items(): add_to(out, w+(k,), c, R)
    return out

def product(X, b, c):
    """product P (x) P -> B_2 on letters: list of (coefficient in R, letter of B_2)"""
    R = X.R; m1 = R.scal(-1, R.one)
    if b == 0 and c == 0: return []
    if b != 0 and c == 0: return [(R.one, ('e', b))]
    if b == 0: return [(m1, ('e', c))] + [(v, ab) for ab, v in X.d1.get(c, {}).items()]
    if b == c: return []
    return [(R.one, (b, c))] if b < c else [(m1, (c, b))]

def conditions(X, n):
    """for every word of P^(x)n the image under all neighbouring products, as {row: element of R}"""
    R = X.R; out = {}
    for word in itertools.product(range(X.d+1), repeat=n):
        im = {}
        for i in range(n-1):
            for coef, letter in product(X, word[i], word[i+1]):
                for w, c in right_mult(X, word[:i], coef).items(): add_to(im, (i,)+w+(letter,)+word[i+2:], c, R)
        out[word] = im
    return out

def nullspace(cols, p):
    """kernel of the matrix whose columns are dicts row -> value"""
    piv = {}; ker = []
    for j, col in enumerate(cols):
        v = dict(col); comb_ = {j: 1}
        while v:
            r = min(v, key=repr)
            if r in piv:
                w, cw = piv[r]; f = v[r]
                for k, x in w.items():
                    y = (v.get(k, 0)-f*x) % p
                    if y: v[k] = y
                    else: v.pop(k, None)
                for k, x in cw.items():
                    y = (comb_.get(k, 0)-f*x) % p
                    if y: comb_[k] = y
                    else: comb_.pop(k, None)
            else:
                f = pow(v[r], -1, p); piv[r] = ({k: x*f % p for k, x in v.items()}, {k: x*f % p for k, x in comb_.items()}); break
        else: ker.append(comb_)
    return ker, len(piv)

def C(X, n):
    """basis over F_p of C_n: list of {word: element of R}"""
    R = X.R; words = list(itertools.product(range(X.d+1), repeat=n)); idx = [(w, b) for w in words for b in R.basis()]
    if n < 2: return [{w: b} for w, b in idx]
    con = conditions(X, n); cols = []
    for w, b in idx:
        c = {}
        for row, val in con[w].items():
            for k, x in enumerate(R.mul(b, val)):
                if x: c[(row, k)] = x
        cols.append(c)
    ker, _ = nullspace(cols, R.p); out = []
    for v in ker:
        e = {}
        for j, x in v.items(): add_to(e, idx[j][0], R.scal(x, idx[j][1]), R)
        out.append(e)
    return out

def inside(X, n, v, con, places):
    """do the conditions at the given places hold for v?"""
    R = X.R; im = {}
    for w, a in v.items():
        for row, val in con[w].items():
            if row[0] in places: add_to(im, row, R.mul(a, val), R)
    return not im

def times(X, v, u):
    R = X.R; out = {}
    for w, a in v.items():
        for w2, b in u.items():
            if all(x == 0 or y == 0 for x, y in zip(w, w2)): add_to(out, tuple(x or y for x, y in zip(w, w2)), R.mul(a, b), R)
    return out

def rank(vs, p):
    cols = [{(w, k): x for w, a in v.items() for k, x in enumerate(a) if x} for v in vs]
    return nullspace(cols, p)[1]

def test(name, X, nmax, good=True):
    R = X.R; res = []; prev = None; rnd = random.Random(1)
    for n in range(1, nmax+1):
        B = C(X, n); want = R.m*comb(n+X.d, X.d); res.append((len(B), want))
        if good:
            assert len(B) == want, (name, n, len(B), want)
            if n >= 2:
                con = conditions(X, n)
                for _ in range(40):
                    a, b = ({}, {})
                    for v in (a, b):
                        for e in rnd.sample(B, min(4, len(B))):
                            c = rnd.randrange(R.p)
                            for w, x in e.items(): add_to(v, w, R.scal(c, x), R)
                    assert inside(X, n, times(X, a, b), con, set(range(n-1))), (name, 'not a subring', n)
                eps = []
                for v in B:
                    first, last = {}, {}
                    for w, a in v.items():
                        if w[-1] == 0: add_to(last, w[:-1], a, R)
                        if w[0] == 0: add_to(first, w[1:], a, R)
                    assert first == last, (name, 'the two maps epsilon differ', n)
                    eps.append(last)
                assert rank(eps, R.p) == len(prev), (name, 'not surjective', n)
        prev = B
    if not good: assert res[-1][0] < res[-1][1], (name, res)
    print('%-58s' % name, 'dim C_n:', [a for a, b in res], '' if good else '(PBW value %s)' % [b for a, b in res])

def main():
    der = lambda p, m, g: (lambda r: tuple(((i+1)*r[i+1] if i+1 < m else 0) % p for i in range(m)) if g == 1 else Alg(p, m).mul(g, tuple(((i+1)*r[i+1] if i+1 < m else 0) % p for i in range(m))))
    zero = lambda m: (lambda r: tuple([0]*m))
    # R = F_p[x]/(x^p), Omega = R dx, delta = d: differential operators on the line, with divided powers
    for p, nmax in ((2, 6), (3, 5)):
        test('R = F_%d[x]/(x^%d), Omega = R dx' % (p, p), DeRham(Alg(p, p), 1, [der(p, p, 1)], {}), nmax)
    # the same with a second form w_2 and delta w_2 = x dx w_2: a non-trivial rank-two case over a non-central base
    R = Alg(3, 3); x = (0, 1, 0)
    test('R = F_3[x]/(x^3), rank 2, d w_2 = x dx w_2', DeRham(R, 2, [der(3, 3, 1), zero(3)], {2: {(1, 2): x}}), 4)
    # Lie algebras over F_p (R = F_p, delta = 0 on R): sl_2, Heisenberg
    for p in (2, 3, 5):
        R = Alg(p, 1); z = zero(1); c = lambda a: (a % p,)
        test('sl_2 over F_%d' % p, DeRham(R, 3, [z, z, z], {1: {(1, 2): c(2)}, 2: {(1, 3): c(-1)}, 3: {(2, 3): c(2)}}), 3 if p == 5 else 4)
    R = Alg(2, 1); z = zero(1)
    test('Heisenberg over F_2', DeRham(R, 3, [z, z, z], {3: {(1, 2): (1,)}}), 4)
    # delta delta != 0: d a = a b, d b = b c, d c = 0
    for p in (2, 3):
        R = Alg(p, 1); z = zero(1)
        test('d a = ab, d b = bc, d c = 0 over F_%d' % p, DeRham(R, 3, [z, z, z], {1: {(1, 2): (1,)}, 2: {(2, 3): (1,)}}), 3, good=False)
    print('all tests passed')

if __name__ == '__main__': main()
