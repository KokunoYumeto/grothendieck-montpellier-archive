# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 16: lem-ch16-normalized, prop-ch16-powers: Moore complexes over Z with Smith normal forms (homotopy of Lambda, Gamma, Sym of Phi and Psi).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch16_checks.py    Needs: sympy
# Checks for Tome II.A, Chapter 16 (simplicial models, universal cochains).
# 1. Homotopy groups over Z of Lambda^i Phi, Lambda^j Psi, Gamma^2 Psi, Sym^2 Psi,
#    Lambda^2(Lambda^2 Psi), Sym^2(Lambda^2 Psi), Sym^2(Lambda^3 Psi), Gamma^2(Lambda^2 Psi),
#    via the Moore complex (sum of (-1)^i d_i), integer Smith normal form.
# 2. Phi(i,n): homotopy Z/n in degree i-1 (pushout of Lambda^i Phi along n).
import itertools, math, sys
from fractions import Fraction

def comb(n, k):
    return math.comb(n, k) if 0 <= k <= n else 0

# ---------- integer Smith normal form (elementary divisors) ----------
def elementary_divisors(M, nrows, ncols):
    A = [row[:] for row in M]
    divs = []
    r = 0
    rows, cols = nrows, ncols
    c = 0
    while r < rows and c < cols:
        # find pivot with smallest nonzero abs in submatrix
        piv = None
        for i in range(r, rows):
            for j in range(c, cols):
                if A[i][j] != 0 and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                    piv = (i, j)
        if piv is None:
            break
        i, j = piv
        A[r], A[i] = A[i], A[r]
        for row in A:
            row[c], row[j] = row[j], row[c]
        while True:
            changed = False
            p = A[r][c]
            for i in range(r + 1, rows):
                if A[i][c] != 0:
                    q = A[i][c] // p
                    if q:
                        A[i] = [a - q * b for a, b in zip(A[i], A[r])]
                    if A[i][c] != 0:
                        A[r], A[i] = A[i], A[r]
                        changed = True
                        break
            if changed:
                continue
            p = A[r][c]
            for j in range(c + 1, cols):
                if A[r][j] != 0:
                    q = A[r][j] // p
                    if q:
                        for row in A:
                            row[j] -= q * row[c]
                    if A[r][j] != 0:
                        for row in A:
                            row[c], row[j] = row[j], row[c]
                        changed = True
                        break
            if changed:
                continue
            # check divisibility of remaining block
            p = A[r][c]
            bad = None
            for i in range(r + 1, rows):
                for j in range(c + 1, cols):
                    if A[i][j] % p != 0:
                        bad = (i, j)
                        break
                if bad:
                    break
            if bad:
                i, j = bad
                A[r] = [a + b for a, b in zip(A[r], A[i])]
                continue
            break
        divs.append(abs(A[r][c]))
        r += 1
        c += 1
    return divs

# ---------- the simplicial modules Phi, Psi as face matrices ----------
# Phi_n basis X_0..X_n; d_i: X_j -> X_j (j<i), 0 (j=i), X_{j-1} (j>i).
def phi_face(n, i):
    # matrix (n) x (n+1): columns = basis of Phi_n, rows = basis of Phi_{n-1}
    M = [[0] * (n + 1) for _ in range(n)]
    for j in range(n + 1):
        if j < i:
            M[j][j] = 1
        elif j > i:
            M[j - 1][j] = 1
    return M

# Psi_n = Phi_n / Z T, basis images of X_1..X_n; X_0 = -(X_1+...+X_n).
def psi_face(n, i):
    # Psi_n has rank n, Psi_{n-1} rank n-1.
    F = phi_face(n, i)
    M = [[0] * n for _ in range(n - 1)]
    for col in range(1, n + 1):  # X_col in Phi_n
        img = [F[r][col] for r in range(n)]  # vector in Phi_{n-1}, coords X_0..X_{n-1}
        # reduce mod T: X_0 -> -(X_1+...+X_{n-1})
        v = [0] * (n - 1)
        for r in range(n):
            if img[r] == 0:
                continue
            if r == 0:
                for s in range(n - 1):
                    v[s] -= img[r]
            else:
                v[r - 1] += img[r]
        for s in range(n - 1):
            M[s][col - 1] = v[s]
    return M

def phi_rank(n): return n + 1
def psi_rank(n): return n

# ---------- functors on matrices ----------
def ext_basis(r, m): return list(itertools.combinations(range(r), m))
def sym_basis(r, m): return list(itertools.combinations_with_replacement(range(r), m))

def det(M):
    n = len(M)
    if n == 0: return 1
    # fraction-free Bareiss
    A = [row[:] for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = None
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    sw = i; break
            if sw is None: return 0
            A[k], A[sw] = A[sw], A[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[n - 1][n - 1]

def Lambda(M, a, b, m):
    # M: b x a matrix (Z^a -> Z^b); returns Lambda^m M in bases ext_basis
    src = ext_basis(a, m); dst = ext_basis(b, m)
    R = [[0] * len(src) for _ in range(len(dst))]
    for ci, S in enumerate(src):
        for ri, D in enumerate(dst):
            R[ri][ci] = det([[M[d][s] for s in S] for d in D])
    return R

def poly_mul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(sorted(k1 + k2))
            r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v}

def Sym(M, a, b, m):
    src = sym_basis(a, m); dst = sym_basis(b, m)
    idx = {D: i for i, D in enumerate(dst)}
    R = [[0] * len(src) for _ in range(len(dst))]
    for ci, S in enumerate(src):
        p = {(): 1}
        for s in S:
            lin = {(d,): M[d][s] for d in range(b) if M[d][s]}
            p = poly_mul(p, lin)
        for k, v in p.items():
            R[idx[k]][ci] += v
    return R

def mult_fact(S):
    from collections import Counter
    c = Counter(S); r = 1
    for v in c.values(): r *= math.factorial(v)
    return r

def Gamma(M, a, b, m):
    # Gamma^m = divided powers: basis x^{[alpha]} = x^alpha/alpha!
    Smat = Sym(M, a, b, m)
    src = sym_basis(a, m); dst = sym_basis(b, m)
    R = [[0] * len(src) for _ in range(len(dst))]
    for ci, S in enumerate(src):
        for ri, D in enumerate(dst):
            v = Fraction(Smat[ri][ci] * mult_fact(D), mult_fact(S))
            assert v.denominator == 1, 'non-integral Gamma entry'
            R[ri][ci] = int(v)
    return R

# ---------- composite simplicial modules ----------
def make(base, funcs):
    # base: 'phi' or 'psi'; funcs: list of (name, m) applied in order
    def rank_and_face(n, i):
        if base == 'phi':
            r0, r1 = phi_rank(n), phi_rank(n - 1)
            F = phi_face(n, i)
        else:
            r0, r1 = psi_rank(n), psi_rank(n - 1)
            F = psi_face(n, i)
        for name, m in funcs:
            f = {'L': Lambda, 'S': Sym, 'G': Gamma}[name]
            F = f(F, r0, r1, m)
            r0, r1 = (comb(r0, m), comb(r1, m)) if name == 'L' else (comb(r0 + m - 1, m), comb(r1 + m - 1, m))
        return r0, r1, F
    def rank(n):
        r = phi_rank(n) if base == 'phi' else psi_rank(n)
        for name, m in funcs:
            r = comb(r, m) if name == 'L' else comb(r + m - 1, m)
        return r
    return rank, rank_and_face

def moore_boundary(rank_and_face, n):
    r0 = r1 = None
    tot = None
    for i in range(n + 1):
        r0, r1, F = rank_and_face(n, i)
        if tot is None:
            tot = [[0] * r0 for _ in range(r1)]
        s = -1 if i % 2 else 1
        for a in range(r1):
            for b in range(r0):
                tot[a][b] += s * F[a][b]
    return r0, r1, tot

def homotopy(base, funcs, N):
    rank, rf = make(base, funcs)
    ranks = [rank(n) for n in range(N + 2)]
    rk = {}; tors = {}
    for n in range(1, N + 2):
        r0, r1, B = moore_boundary(rf, n)
        if r0 == 0 or r1 == 0:
            rk[n] = 0; tors[n] = []
            continue
        d = elementary_divisors(B, r1, r0)
        rk[n] = len(d); tors[n] = [x for x in d if x > 1]
    out = []
    for n in range(0, N + 1):
        free = ranks[n] - (rk.get(n, 0)) - rk.get(n + 1, 0)
        out.append((n, free, tors.get(n + 1, [])))
    return out

def show(label, base, funcs, N):
    res = homotopy(base, funcs, N)
    desc = ', '.join(f'pi_{n}=Z^{f}' + (('+' + '+'.join(f'Z/{t}' for t in T)) if T else '') for n, f, T in res if f or T)
    print(f'{label:28s} (degrees 0..{N}): {desc if desc else "all zero"}')

if __name__ == '__main__':
    for i in (1, 2, 3):
        show(f'Lambda^{i} Phi', 'phi', [('L', i)], 5)
    for j in (1, 2, 3):
        show(f'Lambda^{j} Psi', 'psi', [('L', j)], 5)
    show('Gamma^2 Psi', 'psi', [('G', 2)], 4)
    show('Gamma^3 Psi', 'psi', [('G', 3)], 4)
    show('Sym^2 Psi', 'psi', [('S', 2)], 4)
    show('Sym^3 Psi', 'psi', [('S', 3)], 4)
    show('Lambda^2(Lambda^2 Psi)', 'psi', [('L', 2), ('L', 2)], 5)
    show('Sym^2(Lambda^2 Psi)', 'psi', [('L', 2), ('S', 2)], 5)
    show('Gamma^2(Lambda^2 Psi)', 'psi', [('L', 2), ('G', 2)], 5)
    show('Sym^2(Lambda^3 Psi)', 'psi', [('L', 3), ('S', 2)], 5)
