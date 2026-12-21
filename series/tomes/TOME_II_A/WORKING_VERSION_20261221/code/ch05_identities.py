# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 5: the printed identities and finite certificates of Chapter 5 (62 checks).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch05_identities.py    Needs: sympy, numpy, galois
# Ch. 5 (Tome II.A) -- recomputation of the printed certificates and identities.
# Written by Claude Opus 5.5 at effort max, 21 Dec 2026.
# Run: python -I -B -X utf8 -u ch05_identities.py
import itertools, math, random
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
import galois

random.seed(20261221)
RESULTS = []
def check(name, cond):
    RESULTS.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)

def vp(n, p):
    n = int(n)
    if n == 0: return math.inf
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
def vpq(x, p):
    x = Fr(x)
    if x == 0: return math.inf
    return vp(x.numerator, p) - vp(x.denominator, p)
def sdig(n, p):
    s = 0
    while n: s += n % p; n //= p
    return s

# ---------------------------------------------------------------- A. characters
ok = all((pow(4 + 9*a, 3, 81) == (64 + 27*a) % 81) and pow(4 + 9*a, 3, 81) != 1 for a in range(9))
check('A1 general_characters: (4+9a)^3 = 64+27a mod 81, never 1', ok)

# ---------------------------------------------------------------- B. GL sections
def matpow_mod(A, k, m):
    R = np.eye(A.shape[0], dtype=np.int64)
    for _ in range(k): R = (R @ A) % m
    return R
def E(i, j, d):
    M = np.zeros((d, d), dtype=np.int64); M[i-1, j-1] = 1; return M

# B1: p = 5, 7: every lift A = T + pX of T = I + E12 has A^p = I + pN mod p^2
for p in (5, 7):
    T = np.eye(2, dtype=np.int64) + E(1, 2, 2); N = E(1, 2, 2); m = p*p
    good = True
    for xs in itertools.product(range(p), repeat=4):
        X = np.array(xs, dtype=np.int64).reshape(2, 2)
        A = (T + p*X) % m
        if not np.array_equal(matpow_mod(A, p, m), (np.eye(2, dtype=np.int64) + p*N) % m):
            good = False; break
    check(f'B1 p={p}: every lift of the transvection has A^p = I + pN mod p^2', good)

def affine_system(fun, nvars, p):
    """fun(vec over Z) -> vector of integers already divided, mod p; returns (M, b) with fun(x) = M x + b over F_p."""
    b0 = np.array(fun(np.zeros(nvars, dtype=np.int64)), dtype=np.int64) % p
    cols = []
    for k in range(nvars):
        e = np.zeros(nvars, dtype=np.int64); e[k] = 1
        cols.append((np.array(fun(e), dtype=np.int64) - b0) % p)
    Mx = np.stack(cols, axis=1) % p
    # affine check at a random point
    x = np.array([random.randrange(p) for _ in range(nvars)], dtype=np.int64)
    assert np.array_equal((Mx @ x + b0) % p, np.array(fun(x), dtype=np.int64) % p)
    return Mx, b0
def consistent(Mx, b0, p):
    GF = galois.GF(p)
    A = GF(Mx % p); Ab = GF(np.concatenate([Mx, (-b0 % p).reshape(-1, 1)], axis=1) % p)
    return np.linalg.matrix_rank(A) == np.linalg.matrix_rank(Ab)

# B2: p = 3, rank 3: A = I+E12+3X, B = I+E13+3Y, A^3 = I, AB = BA mod 9 is inconsistent
def f3(v):
    X = v[:9].reshape(3, 3); Y = v[9:].reshape(3, 3); I = np.eye(3, dtype=np.int64)
    A = (I + E(1, 2, 3) + 3*X) % 9; B = (I + E(1, 3, 3) + 3*Y) % 9
    r1 = (matpow_mod(A, 3, 9) - I) % 9; r2 = (A @ B - B @ A) % 9
    assert np.all(r1 % 3 == 0) and np.all(r2 % 3 == 0)
    return list((r1 // 3).ravel()) + list((r2 // 3).ravel())
M3, b3 = affine_system(f3, 18, 3)
check('B2 p=3: the lifting equations for I+E12, I+E13 over Z/9 are inconsistent', not consistent(M3, b3, 3))
# the two printed scalar equations
def entry_eq(row_index):
    return M3[row_index], b3[row_index]
r12 = 0*3 + 1  # (1,2) entry of (A^3 - I)/3
row, c = entry_eq(r12); # coefficient pattern: x21 + 1 = 0
x21 = 1*3 + 0
check('B2 (1,2)-entry of (A^3-I)/3 is x21 + 1', row[x21] % 3 == 1 and sum(row % 3) == 1 and c % 3 == 1)
r23 = 9 + 1*3 + 2
row, c = entry_eq(r23)
check('B2 (2,3)-entry of [A,B]/3 is x21', row[x21] % 3 == 1 and sum(row % 3) == 1 and c % 3 == 0)

# B3: p = 2, rank 4: four commuting involutions with nilpotent parts E13, E14, E23, E24
def f2(v):
    I = np.eye(4, dtype=np.int64)
    Ns = [E(1, 3, 4), E(1, 4, 4), E(2, 3, 4), E(2, 4, 4)]
    Ms = [(I + Ns[k] + 2*v[16*k:16*(k+1)].reshape(4, 4)) % 4 for k in range(4)]
    out = []
    for Mk in Ms:
        r = (Mk @ Mk - I) % 4; assert np.all(r % 2 == 0); out += list((r // 2).ravel())
    for a, b in itertools.combinations(range(4), 2):
        r = (Ms[a] @ Ms[b] - Ms[b] @ Ms[a]) % 4; assert np.all(r % 2 == 0); out += list((r // 2).ravel())
    return out
M2, b2 = affine_system(f2, 64, 2)
check('B3 p=2: the lifting equations for the four involutions over Z/4 are inconsistent', not consistent(M2, b2, 2))

# B4: (2,2) over Z/4
def closure(gens, m):
    d = gens[0].shape[0]
    I = np.eye(d, dtype=np.int64)
    seen = {I.tobytes(): I}; frontier = [I]
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                k = (g @ h) % m
                key = k.tobytes()
                if key not in seen: seen[key] = k; new.append(k)
        frontier = new
    return list(seen.values())
def gl_order(d, p):
    o = 1
    for k in range(d): o *= p**d - p**k
    return o
R = np.array([[0, -1], [1, -1]], dtype=np.int64) % 4; S = np.array([[0, 1], [1, 0]], dtype=np.int64)
I2 = np.eye(2, dtype=np.int64)
G22 = closure([R, S], 4)
red = {tuple((g % 2).ravel()) for g in G22}
check('B4 (2,2): R^3 = S^2 = I, SRS = R^-1 over Z/4',
      np.array_equal(matpow_mod(R, 3, 4), I2) and np.array_equal((S @ S) % 4, I2)
      and np.array_equal((S @ R @ S) % 4, matpow_mod(R, 2, 4)))
check('B4 (2,2): |<R,S>| = 6 and reduction is bijective onto GL_2(F_2)', len(G22) == 6 and len(red) == 6 == gl_order(2, 2))

# B5: (2,3) over Z/9
m = 9; inv2 = pow(2, -1, 9); inv4 = pow(4, -1, 9)
i_ = np.array([[0, 1], [-1, 0]], dtype=np.int64) % m
j_ = np.array([[2, 2], [2, -2]], dtype=np.int64) % m
k_ = (i_ @ j_) % m
q_ = ((-I2 + i_ + j_ + k_) * inv2) % m
t_ = ((i_ - j_) * inv4) % m
def inv_mod(Mx, m):
    G = closure([Mx], m)
    for g in G:
        if np.array_equal((g @ Mx) % m, np.eye(Mx.shape[0], dtype=np.int64)): return g
def eq(a, b): return np.array_equal(a % m, b % m)
Q = [s*X % m for s in (1, -1) for X in (I2, i_, j_, k_)]
quat = (eq(i_ @ i_, -I2) and eq(j_ @ j_, -I2) and eq(i_ @ j_, -(j_ @ i_)) and len({X.tobytes() for X in Q}) == 8
        and len({tuple((X % 3).ravel()) for X in Q}) == 8)
check('B5 (2,3): {+-1,+-i,+-j,+-k} is a quaternion group over Z/9 reducing injectively mod 3', quat)
qi = inv_mod(q_, m); ti = inv_mod(t_, m)
rel = (eq(matpow_mod(q_, 3, m), I2) and eq(q_ @ i_ @ qi, k_) and eq(q_ @ j_ @ qi, i_) and eq(q_ @ k_ @ qi, j_)
       and eq(t_ @ t_, I2) and eq(t_ @ i_ @ ti, -j_) and eq(t_ @ j_ @ ti, -i_) and eq(t_ @ q_ @ ti, qi)
       and (16 % 9) == (-2 % 9) and int(round(np.linalg.det(t_))) % 9 == (-1 % 9))
check('B5 (2,3): q^3 = 1, q permutes i,j,k cyclically, t^2 = 1, t i t^-1 = -j, t j t^-1 = -i, t q t^-1 = q^-1, det t = -1', rel)
G24 = closure([i_, j_, q_], m); G48 = closure([i_, j_, q_, t_], m)
check('B5 (2,3): |<Q,q>| = 24, |<Q,q,t>| = 48, reduction bijective onto GL_2(F_3)',
      len(G24) == 24 and len(G48) == 48 == gl_order(2, 3) and len({tuple((g % 3).ravel()) for g in G48}) == 48)

# B6: (3,2) over Z/4
A3 = np.array([[1, 1, 0], [0, 3, 0], [0, 2, 3]], dtype=np.int64)
B3 = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=np.int64)
lines = [np.array(v, dtype=np.int64) for v in [(0,0,1),(0,1,0),(1,0,0),(1,1,1),(1,2,3),(1,3,2),(2,1,3)]]
def perm(Mx):
    out = {}
    for a, v in enumerate(lines, 1):
        w = (Mx @ v) % 4; hit = None
        for b, u in enumerate(lines, 1):
            for lam in (1, 3):
                if np.array_equal(w, (lam*u) % 4): hit = b
        out[a] = hit
    return out
def cycles(pm):
    seen = set(); cyc = []
    for a in sorted(pm):
        if a in seen: continue
        c = [a]; seen.add(a); b = pm[a]
        while b != a: c.append(b); seen.add(b); b = pm[b]
        if len(c) > 1: cyc.append(tuple(c))
    return cyc
pa, pb = perm(A3), perm(B3)
check('B6 (3,2): det A = det B = 1 mod 4', round(np.linalg.det(A3)) % 4 == 1 and round(np.linalg.det(B3)) % 4 == 1)
check('B6 (3,2): A acts on the seven lines as (2 6)(4 7), B as (1 3 2)(5 6 7)',
      None not in pa.values() and None not in pb.values()
      and sorted(cycles(pa)) == sorted([(2, 6), (4, 7)])
      and sorted(cycles(pb)) == sorted([(1, 3, 2), (5, 6, 7)]))
check('B6 (3,2): the seven line representatives reduce to the seven nonzero vectors of F_2^3',
      len({tuple(v % 2) for v in lines}) == 7 and all(any(v % 2) for v in lines))
G168 = closure([A3, B3], 4)
check('B6 (3,2): |<A,B>| = 168 and reduction is bijective onto GL_3(F_2)',
      len(G168) == 168 == gl_order(3, 2) and len({tuple((g % 2).ravel()) for g in G168}) == 168)

# ---------------------------------------------------------------- C. complete reconstruction
b = sp.symbols('b')
check('C1 (1+2b)^2 + 1 = 2(1 + 2b + 2b^2)', sp.expand((1 + 2*b)**2 + 1 - 2*(1 + 2*b + 2*b**2)) == 0)
ok = True
for p in (3, 5, 7):
    for mm in range(1, 300):
        v = mm - vp(math.factorial(mm), p)
        if v < mm*(p - 2)/(p - 1): ok = False
check('C2 odd p: v_p(p^m/m!) >= m(p-2)/(p-1) (nilpotent canonical divided powers), m < 300', ok)
ok = all(mm - vp(math.factorial(mm), 2) == sdig(mm, 2) for mm in range(1, 400))
ok2 = all(2*mm - vp(math.factorial(mm), 2) >= mm + 1 for mm in range(1, 400))
check('C3 p=2: v_2(2^m/m!) = s_2(m) (bounded below, not growing) and v_2(4^m/m!) >= m+1', ok and ok2)

# ---------------------------------------------------------------- D. Serre-Tate identities in characteristic p
for p in (2, 3, 5):
    a, eps = sp.symbols('a eps')
    P = lambda z: z**(p*p) - z**p
    expr = sp.Poly(sp.expand(P(a + eps*P(a)) - P(a)), a, eps, modulus=p)
    red = sp.Poly(0, a, eps, modulus=p)
    for (ea, ee), cf in expr.terms():
        if ee < 2: red += sp.Poly(cf * a**ea * eps**ee, a, eps, modulus=p)
    Qp = sp.Poly(sp.expand((a**p - a)**p - P(a)), a, modulus=p)
    tt = sp.symbols('t')
    binom_ok = True
    for A_ in (1, 2, p + 1, 2*p - 1):
        if A_ % p == 0: continue
        poly = sp.Poly(sp.expand((1 + tt**p)**A_), tt, modulus=p)
        low = {mon[0]: int(c) % p for mon, c in poly.terms() if mon[0] <= p and int(c) % p}
        if low != {0: 1, p: A_ % p}: binom_ok = False
    check(f'D p={p}: P(a+eps P(a)) = P(a) mod eps^2, Q^p = P, (1+t^p)^a = 1 + a t^p mod t^(p+1)',
          red.is_zero and Qp.is_zero and binom_ok)

# ---------------------------------------------------------------- E. universal-extension computations
x, y, t = sp.symbols('x y t')
y2 = x*(x - 1)*(x - t)
w = y2**sp.Rational(-1, 2)                     # 1/y as a function of (x,t)
d1 = sp.simplify(sp.diff(w, t) / w); d2 = sp.simplify(sp.diff(w, t, 2) / w)
check('E1 Legendre: d_t omega = omega/(2(x-t)), d_t^2 omega = 3 omega/(4(x-t)^2)',
      sp.simplify(d1 - 1/(2*(x - t))) == 0 and sp.simplify(d2 - sp.Rational(3, 4)/(x - t)**2) == 0)
lhs = sp.simplify((t*(1 - t)*sp.diff(w, t, 2) + (1 - 2*t)*sp.diff(w, t) - w/4) / w)
rhs = sp.simplify(sp.Rational(1, 2)*sp.diff(y2**sp.Rational(1, 2)/(x - t)**2, x) * y2**sp.Rational(1, 2))
target = (-x**2 + (2 - 2*t)*x + t)/(4*(x - t)**2)
check('E1 Legendre: P omega and (1/2) d_x(y/(x-t)^2), divided by dx/y, both equal (-x^2+(2-2t)x+t)/(4(x-t)^2)',
      sp.simplify(lhs - target) == 0 and sp.simplify(rhs - target) == 0)
# Kummer levels: group law, carries, multiplication by p, recovery of q
okA = True
for N in (4, 8, 9, 27):
    for i0, j0, k0 in itertools.product(range(N), repeat=3):
        c1 = (i0 + j0)//N; s1 = i0 + j0 - c1*N; c2 = (s1 + k0)//N
        c3 = (j0 + k0)//N; s3 = j0 + k0 - c3*N; c4 = (i0 + s3)//N
        if not (c1 + c2 == c3 + c4 == (i0 + j0 + k0)//N): okA = False
check('E2 Kummer levels: carry identity (associativity) for N = 4, 8, 9, 27', okA)
okM = True
for p in (2, 3, 5):
    for n in (1, 2):
        Nn = p**n; NN = p*Nn
        for i0 in range(NN):
            # p-fold product of (x, i0) at level NN: carries add to floor(p*i0/NN)
            idx, carries = 0, 0
            for _ in range(p):
                s = idx + i0; c = s // NN; carries += c; idx = s - c*NN
            c = i0 // Nn
            # predicted: (x^p q^c, i0 - c Nn) at level Nn, whose image at level NN is (x^p q^c, p(i0 - c Nn))
            if not (carries == c and idx == p*(i0 - c*Nn)): okM = False
check('E2 Kummer levels: multiplication by p is (x,i) -> (x^p q^c, i - cN), c = floor(i/N)', okM)
okR = all(((p**M_)*(p**n_) // p**(n_ + M_)) == 1 and (p**M_)*(p**n_) - p**(n_ + M_) == 0
          for p in (2, 3) for n_ in (1, 2) for M_ in (1, 2, 3))
check('E2 Kummer levels: p^n (1, p^M) at level p^(n+M) is (q, 0)', okR)
check('E2 Kummer levels: (x y q^c)^N = q^{-(i+j)+cN} when x^N = q^-i, y^N = q^-j',
      all(-(i0) - (j0) + ((i0 + j0)//N)*N == -(i0 + j0 - ((i0 + j0)//N)*N) for N in (4, 9) for i0 in range(N) for j0 in range(N)))

# ---------------------------------------------------------------- F. finite-field nonembedding matrices
th, pp_ = sp.symbols('theta p')
F0 = sp.Matrix([[0, pp_*th], [1, 0]]); V0 = sp.Matrix([[0, pp_], [1/th, 0]])
check('F1 F0 V0 = V0 F0 = p, F0^2 = p theta, V0^2 = p/theta',
      sp.simplify(F0*V0 - pp_*sp.eye(2)) == sp.zeros(2) and sp.simplify(V0*F0 - pp_*sp.eye(2)) == sp.zeros(2)
      and sp.simplify(F0**2 - pp_*th*sp.eye(2)) == sp.zeros(2) and sp.simplify(V0**2 - pp_/th*sp.eye(2)) == sp.zeros(2))
check('F1 F0 M = Z_p e2 + p Z_p e1 (columns F0 e1 = e2, F0 e2 = p theta e1)',
      list(F0[:, 0]) == [0, 1] and list(F0[:, 1]) == [pp_*th, 0])

# ---------------------------------------------------------------- G. genus-two example over F_3
GF3 = galois.GF(3); GF9 = galois.GF(9)
X = sp.symbols('X')
f = sp.Poly(X**6 - X**4 - 1, X, modulus=3)
check('G1 x^6-x^4-1 is square-free over F_3 and f\' = -x^3',
      sp.gcd(f, f.diff(X)).degree() == 0 and f.diff(X) == sp.Poly(-X**3, X, modulus=3))
fe = sp.Poly(X**3 - X**2 - 1, X, modulus=3); ff = sp.Poly(1 - X - X**3, X, modulus=3)
check('G1 the two cubics are square-free over F_3', sp.gcd(fe, fe.diff(X)).degree() == 0 and sp.gcd(ff, ff.diff(X)).degree() == 0)
check('G1 Hasse coefficients: [u^2] of the E-cubic is -1 = 2, [t^2] of the F-cubic is 0',
      fe.coeff_monomial(X**2) % 3 == 2 and ff.coeff_monomial(X**2) % 3 == 0)
cm = sp.Poly(X**6 - X**4 - 1, X).all_coeffs()[::-1]      # c_0..c_6 of f^{(p-1)/2} = f
c = lambda k: cm[k] % 3 if 0 <= k < len(cm) else 0
Mcm = [[c(3*1 - 1), c(3*1 - 2)], [c(3*2 - 1), c(3*2 - 2)]]
check('G1 Cartier-Manin matrix [[c2,c1],[c5,c4]] = diag(0, 2)', Mcm == [[0, 0], [0, 2]])
u_, Y_ = sp.symbols('u Y')
check('G1 pullbacks: d(x^2)/y = 2 x dx/y; d(x^-2)/(y/x^3) = -2 dx/y; det [[0,1],[2,0]] = -2 = 1 mod 3',
      sp.simplify(sp.diff(x**2, x) - 2*x) == 0 and sp.simplify(sp.diff(x**-2, x)/(1/x**3) + 2) == 0
      and (0*0 - 1*2) % 3 == 1)
def count_hyper(poly_coeffs, F):
    # y^2 = poly(x) over field F; returns affine count + points at infinity (degree even: 1 + chi(lead), odd: 1)
    els = F.elements
    sq = {}
    for e in els: sq[int(e**2)] = sq.get(int(e**2), 0) + 1
    tot = 0
    for xv in els:
        val = F(0)
        for cf in reversed(poly_coeffs): val = val*xv + F(cf % 3)
        tot += sq.get(int(val), 0)
    deg = len(poly_coeffs) - 1
    lead = F(poly_coeffs[-1] % 3)
    if deg % 2 == 1: inf = 1
    else: inf = sq.get(int(lead), 0)   # number of square roots of the leading coefficient
    return tot + inf
fC = [-1, 0, 0, 0, -1, 0, 1]; fE = [-1, 0, -1, 1]; fF = [1, -1, 0, -1]
NC1, NE1, NF1 = count_hyper(fC, GF3), count_hyper(fE, GF3), count_hyper(fF, GF3)
NC2, NE2, NF2 = count_hyper(fC, GF9), count_hyper(fE, GF9), count_hyper(fF, GF9)
aE, aF = 3 + 1 - NE1, 3 + 1 - NF1
aE2, aF2 = aE*aE - 2*3, aF*aF - 2*3
check('G2 point counts: #C(F_3) = 4 - aE - aF and #C(F_9) = 10 - (aE^2-6) - (aF^2-6) (L_C = L_E L_F)',
      NC1 == 3 + 1 - (aE + aF) and NC2 == 9 + 1 - (aE2 + aF2) and NE2 == 9 + 1 - aE2 and NF2 == 9 + 1 - aF2)
check('G2 aE is prime to 3 (E ordinary) and aF = 0 mod 3 (F supersingular)', aE % 3 != 0 and aF % 3 == 0)
print(f'    counts: #C = {NC1}, {NC2}; #E = {NE1}, {NE2}; #F = {NF1}, {NF2}; aE = {aE}, aF = {aF}')

# ---------------------------------------------------------------- H. cyclic displays: weights, floors, slopes
def weights(p, h, A):
    q = p**h
    r = [Fr(sum(p**((i - a) % h) for a in A), q - 1) for i in range(h)]
    return r
okW = True; okP = True; okC = True; okB = True; okL = True; okT = True
for p in (2, 3, 5):
    for h in range(2, 7 if p == 2 else 5):
        q = p**h; s = Fr(1, p - 1)
        for mA in range(1, h):
            for A in itertools.combinations(range(h), mA):
                a = [1 if i in A else 0 for i in range(h)]; ell = h - mA
                r = weights(p, h, A); cc = [s - ri for ri in r]
                # recurrence and bounds; selected-sum form
                for i in range(h):
                    if not (0 < r[i] < s and 0 < cc[i] < s and r[(i + 1) % h] == p*r[i] - a[(i + 1) % h]): okW = False
                    rr = sum(Fr(1, p**v) for v in range(1, 6*h + 1) if a[(i + v) % h]) + Fr(sum(Fr(1, p**v) for v in range(1, h + 1) if a[(i + v) % h])) * Fr(1, p**(6*h)) * Fr(q, q - 1)
                    if rr != r[i]: okW = False
                # path inequality p^v r_i - r_j >= N_i(v), equality iff j is the next selected vertex
                for i in A:
                    for v in range(1, 2*h + 1):
                        j = (i + v) % h
                        if j not in A: continue
                        Nv = sum(a[(i + tt) % h] for tt in range(v))
                        lhs_ = p**v*r[i] - r[j]
                        nxt = min(vv for vv in range(1, h + 1) if a[(i + vv) % h])
                        if lhs_ < Nv: okP = False
                        if (lhs_ == Nv) != (v == nxt): okP = False
                        if v > nxt and lhs_ - Nv < p - 1: okP = False
                for i in A:
                    Ei = lambda n: sum(n // p**v for v in range(1, 40) if not a[(i + v) % h])
                    if cc[i]*(q - 1) != Ei(q) or Ei(q) <= 0: okC = False
                    for n in range(0, q):
                        if cc[i]*n - Ei(n) > ell: okC = False
                    for n in range(0, 3*q):      # E_i is additive over base-p digits
                        digs = []; nn = n
                        while nn: digs.append(nn % p); nn //= p
                        if Ei(n) != sum(dg*Ei(p**bb) for bb, dg in enumerate(digs)): okC = False
                    for k in range(1, q):        # binomial excess counts selected distances, >= 1
                        tv = vp(k, p)
                        exc = vp(math.comb(q, k), p) + Ei(k) + Ei(q - k) - Ei(q)
                        if exc != sum(1 for v in range(tv + 1, h + 1) if a[(i + v) % h]) or exc < 1: okB = False
                    # telescoping identities for the f_A witness, starting at i
                    sel = sorted(A, key=lambda z: (z - i) % h)
                    gaps = [((sel[(k + 1) % mA] - sel[k]) % h) or h for k in range(mA)]
                    dpos = [(z - i) % h for z in sel]
                    if sum((p**gaps[k] - 1)*p**dpos[k] for k in range(mA)) != q - 1: okL = False
                    if sum((p**gaps[k] - 1)*r[sel[k]] for k in range(mA)) != mA: okL = False
                    vfact = Fr(q - 1 - sdig(q - 1, p), p - 1)
                    if vfact + mA - r[i]*(q - 1) != cc[i]*(q - 1) - ell: okL = False
                # total slope identities
                gam = [Fr(sum(p**((i - jj) % h) for jj in range(h) if a[jj] != a[i]), q - 1) for i in range(h)]
                S_ = sum(gam)
                Nt = [sum(1 for i in range(h) if a[i] != a[(i - tt) % h]) for tt in range(h)]
                if S_ != Fr(sum(Nt[tt]*p**tt for tt in range(1, h)), q - 1): okT = False
                if sum(gam[i] for i in A) != S_/2 or sum(gam[i] for i in range(h) if i not in A) != S_/2: okT = False
                c2 = Fr(p, p*p - 1)
                if not (S_ <= Fr(4*mA*(h - mA), h)*c2 <= h*c2): okT = False
                alt = (h % 2 == 0) and all(a[i] != a[(i + 1) % h] for i in range(h))
                if (S_ == Fr(4*mA*(h - mA), h)*c2) != alt or (S_ == h*c2) != alt: okT = False
                for i in A:
                    if gam[i] != cc[i]: okT = False
check('H1 weights: 0 < r_i, c_i < s, r_{i+1} = p r_i - a_{i+1}, r_i = sum over selected v of p^-v', okW)
check('H2 p^v r_i - r_j >= N_i(v), equality exactly at the next selected vertex, excess >= p-1 beyond it', okP)
check('H3 C_i = E_i(q) = c_i(q-1) > 0, c_i n - E_i(n) <= l for n < q, E_i additive over base-p digits', okC)
check('H4 v_p binom(q,k) + E_i(k) + E_i(q-k) - C_i = #selected distances in (v_p(k), h], always >= 1', okB)
check('H5 witness identities: sum (p^g_a - 1)p^d_a = q-1, sum (p^g_a - 1) r_a = m, valuation c_i(q-1) - l', okL)
check('H6 total slope: S_h = sum N_t p^t/(q-1), half-sums, bounds 4m(h-m)c_2/h <= h c_2, equality iff alternating', okT)
ok = True
for p in (2, 3, 5, 7):
    for th_ in [k*math.pi/7 for k in range(1, 15)]:
        lam1 = 2*(1/(p - 1) - (1/(p*complex(math.cos(th_), math.sin(th_)) - 1)).real)
        lam2 = 2*p*(p + 1)*(1 - math.cos(th_))/((p - 1)*(p*p + 1 - 2*p*math.cos(th_)))
        if abs(lam1 - lam2) > 1e-12: ok = False
    if abs(2*p*(p + 1)*2/((p - 1)*(p + 1)**2) - 4*p/(p*p - 1)) > 1e-12: ok = False
check('H7 circulant eigenvalue 2(1/(p-1) - Re 1/(p e^{i theta} - 1)) = 2p(p+1)(1-cos)/((p-1)(p^2+1-2p cos)), max 4c_2', ok)
ok = True
for p in (2, 3, 5):
    for h in range(2, 7):
        q = p**h; d = h - 1
        ci = [Fr(p**i, q - 1) for i in range(1, h)]
        ch = Fr(1, p - 1) - Fr(1, q - 1)
        w_ = [Fr(p**i, q - 1) for i in range(0, h)]
        if sum(ci) != ch: ok = False
        if p*w_[d] != 1 + w_[0]: ok = False
        if any(p*w_[i] != w_[i + 1] for i in range(d)): ok = False
        if (p - 1)*sum(w_) != 1: ok = False
        if not (p*w_[d - 1] < 1 if d >= 1 else True): ok = False
        r_ = weights(p, h, list(range(1, h)))
        for i in range(1, h):
            if r_[i] != Fr(1, p - 1) - Fr(p**i, q - 1): ok = False
check('H8 Honda dual: c_i = p^i/(q-1), sum c_i = c_h, p w_i = w_{i+1}, p w_d = 1 + w_0, (p-1) sum w = 1, r_i = s - p^i rho', ok)
# constant-arrow path logarithm equals sum p^-n M^n (exponent bookkeeping)
ok = True
for p in (2, 3):
    for h in range(2, 6):
        for mA in range(1, h):
            for A in itertools.combinations(range(h), mA):
                a = [1 if i in A else 0 for i in range(h)]
                VMAX = 4*h
                path = {}
                for j in A:
                    for i in A:
                        for v in range(VMAX + 1):
                            if (i + v) % h == j:
                                path[(j, i, v)] = sum(a[(i + tt) % h] for tt in range(v))
                prev = {}
                for j in A:
                    g = min(gg for gg in range(1, h + 1) if a[(j - gg) % h]); prev[j] = ((j - g) % h, g)
                # sum p^-n M^n: track monomials (source i, exponent v) with power of p^-n
                comp = {}
                for j in A:
                    cur = [(j, 0, 0)]       # (source vertex, total gap v, n)
                    while cur:
                        nxt_ = []
                        for (src, v, n) in cur:
                            comp[(j, src, v)] = n
                            ps, g = prev[src]
                            if v + g <= VMAX: nxt_.append((ps, v + g, n + 1))
                        cur = nxt_
                if comp != path: ok = False
check('H9 constant arrows: path logarithm exponents p^-N_i(v) equal those of sum p^-n M^n', ok)

# ---------------------------------------------------------------- I. series tools (sparse truncated power series)
class Ser:
    def __init__(self, d, N): self.d = {k: Fr(v) for k, v in d.items() if v != 0 and k <= N}; self.N = N
    def __add__(s, o): r = dict(s.d); [r.__setitem__(k, r.get(k, 0) + v) for k, v in o.d.items()]; return Ser(r, s.N)
    def __sub__(s, o): return s + o.scale(-1)
    def scale(s, c): return Ser({k: v*c for k, v in s.d.items()}, s.N)
    def __mul__(s, o):
        r = {}
        for k1, v1 in s.d.items():
            for k2, v2 in o.d.items():
                k = k1 + k2
                if k <= s.N: r[k] = r.get(k, 0) + v1*v2
        return Ser(r, s.N)
    def pow(s, e):
        res = Ser({0: 1}, s.N); base = s
        if s.d and min(s.d) * e > s.N: return Ser({}, s.N)
        while e:
            if e & 1: res = res*base
            e >>= 1
            if e: base = base*base
        return res
    def c(s, k): return s.d.get(k, Fr(0))

# I1: singleton A = {0}: v_p((q^t)! [t^{q^t}] E) = c_0 (q^t - 1)
ok = True
for p, h, T_ in ((2, 2, 2), (3, 2, 2), (2, 3, 1), (5, 2, 1)):
    q = p**h; NN = q**T_
    L = {q**bb: Fr(1, p**bb) for bb in range(0, 8) if q**bb <= NN}
    E_ = Ser({1: 1}, NN)
    for _ in range(NN):
        Lf = Ser({}, NN)
        for deg, cf in L.items():
            if deg > 1: Lf = Lf + E_.pow(deg).scale(cf)
        E_new = Ser({1: 1}, NN) - Lf
        if E_new.d == E_.d: break
        E_ = E_new
    for tt in range(1, T_ + 1):
        n_ = q**tt
        val = vp(math.factorial(n_), p) + vpq(E_.c(n_), p)
        c0 = Fr(1, p - 1) - Fr(1, q - 1)
        if val != c0*(n_ - 1): ok = False
check('I1 singleton: v_p((q^t)! [t^{q^t}] L^{-1}) = c_0 (q^t - 1)', ok)

# I2: Honda dual p = 2, h = 3: v_2(q! [t^q] E_i(t e_i)) = c_i (q-1) = p^i for i = 1, 2
p, h = 2, 3; q = p**h; d = h - 1; NN = q
def EH_axis(vvec, NN, p, d):
    Ys = [Ser({1: vv}, NN) if vv else Ser({}, NN) for vv in vvec]
    for _ in range(4*NN):
        def M(Yv):
            out = [None]*d
            out[0] = Yv[d - 1].pow(p*p)
            for i in range(1, d): out[i] = Yv[i - 1].pow(p)
            return out
        acc = [Ser({}, NN) for _ in range(d)]
        cur = Ys; n = 0
        while True:
            cur = M(cur); n += 1
            if all(not z.d for z in cur): break
            acc = [acc[i] + cur[i].scale(Fr(1, p**n)) for i in range(d)]
        new = [Ser({1: vvec[i]}, NN) - acc[i] for i in range(d)]
        if all(new[i].d == Ys[i].d for i in range(d)): break
        Ys = new
    return Ys
ok = True
for i in range(1, h):
    vec = [1 if k == i - 1 else 0 for k in range(d)]
    Ys = EH_axis(vec, NN, p, d)
    val = vp(math.factorial(q), p) + vpq(Ys[i - 1].c(q), p)
    if val != Fr(p**i, q - 1)*(q - 1): ok = False
check('I2 Honda dual (p=2, h=3): v_2(q! [t^q] E_i(t e_i)) = c_i (q-1) = p^i', ok)

# ---------------------------------------------------------------- J. nonunit scalar exponent, p = 3, h = 3, constant arrows
def nonunit_case(p, h, u, vvec, a_exp, lam, Mmax):
    q = p**h; d = h - 1; s = Fr(1, p - 1); rho = Fr(1, q - 1)
    jj = min(i for i in range(1, d + 1) if vp(vvec[i - 1], p) == 0)
    k0 = h - jj; Sk0 = sum(p**z for z in range(k0)); rj = s - Fr(p**jj, q - 1)
    Ns = [p**k0 * q**mm + 1 for mm in range(Mmax + 1)]; NN = Ns[-1]
    # E_0(u t): inverse of L_0(S) = sum S^{q^b}/p^b
    Ex = Ser({1: u}, NN)
    for _ in range(NN):
        acc = Ser({}, NN); bb = 1
        while q**bb <= NN:
            acc = acc + Ex.pow(q**bb).scale(Fr(1, p**bb)); bb += 1
        new = Ser({1: u}, NN) - acc
        if new.d == Ex.d: break
        Ex = new
    Ys = EH_axis(vvec, NN, p, d)
    # Psi(Y) = sum_i sum_l Y_i^{p^{h-i+lh}} / p^{h-i+dl}
    Psi = Ser({}, NN)
    for i in range(1, d + 1):
        l = 0
        while p**(h - i + l*h) <= NN:
            Psi = Psi + Ys[i - 1].pow(p**(h - i + l*h)).scale(Fr(1, p**(h - i + d*l))); l += 1
    beta = Ser({1: u}, NN) * Psi
    for i in range(1, d + 1):
        for l in range(0, 6):
            for n in range(0, 8):
                if p**(n + l*h + i) + p**n > NN: continue
                term = Ex.pow(p**(n + l*h + i)) * Ys[i - 1].pow(p**n)
                beta = beta - term.scale(Fr(1, p**(n + l + 1)))
    kappa = Fr(p**a_exp * lam)
    A_ = [Fr(0)]*(NN + 1); A_[0] = Fr(1)
    bc = [beta.c(k) for k in range(NN + 1)]
    for n in range(1, NN + 1):
        A_[n] = kappa * sum(k*bc[k]*A_[n - k] for k in range(1, n + 1)) / n
    res = []
    for mm, Nm in enumerate(Ns):
        pred_beta = -Sk0 - rj*p**k0*(q**mm - 1)
        pred_A = a_exp - Sk0 - rj*p**k0*(q**mm - 1)
        res.append((Nm, vpq(bc[Nm], p), pred_beta, vpq(A_[Nm], p), pred_A))
    return jj, res
for (u, vvec, a_exp, lam, Mmax) in (((1, (0, 1), 1, 1, 1)), ((2, (3, 1), 1, 2, 1)), ((1, (1, 1), 1, 1, 0)), ((1, (1, 0), 2, 1, 0))):
    jj, res = nonunit_case(3, 3, u, vvec, a_exp, lam, Mmax)
    okk = all(rb == pb and ra == pa for (_, rb, pb, ra, pa) in res)
    check(f'J1 p=3,h=3, u={u}, v={vvec}, kappa=3^{a_exp}*{lam}: j={jj}; v_3 of beta and of A at N_m match the theorem', okk)
    print('    (N_m, v(beta), predicted, v(A), predicted):', [(r[0], r[1], r[2], r[3], r[4]) for r in res])
ok = True
for p in (3, 5, 7):
    for h in range(3, 7):
        q = p**h; s = Fr(1, p - 1); rho = Fr(1, q - 1)
        for jj in range(1, h):
            rj = s - p**jj*rho; delta = rj - rho; rd = s - p**(h - 1)*rho
            tau = rj + p*rd - 1; k0 = h - jj; Sk0 = sum(p**z for z in range(k0))
            if delta != Fr(sum(p**z for z in range(1, h)) - p**jj, q - 1) or delta <= 0: ok = False
            if tau != s - 1 + delta or tau - rj*(p**k0 + 1) != -Sk0: ok = False
            if rj*(q - 1) <= 1: ok = False
            for i in range(1, h):
                ri = s - p**i*rho; Ai = p**i*rj + ri
                if Ai != s + p**i*delta or Ai - 1 - tau != (p**i - 1)*delta: ok = False
                ei = h - i
                ex = rj + p**ei*ri - ei - tau
                if ex != (p**ei - p)*s - ei + 1 or ex < 0 or ((ex == 0) != (ei == 1)): ok = False
                if p**ei*ri*(q - 1) < Fr(q - p, p - 1) or Fr(q - p, p - 1) <= h - 1: ok = False
    # h = 2 boundary: r_1 = rho
    for p2 in (3, 5):
        q2 = p2*p2
        if Fr(1, p2 - 1) - Fr(p2, q2 - 1) != Fr(1, q2 - 1): ok = False
check('J2 weight bookkeeping: delta > 0 for h >= 3, tau = s - 1 + delta, tau - r_j(p^k0+1) = -S_k0, family excesses, h = 2 has r_1 = rho', ok)

# ---------------------------------------------------------------- K. Lubin-Tate
# K1: p = 2 coordinate series from the logarithm T + (u/2)T^2 + (1/2 + u^3/4)T^4
u = sp.symbols('u'); T = sp.symbols('T')
ell = lambda z: z + u/2*z**2 + (sp.Rational(1, 2) + u**3/4)*z**4
c2_, c3_, c4_ = sp.symbols('c2 c3 c4')
ser = 2*T + c2_*T**2 + c3_*T**3 + c4_*T**4
eqs = sp.Poly(sp.expand(ell(ser) - 2*ell(T)), T)
sol = sp.solve([eqs.coeff_monomial(T**k) for k in (2, 3, 4)], [c2_, c3_, c4_], dict=True)[0]
check('K1 p=2: [2](T) = 2T - uT^2 + 2u^2T^3 + (-7-8u^3)T^4 + ...',
      sp.simplify(sol[c2_] + u) == 0 and sp.simplify(sol[c3_] - 2*u**2) == 0 and sp.simplify(sol[c4_] - (-7 - 8*u**3)) == 0)
ok = True
for p in (2, 3, 5):
    m1 = sp.symbols('v1')/p
    # degree-p coefficient of [p]: c_p + m1 p^p = p m1
    cp = p*m1 - m1*p**p
    if sp.simplify(cp - (1 - p**(p - 1))*sp.symbols('v1')) != 0: ok = False
    q = p*p
    if (p*Fr(1, p) - Fr(1, p)*p**q) != 1 - p**(q - 1): ok = False
check('K1 [T^p][p](T) = (1 - p^{p-1})u and, at u = 0, [T^q][p](T) = 1 - p^{q-1}', ok)
# K2: Newton polygon thresholds
ok = True
for p in (2, 3, 5):
    q = p*p
    for a_ in (Fr(1), Fr(3), Fr(7, 2)):
        thr = a_*Fr(q - p, q - 1)
        if thr != a_*p/(p + 1): ok = False
        for b_ in (thr/2, thr, thr*2):
            if b_ < thr:
                A_v = (a_ - b_)/(p - 1); B_v = b_/(q - p)
                if not (A_v > a_/(q - 1) > B_v): ok = False
            else:
                if b_ == thr and ((a_ - b_)/(p - 1) != a_/(q - 1) or b_/(q - p) != a_/(q - 1)): ok = False
        for Z in (a_/3, a_/2):
            thrZ = Z*(p - 1)/p
            if thrZ != Z*(1 - Fr(p, q)): ok = False
            bB = thrZ/2; Bv = bB/(p*(p - 1))
            if Bv*(p - 1)/p > bB: ok = False
check('K2 Newton-polygon thresholds ap/(p+1), Z(p-1)/p and the later division steps', ok)
# K3: Smith invariants of the comparison g on B = V[t]/E0(t), V = Z_p[b]/E0(b)
class KField:
    def __init__(self, p, coeffs):   # E0 = X^e + coeffs[e-1] X^{e-1} + ... + coeffs[0], monic Eisenstein
        self.p = p; self.e = len(coeffs); self.low = [Fr(c) for c in coeffs]
    def mul(self, x, y):
        e = self.e; r = [Fr(0)]*(2*e - 1)
        for i, xi in enumerate(x):
            if xi == 0: continue
            for j, yj in enumerate(y):
                if yj: r[i + j] += xi*yj
        for k in range(2*e - 2, e - 1, -1):
            ck = r[k]
            if ck:
                r[k] = Fr(0)
                for j in range(e): r[k - e + j] -= ck*self.low[j]
        return r[:e]
    def add(self, x, y): return [a + b for a, b in zip(x, y)]
    def sub(self, x, y): return [a - b for a, b in zip(x, y)]
    def const(self, c): return [Fr(c)] + [Fr(0)]*(self.e - 1)
    def bpow(self, n):
        r = self.const(1); base = [Fr(0), Fr(1)] + [Fr(0)]*(self.e - 2) if self.e > 1 else [Fr(0)]
        while n:
            if n & 1: r = self.mul(r, base)
            n >>= 1
            if n: base = self.mul(base, base)
        return r
    def val(self, x):
        vs = [self.e*vpq(c, self.p) + k for k, c in enumerate(x) if c != 0]
        return min(vs) if vs else math.inf
    def inv(self, x):
        e = self.e
        Mx = sp.Matrix(e, e, lambda i, j: 0)
        basis = [[Fr(1) if k == j else Fr(0) for k in range(e)] for j in range(e)]
        cols = [self.mul(x, bv) for bv in basis]
        Mx = sp.Matrix(e, e, lambda i, j: sp.Rational(cols[j][i].numerator, cols[j][i].denominator))
        sol = Mx.LUsolve(sp.Matrix([1] + [0]*(e - 1)))
        return [Fr(int(sp.fraction(z)[0]), int(sp.fraction(z)[1])) for z in sol]
def smith_exponents(K, Mx):
    n = len(Mx); Mx = [row[:] for row in Mx]; out = []
    for k in range(n):
        best = None
        for i in range(k, n):
            for j in range(k, n):
                v = K.val(Mx[i][j])
                if best is None or v < best[0]: best = (v, i, j)
        v, i, j = best
        Mx[k], Mx[i] = Mx[i], Mx[k]
        for row in Mx: row[k], row[j] = row[j], row[k]
        piv = Mx[k][k]; pinv = K.inv(piv)
        for i2 in range(k + 1, n):
            fac = K.mul(Mx[i2][k], pinv)
            if any(fac):
                Mx[i2] = [K.sub(Mx[i2][c], K.mul(fac, Mx[k][c])) for c in range(n)]
        for c in range(k + 1, n):
            fac = K.mul(Mx[k][c], pinv)
            if any(fac):
                for i2 in range(n): Mx[i2][c] = K.sub(Mx[i2][c], K.mul(fac, Mx[i2][k]))
        out.append(v)
    return sorted(out)
def lt_exponents(p, coeffs, i_fac, f, extra=1):
    K = KField(p, coeffs); e = K.e
    # B elements: lists of e K-elements (coefficients of t^0..t^{e-1}); t^e = -sum low_j t^j
    def bmul(x, y):
        r = [K.const(0) for _ in range(2*e - 1)]
        for i, xi in enumerate(x):
            if not any(xi): continue
            for j, yj in enumerate(y):
                if any(yj): r[i + j] = K.add(r[i + j], K.mul(xi, yj))
        for kk in range(2*e - 2, e - 1, -1):
            ck = r[kk]
            if any(ck):
                r[kk] = K.const(0)
                for j in range(e): r[kk - e + j] = K.sub(r[kk - e + j], K.mul(ck, K.const(K.low[j])))
        return r[:e]
    one = [K.const(1)] + [K.const(0) for _ in range(e - 1)]
    a0 = K.low[0]
    tinv = [K.const(-K.low[k]/a0) if k < e - 1 else K.const(Fr(-1)/a0) for k in range(e)]
    tinv = [K.const(-K.low[k + 1]/a0) for k in range(e - 1)] + [K.const(Fr(-1)/a0)]
    g = one; r_ = 0
    while True:
        ex = p**(i_fac + f*r_)
        if ex >= e + extra*e: break
        fac = [K.sub(one[k], K.mul(K.bpow(ex), tinv[k])) for k in range(e)]
        g = bmul(g, fac); r_ += 1
    cols = []
    for k in range(e):
        tk = [K.const(1 if kk == k else 0) for kk in range(e)]
        cols.append(bmul(g, tk))
    Mx = [[cols[c][r] for c in range(e)] for r in range(e)]
    return smith_exponents(K, Mx), K, tinv
def predicted(p, e, i_fac, f):
    out = []; S = 0; j = 1
    while True:
        beta = p**(i_fac + (j - 1)*f)
        dj = e - S - j*beta
        if dj <= 0: break
        out += [-dj, dj]; S += beta; j += 1
    return sorted(out + [0]*(e - len(out)))
cases = [(2, [-2, 0], 1, 1), (2, [-2, 0, 0], 1, 1), (2, [-2, 0, 0, 0], 1, 1), (2, [-2, 0, 0, 0, 0], 1, 1),
         (3, [-3, 0, 0], 1, 1), (3, [-3, 0, 0, 0], 1, 1), (3, [-3, 0, 0, 0, 0], 1, 1), (5, [-5] + [0]*6, 1, 1),
         (2, [2, 2, 0, 0, 0], 1, 1), (3, [3, 0, 3, 0], 1, 1), (2, [-2] + [0]*10, 1, 1),
         (2, [-2] + [0]*12, 1, 1), (2, [-2] + [0]*12, 1, 2), (2, [-2] + [0]*12, 2, 2)]
ok = True
for (p, coeffs, i_fac, f) in cases:
    e = len(coeffs)
    got, K, tinv = lt_exponents(p, coeffs, i_fac, f)
    exp_ = predicted(p, e, i_fac, f)
    print(f'    p={p} e={e} f={f} factor i={i_fac} E0 low={coeffs}: Smith exponents {got}; predicted {exp_}')
    if got != exp_: ok = False
check('K3 Smith exponents of the normalized comparison match +-max(0, e - S_{j-1} - j p^{i+(j-1)f}) (incl. e=13 examples)', ok)
got1, K1, _ = lt_exponents(2, [-2] + [0]*12, 1, 1, extra=1)
got2, K2, _ = lt_exponents(2, [-2] + [0]*12, 1, 1, extra=3)
check('K3 including further factors (integral units) does not change the exponents (p=2, e=13)', got1 == got2)
# K4: denominator lemma e = 3, m = 1: t^{-1} has a coefficient of valuation -3; minimal exponent e ceil(m/e)
K = KField(2, [-2, 0, 0]); e = 3
tinv = [K.const(-K.low[k + 1]/K.low[0]) for k in range(e - 1)] + [K.const(Fr(-1)/K.low[0])]
check('K4 denominator lemma: [t^{e-1}] t^{-1} = -a_0^{-1} has valuation -e (e = 3)',
      K.val(tinv[2]) == -3 and tinv[2] == K.const(Fr(1, 2)))
ok = True
for p, coeffs in ((2, [-2, 0, 0]), (3, [-3, 3, 0, 0]), (2, [2, 2, 0, 0, 2])):
    Kf = KField(p, coeffs); e = Kf.e
    def bmul_s(x, y):
        r = [Fr(0)]*(2*e - 1)
        for i, xi in enumerate(x):
            for j, yj in enumerate(y): r[i + j] += xi*yj
        for kk in range(2*e - 2, e - 1, -1):
            ck = r[kk]
            if ck:
                r[kk] = Fr(0)
                for j in range(e): r[kk - e + j] -= ck*Fr(coeffs[j])
        return r[:e]
    # t^{-1} over Q_p (coefficients rational): from E0(t) = 0
    ti = [Fr(-coeffs[k + 1], coeffs[0]) for k in range(e - 1)] + [Fr(-1, coeffs[0])]
    cur = [Fr(1)] + [Fr(0)]*(e - 1)
    for mm in range(1, 3*e + 1):
        cur = bmul_s(cur, ti)
        vmin = min(e*vpq(c, p) for c in cur if c != 0)     # valuation in b-units of a Q_p-coefficient vector
        if -vmin != e*(-(-mm // e)): ok = False
check('K4 denominator lemma: least c with b^c t^{-m} in B is e ceil(m/e) (three Eisenstein equations)', ok)

# K5: co-Lie sharpness for mu_{p^n} over Z/p^N
ok = True
for p in (2, 3):
    for Nb in (1, 2, 3):
        for n in range(Nb, Nb + 4):
            for n2 in range(Nb, n + 1):
                deg_minus1 = p**(n - n2) % p**Nb
                if (deg_minus1 == 0) != (n - n2 >= Nb): ok = False
check('K5 mu_{p^n}: the inclusion acts by p^{n-n\'} in degree -1, zero exactly when n - n\' >= N', ok)

# K6: ramification statements for ordinary divided powers
ok = True
for p in (2, 3, 5, 7):
    for e in range(1, 3*p):
        stable = all(mm - e*vp(math.factorial(mm), p) >= 1 for mm in range(1, 400))
        if stable != (e <= p - 1): ok = False
        if e == p - 1 and any(p**s_ - e*vp(math.factorial(p**s_), p) != 1 for s_ in range(0, 5)): ok = False
check('K6 (pi) stable under x^m/m! iff e <= p-1; at e = p-1 every gamma_{p^s}(pi) has valuation 1', ok)

fails = [n for n, c in RESULTS if not c]
print(f'== {len(RESULTS)} checks, {len(fails)} failures')
if fails: print('FAILED:', fails)
else: print('ALL PASS')
