"""
Test 1: Does S = k[x]/(x^3) ALWAYS have H^2(K^.) = 0 (even for larger r, e.g., N = S^2, S^3, S^4, r = 3,4,5,6)?
Test 2: What about étale/non-local S = k^3 (dim 3), k^4 (dim 4), k^2 x k[x]/(x^2) (dim 4)?
Test 3: What about local S of dim 4: ALL isomorphism types of local Artin algebras of dim 4!
        (There are ONLY FOUR local Artin algebras of dim 4 over an algebraically closed field (and 5 over F_p):
         (a) k[x]/(x^4)
         (b) k[x,y]/(x^2, y^2) [and k[x,y]/(x^2 - y^2, xy) over F_p / k[x,y]/(x^2 + y^2, xy)]
         (c) k[x,y]/(x^3, xy, y^2)
         (d) k[x,y,z]/(x,y,z)^2)
        Test ALL FOUR with N = S^2 (dim 12) AND quotients of S^2 (dim 8..11) AND with r = 3, 4, 5!
Test 4: Search 3-var and 4-var NON-MONOMIAL graded algebras of dim 7..11 with ARBITRARY C (including m_C^2 != 0)!
Test 5: Search ALL finite local Artin algebras of dim 7, 8, 9, 10, 11 built by small extensions C -> A
        starting from non-Gorenstein C of dim 3, 4, 5 (including C = k[u,v]/(u^3, uv, v^2) [dim 4, m_C^2 != 0]!)!
"""
import itertools, random
from collections import defaultdict
from sparse_amitsur import SparseBasisModP, graded_amitsur_H1_sparse, build_poly_alg_sparse, mon_of

def fast_H1_from_K(r, s, K_basis, p):
    sbK = SparseBasisModP(p)
    for kv in K_basis: sbK.add(kv)
    dim_K = sbK.rank()
    sb2 = SparseBasisModP(p)
    for kv in sbK.pivots.values():
        nz = [(idx // s, idx % s, val) for idx, val in kv.items()]
        for b in range(s):
            sb2.add({(w * s + a) * s + b: val for w, a, val in nz})
            sb2.add({(w * s + b) * s + a: val for w, a, val in nz})
    free2 = [idx for idx in range(r * s * s) if idx not in sb2.pivots]
    sb_d0 = SparseBasisModP(p)
    for w in range(r):
        for a in range(1, s):
            rv = sb2.reduce_all({(w*s+a)*s+0: 1, (w*s+0)*s+a: (-1)%p})
            if rv: sb_d0.add(rv)
    sb3 = SparseBasisModP(p)
    for kv in sbK.pivots.values():
        nz = [(idx // s, idx % s, val) for idx, val in kv.items()]
        for b in range(s):
            for c in range(s):
                sb3.add({((w*s+a)*s+b)*s+c: val for w, a, val in nz})
                sb3.add({((w*s+b)*s+a)*s+c: val for w, a, val in nz})
                sb3.add({((w*s+b)*s+c)*s+a: val for w, a, val in nz})
    sb_d1 = SparseBasisModP(p)
    for fc in free2:
        w, rem = divmod(fc, s*s)
        a, b = divmod(rem, s)
        v = {}
        c1, c2, c3 = ((w*s+a)*s+b)*s+0, ((w*s+a)*s+0)*s+b, ((w*s+0)*s+a)*s+b
        v[c1] = (v.get(c1,0)+1)%p; v[c2] = (v.get(c2,0)-1)%p; v[c3] = (v.get(c3,0)+1)%p
        rv = sb3.reduce_all(v)
        if rv: sb_d1.add(rv)
    return (len(free2) - sb_d1.rank()) - sb_d0.rank(), dim_K

def S_sub_closure(r, s, mult_S, gens, p):
    sb = SparseBasisModP(p)
    for g in gens:
        for t in range(s):
            row = {}
            for idx, val in g.items():
                w, a = divmod(idx, s)
                for b, mv in mult_S[t][a].items():
                    col = w * s + b
                    row[col] = (row.get(col, 0) + val * mv) % p
            row = {c: v for c, v in row.items() if v}
            if row: sb.add(row)
    return list(sb.pivots.values())

def K_avoids_W1(r, s, K_basis, p):
    sb = SparseBasisModP(p)
    for kv in K_basis: sb.add(kv)
    rk0 = sb.rank()
    for w in range(r): sb.add({w*s+0: 1})
    return sb.rank() == rk0 + r

# Multiplication tables for S
def mult_k_power(s):
    # k^s with basis 0 = (1,...,1), i = e_i for i=1..s-1 (e_i^2 = e_i, e_i e_j = 0)
    m = [[{} for _ in range(s)] for _ in range(s)]
    for i in range(s): m[0][i] = {i:1}; m[i][0] = {i:1}
    for i in range(1, s): m[i][i] = {i:1}
    return m

def mult_monogenic(s):
    return [[{i+j: 1} if i+j < s else {} for j in range(s)] for i in range(s)]

def mult_x3_xy_y2():
    m = [[{} for _ in range(4)] for _ in range(4)]
    for i in range(4): m[0][i] = {i:1}; m[i][0] = {i:1}
    m[1][1] = {2:1}
    return m

def mult_k2_x2():
    # k x k x k[x]/(x^2): 0=1, 1=e1, 2=e2, 3=x (e1^2=e1, e2^2=e2, e1*e2=0, x^2=0, e1*x=0, e2*x=0)
    m = [[{} for _ in range(4)] for _ in range(4)]
    for i in range(4): m[0][i] = {i:1}; m[i][0] = {i:1}
    m[1][1] = {1:1}; m[2][2] = {2:1}
    return m

rng = random.Random(314159)

# ====== TEST 1 & 2: Etale k^3, k^4, k^2 x k[x]/(x^2), and k[x]/(x^3) with larger r ======
print("=== TEST 1 & 2: Etale S (k^3, k^4, k^2 x k[x]/(x^2)) & S=k[x]/(x^3) & S=k[x,y]/(x^3,xy,y^2) ===", flush=True)
for name, s, mS, r_list in [
    ("k^3 [etale]", 3, mult_k_power(3), [2, 3, 4]),
    ("k^4 [etale]", 4, mult_k_power(4), [2, 3]),
    ("k^2 x k[x]/(x^2)", 4, mult_k2_x2(), [2, 3]),
    ("k[x]/(x^3)", 3, mult_monogenic(3), [4, 5]),
    ("k[x,y]/(x^3,xy,y^2)", 4, mult_x3_xy_y2(), [3, 4]),
]:
    for r in r_list:
        hits = 0
        for p in [2, 3]:
            for trial in range(500):
                # Generate K with 1..3 generators of form e_w*1 - sum ... plus optional extra rels
                gens = []
                n_rel = rng.randint(1, min(3, r - 1))
                for gi in range(n_rel):
                    g = { (r - 1 - gi) * s + 0: 1 }
                    for w in range(r - n_rel):
                        for a in range(1, s):
                            if rng.random() < 0.45:
                                g[w * s + a] = rng.randint(1, p - 1)
                    if len(g) > 1: gens.append(g)
                if not gens: continue
                if rng.random() < 0.4:
                    # add an extra random relation
                    g2 = {}
                    for idx in rng.sample(range((r - n_rel)*s), rng.randint(1, min(3, (r - n_rel)*s))):
                        g2[idx] = rng.randint(1, p - 1)
                    if g2: gens.append(g2)
                K = S_sub_closure(r, s, mS, gens, p)
                if not K_avoids_W1(r, s, K, p): continue
                dim_A = (r + 1)*s - len(K)
                h1, dK = fast_H1_from_K(r, s, K, p)
                if h1 > 0:
                    print(f"  *** HIT {name} (s={s}, r={r}, p={p}): dim_K={dK}, DIM_A={dim_A}, H1={h1} ***", flush=True)
                    print(f"      gens={gens}", flush=True)
                    hits += 1
                    if hits >= 3: break
            if hits >= 3: break
        if hits == 0:
            print(f"  {name} (s={s}, r={r}): 0 hits", flush=True)

# ====== TEST 3: Non-monomial 3-var and 4-var graded algebras of dim 7..11 with ARBITRARY C (m_C^2 != 0!) ======
print("\n=== TEST 3: Non-monomial 3-var graded algebras of dim 7..11 (m^4=0 and m^5=0), arbitrary C ===", flush=True)
for max_d, p in [(3, 2), (3, 3), (4, 2), (4, 3)]:
    # Generate all mons in 3 vars up to max_d
    mons_by_d = defaultdict(list)
    for d in range(max_d + 1):
        for c in itertools.combinations_with_replacement(range(3), d):
            mons_by_d[d].append(mon_of(c, 3))
    hits3 = 0
    for trial in range(500):
        # Kill enough forms in deg 2, 3 (and 4) to get dim 7..11!
        igens = []
        # Pick 1..4 quadrics (sparse linear combinations!)
        n_q = rng.randint(2, 4)
        for _ in range(n_q):
            poly = {m: rng.randint(1, p-1) for m in rng.sample(mons_by_d[2], rng.randint(1, 3))}
            igens.append(poly)
        # Pick 1..4 cubics
        for _ in range(rng.randint(0, 4)):
            poly = {m: rng.randint(1, p-1) for m in rng.sample(mons_by_d[3], rng.randint(1, 3))}
            igens.append(poly)
        if max_d == 4:
            for _ in range(rng.randint(0, 4)):
                poly = {m: rng.randint(1, p-1) for m in rng.sample(mons_by_d[4], rng.randint(1, 3))}
                igens.append(poly)
        degs, mult, bmons, to_sp = build_poly_alg_sparse(3, max_d, igens, p)
        if len(degs) < 7 or len(degs) > 11 or degs.count(3) == 0:
            continue
        by_d = defaultdict(list)
        for m in bmons: by_d[sum(m)].append(m)
        pos_degs = [d for d in range(1, max_d+1) if by_d[d]]
        for _ in range(6):
            c_raw = []
            # Allow deg 1 gens (0, 1, or 2) AND deg 2, 3 gens!
            for dc in pos_degs:
                k_g = rng.randint(0, min(2, len(by_d[dc])))
                for _ in range(k_g):
                    poly = {m: rng.randint(0, p-1) for m in by_d[dc]}
                    poly = {k: v for k, v in poly.items() if v}
                    if poly: c_raw.append(poly)
            if len(c_raw) < 2: continue
            h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in c_raw], p, max_check_deg=max_d + 2, min_check_deg=3)
            if h1:
                print(f"  *** 3-VAR HIT! dim={len(degs)} (degs={[degs.count(d) for d in range(max_d+1)]}) p={p} H1={h1} ***", flush=True)
                print(f"      igens={igens}", flush=True)
                print(f"      C_raw={c_raw}", flush=True)
                hits3 += 1
                break
        if hits3 >= 5: break
    print(f"  3-var max_d={max_d} p={p}: hits={hits3}", flush=True)

# ====== TEST 4: 4-variable graded algebras with m^4 = 0, dim 8..11, NON-MONOMIAL ideals! ======
print("\n=== TEST 4: Non-monomial 4-var graded algebras of dim 8..11 (m^4=0) ===", flush=True)
mons4_2 = [mon_of(c, 4) for c in itertools.combinations_with_replacement(range(4), 2)]
mons4_3 = [mon_of(c, 4) for c in itertools.combinations_with_replacement(range(4), 3)]
for p in [2, 3]:
    hits4 = 0
    for trial in range(500):
        # Target Hilbert (1, 4, 3..5, 1..2) summing to 9..11!
        igens = []
        # Kill 5..7 quadrics (mix of monomials and binomials)
        for _ in range(rng.randint(5, 7)):
            poly = {m: rng.randint(1, p-1) for m in rng.sample(mons4_2, rng.randint(1, 2))}
            igens.append(poly)
        # Kill several cubics
        for _ in range(rng.randint(2, 6)):
            poly = {m: rng.randint(1, p-1) for m in rng.sample(mons4_3, rng.randint(1, 2))}
            igens.append(poly)
        degs, mult, bmons, to_sp = build_poly_alg_sparse(4, 3, igens, p)
        if len(degs) < 8 or len(degs) > 11 or degs.count(3) == 0:
            continue
        by_d = defaultdict(list)
        for m in bmons: by_d[sum(m)].append(m)
        for _ in range(6):
            c_raw = []
            # 1 or 2 deg-1 gens, 1 or 2 deg-2 gens
            for _ in range(rng.randint(1, 2)):
                poly = {m: rng.randint(0, p-1) for m in by_d[1]}
                poly = {k: v for k, v in poly.items() if v}
                if poly: c_raw.append(poly)
            for _ in range(rng.randint(1, 2)):
                poly = {m: rng.randint(0, p-1) for m in by_d[2]}
                poly = {k: v for k, v in poly.items() if v}
                if poly: c_raw.append(poly)
            if len(c_raw) < 2: continue
            h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in c_raw], p, max_check_deg=4, min_check_deg=3)
            if h1:
                print(f"  *** 4-VAR HIT! dim={len(degs)} (degs={[degs.count(d) for d in range(4)]}) p={p} H1={h1} ***", flush=True)
                print(f"      igens={igens}", flush=True)
                print(f"      C_raw={c_raw}", flush=True)
                hits4 += 1
                break
        if hits4 >= 5: break
    print(f"  4-var p={p}: hits={hits4}", flush=True)
