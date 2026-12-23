# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 16: thm-ch16-integration: the divided-power Dirichlet integral on simplices of dimension q<=3 and Stokes's formula, by exact integration.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch16_stokes.py    Needs: sympy
# Check for Tome II.A, Chapter 16: the divided-power Dirichlet integral on the simplex
#   k_q(T^[b] X_1^[a_1] ... X_q^[a_q] dX_1 ^ ... ^ dX_q) = binom(b+|a|+q, b) T^[b+|a|+q]
# (1) equals the integral over {X_i >= 0, X_1+...+X_q <= T} (T>0), coordinates X_1..X_q, X_0 = T - sum;
# (2) satisfies Stokes: k_q(sum_i (-1)^i d_i omega) = k_{q+1}(d omega) for omega in C^{p,q} on Delta[q+1],
#     the faces d_i setting X_i = 0 and renumbering, with dX_0 = -(dX_1+...+dX_m) in Psi.
import itertools, random, sys
import sympy as sp

T = sp.Symbol('T', positive=True)

def X(m):
    return sp.symbols(' '.join(f'X{i}' for i in range(m + 1)), seq=True)

def dp(x, a):
    return x**a / sp.factorial(a)

def integrate_simplex(f, q, Xs):
    # f polynomial in T, X_1..X_q (X_0 eliminated); integrate over X_i>=0, sum<=T
    if q == 0:
        return sp.expand(f)
    res = f
    # integrate X_q from 0 to T - X_1 - ... - X_{q-1}, then X_{q-1}, ...
    for j in range(q, 0, -1):
        upper = T - sum(Xs[1:j])
        res = sp.integrate(res, (Xs[j], 0, upper))
    return sp.expand(res)

# a q-form on Delta[m] is a dict: frozenset/tuple of increasing indices (subset of 1..m) -> coefficient polynomial
# in X_0..X_m (we always eliminate X_0 = T - sum X_i before integrating).

def wedge_basis_reduce(form, m):
    # form: dict tuple(indices in 0..m, any order) -> coeff; rewrite dX_0 = -(dX_1+...+dX_m), sort with sign
    out = {}
    def add(idx, c):
        if len(set(idx)) < len(idx):
            return
        perm = sorted(range(len(idx)), key=lambda t: idx[t])
        # sign of permutation
        sign = 1
        p = list(perm)
        visited = [False]*len(p)
        for s in range(len(p)):
            if not visited[s]:
                L = 0; t = s
                while not visited[t]:
                    visited[t] = True; t = p[t]; L += 1
                if L % 2 == 0: sign = -sign
        key = tuple(sorted(idx))
        out[key] = sp.expand(out.get(key, 0) + sign * c)
    for idx, c in form.items():
        if 0 in idx:
            pos = idx.index(0)
            for r in range(1, m + 1):
                new = list(idx); new[pos] = r
                add(tuple(new), -c)
        else:
            add(tuple(idx), c)
    return {k: v for k, v in out.items() if v != 0}

def d_form(form, m, Xs):
    # exterior derivative: d(f dX_I) = sum_j df/dX_j dX_j ^ dX_I, j over 0..m, with T = sum X_j treated via X_0
    out = {}
    for idx, c in form.items():
        for j in range(m + 1):
            der = sp.diff(c, Xs[j])
            if der != 0:
                key = (j,) + tuple(idx)
                out[key] = out.get(key, 0) + der
    return wedge_basis_reduce(out, m)

def face(form, m, i, Xs, Ys):
    # d_i: Delta[m] -> Delta[m-1]: X_j -> Y_j (j<i), 0 (j=i), Y_{j-1} (j>i); dX likewise
    sub = {}
    for j in range(m + 1):
        if j < i: sub[Xs[j]] = Ys[j]
        elif j == i: sub[Xs[j]] = 0
        else: sub[Xs[j]] = Ys[j - 1]
    out = {}
    for idx, c in form.items():
        newidx = []
        zero = False
        for j in idx:
            if j == i: zero = True; break
            newidx.append(j if j < i else j - 1)
        if zero: continue
        cc = sp.expand(c.subs(sub, simultaneous=True))
        out[tuple(newidx)] = out.get(tuple(newidx), 0) + cc
    return wedge_basis_reduce(out, m - 1)

def k_int(form, q, Xs):
    # integrate a top form on Delta[q]: coefficient of dX_1..dX_q, X_0 eliminated
    top = tuple(range(1, q + 1))
    c = form.get(top, 0)
    c = sp.expand(sp.sympify(c).subs(Xs[0], T - sum(Xs[1:q + 1])))
    return integrate_simplex(c, q, Xs)

def check_dirichlet(maxdeg=4):
    for q in range(0, 4):
        Xs = X(q)
        for b in range(0, 3):
            for a in itertools.product(range(0, 3), repeat=q):
                f = dp(T, b)
                for i, ai in enumerate(a):
                    f *= dp(Xs[i + 1], ai)
                val = integrate_simplex(f, q, Xs)
                n = b + sum(a) + q
                expect = sp.binomial(n, b) * dp(T, n)
                if sp.simplify(val - expect) != 0:
                    print('Dirichlet FAIL', q, b, a, val, expect); return False
    print('Dirichlet formula: OK for q<=3, exponents <=2')
    return True

def random_form(p, q, m, Xs, rng):
    # random element of Gamma^p Phi_m (x) Lambda^q Psi_m : polynomial of degree p in X_0..X_m, dX_I with I subset 1..m
    form = {}
    for I in itertools.combinations(range(1, m + 1), q):
        c = 0
        for mono in itertools.combinations_with_replacement(range(m + 1), p):
            coef = rng.randint(-3, 3)
            if coef == 0: continue
            term = 1
            from collections import Counter
            for j, e in Counter(mono).items():
                term *= dp(Xs[j], e)
            c += coef * term
        if c != 0:
            form[I] = sp.expand(c)
    return form

def check_stokes(trials=3):
    rng = random.Random(20261221)
    for q in range(0, 3):
        m = q + 1
        Xs = X(m); Ys = X(m - 1)
        for p in range(0, 4):
            for _ in range(trials):
                w = random_form(p, q, m, Xs, rng)
                if not w: continue
                lhs = 0
                for i in range(m + 1):
                    fw = face(w, m, i, Xs, Ys)
                    lhs += (-1)**i * k_int(fw, q, Ys)
                rhs = k_int(d_form(w, m, Xs), q + 1, Xs)
                if sp.simplify(lhs - rhs) != 0:
                    print('Stokes FAIL', q, p, sp.simplify(lhs - rhs)); return False
    print('Stokes k_q(sum (-1)^i d_i w) = k_{q+1}(dw): OK for q<=2, p<=3, random forms')
    return True

def check_cup_example():
    # on Delta[2]: k(dX1^dX2) vs cup of the 1-cochains
    Xs = X(2)
    vol = {(1, 2): sp.Integer(1)}
    I_vol = k_int(vol, 2, Xs)
    # 1-cochains: integrate dX1 over edge (0,1) and dX2 over edge (1,2)
    # edge (0,1) = face d_2 of Delta[2]; edge (1,2) = face d_0
    Ys = X(1)
    a = k_int(face({(1,): sp.Integer(1)}, 2, 2, Xs, Ys), 1, Ys)
    b = k_int(face({(2,): sp.Integer(1)}, 2, 0, Xs, Ys), 1, Ys)
    print('integral of dX1^dX2 over Delta^2 =', I_vol, '; cup (dX1 on 01)(dX2 on 12) =', sp.expand(a * b))

if __name__ == '__main__':
    ok1 = check_dirichlet()
    ok2 = check_stokes()
    check_cup_example()
    sys.exit(0 if (ok1 and ok2) else 1)
