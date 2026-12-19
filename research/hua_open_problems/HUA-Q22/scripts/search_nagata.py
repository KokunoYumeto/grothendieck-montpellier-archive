"""
Search Nagata idealizations A = S (+) N (square-zero extensions, N^2 = 0)
with C = k + W (W <= N) of total dimension 7, 8, 9, 10, 11!
Also inspect the EXACT cocycles of our 12-dim examples (Example 2 and Example 3)
to understand why dim 12 worked and whether ANY dim <= 11 exists!
"""
import itertools, random
from collections import defaultdict
from sparse_amitsur import SparseBasisModP, graded_amitsur_H1_sparse, build_poly_alg_sparse

def ungraded_H1_and_cocycle(n, mult, C_gens, p, find_cocycle=False):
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

    sb_d0 = SparseBasisModP(p)
    for a in range(1, n):
        v = {a * n + 0: 1, 0 * n + a: (-1) % p}
        rv = sb2.reduce_all(v)
        if rv:
            sb_d0.add(rv)
    dim_im_d0 = sb_d0.rank()

    sb3 = SparseBasisModP(p)
    for prow in sb2.pivots.values():
        nz = [(idx // n, idx % n, val) for idx, val in prow.items()]
        for d in range(n):
            row = {(i * n + j) * n + d: val for i, j, val in nz}
            sb3.add(row)
        for a in range(n):
            row = {(a * n + j) * n + d: val for j, d, val in nz}
            sb3.add(row)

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

def build_nagata(dim_S, mult_S, dim_N, act_N, p):
    """
    Build A = S (+) N (dim = dim_S + dim_N).
    act_N[s][i] = dict {j: coeff} for s * n_i in N (s in 0..dim_S-1, i in 0..dim_N-1).
    """
    n = dim_S + dim_N
    mult = [[{} for _ in range(n)] for _ in range(n)]
    for i in range(dim_S):
        for j in range(dim_S):
            mult[i][j] = dict(mult_S[i][j])
    for s in range(dim_S):
        for i in range(dim_N):
            d = {dim_S + j: v % p for j, v in act_N[s][i].items() if v % p}
            mult[s][dim_S + i] = d
            mult[dim_S + i][s] = d
    return n, mult

# Helper: build S = k[x]/(x^k)
def monogenic_S(k):
    mult_S = [[{i+j: 1} if i+j < k else {} for j in range(k)] for i in range(k)]
    return k, mult_S

# Helper: build S = k[x, y]/(x^2, y^2) (dim 4: 0=1, 1=x, 2=y, 3=xy)
def bidual_S():
    mult_S = [[{} for _ in range(4)] for _ in range(4)]
    for i in range(4):
        mult_S[0][i] = {i: 1}
        mult_S[i][0] = {i: 1}
    mult_S[1][2] = {3: 1}
    mult_S[2][1] = {3: 1}
    return 4, mult_S

# Helper: build S = k[x, y]/(x, y)^2 (dim 3: 0=1, 1=x, 2=y)
def triv3_S():
    mult_S = [[{} for _ in range(3)] for _ in range(3)]
    for i in range(3):
        mult_S[0][i] = {i: 1}
        mult_S[i][0] = {i: 1}
    return 3, mult_S

# Helper: build S = k[x]/(x^2) x k (NON-LOCAL dim 3: 0=(1,1), 1=(x,0), 2=(0,1))
# Actually let's use basis 0=1=(1,1), 1=e=(0,1) [e^2=e], 2=x=(x,0) [x^2=0, ex=0]!
def nonlocal3_S():
    mult_S = [[{} for _ in range(3)] for _ in range(3)]
    for i in range(3):
        mult_S[0][i] = {i: 1}
        mult_S[i][0] = {i: 1}
    mult_S[1][1] = {1: 1}
    return 3, mult_S

# ==========================================================
# PART 1: S = k[x]/(x^k) (k = 3, 4) with ALL nilpotent Jordan-form modules N of dim <= 11-k!
# Over k[x]/(x^k), EVERY finite module N is a direct sum of Jordan blocks J_{a_1} (+) ... (+) J_{a_r}
# with a_i <= k!
# THAT'S COMPLETE CLASSIFICATION OF ALL S-MODULES N!!
# Let's test EVERY partition (a_1, ..., a_r) with a_i <= k and k + sum(a_i) <= 11!
# ==========================================================
print("=== PART 1: Nagata A = k[x]/(x^k) (+) N for ALL Jordan types with dim A <= 11 ===", flush=True)
rng = random.Random(42)

def jordan_module(blocks, k, p):
    # Each block of size a has basis v_0, ..., v_{a-1} with x*v_i = v_{i+1} (0 if i=a-1)
    dim_N = sum(blocks)
    # Build action of 1, x, x^2, ..., x^{k-1}
    act_x = [{} for _ in range(dim_N)]
    off = 0
    for a in blocks:
        for i in range(a - 1):
            act_x[off + i] = {off + i + 1: 1}
        off += a
    # Powers of x
    act = [None] * k
    act[0] = [{i: 1} for i in range(dim_N)]
    for d in range(1, k):
        prev = act[d - 1]
        cur = []
        for i in range(dim_N):
            res = {}
            for j, v in prev[i].items():
                for l, v2 in act_x[j].items():
                    res[l] = (res.get(l, 0) + v * v2) % p
            cur.append({l: v for l, v in res.items() if v})
        act[d] = cur
    return dim_N, act

def partitions_bounded(N, bound):
    if N == 0:
        yield ()
        return
    for first in range(min(N, bound), 0, -1):
        for rest in partitions_bounded(N - first, first):
            yield (first,) + rest

# For S = k[x]/(x^4), dim_S = 4, test ALL dim_N in [4, 5, 6, 7] (so dim A in [8, 9, 10, 11])!
# AND S = k[x]/(x^3), dim_S = 3, test ALL dim_N in [4, 5, 6, 7, 8] (so dim A in [7, 8, 9, 10, 11])!
# AND S = k[x]/(x^5), dim_S = 5, test ALL dim_N in [4, 5, 6] (so dim A in [9, 10, 11])!
for k_pow in [3, 4, 5]:
    dim_S, mult_S = monogenic_S(k_pow)
    for dim_N in range(4, 12 - dim_S):
        tot = dim_S + dim_N
        for blocks in partitions_bounded(dim_N, k_pow):
            if len(blocks) < 2: continue # cyclic N -> maybe still check? Actually test len>=2 first
            if blocks[0] < 2: continue # if all blocks=1, x*N=0 -> m^2 on N is 0!
            for p in [2, 3]:
                _, act_N = jordan_module(blocks, k_pow, p)
                n, mult = build_nagata(dim_S, mult_S, dim_N, act_N, p)
                # Test random subspaces W <= N of dim 2, 3, 4 (with W containing generators of N or random!)
                hits = 0
                for trial in range(120):
                    w_dim = rng.randint(2, min(4, dim_N - 1))
                    C_gens = []
                    # Include block tops on half the trials!
                    if trial % 2 == 0:
                        off = 0
                        tops = []
                        for a in blocks:
                            tops.append(off)
                            off += a
                        for t in tops[:2]:
                            C_gens.append({dim_S + t: 1})
                        for _ in range(max(1, w_dim - 2)):
                            g = {dim_S + i: rng.randint(0, p-1) for i in range(dim_N)}
                            g = {idx: v for idx, v in g.items() if v}
                            if g: C_gens.append(g)
                    else:
                        for _ in range(w_dim):
                            g = {dim_S + i: rng.randint(0, p-1) for i in range(dim_N)}
                            g = {idx: v for idx, v in g.items() if v}
                            if g: C_gens.append(g)
                    if not C_gens: continue
                    h1 = ungraded_H1_and_cocycle(n, mult, C_gens, p)
                    if h1 > 0:
                        print(f"  *** BREAKTHROUGH! S=k[x]/(x^{k_pow}), N={blocks}, dim={tot}, p={p}, H1={h1} ***", flush=True)
                        print(f"      C_gens={C_gens}", flush=True)
                        hits += 1
                        break
                if hits: break
print("PART 1 (monogenic S (+) Jordan N, dim <= 11) done!", flush=True)

# ==========================================================
# PART 2: S = k[x]/(x^k) (+) N with dim_S + dim_N = 10 or 11, where C is NOT contained in k + N
# (i.e. C also uses x^2, x^3 in S!)
# AND also S = k[x, y]/(x^2, y^2) [dim 4] (+) N [dim 4, 5, 6, 7] -> dim A = 8, 9, 10, 11!
# ==========================================================
print("\n=== PART 2: S = k[x, y]/(x^2, y^2) (+) N of dim 8..11 ===", flush=True)
dim_S, mult_S = bidual_S()
# Notice over S = k[x, y]/(x^2, y^2), a module N is just TWO COMMUTING SQUARE-ZERO MATRICES X, Y!
for dim_N in [4, 5, 6, 7]:
    tot = dim_S + dim_N
    for p in [2, 3]:
        hits2 = 0
        for trial in range(250):
            # Build commuting square-zero X, Y on F_p^{dim_N} via graded/layered construction:
            # Partition N into layers L0 (top), L1 (mid), L2 (bot) with X, Y mapping L0 -> L1 -> L2!
            # Wait: for X^2 = Y^2 = 0 and XY = YX, just map L0 -> L1 arbitrarily by X, Y,
            # and pick L1 -> L2 so XY = YX and X^2 = Y^2 = 0!
            # Simplest rich family: take quotient of S (+) S (dim 8) by a random S-submodule of dim (8 - dim_N)!
            # WAIT A SECOND!! THAT COVERS ALL QUOTIENTS OF S (+) S (including glued socles, etc.)!!
            # Basis of S(+)S: 0..3 is m*(1,x,y,xy), 4..7 is n*(1,x,y,xy).
            # An S-submodule of S(+)S of dim d_sub can be generated by 1 or 2 elements of S(+)S!
            # Let's build random quotients of S(+)S of dimension dim_N!
            pass
        # Actually build quotients of S(+)S cleanly using build_poly_alg_sparse!
        # Wait: in S(+)S = k[m,n,x,y]/((m,n)^2, x^2, y^2), an S-submodule of N = mS + nS is an ideal in (m,n)!
        # Let's test random (m,n)-ideals giving dim_A in {8, 9, 10, 11} with BOTH C = <m, n, mx+ny> AND random C <= N!
        mn_mons = [(1,0,0,0),(0,1,0,0),(1,0,1,0),(1,0,0,1),(0,1,1,0),(0,1,0,1),(1,0,1,1),(0,1,1,1)]
        base4 = [{(2,0,0,0):1},{(1,1,0,0):1},{(0,2,0,0):1},{(0,0,2,0):1},{(0,0,0,2):1}]
        for trial in range(200):
            # Pick 1 or 2 random elements of mS + nS (deg 2 or deg 3, or mixed!) to kill!
            # Wait: ungraded quotient of S(+)S!
            # Better: construct explicit S-submodule of S(+)S of dim 8 - dim_N!
            # Vector in S(+)S has 8 coords: [m, mx, my, mxy, n, nx, ny, nxy]
            def act_s_on_v(s_idx, v):
                res = [0]*8
                for off in [0, 4]:
                    if s_idx == 0:
                        for i in range(4): res[off+i] = v[off+i]
                    elif s_idx == 1: # *x
                        res[off+1] = v[off+0]
                        res[off+3] = v[off+2]
                    elif s_idx == 2: # *y
                        res[off+2] = v[off+0]
                        res[off+3] = v[off+1]
                    elif s_idx == 3: # *xy
                        res[off+3] = v[off+0]
                return [x % p for x in res]
            # Pick random generators in (mx, my, mxy, nx, ny, nxy)
            sb_sub = SparseBasisModP(p)
            for _ in range(rng.randint(1, 3)):
                # bias towards deg 2+3 elements so m, n survive
                v = [0]*8
                for idx in [1,2,3,5,6,7]:
                    if rng.random() < 0.35:
                        v[idx] = rng.randint(1, p-1)
                for s_idx in range(4):
                    sv = act_s_on_v(s_idx, v)
                    d = {i: val for i, val in enumerate(sv) if val}
                    if d: sb_sub.add(d)
            if 8 - sb_sub.rank() != dim_N:
                continue
            free_N = [i for i in range(8) if i not in sb_sub.pivots]
            idx_N = {col: k for k, col in enumerate(free_N)}
            act_N = [[{} for _ in range(dim_N)] for _ in range(4)]
            for s_idx in range(4):
                for k, col in enumerate(free_N):
                    v = [0]*8
                    v[col] = 1
                    sv = act_s_on_v(s_idx, v)
                    rd = sb_sub.reduce_all({i: val for i, val in enumerate(sv) if val})
                    act_N[s_idx][k] = {idx_N[c]: val for c, val in rd.items() if val}
            n, mult = build_nagata(4, mult_S, dim_N, act_N, p)
            # Test C = <m, n, mx+ny> and 3 random W <= N!
            def vec_to_N(v):
                rd = sb_sub.reduce_all({i: val for i, val in enumerate(v) if val})
                return {4 + idx_N[c]: val for c, val in rd.items() if val}
            c_list = [
                [vec_to_N([1,0,0,0,0,0,0,0]), vec_to_N([0,0,0,0,1,0,0,0]), vec_to_N([0,1,0,0,0,0,1,0])]
            ]
            for _ in range(3):
                c_rand = [vec_to_N([1,0,0,0,0,0,0,0]), vec_to_N([0,0,0,0,1,0,0,0])]
                g = {4 + i: rng.randint(0, p-1) for i in range(dim_N)}
                g = {k: v for k, v in g.items() if v}
                if g: c_rand.append(g)
                c_list.append(c_rand)
            for cg in c_list:
                cg = [g for g in cg if g]
                if len(cg) < 2: continue
                h1 = ungraded_H1_and_cocycle(n, mult, cg, p)
                if h1 > 0:
                    print(f"  *** BREAKTHROUGH in quotient of S(+)S! dim={tot}, p={p}, H1={h1} ***", flush=True)
                    print(f"      sub_pivots={sb_sub.pivots}", flush=True)
                    print(f"      C_gens={cg}", flush=True)
                    hits2 += 1
                    break
            if hits2: break
        if hits2: break
print("PART 2 done!", flush=True)

# ==========================================================
# PART 3: NON-LOCAL S = k x k[x]/(x^2) [dim 3] (+) N [dim 4..8] -> dim 7..11!
# AND S = k[x]/(x^2) x k[y]/(y^2) [dim 4] (+) N [dim 4..7] -> dim 8..11!
# ==========================================================
print("\n=== PART 3: Non-local Nagata A = (k x k[x]/(x^2)) (+) N, dim 7..11 ===", flush=True)
dim_S, mult_S = nonlocal3_S()
# An S-module N splits as N = N_1 (+) N_2 where N_1 is a k-module (e=1, x=0) and N_2 is a k[x]/(x^2)-module (e=0)!
for dim_N1 in range(1, 5):
    for dim_N2 in range(2, 9 - dim_N1):
        dim_N = dim_N1 + dim_N2
        tot = 3 + dim_N
        if tot > 11 or tot < 7: continue
        # On N_2, x has some number r of Jordan 2-blocks (1 <= r <= dim_N2 // 2)
        for r in range(1, dim_N2 // 2 + 1):
            p = 3
            act_N = [[{} for _ in range(dim_N)] for _ in range(3)]
            for i in range(dim_N): act_N[0][i] = {i: 1}
            for i in range(dim_N1): act_N[1][i] = {i: 1} # e acts as 1 on N_1, 0 on N_2
            for b in range(r):
                act_N[2][dim_N1 + 2*b] = {dim_N1 + 2*b + 1: 1} # x acts as shift on N_2
            n, mult = build_nagata(3, mult_S, dim_N, act_N, p)
            hits3 = 0
            for trial in range(80):
                # Local subalgebra C = k*(1,0) + W with W <= N (since N^2 = 0!)
                w_dim = rng.randint(2, min(4, dim_N - 1))
                cg = []
                for _ in range(w_dim):
                    g = {3 + i: rng.randint(0, p-1) for i in range(dim_N)}
                    g = {k: v for k, v in g.items() if v}
                    if g: cg.append(g)
                h1 = ungraded_H1_and_cocycle(n, mult, cg, p)
                if h1 > 0:
                    print(f"  *** NON-LOCAL BREAKTHROUGH! dim={tot} (N1={dim_N1}, N2={dim_N2}, r={r}), H1={h1} ***", flush=True)
                    print(f"      C_gens={cg}", flush=True)
                    hits3 += 1
                    break
            if hits3: break
print("PART 3 done!", flush=True)
