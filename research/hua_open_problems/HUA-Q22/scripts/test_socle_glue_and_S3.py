"""
Targeted exact search for dim A <= 11 in Nagata idealizations A = S (+) N:
1. Quotient our working 12-dim Example 3 (S=k[x]/(x^4), N=mS+nS, W=<m,n,mx+nx^2>)
   by EVERY 1-dim, 2-dim, 3-dim S-submodule K' <= mS + nS (especially in socle <mx^3, nx^3>
   and <mx^2, nx^2, mx^3, nx^3>)!
2. Quotient our working 12-dim Example 2 (S=k[x,y]/(x^2,y^2), N=mS+nS, W=<m,n,mx+ny>)
   by EVERY 1-dim, 2-dim, 3-dim S-submodule K' <= mS + nS!
3. Exhaustive / targeted search over S = k[x]/(x^3) [dim 3] with N = (S^2 or S^3)/K'
   and dim A <= 11 (e.g. N of dim 5, 6, 7, 8 -> dim A = 8, 9, 10, 11)!
4. Test S = k[x,y]/(x^3, xy, y^2) [dim 4] and S = k[x,y]/(x^2, xy, y^2) [dim 3]!
5. Inspect the EXACT cocycle in Example 3 (dim 12) and Example 2 (dim 12) so we SEE why!
"""
import itertools, random
from sparse_amitsur import SparseBasisModP

# Import ONLY the functions cleanly? No, rewrite the 40-line fast_H1_from_K cleanly so no top-level runs!
def fast_H1_from_K(r, s, K_basis, p):
    sbK = SparseBasisModP(p)
    for kv in K_basis:
        sbK.add(kv)
    dim_K = sbK.rank()

    sb2 = SparseBasisModP(p)
    for kv in sbK.pivots.values():
        nz = [(idx // s, idx % s, val) for idx, val in kv.items()]
        for b in range(s):
            sb2.add({(w * s + a) * s + b: val for w, a, val in nz})
            sb2.add({(w * s + b) * s + a: val for w, a, val in nz})
    free2 = [idx for idx in range(r * s * s) if idx not in sb2.pivots]
    dim_Q1 = len(free2)

    sb_d0 = SparseBasisModP(p)
    for w in range(r):
        for a in range(1, s):
            v = {(w * s + a) * s + 0: 1, (w * s + 0) * s + a: (-1) % p}
            rv = sb2.reduce_all(v)
            if rv:
                sb_d0.add(rv)
    dim_im_d0 = sb_d0.rank()

    sb3 = SparseBasisModP(p)
    for kv in sbK.pivots.values():
        nz = [(idx // s, idx % s, val) for idx, val in kv.items()]
        for b in range(s):
            for c in range(s):
                sb3.add({((w * s + a) * s + b) * s + c: val for w, a, val in nz})
                sb3.add({((w * s + b) * s + a) * s + c: val for w, a, val in nz})
                sb3.add({((w * s + b) * s + c) * s + a: val for w, a, val in nz})

    sb_d1 = SparseBasisModP(p)
    for fc in free2:
        w, rem = divmod(fc, s * s)
        a, b = divmod(rem, s)
        v = {}
        c1 = ((w * s + a) * s + b) * s + 0
        c2 = ((w * s + a) * s + 0) * s + b
        c3 = ((w * s + 0) * s + a) * s + b
        v[c1] = (v.get(c1, 0) + 1) % p
        v[c2] = (v.get(c2, 0) - 1) % p
        v[c3] = (v.get(c3, 0) + 1) % p
        rv = sb3.reduce_all(v)
        if rv:
            sb_d1.add(rv)
    dim_ker_d1 = dim_Q1 - sb_d1.rank()
    return dim_ker_d1 - dim_im_d0, dim_K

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
            if row:
                sb.add(row)
    return list(sb.pivots.values())

def K_avoids_W1(r, s, K_basis, p):
    sb = SparseBasisModP(p)
    for kv in K_basis: sb.add(kv)
    rk0 = sb.rank()
    for w in range(r): sb.add({w * s + 0: 1})
    return sb.rank() == rk0 + r

def mult_monogenic(s):
    return [[{i+j: 1} if i+j < s else {} for j in range(s)] for i in range(s)]

def mult_bidual():
    m = [[{} for _ in range(4)] for _ in range(4)]
    for i in range(4): m[0][i] = {i:1}; m[i][0] = {i:1}
    m[1][2] = {3:1}; m[2][1] = {3:1}
    return m

def mult_x3_xy_y2():
    # k[x,y]/(x^3, xy, y^2): 0=1, 1=x, 2=x^2, 3=y
    m = [[{} for _ in range(4)] for _ in range(4)]
    for i in range(4): m[0][i] = {i:1}; m[i][0] = {i:1}
    m[1][1] = {2:1}
    return m

# ==========================================================
# 1. Quotient Example 3 (S = k[x]/(x^4), W = <m, n, u = mx + nx^2>) by EVERY 1-dim / 2-dim submodule K' <= mS + nS!
# ==========================================================
print("=== 1. Quotients of Example 3 (S=k[x]/(x^4), W=<m,n,mx+nx^2>) ===", flush=True)
mS4 = mult_monogenic(4)
for p in [2, 3, 5]:
    r1 = {2*4 + 0: 1, 0*4 + 1: (-1)%p, 1*4 + 2: (-1)%p}
    # 1a: Kill a*mx^3 + b*nx^3 (1-dim socle submodule -> dim A = 11!)
    for a in range(p):
        for b in range(p):
            if (a, b) == (0, 0): continue
            if a == 0 and b != 1: continue
            if a != 0 and a != 1: continue
            r2 = {}
            if a: r2[0*4 + 3] = a
            if b: r2[1*4 + 3] = b
            K = S_sub_closure(3, 4, mS4, [r1, r2], p)
            h1, dK = fast_H1_from_K(3, 4, K, p)
            if h1 > 0:
                print(f"  *** DIM 11 BREAKTHROUGH in Ex3! p={p}, kill ({a}*mx^3 + {b}*nx^3): dim_A={16-dK}, H1={h1} ***", flush=True)
    # 1b: Kill a*mx^2 + b*nx^2 + c*mx^3 + d*nx^3 (dim 2 or 1 submodule -> dim A = 10 or 11!)
    for a, b, c, d in itertools.product(range(p), repeat=4):
        if (a, b, c, d) == (0, 0, 0, 0): continue
        if next(x for x in (a,b,c,d) if x) != 1: continue
        r2 = {}
        if a: r2[0*4 + 2] = a
        if b: r2[1*4 + 2] = b
        if c: r2[0*4 + 3] = c
        if d: r2[1*4 + 3] = d
        K = S_sub_closure(3, 4, mS4, [r1, r2], p)
        if not K_avoids_W1(3, 4, K, p): continue
        h1, dK = fast_H1_from_K(3, 4, K, p)
        if h1 > 0:
            print(f"  *** BREAKTHROUGH in Ex3! p={p}, rel=({a},{b},{c},{d}): dim_K={dK}, dim_A={16-dK}, H1={h1} ***", flush=True)

# ==========================================================
# 2. Quotient Example 2 (S = k[x,y]/(x^2,y^2), W = <m, n, u = mx + ny>) by EVERY socle/deg2 submodule!
# ==========================================================
print("\n=== 2. Quotients of Example 2 (S=k[x,y]/(x^2,y^2), W=<m,n,mx+ny>) ===", flush=True)
mSb = mult_bidual()
for p in [2, 3, 5]:
    r1 = {2*4 + 0: 1, 0*4 + 1: (-1)%p, 1*4 + 2: (-1)%p}
    # 2a: Socle <mxy, nxy> -> dim A = 11!
    for a in range(p):
        for b in range(p):
            if (a, b) == (0, 0): continue
            if next(x for x in (a,b) if x) != 1: continue
            r2 = {}
            if a: r2[0*4 + 3] = a
            if b: r2[1*4 + 3] = b
            K = S_sub_closure(3, 4, mSb, [r1, r2], p)
            h1, dK = fast_H1_from_K(3, 4, K, p)
            if h1 > 0:
                print(f"  *** DIM 11 BREAKTHROUGH in Ex2! p={p}, kill ({a}*mxy + {b}*nxy): dim_A={16-dK}, H1={h1} ***", flush=True)

# ==========================================================
# 3. WAIT A SECOND! What about S = k[x,y]/(x^2, y^2) with W = <m, n, u1, u2> (r=4 -> dim C=5)
#    and N = (mS + nS)/K' of dim 5, 6, 7 (so dim A = 9, 10, 11)?!
# ==========================================================
print("\n=== 3. Testing S=k[x]/(x^4) and S=k[x,y]/(x^2,y^2) with 1-dim socle glue + DIFFERENT u = m*a + n*b ===", flush=True)
for s_name, mS in [("k[x]/(x^4)", mS4), ("k[x,y]/(x^2,y^2)", mSb), ("k[x,y]/(x^3,xy,y^2)", mult_x3_xy_y2())]:
    p = 3
    hits = 0
    # Try ALL u = m*(c1*s1 + c2*s2 + c3*s3) + n*(d1*s1 + d2*s2 + d3*s3) with 1-dim socle kill!
    rng = random.Random(101)
    for trial in range(800):
        # random r1 = e3*1 - e1*a - e2*b
        r1 = {2*4 + 0: 1}
        for idx in [1,2,3,5,6,7]:
            if rng.random() < 0.4:
                r1[idx] = rng.randint(1, p-1)
        if len(r1) == 1: continue
        # random socle kill (or deg-2 kill)
        r2 = {}
        if s_name == "k[x,y]/(x^3,xy,y^2)":
            soc = [2, 3, 6, 7] # x^2, y in socle!
        else:
            soc = [3, 7]
        for idx in soc:
            if rng.random() < 0.6:
                r2[idx] = rng.randint(1, p-1)
        if not r2: continue
        K = S_sub_closure(3, 4, mS, [r1, r2], p)
        if not K_avoids_W1(3, 4, K, p): continue
        dim_A = 16 - len(K)
        if dim_A >= 12: continue
        h1, dK = fast_H1_from_K(3, 4, K, p)
        if h1 > 0:
            print(f"  *** BREAKTHROUGH! S={s_name}, dim_A={dim_A}, dim_K={dK}, H1={h1} ***", flush=True)
            print(f"      r1={r1}, r2={r2}", flush=True)
            hits += 1
            if hits >= 5: break
    print(f"  {s_name}: hits={hits}", flush=True)

# ==========================================================
# 4. S = k[x]/(x^3) [dim 3!!] with N = (S^3) / K' (dim N <= 8 -> dim A <= 11!)
#    Wait: for S = k[x]/(x^3) and N = S^2 (dim 6), dim A = 9!
#    Let's test N = S^2 (dim 6 -> dim A = 9!) with ALL W = <m, n, u1, ...> (r=3, 4)!
#    AND N = S^3 (dim 9 -> dim A = 12!) and quotients of S^3 (dim 7, 8 -> dim A = 10, 11)!
# ==========================================================
print("\n=== 4. Testing S = k[x]/(x^3) [dim 3] with N = S^2 (dim A=9) and N = S^3/K' (dim A=10,11,12) ===", flush=True)
mS3 = mult_monogenic(3)
for p in [2, 3]:
    # 4a: N = S^2 (dim A = 9!), r = 3 (W = <m, n, u>), ALL u in m*(x,x^2) + n*(x,x^2)!
    hits_s3_9 = 0
    for c1, c2, d1, d2 in itertools.product(range(p), repeat=4):
        if (c1,c2,d1,d2) == (0,0,0,0): continue
        r1 = {2*3 + 0: 1}
        if c1: r1[0*3 + 1] = c1
        if c2: r1[0*3 + 2] = c2
        if d1: r1[1*3 + 1] = d1
        if d2: r1[1*3 + 2] = d2
        K = S_sub_closure(3, 3, mS3, [r1], p)
        h1, dK = fast_H1_from_K(3, 3, K, p)
        if h1 > 0:
            print(f"  *** DIM 9 HIT (S=k[x]/(x^3), N=S^2, r=3, p={p})! u=({c1},{c2},{d1},{d2}), H1={h1} ***", flush=True)
            hits_s3_9 += 1
    print(f"  S=k[x]/(x^3), N=S^2, r=3 (dim 9, p={p}): hits={hits_s3_9}", flush=True)

    # 4b: N = S^2 (dim A = 9!), r = 4 (W = <m, n, u1, u2>)!
    hits_s3_9_r4 = 0
    # 4-dim space m*(x,x^2) + n*(x,x^2); all 2-dim subspaces!
    vecs4 = [v for v in itertools.product(range(p), repeat=4) if any(v)]
    rng = random.Random(55)
    for trial in range(500):
        v1, v2 = rng.sample(vecs4, 2)
        r1 = {2*3 + 0: 1}
        r2 = {3*3 + 0: 1}
        for i, idx in enumerate([1,2,4,5]):
            if v1[i]: r1[idx] = v1[i]
            if v2[i]: r2[idx] = v2[i]
        K = S_sub_closure(4, 3, mS3, [r1, r2], p)
        if not K_avoids_W1(4, 3, K, p): continue
        h1, dK = fast_H1_from_K(4, 3, K, p)
        if h1 > 0:
            print(f"  *** DIM 9 HIT (S=k[x]/(x^3), N=S^2, r=4, p={p})! v1={v1}, v2={v2}, H1={h1} ***", flush=True)
            hits_s3_9_r4 += 1
            break
    print(f"  S=k[x]/(x^3), N=S^2, r=4 (dim 9, p={p}): hits={hits_s3_9_r4}", flush=True)

    # 4c: N = S^3 (dim A = 12!) and quotients of S^3 (dim A = 10, 11) with r = 4 (W = <m1, m2, m3, u>) or r = 5!
    hits_s3_12 = 0
    for trial in range(600):
        # W = <e0, e1, e2, e3> with e3 = e0*a0 + e1*a1 + e2*a2 (plus optionally e4 = ...)
        r1 = {3*3 + 0: 1}
        for w in range(3):
            for a in [1, 2]:
                if rng.random() < 0.45:
                    r1[w*3 + a] = rng.randint(1, p-1)
        if len(r1) == 1: continue
        gens = [r1]
        if trial % 2 == 0:
            # Also add a 1-dim socle kill in <e0*x^2, e1*x^2, e2*x^2> -> dim A = 11!
            rsoc = {}
            for w in range(3):
                if rng.random() < 0.6:
                    rsoc[w*3 + 2] = rng.randint(1, p-1)
            if rsoc: gens.append(rsoc)
        K = S_sub_closure(4, 3, mS3, gens, p)
        if not K_avoids_W1(4, 3, K, p): continue
        h1, dK = fast_H1_from_K(4, 3, K, p)
        if h1 > 0:
            print(f"  *** HIT S=k[x]/(x^3), N=S^3/K', dim_A={15-dK}, p={p}, H1={h1}, gens={gens} ***", flush=True)
            hits_s3_12 += 1
            if hits_s3_12 >= 5: break
    print(f"  S=k[x]/(x^3), N=S^3/K' (p={p}): hits={hits_s3_12}", flush=True)
