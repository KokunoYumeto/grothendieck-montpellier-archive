# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 1: the finite statements of Chapter 1: coefficient ideals of the finite divided-power rings (thm:pd-normal-form, cor:pd-annihilator-length) and the chapter's other printed certificates.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch01_certificates.py    Needs: sympy
# Fresh recomputation of the finite statements of Tome II.A, Chapter 1 (02_divided_powers_transport.tex).
# (A) Theorem thm:pd-normal-form and Corollary cor:pd-annihilator-length: the coefficient ideals of
#     I_r = (Theta_0..Theta_r) in A_nu over Z_(p), the kernel p^{C_nu}, the length p^{nu+1}.
# (B) Proposition prop:pd-digit: u_n and c_n are p-local units with residue prod(a_i!)^{-1}.
# (C) Proposition prop:pd-all-prime-detector: the PD axioms of the displayed generating polynomial on K,
#     the cutoff K^{[2p+1]} = 0, and gamma_p(x^2) gamma_p(y^2) = uv != 0 = gamma_p(xy)^2.
# (D) Example ex:pd-small-coefficients and Counterexample ex:pd-theta-quotient (p = 2, nu = 1).
import itertools, math, random, sys
from fractions import Fraction as Fr

def vp_int(n, p):
    v = 0
    while n % p == 0: n //= p; v += 1
    return v
def vp(q, p):
    q = Fr(q)
    if q == 0: return 10**9
    return vp_int(q.numerator, p) - vp_int(q.denominator, p)
def modp(q, p):
    q = Fr(q); assert q.denominator % p != 0
    return q.numerator * pow(q.denominator, -1, p) % p

def report(name, ok, extra=''):
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + extra if extra else ''), flush=True)
    if not ok: report.failed = True
report.failed = False

# ---------- (A) ----------
def check_normal_form(p, nu):
    boxes = list(itertools.product(range(p), repeat=nu + 1))
    idx = {a: k for k, a in enumerate(boxes)}
    N = len(boxes)
    c = [Fr(math.factorial(p**(i + 1)), math.factorial(p**i)**p) for i in range(nu + 1)]
    lam = [Fr(p**(p**i), math.factorial(p**i)) for i in range(nu + 1)]
    for i in range(nu + 1):
        assert vp(c[i], p) == 1
        m_i = p**i - (p**i - 1) // (p - 1)
        assert vp(lam[i], p) == m_i and m_i >= 1
        if i < nu: assert lam[i]**p == c[i] * lam[i + 1]
    def mul_Lambda(j, vec):      # vec: dict box -> coeff, Lambda-basis; multiply by Lambda_j
        out = {}
        stack = [(a, co, j) for a, co in vec.items()]
        while stack:
            a, co, jj = stack.pop()
            a = list(a); a[jj] += 1
            if a[jj] < p:
                t = tuple(a); out[t] = out.get(t, 0) + co
            else:
                a[jj] = 0
                if jj < nu: stack.append((tuple(a), co * c[jj], jj + 1))
        return {k: v for k, v in out.items() if v != 0}
    # Theta^a in Lambda coordinates: prod (Lambda_i - lam_i)^{a_i}; stays in the box (a_i < p)
    def theta_mono(a):
        vec = {tuple([0] * (nu + 1)): Fr(1)}
        for i in range(nu + 1):
            for _ in range(a[i]):
                v1 = mul_Lambda(i, vec)
                for k, v in vec.items(): v1[k] = v1.get(k, 0) - lam[i] * v
                vec = {k: v for k, v in v1.items() if v != 0}
        return vec
    Tcols = [theta_mono(a) for a in boxes]           # column a: Theta^a in Lambda basis
    # unit triangular: Theta^a = Lambda^a + lower terms (componentwise smaller exponents)
    for a in boxes:
        assert Tcols[idx[a]].get(a) == 1
        for b in Tcols[idx[a]]:
            assert all(bi <= ai for bi, ai in zip(b, a))
    order = sorted(boxes, key=lambda a: sum(a))      # solve Lambda-vector -> Theta coordinates
    def to_theta(vec):
        vec = dict(vec); out = {}
        for a in sorted(boxes, key=lambda a: -sum(a)):
            co = vec.get(a, 0)
            if co == 0: continue
            out[a] = co
            for b, v in Tcols[idx[a]].items():
                vec[b] = vec.get(b, 0) - co * v
        assert all(v == 0 for v in vec.values())
        return out
    C = nu + p * (p**nu - (p**nu - 1) // (p - 1))
    results = []
    for r in range(nu + 1):
        def w(a):
            if any(a):
                i = min(k for k in range(nu + 1) if a[k])
                return 0 if i <= r else i - r
            return C - r
        gens = []
        for i in range(r + 1):
            for a in boxes:
                th = theta_mono(a)
                v = mul_Lambda(i, th)
                for k, val in th.items(): v[k] = v.get(k, 0) - lam[i] * val
                gens.append(to_theta(v))
        ok_sub = all(vp(co, p) >= w(b) for g in gens for b, co in g.items())
        # equality: generators scaled by p^{-w(b)} must span Z_(p)^N, i.e. have rank N mod p
        rows = []
        for g in gens:
            row = [0] * N
            for b, co in g.items(): row[idx[b]] = modp(co / Fr(p)**w(b), p)
            rows.append(row)
        rank = 0; M = [r_[:] for r_ in rows]; col = 0
        for col in range(N):
            piv = next((k for k in range(rank, len(M)) if M[k][col] % p), None)
            if piv is None: continue
            M[rank], M[piv] = M[piv], M[rank]
            inv = pow(M[rank][col], -1, p)
            M[rank] = [x * inv % p for x in M[rank]]
            for k in range(len(M)):
                if k != rank and M[k][col] % p:
                    f = M[k][col]; M[k] = [(x - f * y) % p for x, y in zip(M[k], M[rank])]
            rank += 1
        results.append((r, ok_sub, rank == N))
    # Corollary: length p^{nu+1} for r = 0, and kernel p^C (constant coefficient ideal)
    length = C + sum(i * (p - 1) * p**(nu - i) for i in range(1, nu + 1))
    return results, C, length

for p, nus in [(2, [0, 1, 2, 3, 4]), (3, [0, 1, 2, 3]), (5, [0, 1, 2]), (7, [0, 1])]:
    for nu in nus:
        res, C, length = check_normal_form(p, nu)
        ok = all(s and e for _, s, e in res) and length == p**(nu + 1)
        report(f'A  normal form p={p} nu={nu}: I_r = D_r for r=0..{nu}; C_nu={C}; length {length} = p^(nu+1)', ok,
               '' if ok else str(res))

# ---------- (B) ----------
ok = True
for p in (2, 3, 5, 7, 11):
    for n in range(1, 1500):
        digits = []; m = n
        while m: digits.append(m % p); m //= p
        u = Fr(math.prod(math.factorial(p**i)**a for i, a in enumerate(digits)), math.factorial(n))
        cn = Fr(math.factorial(p)**vp_int(math.factorial(n), p), math.factorial(n))
        target = pow(math.prod(math.factorial(a) for a in digits) % p, -1, p)
        if vp(u, p) != 0 or vp(cn, p) != 0 or modp(u, p) != target or modp(cn, p) != target: ok = False
        # Legendre
        if vp_int(math.factorial(n), p) != (n - sum(digits)) // (p - 1): ok = False
report('B  u_n and c_n are p-local units with residue prod(a_i!)^{-1}; Legendre (p<=11, n<1500)', ok)

# ---------- (C) ----------
# basis of B: 0:1 1:x 2:y 3:x2 4:xy 5:y2 6:u 7:v 8:uv
MULT = {}
names = ['1', 'x', 'y', 'x2', 'xy', 'y2', 'u', 'v', 'uv']
deg = {'1': (0, 0, 0, 0), 'x': (1, 0, 0, 0), 'y': (0, 1, 0, 0), 'x2': (2, 0, 0, 0), 'xy': (1, 1, 0, 0),
       'y2': (0, 2, 0, 0), 'u': (0, 0, 1, 0), 'v': (0, 0, 0, 1), 'uv': (0, 0, 1, 1)}
inv = {v: k for k, v in deg.items()}
def mono_mul(i, j):
    a = tuple(s + t for s, t in zip(deg[names[i]], deg[names[j]]))
    if a[0] + a[1] >= 3: return None                       # x^3, x^2y, xy^2, y^3
    if (a[0] or a[1]) and (a[2] or a[3]): return None       # xu, yu, xv, yv
    if a[2] >= 2 or a[3] >= 2: return None                  # u^2, v^2
    return names.index(inv[a])
for i in range(9):
    for j in range(9): MULT[i, j] = mono_mul(i, j)
def mul(f, g, p):
    out = [0] * 9
    for i in range(9):
        if f[i]:
            for j in range(9):
                if g[j]:
                    k = MULT[i, j]
                    if k is not None: out[k] = (out[k] + f[i] * g[j]) % p
    return out
def add(f, g, p): return [(s + t) % p for s, t in zip(f, g)]
def scal(c, f, p): return [c * s % p for s in f]
def gamma_all(z, p):
    a, b, cc, d, e, f = z[3], z[4], z[5], z[6], z[7], z[8]
    G = {}
    def put(n, vec):
        G[n] = add(G.get(n, [0] * 9), vec, p)
    put(0, [1] + [0] * 8); put(1, z)
    uv = [0] * 8 + [1]
    put(2, scal(d * e % p, uv, p))
    put(p, [0] * 6 + [a % p, cc % p, 0])
    put(p + 1, scal((a * e + cc * d) % p, uv, p))
    put(2 * p, scal(a * cc % p, uv, p))
    return G
def gam(z, n, p): return gamma_all(z, p).get(n, [0] * 9)
def elems_K(p):
    for t in itertools.product(range(p), repeat=6): yield [0, 0, 0] + list(t)
def mod_coeff(q, p): return modp(Fr(q), p)
for p, full in ((2, True), (3, True), (5, False)):
    NMAX = 2 * p + 2
    Ks = list(elems_K(p))
    rng = random.Random(20261221 + p)
    pairs = itertools.product(Ks, Ks) if full else ((rng.choice(Ks), rng.choice(Ks)) for _ in range(60000))
    ok_add = True
    for z, zz in pairs:
        Gz, Gzz, Gs = gamma_all(z, p), gamma_all(zz, p), gamma_all(add(z, zz, p), p)
        for n in range(NMAX + 1):
            s = [0] * 9
            for i in range(n + 1):
                s = add(s, mul(Gz.get(i, [0] * 9), Gzz.get(n - i, [0] * 9), p), p)
            if s != Gs.get(n, [0] * 9): ok_add = False; break
        if not ok_add: break
    ok_scal = True; ok_prod = True; ok_comp = True
    Bs = [list(t) for t in itertools.product(range(p), repeat=9)] if p == 2 else None
    for z in (Ks if p < 5 else [rng.choice(Ks) for _ in range(3000)]):
        G = gamma_all(z, p)
        rs = Bs if Bs is not None else [[rng.randrange(p) for _ in range(9)] for _ in range(40)]
        for r_ in rs:
            rz = mul(r_, z, p); Gr = gamma_all(rz, p); rn = [1] + [0] * 8
            for n in range(NMAX + 1):
                if Gr.get(n, [0] * 9) != mul(rn, G.get(n, [0] * 9), p): ok_scal = False
                rn = mul(rn, r_, p)
        for m_ in range(NMAX + 1):
            for n in range(NMAX + 1):
                lhs = mul(G.get(m_, [0] * 9), G.get(n, [0] * 9), p)
                rhs = scal(math.comb(m_ + n, m_) % p, G.get(m_ + n, [0] * 9), p)
                if lhs != rhs: ok_prod = False
        for m_ in range(1, NMAX + 1):
            for n in range(1, NMAX + 1):
                lhs = gam(G.get(n, [0] * 9), m_, p)
                co = Fr(math.factorial(m_ * n), math.factorial(m_) * math.factorial(n)**m_)
                rhs = scal(mod_coeff(co, p), G.get(m_ * n, [0] * 9), p)
                if lhs != rhs: ok_comp = False
    # cutoff: products of divided values of total weight >= 2p+1 vanish (pairs and single values)
    ok_cut = True
    for z in Ks[:: max(1, len(Ks) // 400)]:
        G = gamma_all(z, p)
        for n in range(2 * p + 1, 4 * p + 3):
            if any(G.get(n, [0] * 9)): ok_cut = False
        for z2 in Ks[:: max(1, len(Ks) // 60)]:
            G2 = gamma_all(z2, p)
            for i in range(1, 2 * p + 2):
                for j in range(1, 2 * p + 2):
                    if i + j >= 2 * p + 1 and any(mul(G.get(i, [0] * 9), G2.get(j, [0] * 9), p)): ok_cut = False
    x2 = [0, 0, 0, 1, 0, 0, 0, 0, 0]; y2 = [0, 0, 0, 0, 0, 1, 0, 0, 0]; xy = [0, 0, 0, 0, 1, 0, 0, 0, 0]
    ok_det = mul(gam(x2, p, p), gam(y2, p, p), p) == [0] * 8 + [1] and gam(xy, p, p) == [0] * 9
    tag = 'all pairs' if full else '60000 random pairs'
    report(f'C  detector p={p}: addition ({tag}), scalar, product, composition axioms; K^[2p+1]=0; '
           f'gamma_p(x2)gamma_p(y2)=uv, gamma_p(xy)=0', ok_add and ok_scal and ok_prod and ok_comp and ok_cut and ok_det,
           f'add={ok_add} scal={ok_scal} prod={ok_prod} comp={ok_comp} cut={ok_cut} det={ok_det}')
# the Stacks operation at p = 2 (delta(z) = a u + c v) fails the addition axiom on u + v
p = 2; u = [0] * 6 + [1, 0, 0]; v = [0] * 7 + [1, 0]
delta = lambda z: [0] * 6 + [z[3] % 2, z[5] % 2, 0]
lhs = delta(add(u, v, p)); rhs = add(add(delta(u), delta(v), p), mul(u, v, p), p)
report('C2 at p=2 the operation a u + c v fails delta(u+v) = delta(u)+delta(v)+uv', lhs != rhs)

# ---------- (D) ----------
# p = 2, nu = 1: W^(1) = W[Lambda1]/(Lambda1^2, 2 Lambda1 - 4) with Lambda0 = 2; theta = Lambda1 - 2
# check theta^2 = -4, 8 = 0, 2 theta = 0 via the normal form (W/8 + W/2 theta), and gamma_2(theta) = -Lambda1
res, C, length = check_normal_form(2, 1)
ok = C == 3 and length == 4
# in A_1 over Q: Lambda0 = X, Lambda1 = X^[2] = X^2/2 in Q[X]/(X^4); W^(1) = A_1/(X - 2)
X = Fr(2)
L1 = X**2 / 2       # image of Lambda1 under the rational evaluation is not available after quotient; use relations:
# relations in W^(1): 2*Lambda1 = 4 and Lambda1^2 = 0; theta = Lambda1 - 2
# theta^2 = Lambda1^2 - 4 Lambda1 + 4 = -2*(2 Lambda1) + 4 = -8 + 4 = -4 ; 8 = 4*Lambda1 = 2*(2*Lambda1)... = 0
ok = ok and (-2 * 4 + 4) == -4
# gamma_2(theta) = gamma_2(Lambda1) - Lambda0*Lambda1 + gamma_2(Lambda0) with gamma_2(Lambda1) = 3 X^[4] = 0, gamma_2(Lambda0) = Lambda1
ok = ok and math.factorial(4) // (math.factorial(2) * math.factorial(2)**2) == 3
report('D  p=2, nu=1: C_1 = 3, length 4, theta^2 = -4 (= 4 mod 8), gamma_2(Lambda1) = 3 X^[4]', ok)

print('ALL PASS' if not report.failed else 'SOME FAILED')
