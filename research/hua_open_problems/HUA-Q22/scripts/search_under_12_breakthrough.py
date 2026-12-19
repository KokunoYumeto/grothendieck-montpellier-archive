"""
Aggressive search for non-effective closed equivalence relations (and H^1(A/C, G_a) != 0)
of dimension < 12!

Tests:
1. Weighted 3-variable algebras: k[m, n]/(m,n)^2 tensor k[x]/(x^3) [dim 9]
   and k[m, n]/(m,n)^2 tensor k[x]/(x^4) [dim 12 -> pruned to 10, 11]!
2. Weighted 2-variable algebras: k[x, y]/I with weights (1, 2), (1, 3), (2, 3) of dim <= 11!
3. General UNGRADED finite local Artin algebras of dim 7, 8, 9, 10, 11 (including C of dim 3, 4, 5, 6)!
   Wait: also check NON-H^1 non-effective equivalence relations? First check H^1 for ALL small local algebras!
4. Systematic check of C = k[m, n]/(m, n)^2 (dim 3) with arbitrary extensions of dim 7..11!
"""
import itertools, random, time
from collections import defaultdict
from sparse_amitsur import SparseBasisModP, graded_amitsur_H1_sparse, build_poly_alg_sparse, mon_of

def ungraded_amitsur_H1_sparse(n, mult, C_gens, p):
    """
    Full UNGRADED computation of dim H^1(A/C, G_a) for ANY finite commutative algebra A
    of dimension n with mult[i][j] = dict {k: val mod p} (basis 0 = 1),
    and C_gens = list of dicts {k: val mod p}.
    Returns (dim_H1, cocycles_not_coboundaries) where dim_H1 is exact!
    """
    # Build J_C in A x A (dim n^2)
    sb2 = SparseBasisModP(p)
    for c in C_gens:
        for a in range(n):
            ac = defaultdict(int)
            for ci, cv in c.items():
                for k, mv in mult[a][ci].items():
                    ac[k] = (ac[k] + cv * mv) % p
            for b in range(n):
                bc = defaultdict(int)
                for ci, cv in c.items():
                    for k, mv in mult[b][ci].items():
                        bc[k] = (bc[k] + cv * mv) % p
                row = {}
                for k, v in ac.items():
                    if v:
                        col = k * n + b
                        row[col] = (row.get(col, 0) + v) % p
                for k, v in bc.items():
                    if v:
                        col = a * n + k
                        row[col] = (row.get(col, 0) - v) % p
                row = {col: v for col, v in row.items() if v}
                if row:
                    sb2.add(row)
    free2 = [idx for idx in range(n * n) if idx not in sb2.pivots]
    dim_A2 = len(free2)

    # im(d^0)
    sb_d0 = SparseBasisModP(p)
    for a in range(1, n):
        v = {a * n + 0: 1, 0 * n + a: (-1) % p}
        rv = sb2.reduce_all(v)
        if rv:
            sb_d0.add(rv)
    dim_im_d0 = sb_d0.rank()

    # J3 = p12(J_C) + p23(J_C) in A^{x 3} (dim n^3)
    sb3 = SparseBasisModP(p)
    for prow in sb2.pivots.values():
        nz = [(idx // n, idx % n, val) for idx, val in prow.items()]
        for d in range(n):
            row = {(i * n + j) * n + d: val for i, j, val in nz}
            sb3.add(row)
        for a in range(n):
            row = {(a * n + j) * n + d: val for j, d, val in nz}
            sb3.add(row)

    # Rank of d^1 : free2 -> A^{x 3} / J3
    sb_im_d1 = SparseBasisModP(p)
    for fc in free2:
        i, j = divmod(fc, n)
        v = {}
        c1 = (i * n + j) * n + 0
        c2 = (i * n + 0) * n + j
        c3 = (0 * n + i) * n + j
        v[c1] = (v.get(c1, 0) + 1) % p
        v[c2] = (v.get(c2, 0) - 1) % p
        v[c3] = (v.get(c3, 0) + 1) % p
        rv = sb3.reduce_all(v)
        if rv:
            sb_im_d1.add(rv)
    dim_ker_d1 = dim_A2 - sb_im_d1.rank()
    return dim_ker_d1 - dim_im_d0

# ==========================================================
# TEST 1: k[m, n]/(m,n)^2 tensor k[x]/(x^3) [dim 9] & tensor k[x]/(x^4) [dim 12 -> prune!]
# ==========================================================
print("=== TEST 1: Weighted k[m,n]/(m,n)^2 tensor k[x]/(x^k) ===", flush=True)
# 1a: k=3 (dim 9), weights: m=2, n=1, x=1 (so mx and nx^2 both deg 3!)
# Also test UNGRADED with ALL C containing m, n and 1 or 2 extra elements!
for p in [2, 3, 5]:
    # Build k[m, n, x] / (m^2, mn, n^2, x^3) with weights (2, 1, 1), max_deg=4
    gens9 = [{(2,0,0):1}, {(1,1,0):1}, {(0,2,0):1}, {(0,0,3):1}]
    degs, mult, bmons, to_sp = build_poly_alg_sparse(3, 4, gens9, p, weights=[2,1,1])
    print(f"dim9 (p={p}): dim={len(degs)}, basis={bmons}", flush=True)
    # Test C = <m, n, mx + nx^2>
    C_9 = [to_sp({(1,0,0):1}), to_sp({(0,1,0):1}), to_sp({(1,0,1):1, (0,1,2):1})]
    h1 = graded_amitsur_H1_sparse(degs, mult, C_9, p, max_check_deg=6)
    print(f"  C=<m,n,mx+nx^2>: H1={h1}", flush=True)

# Exhaustive over ALL 1-extra-generator and 2-extra-generator subalgebras C >= <m, n> in dim 9 (p=2, 3)!
print("=== TEST 1b: Exhaustive C >= <m,n> in dim-9 k[m,n]/(m,n)^2 x k[x]/(x^3) (p=2) ===", flush=True)
gens9 = [{(2,0,0):1}, {(1,1,0):1}, {(0,2,0):1}, {(0,0,3):1}]
degs9, mult9, bmons9, _ = build_poly_alg_sparse(3, 4, gens9, 2, weights=[2,1,1])
# Basis of dim 9: 0=1, others are 1..8. Find indices of m=(1,0,0) and n=(0,1,0)
idx_m = bmons9.index((1,0,0))
idx_n = bmons9.index((0,1,0))
rem_idx = [i for i in range(1, 9) if i not in (idx_m, idx_n)] # 6 basis elements: x, x^2, mx, nx, mx^2, nx^2
hits9 = 0
for mask in range(1, 1 << 6):
    g = {rem_idx[b]: 1 for b in range(6) if (mask >> b) & 1}
    h1 = ungraded_amitsur_H1_sparse(9, mult9, [{idx_m:1}, {idx_n:1}, g], 2)
    if h1 > 0:
        print(f"  *** UNGRADED DIM-9 HIT (p=2)! extra gen={[bmons9[i] for i in g]}, H1={h1} ***", flush=True)
        hits9 += 1
        if hits9 >= 5: break
print(f"  dim-9 (p=2, 1 extra gen over <m,n>): hits={hits9}", flush=True)

# 1c: k=4: k[m, n]/(m,n)^2 tensor k[x]/(x^4) (dim 12), weights (2, 1, 1), C = <m, n, mx + nx^2>!
print("\n=== TEST 1c: k[m,n]/(m,n)^2 tensor k[x]/(x^4) (dim 12 -> try shrinking!) ===", flush=True)
gens12_3v = [{(2,0,0):1}, {(1,1,0):1}, {(0,2,0):1}, {(0,0,4):1}]
for p in [2, 3, 5]:
    degs, mult, bmons, to_sp = build_poly_alg_sparse(3, 5, gens12_3v, p, weights=[2,1,1])
    C_3v = [to_sp({(1,0,0):1}), to_sp({(0,1,0):1}), to_sp({(1,0,1):1, (0,1,2):1})]
    h1 = graded_amitsur_H1_sparse(degs, mult, C_3v, p, max_check_deg=7)
    print(f"  3-var dim12 (p={p}) C=<m,n,mx+nx^2>: dim={len(degs)}, H1={h1}", flush=True)
    # Also try C = <m, n, mx + nx^3> with weights (3, 1, 1) or C = <m, n, mx^2 + nx^3>
    degs2, mult2, bmons2, to_sp2 = build_poly_alg_sparse(3, 6, gens12_3v, p, weights=[3,1,1])
    C_3v2 = [to_sp2({(1,0,0):1}), to_sp2({(0,1,0):1}), to_sp2({(1,0,1):1, (0,1,3):1})]
    h1_2 = graded_amitsur_H1_sparse(degs2, mult2, C_3v2, p, max_check_deg=8)
    if h1_2:
        print(f"  3-var dim12 (p={p}) C=<m,n,mx+nx^3>: H1={h1_2}", flush=True)

# ==========================================================
# TEST 2: WAIT A SECOND!! Check k[m, n]/(m,n)^2 tensor k[x]/(x^4) MOD m*x^3 or n*x^3 (DIM 10 or 11!!)
# Wait: in 1c above, if H1 != 0 at dim 12, IMMEDIATELY PRUNE IT!
# Let's check killing EVERY subset of {x^3, mx^2, mx^3, nx^3} in k[m,n]/(m,n)^2 x k[x]/(x^4) with C=<m,n,mx+nx^2>!
# ==========================================================
print("\n=== TEST 2: Pruning 3-var k[m,n]/(m,n)^2 tensor k[x]/(x^4) with C=<m,n,mx+nx^2> ===", flush=True)
cand_kills = [(0,0,3), (1,0,3), (0,1,3), (1,0,2), (0,1,2), (0,0,2)]
for p in [2, 3]:
    best = 99
    for r in range(1, len(cand_kills)+1):
        for ks in itertools.combinations(cand_kills, r):
            rels = gens12_3v + [{m: 1} for m in ks]
            degs, mult, bmons, to_sp = build_poly_alg_sparse(3, 5, rels, p, weights=[2,1,1])
            if len(degs) > best: continue
            C_3v = [to_sp({(1,0,0):1}), to_sp({(0,1,0):1}), to_sp({(1,0,1):1, (0,1,2):1})]
            h1 = graded_amitsur_H1_sparse(degs, mult, C_3v, p, max_check_deg=7)
            if h1:
                if len(degs) <= best:
                    best = len(degs)
                    print(f"  *** 3-var HIT (p={p}) dim={len(degs)} kill={ks} basis={bmons} H1={h1} ***", flush=True)

# ==========================================================
# TEST 3: Weighted 2-variable algebras k[x, y]/I with weights (1, 2) and (2, 3) of dim <= 11!
# ==========================================================
print("\n=== TEST 3: Weighted 2-variable algebras of dim <= 11 (p=2, 3) ===", flush=True)
rng = random.Random(999)
for weights, max_wdeg in [([1, 2], 6), ([1, 2], 7), ([1, 3], 7), ([2, 3], 9)]:
    for p in [2, 3]:
        degs_full, _, bmons_full, _ = build_poly_alg_sparse(2, max_wdeg, [], p, weights=weights)
        # Try random quotients of dim 7..11 + random C!
        hits_w = 0
        for trial in range(500):
            # Kill 2..6 monomials or binomials
            hi_mons = [m for m in bmons_full if m[0]*weights[0] + m[1]*weights[1] >= 3]
            if len(hi_mons) < 2: continue
            rels = []
            for _ in range(rng.randint(2, min(5, len(hi_mons)))):
                m1 = rng.choice(hi_mons)
                if rng.random() < 0.4:
                    same_d = [m for m in hi_mons if m[0]*weights[0]+m[1]*weights[1] == m1[0]*weights[0]+m1[1]*weights[1] and m != m1]
                    if same_d:
                        rels.append({m1: 1, rng.choice(same_d): rng.randint(1, p-1)})
                        continue
                rels.append({m1: 1})
            degs, mult, bmons, to_sp = build_poly_alg_sparse(2, max_wdeg, rels, p, weights=weights)
            if len(degs) > 11 or len(degs) < 7: continue
            by_d = defaultdict(list)
            for m in bmons:
                d = m[0]*weights[0] + m[1]*weights[1]
                if d > 0: by_d[d].append(m)
            pos_degs = [d for d in by_d if by_d[d]]
            if len(pos_degs) < 2: continue
            for _ in range(5):
                c_raw = []
                for _ in range(rng.randint(2, 4)):
                    dc = rng.choice(pos_degs)
                    poly = {m: rng.randint(0, p-1) for m in by_d[dc]}
                    poly = {k: v for k, v in poly.items() if v}
                    if poly: c_raw.append(poly)
                if not c_raw: continue
                h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in c_raw], p, max_check_deg=max_wdeg + 2)
                if h1:
                    print(f"  *** WEIGHTED 2-VAR HIT! weights={weights} p={p} dim={len(degs)} H1={h1} ***", flush=True)
                    print(f"      rels={rels}", flush=True)
                    print(f"      C_raw={c_raw}", flush=True)
                    hits_w += 1
                    break
            if hits_w >= 3: break
        print(f"  weights={weights} max_wdeg={max_wdeg} p={p}: hits={hits_w}", flush=True)

# ==========================================================
# TEST 4: WAIT A SECOND!! What about k[x, y, z] / (relations) where C = <u, v, w> has dim 4 (m_C^2=0)
# and A is a GENERAL 10-dim or 11-dim graded algebra?!
# Specifically, look at our dim-12 tensor product:
#   A = k[m,n]/(m,n)^2 x k[x,y]/(x^2, y^2) has dim = 12.
# What about replacing k[x,y]/(x^2, y^2) [dim 4] by k[x,y]/(x^2, xy, y^2) [dim 3]?!
# WAIT A SECOND!! CHECK k[m,n]/(m,n)^2 x k[x,y]/(x,y)^2 [dim 9]?!
# No, in k[x,y]/(x,y)^2, m^3=0? Wait: m*x has deg 2, m*x*y = 0 -> m^3 = 0 -> H^1 = 0 by our theorem!
# AHA!! What about k[m,n]/(m,n)^2 x R where dim R = 3 and R is NOT m^2=0 -> R = k[x]/(x^3) (TEST 1 above!!)!
# What about A = k[m,n,x,y]/((m,n)^2, ...) with dim A = 10 or 11 where R is NOT a tensor product?!
# Wait: in our dim-12 tensor product, the ONLY deg-3 elements are mxy and nxy!
# And the deg-2 elements are mx, my, nx, ny, xy!
# Wait: why couldn't we drop xy? Because m * (xy) = mxy!
# WHAT IF WE REPLACE (m, n, x, y) BY A RING WHERE mxy AND nxy STILL EXIST, WITH FEWER DEG-1 OR DEG-2 ELEMENTS?!
# Say 3 variables (m, x, y) where n IS NOT IN DEG 1, n = x^2 (deg 2)!!
# CHECK THAT!!
# Variables: m (deg 2), x (deg 1), y (deg 1), so n = x^2 (deg 2)!
# Wait: m^2 = 0, m*x^2 = 0, x^4 = 0, y^2 = 0!
# Monomials of k[m, x, y] / (m^2, m*x^2, x^4, y^2, x^3*y? no keep x^3*y!):
#   1 (0); x, y (1); m, x^2, xy (2); mx, my, x^3, x^2*y (3); mxy, x^3*y (4) -> dim 12.
# Wait: what if we kill x^3? Then nx = x^3 = 0, wait: what if C = <m, x^2, my + x^3>?
# Let's test ALL weighted 3-var (m, x, y) with weights [2, 1, 1] and dim <= 11!
# ==========================================================
print("\n=== TEST 4: Weighted 3-var (m, x, y) weights=[2,1,1] dim <= 11 ===", flush=True)
# Base: m^2 = 0, y^2 = 0, x^4 = 0, m*x^2 = 0 (dim 12: 1; x,y; m,x^2,xy; mx,my,x^3,x^2y; mxy,x^3y)
# Try killing 1, 2, or 3 monomials + testing C = <m, x^2, my + x^3> AND <m, x^2, mx + x^2y>!
base_mxy = [{(2,0,0):1}, {(0,0,2):1}, {(0,4,0):1}, {(1,2,0):1}]
for p in [2, 3, 5]:
    degs, mult, bmons, to_sp = build_poly_alg_sparse(3, 4, base_mxy, p, weights=[2,1,1])
    for cname, c_raw in [
        ("m, x^2, my+x^3", [{(1,0,0):1}, {(0,2,0):1}, {(1,0,1):1, (0,3,0):1}]),
        ("m, x^2, mx+x^2y", [{(1,0,0):1}, {(0,2,0):1}, {(1,1,0):1, (0,2,1):1}]),
        ("m, x^2, mx-x^2y", [{(1,0,0):1}, {(0,2,0):1}, {(1,1,0):1, (0,2,1):p-1}]),
        ("m, x^2, my-x^3", [{(1,0,0):1}, {(0,2,0):1}, {(1,0,1):1, (0,3,0):p-1}]),
    ]:
        h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in c_raw], p, max_check_deg=6)
        if h1:
            print(f"  *** HIT 3-var (m,x,y) p={p} dim={len(degs)} {cname}: H1={h1} ***", flush=True)
            # Try killing each monomial to shrink below 12!
            for km in bmons:
                if km in [(0,0,0), (1,0,0), (0,2,0), (0,1,0), (0,0,1)]: continue
                d2, m2, b2, ts2 = build_poly_alg_sparse(3, 4, base_mxy + [{km: 1}], p, weights=[2,1,1])
                h1_2 = graded_amitsur_H1_sparse(d2, m2, [ts2(c) for c in c_raw], p, max_check_deg=6)
                if h1_2:
                    print(f"      -> SHRUNK to dim={len(d2)} by killing {km}! basis={b2}, H1={h1_2}", flush=True)
