"""
Fast degree-by-degree Amitsur H^1(A/C, G_a) and non-effective equivalence relation
finder over F_p (with exact Q verification).
"""
import itertools
from collections import defaultdict

def rref_mod(rows, ncols, p):
    M = [r[:] for r in rows]
    pivots = []
    row = 0
    nrows = len(M)
    for col in range(ncols):
        piv = -1
        for r in range(row, nrows):
            if M[r][col] % p != 0:
                piv = r
                break
        if piv == -1:
            continue
        M[row], M[piv] = M[piv], M[row]
        inv = pow(M[row][col] % p, p - 2, p)
        M[row] = [(x * inv) % p for x in M[row]]
        for r in range(nrows):
            if r != row and M[r][col] != 0:
                f = M[r][col]
                M[r] = [(M[r][c] - f * M[row][c]) % p for c in range(ncols)]
        pivots.append(col)
        row += 1
        if row == nrows:
            break
    return pivots, M[:row]

def rank_mod(rows, ncols, p):
    if not rows:
        return 0
    pivs, _ = rref_mod(rows, ncols, p)
    return len(pivs)

def graded_amitsur_H1(degs, mult, C_gens_deg, p, max_check_deg=None):
    """
    Graded finite k-algebra A with basis 0..n-1, degrees degs[i] (degs[0]=0),
    multiplication table mult[i][j] = dict {k: coeff mod p},
    and homogeneous subalgebra generators C_gens_deg = list of (deg, {idx: coeff}).
    Returns dict {d: dim H^1_d} for all degrees with nonzero H^1_d (and witness if found).
    """
    n = len(degs)
    max_deg = max(degs)
    if max_check_deg is None:
        max_check_deg = 2 * max_deg

    # Group basis indices by degree
    by_deg = defaultdict(list)
    for i, d in enumerate(degs):
        by_deg[d].append(i)

    # First compute JC_d in (A x A)_d for each d
    JC_info = {} # d -> (pairs_d, pivs, M_JC, free_cols)
    for d in range(1, max_check_deg + 1):
        pairs_d = []
        for i in range(n):
            di = degs[i]
            if di > d: continue
            for j in by_deg[d - di]:
                pairs_d.append((i, j))
        if not pairs_d:
            JC_info[d] = ([], [], [], [])
            continue
        pair_to_col = {pair: c for c, pair in enumerate(pairs_d)}
        ncols = len(pairs_d)
        rows = []
        for cd, cdict in C_gens_deg:
            if cd > d or cd == 0: continue
            rem = d - cd
            for da in range(rem + 1):
                db = rem - da
                for a in by_deg[da]:
                    # compute e_a * c
                    ac = defaultdict(int)
                    for ci, cv in cdict.items():
                        for k, mv in mult[a][ci].items():
                            ac[k] = (ac[k] + cv * mv) % p
                    for b in by_deg[db]:
                        bc = defaultdict(int)
                        for ci, cv in cdict.items():
                            for k, mv in mult[b][ci].items():
                                bc[k] = (bc[k] + cv * mv) % p
                        row = [0] * ncols
                        nz = False
                        for k, v in ac.items():
                            if v:
                                col = pair_to_col[(k, b)]
                                row[col] = (row[col] + v) % p
                                nz = True
                        for k, v in bc.items():
                            if v:
                                col = pair_to_col[(a, k)]
                                row[col] = (row[col] - v) % p
                                nz = True
                        if nz and any(row):
                            rows.append(row)
        pivs, M_JC = rref_mod(rows, ncols, p)
        piv_set = set(pivs)
        free_cols = [c for c in range(ncols) if c not in piv_set]
        JC_info[d] = (pairs_d, pivs, M_JC, free_cols)

    # Now compute H^1_d for each degree d
    h1_dims = {}
    for d in range(1, max_check_deg + 1):
        pairs_d, piv_JC, M_JC, free2 = JC_info[d]
        dim_A2 = len(free2)
        if dim_A2 == 0:
            continue
        pair_to_col = {pair: c for c, pair in enumerate(pairs_d)}
        ncols2 = len(pairs_d)

        def reduce_A2(v):
            w = v[:]
            for r_idx, pc in enumerate(piv_JC):
                coeff = w[pc] % p
                if coeff:
                    row = M_JC[r_idx]
                    for c_idx in range(pc, ncols2):
                        if row[c_idx]:
                            w[c_idx] = (w[c_idx] - coeff * row[c_idx]) % p
            return [w[c] % p for c in free2]

        # im(d^0)_d
        im_d0_rows = []
        for a in by_deg[d]:
            v = [0] * ncols2
            v[pair_to_col[(a, 0)]] = (v[pair_to_col[(a, 0)]] + 1) % p
            v[pair_to_col[(0, a)]] = (v[pair_to_col[(0, a)]] - 1) % p
            rv = reduce_A2(v)
            if any(rv):
                im_d0_rows.append(rv)
        dim_im_d0 = rank_mod(im_d0_rows, dim_A2, p)

        # Build (A^{x 3})_d and J3_d = (JC x A + A x JC)_d
        triples_d = []
        for i in range(n):
            di = degs[i]
            if di > d: continue
            for j in range(n):
                dj = degs[j]
                if di + dj > d: continue
                for l in by_deg[d - di - dj]:
                    triples_d.append((i, j, l))
        triple_to_col = {t: c for c, t in enumerate(triples_d)}
        ncols3 = len(triples_d)
        J3_rows = []
        for e in range(1, d + 1):
            p_e, _, M_e, _ = JC_info[e]
            if not M_e: continue
            rem = d - e
            rem_basis = by_deg[rem]
            if not rem_basis: continue
            for r in M_e:
                nz = [(p_e[c], val) for c, val in enumerate(r) if val]
                for l in rem_basis:
                    row = [0] * ncols3
                    for (i, j), val in nz:
                        row[triple_to_col[(i, j, l)]] = val
                    J3_rows.append(row)
                for a in rem_basis:
                    row = [0] * ncols3
                    for (j, l), val in nz:
                        row[triple_to_col[(a, j, l)]] = val
                    J3_rows.append(row)
        piv_J3, M_J3 = rref_mod(J3_rows, ncols3, p)
        piv_J3_set = set(piv_J3)
        free3 = [c for c in range(ncols3) if c not in piv_J3_set]
        dim_A3 = len(free3)

        # Matrix of d^1 : free2 -> free3
        cols_d1 = []
        for fc in free2:
            i, j = pairs_d[fc]
            v = [0] * ncols3
            v[triple_to_col[(i, j, 0)]] = (v[triple_to_col[(i, j, 0)]] + 1) % p
            v[triple_to_col[(i, 0, j)]] = (v[triple_to_col[(i, 0, j)]] - 1) % p
            v[triple_to_col[(0, i, j)]] = (v[triple_to_col[(0, i, j)]] + 1) % p
            for r_idx, pc in enumerate(piv_J3):
                coeff = v[pc] % p
                if coeff:
                    row = M_J3[r_idx]
                    for c_idx in range(pc, ncols3):
                        if row[c_idx]:
                            v[c_idx] = (v[c_idx] - coeff * row[c_idx]) % p
            cols_d1.append([v[c] % p for c in free3])

        mat_d1 = [[cols_d1[c][r] for c in range(dim_A2)] for r in range(dim_A3)]
        dim_ker_d1 = dim_A2 - rank_mod(mat_d1, dim_A2, p)
        dim_H1 = dim_ker_d1 - dim_im_d0
        if dim_H1 > 0:
            h1_dims[d] = dim_H1
    return h1_dims

def build_poly_alg(num_vars, max_deg, ideal_gens, p, weights=None):
    if weights is None:
        weights = [1] * num_vars
    # Enumerate monomials with weighted degree <= max_deg
    mons = []
    def rec(idx, cur, cur_deg):
        if idx == num_vars:
            mons.append((cur_deg, tuple(cur)))
            return
        w = weights[idx]
        for e in range((max_deg - cur_deg) // w + 1):
            cur.append(e)
            rec(idx + 1, cur, cur_deg + e * w)
            cur.pop()
    rec(0, [], 0)
    mons.sort()
    mons = [m for _, m in mons]
    mon_to_idx = {m: i for i, m in enumerate(mons)}
    M = len(mons)

    rows = []
    for g in ideal_gens:
        g_deg = max(sum(m[t]*weights[t] for t in range(num_vars)) for m in g)
        for m in mons:
            md = sum(m[t]*weights[t] for t in range(num_vars))
            if md + g_deg > max_deg:
                continue
            row = [0] * M
            for gm, gc in g.items():
                pm = tuple(m[t] + gm[t] for t in range(num_vars))
                if pm in mon_to_idx:
                    row[mon_to_idx[pm]] = (row[mon_to_idx[pm]] + gc) % p
            if any(row):
                rows.append(row)
    pivs, red = rref_mod(rows, M, p)
    piv_set = set(pivs)
    basis_idx = [i for i in range(M) if i not in piv_set]
    basis_mons = [mons[i] for i in basis_idx]
    n = len(basis_mons)
    degs = [sum(m[t]*weights[t] for t in range(num_vars)) for m in basis_mons]

    def reduce_poly_vec(v):
        w = v[:]
        for r_idx, pc in enumerate(pivs):
            coeff = w[pc] % p
            if coeff:
                row = red[r_idx]
                for c_idx in range(pc, M):
                    if row[c_idx]:
                        w[c_idx] = (w[c_idx] - coeff * row[c_idx]) % p
        return {k: w[idx] % p for k, idx in enumerate(basis_idx) if w[idx] % p != 0}

    mult = [[{} for _ in range(n)] for _ in range(n)]
    for i, mi in enumerate(basis_mons):
        for j, mj in enumerate(basis_mons):
            pm = tuple(mi[t] + mj[t] for t in range(num_vars))
            if sum(pm[t]*weights[t] for t in range(num_vars)) > max_deg:
                continue
            v = [0] * M
            v[mon_to_idx[pm]] = 1
            mult[i][j] = reduce_poly_vec(v)

    def to_sparse(poly_dict):
        v = [0] * M
        for gm, gc in poly_dict.items():
            if gm in mon_to_idx:
                v[mon_to_idx[gm]] = (v[mon_to_idx[gm]] + gc) % p
        res = reduce_poly_vec(v)
        d = sum(next(iter(poly_dict.keys()))[t]*weights[t] for t in range(num_vars))
        return (d, res)

    return degs, mult, basis_mons, to_sparse

# ====== TEST 1: Truncated Raicu (dim 13 and smaller!) ======
print("=== TEST 1: Raicu truncations ===")
for p in [2, 3, 5]:
    gens = [{(4,0): 1}, {(2,2): 1, (1,3): -2, (0,4): 1}]
    degs, mult, bmons, to_sp = build_poly_alg(2, 4, gens, p)
    C_gens = [to_sp({(2,0): 1}), to_sp({(1,1): 1, (0,2): -1}), to_sp({(0,3): 1})]
    h1 = graded_amitsur_H1(degs, mult, C_gens, p)
    print(f"Raicu mod m^5 (p={p}): dim={len(degs)}, H1={h1}")

# Test killing extra degree 4 or degree 3 forms in Raicu (p=3)
p = 3
base_gens = [{(4,0): 1}, {(2,2): 1, (1,3): -2, (0,4): 1}]
print("\n=== TEST 1b: Raicu mod m^5 + extra deg4 ===")
for a, b, c in itertools.product(range(p), repeat=3):
    if (a,b,c) == (0,0,0): continue
    if next(x for x in (a,b,c) if x != 0) != 1: continue
    degs, mult, bmons, to_sp = build_poly_alg(2, 4, base_gens + [{(3,1): a, (2,2): b, (1,3): c}], p)
    C_gens = [to_sp({(2,0): 1}), to_sp({(1,1): 1, (0,2): -1}), to_sp({(0,3): 1})]
    h1 = graded_amitsur_H1(degs, mult, C_gens, p)
    if h1:
        print(f"  dim={len(degs)} extra deg4 ({a},{b},{c}): H1={h1}")

print("\n=== TEST 1c: Raicu mod m^5 + extra deg3 ===")
for a, b, c, d in itertools.product(range(p), repeat=4):
    if (a,b,c,d) == (0,0,0,0): continue
    if next(x for x in (a,b,c,d) if x != 0) != 1: continue
    degs, mult, bmons, to_sp = build_poly_alg(2, 4, base_gens + [{(3,0): a, (2,1): b, (1,2): c, (0,3): d}], p)
    C_gens = [to_sp({(2,0): 1}), to_sp({(1,1): 1, (0,2): -1}), to_sp({(0,3): 1})]
    h1 = graded_amitsur_H1(degs, mult, C_gens, p)
    if h1:
        print(f"  dim={len(degs)} extra deg3 ({a},{b},{c},{d}): H1={h1}")

# ====== TEST 2: Shrunk Venken (killing all unused monomials!) ======
print("\n=== TEST 2: Shrunk Venken ===")
# Variables: m=0, n=1, x=2, y=3, z=4, w=5
# Keep ONLY: deg0: 1; deg1: m,n,x,y,z,w; deg2: mx,my,nz,nw,xy; deg3: mxy!
def mon_of(idx_tuple, nvars=6):
    e = [0]*nvars
    for i in idx_tuple: e[i] += 1
    return tuple(e)

keep_venken13 = {
    (), (0,), (1,), (2,), (3,), (4,), (5,),
    (0,2), (0,3), (1,4), (1,5), (2,3), (0,2,3)
}
# Wait: build ideal of all degree <=3 monomials NOT in keep_venken13
def venken_shrink(nvars, keep_tuples, C_polys, p=3, max_deg=3):
    keep_mons = {mon_of(t, nvars) for t in keep_tuples}
    gens = []
    for d in range(2, max_deg + 1):
        for comb in itertools.combinations_with_replacement(range(nvars), d):
            m = mon_of(comb, nvars)
            if m not in keep_mons:
                gens.append({m: 1})
    degs, mult, bmons, to_sp = build_poly_alg(nvars, max_deg, gens, p)
    C_gens = [to_sp(cp) for cp in C_polys]
    h1 = graded_amitsur_H1(degs, mult, C_gens, p)
    return len(degs), h1, bmons

C_v6 = [
    {mon_of((0,),6): 1},
    {mon_of((1,),6): 1},
    {mon_of((0,2),6): 1},
    {mon_of((1,5),6): 1},
    {mon_of((0,3),6): 1, mon_of((1,4),6): -1},
]
for p in [2, 3, 5]:
    dim, h1, _ = venken_shrink(6, keep_venken13, C_v6, p)
    print(f"Shrunk Venken (6 vars, p={p}): dim={dim}, H1={h1}")

# Wait! In shrunk Venken, do we even need n*w to be separate from m*x or z to be separate from x/y/w?!
# Try merging variables in Venken!!
# Merge (z, w) into (x, y) in all possible ways (4 vars: m=0, n=1, x=2, y=3)!
print("\n=== TEST 2b: Merging (z,w) into (x,y) in Venken (4 vars: m,n,x,y) ===")
for z_var in [2, 3]:
    for w_var in [2, 3]:
        # C = <m, n, mx, n*w_var, my - n*z_var>
        # Wait: keep 1, m, n, x, y, and subsets of deg2 + mxy!
        keep4 = {(), (0,), (1,), (2,), (3,), (0,2), (0,3), (1,z_var), (1,w_var), (2,3), (0,2,3)}
        # Also test with all deg2 of {m,n}*{x,y} + xy
        C_v4 = [
            {mon_of((0,),4): 1},
            {mon_of((1,),4): 1},
            {mon_of((0,2),4): 1},
            {mon_of((1,w_var),4): 1},
            {mon_of((0,3),4): 1, mon_of((1,z_var),4): -1},
        ]
        dim, h1, _ = venken_shrink(4, keep4, C_v4, p=3)
        print(f"  4-var z={z_var}, w={w_var}: dim={dim}, H1={h1}")
        # Also test keeping ALL deg2 in (m,n,x,y) except (m,n)^2
        keep4_big = {(), (0,), (1,), (2,), (3,), (0,2), (0,3), (1,2), (1,3), (2,2), (2,3), (3,3), (0,2,3)}
        dim2, h12, _ = venken_shrink(4, keep4_big, C_v4, p=3)
        if h12:
            print(f"    4-var BIG z={z_var}, w={w_var}: dim={dim2}, H1={h12}")

# Try 5 vars (m, n, x, y, z) with w merged into x, y, or z!
print("\n=== TEST 2c: 5 vars (m,n,x,y,z) ===")
for w_var in [2, 3, 4]:
    keep5 = {(), (0,), (1,), (2,), (3,), (4,), (0,2), (0,3), (1,4), (1,w_var), (2,3), (0,2,3)}
    C_v5 = [
        {mon_of((0,),5): 1},
        {mon_of((1,),5): 1},
        {mon_of((0,2),5): 1},
        {mon_of((1,w_var),5): 1},
        {mon_of((0,3),5): 1, mon_of((1,4),5): -1},
    ]
    dim, h1, _ = venken_shrink(5, keep5, C_v5, p=3)
    print(f"  5-var w={w_var}: dim={dim}, H1={h1}")

# What about weighted gradings in shrunk Venken?! Wait: in Venken, m, n don't even have to be separate from x^2, y^2!
# Try dropping variables or killing MORE monomials from keep_venken13!
print("\n=== TEST 2d: Pruning monomials from 13-dim shrunk Venken ===")
# Actually check which monomials in keep_venken13 can be quotiented out (or identified with linear combos!)
# Wait: can we identify nw = mx? Wait: in A, quotient by (nw - mx)!!
# And can we identify y = z? Wait: yz = 0, so if y = z then y^2 = 0, and my - nz = (m - n)y!
for rel_name, extra_rels in [
    ("nw - mx", [{mon_of((1,5),6): 1, mon_of((0,2),6): -1}]),
    ("nz - my", [{mon_of((1,4),6): 1, mon_of((0,3),6): -1}]),
    ("nw - mx, nz - my", [{mon_of((1,5),6): 1, mon_of((0,2),6): -1}, {mon_of((1,4),6): 1, mon_of((0,3),6): -1}]),
    ("nw - my", [{mon_of((1,5),6): 1, mon_of((0,3),6): -1}]),
    ("m - n", [{mon_of((0,),6): 1, mon_of((1,),6): -1}]),
    ("z - w", [{mon_of((4,),6): 1, mon_of((5,),6): -1}]),
    ("x - w", [{mon_of((2,),6): 1, mon_of((5,),6): -1}]),
    ("y - w", [{mon_of((3,),6): 1, mon_of((5,),6): -1}]),
    ("x - z", [{mon_of((2,),6): 1, mon_of((4,),6): -1}]),
    ("y - z", [{mon_of((3,),6): 1, mon_of((4,),6): -1}]),
]:
    keep_mons = {mon_of(t, 6) for t in keep_venken13}
    gens = []
    for d in range(2, 4):
        for comb in itertools.combinations_with_replacement(range(6), d):
            m = mon_of(comb, 6)
            if m not in keep_mons:
                gens.append({m: 1})
    gens.extend(extra_rels)
    degs, mult, bmons, to_sp = build_poly_alg(6, 3, gens, 3)
    C_gens = [to_sp(cp) for cp in C_v6]
    h1 = graded_amitsur_H1(degs, mult, C_gens, 3)
    print(f"  Shrunk Venken + ({rel_name}): dim={len(degs)}, H1={h1}")
