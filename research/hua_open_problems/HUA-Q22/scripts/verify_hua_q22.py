"""
Standalone exact verification script for HUA-Q22:
  Minimal-length non-effective finite equivalence relations on finite schemes over a field.

Author: Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q22
Date: 2026-12-18

Verifies with exact arithmetic (over Q with prime-factor pivot certification, and over F_p):
  1. Theorem A (3-var Nagata algebra, dim 12, all fields k including char 2):
     A = k[m, n, x] / (m^2, mn, n^2, x^4), C = k[m, n, mx + nx^2],
     I_R = J_C + (n x^3 (x) x^2 - n x^2 (x) x^3).
     Checks associativity, commutativity, reflexivity, symmetry, transitivity,
     exact invariant ring B = A^R = C (dim 4), J_B != I_R, the Z-polynomial Vandermonde
     identity for d^1(z), and the Z-linear form phi separating z in degree 6.
  2. Theorem B (2-var truncated Raicu quotient, dim 12, all fields k including char 2):
     A = k[x1, x2] / (x1^4, x1^3 x2 - x1^2 x2^2, (x1 x2 - x2^2)^2, m^5),
     C = k[x1^2, x1 x2 - x2^2, x2^3], I_R = J_C + ((x1 y2 - x2 y1) y2^3).
     Checks all equivalence axioms directly in A (x) A and A^{(x) 3}, exact invariant ring
     B = A^R = C (dim 4), J_B != I_R (1-dim gap in deg 5), and the linear form phi = lambda + nu.
  3. Theorem C (4-var Loewy-4 Nagata algebra, dim 12, char k != 2, m_A^4 = 0):
     A = k[m, n, x, y] / ((m, n)^2, x^2, y^2), C = k[m, n, mx + ny],
     I_R = J_C + (mxy (x) x - x (x) mxy).
     Checks all equivalence axioms, B = C (dim 4), J_B != I_R over Q, F_3, F_5, F_7,
     vanishing of z mod J_C over F_2, the Z-polynomial identity for d^1(z), and the Z-linear form psi.
  4. Lower-bound sanity and control checks:
     - Exhaustive enumeration of all ideals <= ker(mu) and all equivalence ideals on
       k[x]/(x^3) and k[x,y]/(x,y)^2 over F_2 (all effective).
     - Exact check of H^1(A/B, G_a) = 0 for all graded subalgebras of k[x]/(x^n) (n = 2..10) over F_2, F_3.
     - Explicit check of the non-Gorenstein dim-5 algebra A = k[u, x]/(u^2, ux - delta*x^3, x^4)
       with B = k[u, x^2] (dim 3) showing B-module splitting and H^1 = 0.
"""

from collections import defaultdict
from fractions import Fraction
import itertools
import math


def prime_factors(n):
    n = abs(int(n))
    if n <= 1:
        return set()
    res = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            res.add(d)
            n //= d
        d += 1
    if n > 1:
        res.add(n)
    return res


class ExactBasis:
    """Exact sparse row-echelon basis over Q (p=0) or F_p (p prime)."""

    def __init__(self, p=0):
        self.p = p
        self.pivots = {}
        self.pivot_primes = set()

    def _norm(self, v):
        return v % self.p if self.p else v

    def _inv(self, v):
        return pow(v, self.p - 2, self.p) if self.p else Fraction(1, v)

    def reduce_all(self, vec):
        v = {c: self._norm(val) for c, val in vec.items()}
        v = {c: val for c, val in v.items() if val}
        while v:
            c = min(v.keys())
            if c not in self.pivots:
                break
            fac = v[c]
            prow = self.pivots[c]
            for pc, pv in prow.items():
                nv = self._norm(v.get(pc, 0) - fac * pv)
                if nv:
                    v[pc] = nv
                elif pc in v:
                    del v[pc]
        return v

    def add(self, vec):
        v = self.reduce_all(vec)
        if not v:
            return False
        c = min(v.keys())
        pv = v[c]
        if self.p == 0:
            self.pivot_primes |= prime_factors(pv.numerator)
            self.pivot_primes |= prime_factors(pv.denominator)
        inv = self._inv(pv)
        self.pivots[c] = {col: self._norm(val * inv) for col, val in v.items()}
        return True

    def rank(self):
        return len(self.pivots)


def verify_equiv_relation(name, bmons, mult_int, C_gens_int, z_int, p=0, expect_effective=False):
    """
    Full exact verification of (A, I_R = J_C + (z)) over Q (p=0) or F_p.
    Returns (dim_B, dim_JC, dim_JB, dim_IR, pivot_primes).
    """
    n = len(bmons)
    conv = (lambda x: x % p) if p else (lambda x: Fraction(x))
    mult = [[{k: conv(v) for k, v in cell.items() if conv(v)} for cell in row] for row in mult_int]

    # 1. Verify commutative associative unital k-algebra with e_0 = 1
    for i in range(n):
        assert mult[0][i] == {i: conv(1)}, f"{name}: unit failed on {i}"
        assert mult[i][0] == {i: conv(1)}, f"{name}: unit failed on {i}"
        for j in range(n):
            assert mult[i][j] == mult[j][i], f"{name}: commutativity failed on ({i},{j})"
    for i in range(n):
        for j in range(n):
            for l in range(n):
                lhs, rhs = defaultdict(lambda: conv(0)), defaultdict(lambda: conv(0))
                for m, v1 in mult[i][j].items():
                    for k, v2 in mult[m][l].items():
                        lhs[k] = conv(lhs[k] + v1 * v2)
                for m, v1 in mult[j][l].items():
                    for k, v2 in mult[i][m].items():
                        rhs[k] = conv(rhs[k] + v1 * v2)
                lhs_nz = {k: v for k, v in lhs.items() if v}
                rhs_nz = {k: v for k, v in rhs.items() if v}
                assert lhs_nz == rhs_nz, f"{name}: associativity failed on ({i},{j},{l})"

    def mul_A2(vec1, vec2):
        res = defaultdict(lambda: conv(0))
        for idx1, v1 in vec1.items():
            i1, j1 = divmod(idx1, n)
            for idx2, v2 in vec2.items():
                i2, j2 = divmod(idx2, n)
                for k1, m1 in mult[i1][i2].items():
                    for k2, m2 in mult[j1][j2].items():
                        res[k1 * n + k2] = conv(res[k1 * n + k2] + v1 * v2 * m1 * m2)
        return {k: v for k, v in res.items() if v}

    # 2. Build J_C and I_R = J_C + (z) in A (x) A
    sb_JC = ExactBasis(p)
    for cg in C_gens_int:
        dc = {}
        for k, v in cg.items():
            cv = conv(v)
            if cv:
                dc[k * n + 0] = conv(dc.get(k * n + 0, conv(0)) + cv)
                dc[0 * n + k] = conv(dc.get(0 * n + k, conv(0)) - cv)
        dc = {col: val for col, val in dc.items() if val}
        for i in range(n):
            for j in range(n):
                prod = mul_A2({i * n + j: conv(1)}, dc)
                if prod:
                    sb_JC.add(prod)

    z_vec = {i * n + j: conv(v) for (i, j), v in z_int.items() if conv(v)}
    sb_IR = ExactBasis(p)
    for r in sb_JC.pivots.values():
        sb_IR.add(r)
    for i in range(n):
        for j in range(n):
            prod = mul_A2({i * n + j: conv(1)}, z_vec)
            if prod:
                sb_IR.add(prod)

    # 3. Reflexivity: I_R <= ker(mu)
    for r in sb_IR.pivots.values():
        mu_v = defaultdict(lambda: conv(0))
        for idx, val in r.items():
            i, j = divmod(idx, n)
            for k, m in mult[i][j].items():
                mu_v[k] = conv(mu_v[k] + val * m)
        assert not any(v for v in mu_v.values()), f"{name}: reflexivity failed"

    # 4. Symmetry: tau(I_R) <= I_R
    for r in sb_IR.pivots.values():
        tr = {(idx % n) * n + (idx // n): val for idx, val in r.items()}
        assert not sb_IR.reduce_all(tr), f"{name}: symmetry failed"

    # 5. Transitivity: p13(I_R) <= p12(I_R) + p23(I_R) in A^{(x) 3}
    sb3 = ExactBasis(p)
    for r in sb_IR.pivots.values():
        nz = [(idx // n, idx % n, val) for idx, val in r.items()]
        for d in range(n):
            sb3.add({(i * n + j) * n + d: val for i, j, val in nz})
        for a in range(n):
            sb3.add({(a * n + j) * n + d: val for j, d, val in nz})
    for r in sb_IR.pivots.values():
        p13r = {((idx // n) * n + 0) * n + (idx % n): val for idx, val in r.items()}
        assert not sb3.reduce_all(p13r), f"{name}: transitivity failed"

    # 6. Exact invariant ring B = A^R = {a in A : a (x) 1 - 1 (x) a in I_R}
    pivs_inv = {}
    inv_primes = set()
    B_basis = [{0: conv(1)}]
    for a in range(1, n):
        r = sb_IR.reduce_all({a * n + 0: conv(1), 0 * n + a: conv(-1)})
        combo = {a: conv(1)}
        while r:
            pc = min(r.keys())
            if pc not in pivs_inv:
                pv = r[pc]
                if p == 0:
                    inv_primes |= prime_factors(pv.numerator) | prime_factors(pv.denominator)
                inv = sb_IR._inv(pv)
                r = {c: conv(v * inv) for c, v in r.items()}
                combo = {k: conv(v * inv) for k, v in combo.items()}
                pivs_inv[pc] = (r, combo)
                r = None
                break
            fac = r[pc]
            pr, pc2 = pivs_inv[pc]
            for c, pv in pr.items():
                nv = conv(r.get(c, conv(0)) - fac * pv)
                if nv:
                    r[c] = nv
                elif c in r:
                    del r[c]
            for k, pv in pc2.items():
                nv = conv(combo.get(k, conv(0)) - fac * pv)
                if nv:
                    combo[k] = nv
                elif k in combo:
                    del combo[k]
        if r is not None:
            B_basis.append(combo)

    # 7. Build J_B and compare with I_R
    sb_JB = ExactBasis(p)
    for bg in B_basis[1:]:
        db = {}
        for k, v in bg.items():
            db[k * n + 0] = conv(db.get(k * n + 0, conv(0)) + v)
            db[0 * n + k] = conv(db.get(0 * n + k, conv(0)) - v)
        db = {col: val for col, val in db.items() if val}
        for i in range(n):
            for j in range(n):
                prod = mul_A2({i * n + j: conv(1)}, db)
                if prod:
                    sb_JB.add(prod)

    for r in sb_JB.pivots.values():
        assert not sb_IR.reduce_all(r), f"{name}: J_B not contained in I_R"

    z_in_IR = not sb_IR.reduce_all(z_vec)
    z_in_JB = not sb_JB.reduce_all(z_vec)
    assert z_in_IR, f"{name}: witness z not in I_R"
    if expect_effective:
        assert z_in_JB and sb_JB.rank() == sb_IR.rank(), f"{name}: expected effective"
    else:
        assert (not z_in_JB) and sb_JB.rank() < sb_IR.rank(), f"{name}: expected non-effective"

    all_primes = sb_JC.pivot_primes | sb_IR.pivot_primes | sb3.pivot_primes | inv_primes | sb_JB.pivot_primes
    field = "Q" if p == 0 else f"F_{p}"
    status = "EFFECTIVE (expected)" if expect_effective else "NON-EFFECTIVE"
    print(
        f"  [{name} over {field}] PASS ({status}): dim A={n}, dim B={len(B_basis)}, "
        f"dim J_C={sb_JC.rank()}, dim J_B={sb_JB.rank()}, dim I_R={sb_IR.rank()}, "
        f"gap={sb_IR.rank() - sb_JB.rank()}"
        + (f", pivot_primes={sorted(all_primes)}" if p == 0 else "")
    )
    return len(B_basis), sb_JC.rank(), sb_JB.rank(), sb_IR.rank(), all_primes


def verify_z_polynomial_identities():
    """Verify the exact Z-polynomial identities in Theorem A, Theorem B, and Theorem C."""
    print("=== 0. Exact Z-polynomial and Z-linear-form identities ===")

    # (a) Theorem A Vandermonde identity in Z[x1, x2, x3]:
    # (x1 - x2)(x2 - x3)(x1 - x3)(x1 x2 + x2 x3 + x3 x1) == (x2^3 x3^2 - x2^2 x3^3) - (x1^3 x3^2 - x1^2 x3^3) + (x1^3 x2^2 - x1^2 x2^3)
    def poly_mul(p1, p2):
        out = defaultdict(int)
        for m1, c1 in p1.items():
            for m2, c2 in p2.items():
                m = tuple(a + b for a, b in zip(m1, m2))
                out[m] += c1 * c2
        return {m: c for m, c in out.items() if c}

    def poly_add(p1, p2, sgn=1):
        out = defaultdict(int, p1)
        for m, c in p2.items():
            out[m] += sgn * c
        return {m: c for m, c in out.items() if c}

    x1_m_x2 = {(1, 0, 0): 1, (0, 1, 0): -1}
    x2_m_x3 = {(0, 1, 0): 1, (0, 0, 1): -1}
    x1_m_x3 = {(1, 0, 0): 1, (0, 0, 1): -1}
    e2 = {(1, 1, 0): 1, (0, 1, 1): 1, (1, 0, 1): 1}
    lhs_A = poly_mul(poly_mul(poly_mul(x1_m_x2, x2_m_x3), x1_m_x3), e2)
    rhs_A = {
        (0, 3, 2): 1, (0, 2, 3): -1,
        (3, 0, 2): -1, (2, 0, 3): 1,
        (3, 2, 0): 1, (2, 3, 0): -1,
    }
    assert lhs_A == rhs_A, "Theorem A Vandermonde identity failed!"

    # Also check (x2 - x3)(x1^2 - x2^2) - (x1 - x2)(x2^2 - x3^2) == (x1 - x2)(x2 - x3)(x1 - x3)
    x12_m_x22 = {(2, 0, 0): 1, (0, 2, 0): -1}
    x22_m_x32 = {(0, 2, 0): 1, (0, 0, 2): -1}
    elim_A = poly_add(poly_mul(x2_m_x3, x12_m_x22), poly_mul(x1_m_x2, x22_m_x32), -1)
    vand_A = poly_mul(poly_mul(x1_m_x2, x2_m_x3), x1_m_x3)
    assert elim_A == vand_A, "Theorem A elimination identity failed!"

    # Theorem A Z-linear form phi on F_6 = span(m*x1^3 x2, m*x1^2 x2^2, m*x1 x2^3, n*x1^3 x2^2, n*x1^2 x2^3)
    phi_A = {"mx3x": 1, "mx2x2": 1, "mxx3": 0, "nx3x2": -1, "nx2x3": 0}
    rels_A = [
        {"mx3x": -1, "nx3x2": -1},
        {"mx3x": 1, "mx2x2": -1, "nx2x3": -1},
        {"mx2x2": 1, "mxx3": -1, "nx3x2": 1},
        {"mxx3": 1, "nx2x3": 1},
    ]
    for r in rels_A:
        assert sum(phi_A[k] * v for k, v in r.items()) == 0
    assert phi_A["nx3x2"] - phi_A["nx2x3"] == -1
    print("  [Theorem A Z-identities & Z-linear form phi] PASS (phi(z) = -1 over Z)")

    # (b) Theorem B Z-linear form phi = lambda + nu on (A (x)_C F)_5
    def lam(e):
        return 0 if e == (4, 0) else 1

    nu = {(3, 0): 2, (2, 1): 2, (1, 2): 1, (0, 3): 0}
    assert lam((4, 0)) == 0
    assert lam((3, 1)) - lam((2, 2)) == 0  # f1*f2
    assert lam((2, 2)) - 2 * lam((1, 3)) + lam((0, 4)) == 0  # f2^2
    # Check phi on A_2 * rho, A_1 * sigma1, A_1 * sigma2, E_5, and W
    for a in [(2, 0), (1, 1), (0, 2)]:
        # a * f2 = a*(1,1) - a*(0,2)
        val = lam((a[0] + 1, a[1] + 1)) - lam((a[0], a[1] + 2))
        assert val == 0
    for b in [(1, 0), (0, 1)]:
        # b * sigma1: -lam(b*f3) + nu(b*f2)
        v1 = -lam((b[0], b[1] + 3)) + nu[(b[0] + 1, b[1] + 1)] - nu[(b[0], b[1] + 2)]
        assert v1 == 0
        # b * sigma2: -2*lam(b*f3) + nu(b*f1)
        v2 = -2 * lam((b[0], b[1] + 3)) + nu[(b[0] + 2, b[1])]
        assert v2 == 0
    assert nu[(0, 3)] == 0  # E_5 has c1 in C_4 = 0, c3 in C_3 = k*f3
    assert -lam((0, 4)) == -1  # phi(W) = -lambda(x2^4) = -1
    print("  [Theorem B Z-linear form phi = lambda + nu] PASS (phi(W) = -1 over Z)")

    # (c) Theorem C identity in Z[x1,y1,x2,y2,x3,y3]/(x1^2, x2^2, x3^2):
    # -(x1+x2+x3)*((x1-x2)(y2-y3) - (x2-x3)(y1-y2)) == d^1(x1 x2 (y1 - y2))
    def mul_mod_x2(p1, p2):
        out = defaultdict(int)
        for m1, c1 in p1.items():
            for m2, c2 in p2.items():
                m = tuple(a + b for a, b in zip(m1, m2))
                if m[0] >= 2 or m[2] >= 2 or m[4] >= 2:
                    continue
                out[m] += c1 * c2
        return {m: c for m, c in out.items() if c}

    # indices: 0=x1, 1=y1, 2=x2, 3=y2, 4=x3, 5=y3
    def unit(i):
        t = [0] * 6
        t[i] = 1
        return {tuple(t): 1}

    dx12 = poly_add(unit(0), unit(2), -1)
    dx23 = poly_add(unit(2), unit(4), -1)
    dy12 = poly_add(unit(1), unit(3), -1)
    dy23 = poly_add(unit(3), unit(5), -1)
    det_xy = poly_add(mul_mod_x2(dx12, dy23), mul_mod_x2(dx23, dy12), -1)
    sum_x = poly_add(poly_add(unit(0), unit(2)), unit(4))
    lhs_C = {m: -c for m, c in mul_mod_x2(sum_x, det_xy).items()}
    # d^1(x1 x2 (y1 - y2)) = x2 x3 (y2 - y3) - x1 x3 (y1 - y3) + x1 x2 (y1 - y2)
    rhs_C = {
        (0, 0, 1, 1, 1, 0): 1, (0, 0, 1, 0, 1, 1): -1,
        (1, 1, 0, 0, 1, 0): -1, (1, 0, 0, 0, 1, 1): 1,
        (1, 1, 1, 0, 0, 0): 1, (1, 0, 1, 1, 0, 0): -1,
    }
    assert lhs_C == rhs_C, "Theorem C cocycle identity failed!"

    # Theorem C Z-linear form psi on F_4 (8-dim)
    psi_C = {
        "m_x1y1x2": 1, "m_x1x2y2": -1, "m_x1y1y2": 0, "m_y1x2y2": 0,
        "n_x1y1x2": 0, "n_x1x2y2": 0, "n_x1y1y2": -1, "n_y1x2y2": 1,
    }
    rels_C = [
        {"m_x1y1x2": -1, "n_x1y1y2": -1},
        {"n_x1y1x2": 1, "n_x1x2y2": -1},
        {"m_x1x2y2": -1, "n_x1y1y2": 1},
        {"m_x1y1x2": 1, "n_y1x2y2": -1},
        {"m_x1y1y2": 1, "m_y1x2y2": -1},
        {"m_x1x2y2": 1, "n_y1x2y2": 1},
    ]
    for r in rels_C:
        assert sum(psi_C[k] * v for k, v in r.items()) == 0
    assert psi_C["m_x1y1x2"] - psi_C["m_x1x2y2"] == 2
    print("  [Theorem C Z-identities & Z-linear form psi] PASS (psi(z) = 2 over Z)")


def verify_all_dim12_examples():
    print("\n=== 1. Theorem A: 3-variable Nagata algebra (dim 12, all fields k) ===")
    bm3 = [
        (0, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (0, 1, 1), (0, 0, 2),
        (1, 0, 1), (0, 1, 2), (0, 0, 3), (1, 0, 2), (0, 1, 3), (1, 0, 3),
    ]
    b2i3 = {m: i for i, m in enumerate(bm3)}
    m3 = [[{} for _ in range(12)] for _ in range(12)]
    for i, a in enumerate(bm3):
        for j, b in enumerate(bm3):
            c = (a[0] + b[0], a[1] + b[1], a[2] + b[2])
            if c[0] + c[1] <= 1 and c[2] <= 3:
                m3[i][j] = {b2i3[c]: 1}
    C3 = [{b2i3[(1, 0, 0)]: 1}, {b2i3[(0, 1, 0)]: 1}, {b2i3[(1, 0, 1)]: 1, b2i3[(0, 1, 2)]: 1}]
    z3 = {(b2i3[(0, 1, 3)], b2i3[(0, 0, 2)]): 1, (b2i3[(0, 1, 2)], b2i3[(0, 0, 3)]): -1}
    _, _, _, _, primes_A = verify_equiv_relation("Theorem A", bm3, m3, C3, z3, p=0)
    for p in sorted({2, 3, 5, 7} | primes_A):
        verify_equiv_relation("Theorem A", bm3, m3, C3, z3, p=p)

    print("\n=== 2. Theorem B: 2-variable truncated Raicu quotient (dim 12, all fields k) ===")
    bm1 = [
        (0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2),
        (3, 0), (2, 1), (1, 2), (0, 3), (2, 2), (1, 3),
    ]
    b2i1 = {m: i for i, m in enumerate(bm1)}

    def red1(e):
        if sum(e) >= 5 or e == (4, 0):
            return {}
        if e == (3, 1):
            return {b2i1[(2, 2)]: 1}
        if e == (0, 4):
            return {b2i1[(1, 3)]: 2, b2i1[(2, 2)]: -1}
        return {b2i1[e]: 1}

    m1 = [[red1((a[0] + b[0], a[1] + b[1])) for b in bm1] for a in bm1]
    C1 = [{b2i1[(2, 0)]: 1}, {b2i1[(1, 1)]: 1, b2i1[(0, 2)]: -1}, {b2i1[(0, 3)]: 1}]
    z1 = {
        (b2i1[(1, 0)], b2i1[(1, 3)]): 2,
        (b2i1[(1, 0)], b2i1[(2, 2)]): -1,
        (b2i1[(0, 1)], b2i1[(1, 3)]): -1,
    }
    _, _, _, _, primes_B = verify_equiv_relation("Theorem B", bm1, m1, C1, z1, p=0)
    for p in sorted({2, 3, 5, 7} | primes_B):
        verify_equiv_relation("Theorem B", bm1, m1, C1, z1, p=p)

    print("\n=== 3. Theorem C: 4-variable Loewy-4 Nagata algebra (dim 12, char k != 2) ===")
    bm2 = [
        (0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
        (1, 0, 1, 0), (1, 0, 0, 1), (0, 1, 1, 0), (0, 1, 0, 1), (0, 0, 1, 1),
        (1, 0, 1, 1), (0, 1, 1, 1),
    ]
    b2i2 = {m: i for i, m in enumerate(bm2)}
    m2 = [[{} for _ in range(12)] for _ in range(12)]
    for i, a in enumerate(bm2):
        for j, b in enumerate(bm2):
            c = tuple(a[t] + b[t] for t in range(4))
            if c[0] + c[1] <= 1 and c[2] <= 1 and c[3] <= 1:
                m2[i][j] = {b2i2[c]: 1}
    C2 = [{b2i2[(1, 0, 0, 0)]: 1}, {b2i2[(0, 1, 0, 0)]: 1}, {b2i2[(1, 0, 1, 0)]: 1, b2i2[(0, 1, 0, 1)]: 1}]
    z2 = {(b2i2[(1, 0, 1, 1)], b2i2[(0, 0, 1, 0)]): 1, (b2i2[(0, 0, 1, 0)], b2i2[(1, 0, 1, 1)]): -1}
    _, _, _, _, primes_C = verify_equiv_relation("Theorem C", bm2, m2, C2, z2, p=0)
    for p in sorted({3, 5, 7} | (primes_C - {2})):
        verify_equiv_relation("Theorem C", bm2, m2, C2, z2, p=p)
    # Control case: in char 2, z2 collapses into J_C so I_R = J_B is effective!
    verify_equiv_relation("Theorem C (char 2 control)", bm2, m2, C2, z2, p=2, expect_effective=True)


def verify_lower_bound_controls():
    print("\n=== 4. Lower-bound sanity and control checks ===")

    # 4a. Exhaustive enumeration of ALL ideals <= ker(mu) on k[x]/(x^3) and k[x,y]/(x,y)^2 over F_2
    def exhaustive_dim3(name, mult, p=2):
        n = 3

        def mul_A2(v, w):
            res = defaultdict(int)
            for idx1, c1 in v.items():
                i1, j1 = divmod(idx1, n)
                for idx2, c2 in w.items():
                    i2, j2 = divmod(idx2, n)
                    for k1, m1 in mult[i1][i2].items():
                        for k2, m2 in mult[j1][j2].items():
                            res[k1 * n + k2] = (res[k1 * n + k2] + c1 * c2 * m1 * m2) % p
            return {k: val for k, val in res.items() if val}

        def ideal_closure(gens):
            sb = ExactBasis(p)
            for g in gens:
                for i in range(n):
                    for j in range(n):
                        prod = mul_A2({i * n + j: 1}, g)
                        if prod:
                            sb.add(prod)
            return sb

        def sb_key(sb):
            pivs = sorted(sb.pivots.keys())
            rows = {pc: dict(sb.pivots[pc]) for pc in pivs}
            for i in range(len(pivs) - 1, -1, -1):
                pc = pivs[i]
                for j in range(i):
                    pj = pivs[j]
                    if pc in rows[pj]:
                        fac = rows[pj][pc]
                        for c, val in rows[pc].items():
                            nv = (rows[pj].get(c, 0) - fac * val) % p
                            if nv:
                                rows[pj][c] = nv
                            elif c in rows[pj]:
                                del rows[pj][c]
            return tuple((pc, tuple(sorted(rows[pc].items()))) for pc in pivs)

        ker_basis = []
        sb_ker = ExactBasis(p)
        for i in range(n):
            for j in range(n):
                v = {i * n + j: 1}
                for k, m in mult[i][j].items():
                    v[k * n + 0] = (v.get(k * n + 0, 0) - m) % p
                v = {c: val for c, val in v.items() if val}
                if v and sb_ker.add(v):
                    ker_basis.append(v)

        princs = []
        pseen = set()
        for coeffs in itertools.product(range(p), repeat=len(ker_basis)):
            if not any(coeffs):
                continue
            v = defaultdict(int)
            for c, b in zip(coeffs, ker_basis):
                if c:
                    for col, val in b.items():
                        v[col] = (v[col] + c * val) % p
            v = {col: val for col, val in v.items() if val}
            sb = ideal_closure([v])
            k = sb_key(sb)
            if k not in pseen:
                pseen.add(k)
                princs.append(sb)

        seen = {}
        q = [ExactBasis(p)]
        seen[sb_key(q[0])] = q[0]
        idx = 0
        while idx < len(q):
            cur = q[idx]
            idx += 1
            for pr in princs:
                nxt = ExactBasis(p)
                for r in cur.pivots.values():
                    nxt.add(r)
                for r in pr.pivots.values():
                    nxt.add(r)
                k = sb_key(nxt)
                if k not in seen:
                    seen[k] = nxt
                    q.append(nxt)

        n_eq, n_noneff = 0, 0
        for sb in seen.values():
            # symmetry
            sym = True
            for g in sb.pivots.values():
                tg = {(col % n) * n + (col // n): c for col, c in g.items()}
                if sb.reduce_all(tg):
                    sym = False
                    break
            if not sym:
                continue
            # transitivity
            sb3 = ExactBasis(p)
            for g in sb.pivots.values():
                nz = [(col // n, col % n, c) for col, c in g.items()]
                for d in range(n):
                    sb3.add({(i * n + j) * n + d: c for i, j, c in nz})
                for a in range(n):
                    sb3.add({(a * n + j) * n + d: c for j, d, c in nz})
            trans = True
            for g in sb.pivots.values():
                p13g = {((col // n) * n + 0) * n + (col % n): c for col, c in g.items()}
                if sb3.reduce_all(p13g):
                    trans = False
                    break
            if not trans:
                continue
            n_eq += 1
            # invariants
            pivs = {}
            invs = []
            for a in range(1, n):
                r = sb.reduce_all({a * n + 0: 1, 0 * n + a: (-1) % p})
                combo = {a: 1}
                while r:
                    pc = min(r.keys())
                    if pc not in pivs:
                        pivs[pc] = (r, combo)
                        r = None
                        break
                    pr, pc2 = pivs[pc]
                    for c, pv in pr.items():
                        nv = (r.get(c, 0) - pv) % p
                        if nv:
                            r[c] = nv
                        elif c in r:
                            del r[c]
                    for k, pv in pc2.items():
                        nv = (combo.get(k, 0) - pv) % p
                        if nv:
                            combo[k] = nv
                        elif k in combo:
                            del combo[k]
                if r is not None:
                    invs.append(combo)
            sbJB = ExactBasis(p)
            for b in invs:
                db = {}
                for k, v in b.items():
                    db[k * n + 0] = (db.get(k * n + 0, 0) + v) % p
                    db[0 * n + k] = (db.get(0 * n + k, 0) - v) % p
                db = {k: v for k, v in db.items() if v}
                for i in range(n):
                    for j in range(n):
                        pr = mul_A2({i * n + j: 1}, db)
                        if pr:
                            sbJB.add(pr)
            if sbJB.rank() != sb.rank():
                n_noneff += 1
        assert n_noneff == 0
        print(f"  [Exhaustive {name} over F_2] PASS: {len(seen)} ideals <= ker(mu), {n_eq} equiv relations, 0 non-effective")

    exhaustive_dim3("k[x]/(x^3)", [[{i + j: 1} if i + j < 3 else {} for j in range(3)] for i in range(3)])
    exhaustive_dim3(
        "k[x,y]/(x,y)^2",
        [[{i: 1} if j == 0 else ({j: 1} if i == 0 else {}) for j in range(3)] for i in range(3)],
    )

    # 4b. Explicit check of dim-5 Case 2(ii): A = k[u, x]/(u^2, ux - delta*x^3, x^4), B = k[u, x^2] (dim 3)
    # Basis: 0=1, 1=u, 2=x, 3=x^2, 4=x^3. For delta in {0, 1, 2} over F_3 (and {0, 1} over F_2):
    for p in [2, 3]:
        for delta in range(p):
            m5 = [[{} for _ in range(5)] for _ in range(5)]
            for i in range(5):
                m5[0][i] = {i: 1}
                m5[i][0] = {i: 1}
            if delta:
                m5[1][2] = {4: delta}
                m5[2][1] = {4: delta}
            m5[2][2] = {3: 1}
            m5[2][3] = {4: 1}
            m5[3][2] = {4: 1}
            # Compute ungraded H^1(A/B, G_a) for B = <u, x^2>
            n = 5
            sb2 = ExactBasis(p)
            for cg in [{1: 1}, {3: 1}]:
                for a in range(n):
                    ac = defaultdict(int)
                    for ci, cv in cg.items():
                        for k, mv in m5[a][ci].items():
                            ac[k] = (ac[k] + cv * mv) % p
                    for b in range(n):
                        bc = defaultdict(int)
                        for ci, cv in cg.items():
                            for k, mv in m5[b][ci].items():
                                bc[k] = (bc[k] + cv * mv) % p
                        row = {}
                        for k, v in ac.items():
                            if v:
                                row[k * n + b] = (row.get(k * n + b, 0) + v) % p
                        for k, v in bc.items():
                            if v:
                                row[a * n + k] = (row.get(a * n + k, 0) - v) % p
                        row = {col: v for col, v in row.items() if v}
                        if row:
                            sb2.add(row)
            free2 = [idx for idx in range(n * n) if idx not in sb2.pivots]
            sb_d0 = ExactBasis(p)
            for a in range(1, n):
                rv = sb2.reduce_all({a * n + 0: 1, 0 * n + a: (-1) % p})
                if rv:
                    sb_d0.add(rv)
            sb3 = ExactBasis(p)
            for prow in sb2.pivots.values():
                nz = [(idx // n, idx % n, val) for idx, val in prow.items()]
                for d in range(n):
                    sb3.add({(i * n + j) * n + d: val for i, j, val in nz})
                for a in range(n):
                    sb3.add({(a * n + j) * n + d: val for j, d, val in nz})
            sb_d1 = ExactBasis(p)
            for fc in free2:
                i, j = divmod(fc, n)
                v = {}
                for col, sgn in [((i * n + j) * n + 0, 1), ((i * n + 0) * n + j, -1), ((0 * n + i) * n + j, 1)]:
                    v[col] = (v.get(col, 0) + sgn) % p
                rv = sb3.reduce_all(v)
                if rv:
                    sb_d1.add(rv)
            h1 = (len(free2) - sb_d1.rank()) - sb_d0.rank()
            assert h1 == 0, f"dim-5 Case 2(ii) failed for p={p}, delta={delta}"
    print("  [Dim-5 Case 2(ii) A = k[u,x]/(u^2, ux-delta*x^3, x^4), B = k[u,x^2]] PASS (H^1 = 0 for all p in {2,3}, delta)")

    # 4c. Graded subalgebras of k[x]/(x^n) for n=2..10 over F_2, F_3
    total_subalgs = 0
    for n in range(2, 11):
        seen_S = set()
        mult = [[{i + j: 1} if i + j < n else {} for j in range(n)] for i in range(n)]
        for mask in range(1, 1 << (n - 1)):
            S = {b + 1 for b in range(n - 1) if (mask >> b) & 1}
            changed = True
            while changed:
                changed = False
                for a in list(S):
                    for b in list(S):
                        if a + b < n and (a + b) not in S:
                            S.add(a + b)
                            changed = True
            fs = frozenset(S)
            if fs in seen_S or 1 in fs:
                continue
            seen_S.add(fs)
            total_subalgs += 1
            for p in [2, 3]:
                # Graded H^1 check degree by degree
                JC = {}
                for d in range(1, 2 * n - 1):
                    pairs = [(i, d - i) for i in range(max(0, d - n + 1), min(d, n - 1) + 1)]
                    p2c = {pr: idx for idx, pr in enumerate(pairs)}
                    sb = ExactBasis(p)
                    for s in fs:
                        if s > d:
                            continue
                        for a in range(n):
                            b = d - s - a
                            if 0 <= b < n:
                                row = {}
                                if a + s < n:
                                    row[p2c[(a + s, b)]] = 1
                                if b + s < n:
                                    c2 = p2c[(a, b + s)]
                                    row[c2] = (row.get(c2, 0) - 1) % p
                                row = {c: v for c, v in row.items() if v}
                                if row:
                                    sb.add(row)
                    free2 = [c for c in range(len(pairs)) if c not in sb.pivots]
                    JC[d] = (pairs, p2c, sb, free2)
                for d in range(3, 2 * n - 1):
                    pairs, p2c, sb2, free2 = JC[d]
                    if not free2:
                        continue
                    triples = [
                        (i, j, d - i - j)
                        for i in range(min(d, n - 1) + 1)
                        for j in range(min(d - i, n - 1) + 1)
                        if d - i - j < n
                    ]
                    t2c = {t: idx for idx, t in enumerate(triples)}
                    sb3 = ExactBasis(p)
                    for e in range(1, d + 1):
                        pe, _, sbe, _ = JC[e]
                        rem = d - e
                        if rem >= n or not sbe.pivots:
                            continue
                        for prow in sbe.pivots.values():
                            nz = [(pe[c], val) for c, val in prow.items()]
                            sb3.add({t2c[(i, j, rem)]: val for (i, j), val in nz})
                            sb3.add({t2c[(rem, i, j)]: val for (i, j), val in nz})
                    sb_d1 = ExactBasis(p)
                    for fc in free2:
                        i, j = pairs[fc]
                        v = {}
                        for t, sgn in [((i, j, 0), 1), ((i, 0, j), -1), ((0, i, j), 1)]:
                            c = t2c[t]
                            v[c] = (v.get(c, 0) + sgn) % p
                        rv = sb3.reduce_all(v)
                        if rv:
                            sb_d1.add(rv)
                    sb_d0 = ExactBasis(p)
                    if d < n:
                        rv = sb2.reduce_all({p2c[(d, 0)]: 1, p2c[(0, d)]: (-1) % p})
                        if rv:
                            sb_d0.add(rv)
                    h1_d = (len(free2) - sb_d1.rank()) - sb_d0.rank()
                    assert h1_d == 0, f"Monogenic H^1 != 0 at n={n}, p={p}, S={fs}, d={d}"
    print(f"  [Monogenic k[x]/(x^n), n=2..10, all {total_subalgs} proper graded subalgebras over F_2, F_3] PASS (H^1 = 0)")


if __name__ == "__main__":
    verify_z_polynomial_identities()
    verify_all_dim12_examples()
    verify_lower_bound_controls()
    print("\nALL CHECKS PASSED (exit code 0).")
