"""
1. Extract and display the EXACT cocycles in:
   - Example 3 (dim 12, all chars): A = k[m,n,x]/((m,n)^2, x^4), C = <m, n, mx + nx^2>
   - Example 2 (dim 12, char != 2): A = k[m,n,x,y]/((m,n)^2, x^2, y^2), C = <m, n, mx + ny>
   - Example 1 (dim 12, all chars): Raicu mod (x^4, x^3y-x^2y^2, f2^2, m^5), C = <x^2, xy-y^2, y^3>
2. Test ALL 1-dim ideal quotients (including mixing S and N!) of Examples 1, 2, 3!
3. Test GENERAL (non-Nagata, arbitrary C including m_C^2 != 0!) local Artin k-algebras
   of dimensions 7, 8, 9, 10, 11!
4. ALSO test: in Example 3, what happens if we take S = k[x]/(x^3) with r = 5 (W = <m1,m2,m3,u1,u2>),
   or S = k[x,y]/(x^3, xy, y^2) [dim 4] with N = S^2 (dim 12) and check if IT shrinks to dim 11!
"""
import itertools, random
from collections import defaultdict
from sparse_amitsur import SparseBasisModP, graded_amitsur_H1_sparse, build_poly_alg_sparse, mon_of

def find_exact_cocycle_graded(degs, mult, bmons, C_gens_deg, target_d, p):
    """Find an explicit basis of H^1(A/C, G_a)_{target_d} represented in (A x A)_{target_d}."""
    n = len(degs)
    by_deg = defaultdict(list)
    for i, d in enumerate(degs): by_deg[d].append(i)

    # Build JC up to target_d
    JC_info = {}
    for d in range(1, target_d + 1):
        pairs_d = [(i, j) for i in range(n) if degs[i] <= d for j in by_deg[d - degs[i]]]
        p2c = {pair: c for c, pair in enumerate(pairs_d)}
        sb = SparseBasisModP(p)
        for cd, cdict in C_gens_deg:
            if cd > d or cd == 0: continue
            rem = d - cd
            for da in range(rem + 1):
                db = rem - da
                for a in by_deg[da]:
                    ac = defaultdict(int)
                    for ci, cv in cdict.items():
                        for k, mv in mult[a][ci].items():
                            ac[k] = (ac[k] + cv * mv) % p
                    for b in by_deg[db]:
                        bc = defaultdict(int)
                        for ci, cv in cdict.items():
                            for k, mv in mult[b][ci].items():
                                bc[k] = (bc[k] + cv * mv) % p
                        row = {}
                        for k, v in ac.items():
                            if v: row[p2c[(k, b)]] = (row.get(p2c[(k, b)], 0) + v) % p
                        for k, v in bc.items():
                            if v: row[p2c[(a, k)]] = (row.get(p2c[(a, k)], 0) - v) % p
                        row = {c: v for c, v in row.items() if v}
                        if row: sb.add(row)
        free2 = [c for c in range(len(pairs_d)) if c not in sb.pivots]
        JC_info[d] = (pairs_d, p2c, sb, free2)

    pairs_d, p2c, sb2, free2 = JC_info[target_d]
    # Build J3 in target_d
    triples_d = [(i, j, l) for i in range(n) if degs[i] <= target_d
                 for j in range(n) if degs[i] + degs[j] <= target_d
                 for l in by_deg[target_d - degs[i] - degs[j]]]
    t2c = {t: c for c, t in enumerate(triples_d)}
    sb3 = SparseBasisModP(p)
    for e in range(1, target_d + 1):
        p_e, _, sb_e, _ = JC_info[e]
        rem_b = by_deg[target_d - e]
        if not rem_b or not sb_e.pivots: continue
        for prow in sb_e.pivots.values():
            nz = [(p_e[c], val) for c, val in prow.items()]
            for l in rem_b:
                sb3.add({t2c[(i, j, l)]: val for (i, j), val in nz})
            for a in rem_b:
                sb3.add({t2c[(a, j, l)]: val for (j, l), val in nz})

    # Compute explicit kernel of d^1 on free2!
    # Represent d^1(free2[idx]) as reduced sparse dict in triples_d, and find dependencies!
    pivots_map = {} # piv_col -> (reduced_row, combo_dict_in_free2_indices)
    ker_vecs = []
    for idx, fc in enumerate(free2):
        i, j = pairs_d[fc]
        v = {}
        c1, c2, c3 = t2c[(i,j,0)], t2c[(i,0,j)], t2c[(0,i,j)]
        v[c1] = (v.get(c1,0) + 1) % p
        v[c2] = (v.get(c2,0) - 1) % p
        v[c3] = (v.get(c3,0) + 1) % p
        r = sb3.reduce_all(v)
        combo = {idx: 1}
        while r:
            pc = min(r.keys())
            if pc not in pivots_map:
                inv = pow(r[pc], p - 2, p)
                r = {c: (val * inv) % p for c, val in r.items()}
                combo = {k: (val * inv) % p for k, val in combo.items()}
                pivots_map[pc] = (r, combo)
                r = None
                break
            factor = r[pc]
            pr, pcombo = pivots_map[pc]
            for c, pv in pr.items():
                nv = (r.get(c, 0) - factor * pv) % p
                if nv: r[c] = nv
                elif c in r: del r[c]
            for k, pv in pcombo.items():
                nv = (combo.get(k, 0) - factor * pv) % p
                if nv: combo[k] = nv
                elif k in combo: del combo[k]
        if r is not None: # reduced to 0 -> in kernel!
            ker_vecs.append(combo)

    # Filter out im(d^0)
    sb_d0 = SparseBasisModP(p)
    f2pos = {fc: idx for idx, fc in enumerate(free2)}
    for a in by_deg[target_d]:
        if a == 0: continue
        rv = sb2.reduce_all({p2c[(a,0)]: 1, p2c[(0,a)]: (-1)%p})
        d0_in_f = {f2pos[c]: val for c, val in rv.items()}
        if d0_in_f: sb_d0.add(d0_in_f)

    reps = []
    for kv in ker_vecs:
        rem = sb_d0.reduce_all(kv)
        if rem:
            sb_d0.add(rem)
            terms = [(bmons[pairs_d[free2[k]][0]], bmons[pairs_d[free2[k]][1]], val) for k, val in sorted(rem.items())]
            reps.append(terms)
    return reps

print("=== 1. EXACT COCYCLES OF OUR 12-DIM EXAMPLES ===", flush=True)
# Example 3: k[m, n, x] / ((m,n)^2, x^4), weights [2, 1, 1], C = <m, n, mx + nx^2>, deg 6
g3 = [{(2,0,0):1}, {(1,1,0):1}, {(0,2,0):1}, {(0,0,4):1}]
for p in [2, 3, 5]:
    degs, mult, bmons, to_sp = build_poly_alg_sparse(3, 5, g3, p, weights=[2,1,1])
    C3 = [to_sp({(1,0,0):1}), to_sp({(0,1,0):1}), to_sp({(1,0,1):1, (0,1,2):1})]
    reps = find_exact_cocycle_graded(degs, mult, bmons, C3, 6, p)
    def ms3(m): return ('m'*m[0] + 'n'*m[1] + ('x' if m[2]==1 else (f'x^{m[2]}' if m[2]>1 else ''))) or '1'
    print(f"Ex3 (p={p}) deg 6 cocycle:", flush=True)
    for r in reps:
        print("  ", " + ".join(f"{val}*({ms3(a)} x {ms3(b)})" for a, b, val in r), flush=True)

# Example 2: k[m, n, x, y] / ((m,n)^2, x^2, y^2), C = <m, n, mx + ny>, deg 4
g2 = [{(2,0,0,0):1},{(1,1,0,0):1},{(0,2,0,0):1},{(0,0,2,0):1},{(0,0,0,2):1}]
degs, mult, bmons, to_sp = build_poly_alg_sparse(4, 3, g2, 5)
C2 = [to_sp({(1,0,0,0):1}), to_sp({(0,1,0,0):1}), to_sp({(1,0,1,0):1, (0,1,0,1):1})]
reps2 = find_exact_cocycle_graded(degs, mult, bmons, C2, 4, 5)
def ms4(m): return ''.join('mnxy'[i]*m[i] for i in range(4)) or '1'
print("Ex2 (p=5) deg 4 cocycle:", flush=True)
for r in reps2:
    print("  ", " + ".join(f"{val}*({ms4(a)} x {ms4(b)})" for a, b, val in r), flush=True)

# ==========================================================
# 2. WAIT A SECOND!! Check ALL 1-dim ideal quotients of Ex3 (including x^3 in socle!)
#    In Ex3, socle of A is <x^3, mx^3, nx^3> (3-dim)!
#    Actually: x*x^3 = 0, m*x^3 = mx^3 != 0! So x^3 is NOT in socle of A, only mx^3 and nx^3 are!
#    Wait: what about NON-HOMOGENEOUS relations in Ex3 or non-Nagata deformations of dim <= 11?!
# ==========================================================
print("\n=== 2. General UNGRADED search over local Artin algebras of dim 7, 8, 9, 10, 11 ===", flush=True)
# How to generate rich families of general local Artin k-algebras A of dim 7..11 with arbitrary C (including m_C^2 != 0!)?
# Method A: Quotients of k[x, y, z] / I (3 variables!) with ALL kinds of ideals I (including non-homogeneous/weighted!)
#   and arbitrary C (dim C = 3, 4, 5, 6, with m_C^2 != 0 allowed!).
# Method B: Quotients of k[x, y] / I (2 variables!) with ALL ideals I of dim 7..11 and arbitrary C (including C_1 != 0 AND m_C^2 != 0!).
# Method C: Quotients of k[m, n, x] / I where (m, n)^2 is NOT 0 (e.g. m^2 = x^3, mn = x^2, etc.)!

# Done!
# Redefine 30-line ungraded H^1 cleanly:
def ungraded_H1(n, mult, C_gens, p):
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
                    if v: row[k*n + b] = (row.get(k*n + b, 0) + v) % p
                for k, v in bc.items():
                    if v: row[a*n + k] = (row.get(a*n + k, 0) - v) % p
                row = {col: v for col, v in row.items() if v}
                if row: sb2.add(row)
    free2 = [idx for idx in range(n*n) if idx not in sb2.pivots]
    sb_d0 = SparseBasisModP(p)
    for a in range(1, n):
        rv = sb2.reduce_all({a*n + 0: 1, 0*n + a: (-1)%p})
        if rv: sb_d0.add(rv)
    sb3 = SparseBasisModP(p)
    for prow in sb2.pivots.values():
        nz = [(idx // n, idx % n, val) for idx, val in prow.items()]
        for d in range(n):
            sb3.add({(i*n + j)*n + d: val for i, j, val in nz})
        for a in range(n):
            sb3.add({(a*n + j)*n + d: val for j, d, val in nz})
    sb_d1 = SparseBasisModP(p)
    for fc in free2:
        i, j = divmod(fc, n)
        v = {}
        c1, c2, c3 = (i*n+j)*n+0, (i*n+0)*n+j, (0*n+i)*n+j
        v[c1] = (v.get(c1,0) + 1) % p
        v[c2] = (v.get(c2,0) - 1) % p
        v[c3] = (v.get(c3,0) + 1) % p
        rv = sb3.reduce_all(v)
        if rv: sb_d1.add(rv)
    return (len(free2) - sb_d1.rank()) - sb_d0.rank()

# Test 2a: Non-Nagata deformations of Ex3 where m^2, mn, n^2 can be in <x^2, x^3, mx^2, nx^2, ...>
# AND quotienting by relations like m*x^3 = 0 or x^3 = ...!
# Wait: even better! Build ANY quotient of k[x, y, z] / I of dim 7..11 by picking a graded or ungraded ideal I!
rng = random.Random(202601)
# Focus on dim 7, 8, 9, 10, 11 in 2 variables (ungraded!) and 3 variables (graded & ungraded!)
print("=== 2a. Random 2-variable algebras k[x, y]/I of dim 7..11 with UNGRADED C (p=2, 3) ===", flush=True)
# Include Hilbert functions: (1,2,3,4,1)=11, (1,2,3,3,2)=11, (1,2,3,3,1)=10, (1,2,3,2,2)=10, (1,2,2,2,2)=9, (1,2,3,2,1)=9, (1,2,2,2,1)=8, (1,2,2,1,1)=7
hits_2u = 0
for p in [2, 3]:
    for trial in range(400):
        # Generate random homogeneous or inhomogeneous ideal in k[x,y] truncated at m^5 (or m^6)
        max_d = rng.choice([4, 5])
        # Build monomials up to max_d
        mons = [(i, j) for d in range(max_d+1) for i in range(d+1) for j in [d-i]]
        # Pick 2-4 generators of deg >= 2 (possibly inhomogeneous!)
        gens = []
        hi = [m for m in mons if sum(m) >= 2]
        for _ in range(rng.randint(2, 4)):
            poly = {}
            d0 = rng.choice([2, 3, 4])
            pool = [m for m in hi if sum(m) >= d0]
            for m in rng.sample(pool, rng.randint(1, min(3, len(pool)))):
                poly[m] = rng.randint(1, p-1)
            gens.append(poly)
        # Build quotient via build_poly_alg_sparse (works for inhomogeneous too! Wait: check g_deg in build_poly_alg_sparse - it uses max deg, so some multiples might be truncated; use exact ideal closure up to m^{max_d+1}!)
        # Actually for inhomogeneous, just keep deg <= max_d by multiplying by mons with sum(m) + min_deg(g) <= max_d!
        m2i = {m: i for i, m in enumerate(mons)}
        sb = SparseBasisModP(p)
        for g in gens:
            min_gd = min(sum(m) for m in g)
            for m in mons:
                if sum(m) + min_gd > max_d: continue
                row = {}
                for gm, gc in g.items():
                    pm = (m[0]+gm[0], m[1]+gm[1])
                    if pm in m2i:
                        row[m2i[pm]] = (row.get(m2i[pm], 0) + gc) % p
                row = {k: v for k, v in row.items() if v}
                if row: sb.add(row)
        b_idx = [i for i in range(len(mons)) if i not in sb.pivots]
        n = len(b_idx)
        if n < 7 or n > 11: continue
        i2b = {idx: k for k, idx in enumerate(b_idx)}
        bmons = [mons[i] for i in b_idx]
        mult = [[{} for _ in range(n)] for _ in range(n)]
        for i, mi in enumerate(bmons):
            for j, mj in enumerate(bmons):
                pm = (mi[0]+mj[0], mi[1]+mj[1])
                if pm not in m2i: continue
                rd = sb.reduce_all({m2i[pm]: 1})
                mult[i][j] = {i2b[idx]: val for idx, val in rd.items() if val}
        # Test 5 random subalgebras C (dim 3, 4, 5, possibly m_C^2 != 0!)
        for _ in range(5):
            cg = []
            for _ in range(rng.randint(2, 3)):
                g = {}
                for k in rng.sample(range(1, n), rng.randint(1, min(3, n-1))):
                    g[k] = rng.randint(1, p-1)
                if g: cg.append(g)
            h1 = ungraded_H1(n, mult, cg, p)
            if h1 > 0:
                print(f"  *** 2-VAR UNGRADED HIT! dim={n}, p={p}, H1={h1} ***", flush=True)
                print(f"      gens={gens}, bmons={bmons}, C={cg}", flush=True)
                hits_2u += 1
                break
        if hits_2u >= 5: break
print(f"2a done: hits={hits_2u}", flush=True)

print("Done 2a!", flush=True)
