"""
TEST: Can we break dimension 12?!
1. Test 2-variable A = k[n, x] / I (dim 7, 8, 9, 10, 11!) with n in C!
   Specifically test k[n, x]/(n^3, x^4) [dim 12] with C = <n, n^2*x + n*x^2> AND prune it!
   AND test k[n, x]/(n^2, x^k) and k[n, x]/(n^3, ...) with ALL possible C!
2. Test 3-var dim 12 = k[m,n]/(m,n)^2 tensor k[x]/(x^4) with LINEAR relations (both graded and ungraded!)
   and inspect the EXACT cocycle in 3-var dim 12!
3. Test MONOGENIC algebras A = k[t]/(t^N) for N = 5..14 with graded AND ungraded subalgebras C!
4. Test ALL small 3-var graded algebras with C_1 != 0 of dim 7..11!
"""
import itertools, random
from collections import defaultdict
from sparse_amitsur import SparseBasisModP, graded_amitsur_H1_sparse, build_poly_alg_sparse, mon_of
from search_under_12_breakthrough import ungraded_amitsur_H1_sparse

# ==========================================================
# 1. Test A = k[n, x] / (n^3, x^4) [dim 12] with C = <n, n^2*x + n*x^2> (weights: deg n = 1, deg x = 1)!
# ==========================================================
print("=== 1. Testing A = k[n, x] / (n^3, x^4) with C = <n, n^2*x + n*x^2> ===", flush=True)
base_nx = [{(3,0): 1}, {(0,4): 1}]
C_nx = [{(1,0): 1}, {(2,1): 1, (1,2): 1}]
for p in [2, 3, 5]:
    degs, mult, bmons, to_sp = build_poly_alg_sparse(2, 5, base_nx, p)
    h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in C_nx], p, max_check_deg=7)
    print(f"  k[n,x]/(n^3,x^4) p={p}: dim={len(degs)}, H1={h1}", flush=True)

# Try pruning k[n,x]/(n^3, x^4) by killing monomials or linear combinations!
print("\n=== 1b. Pruning k[n,x]/(n^3, x^4) with C = <n, n^2*x + n*x^2> (p=2, 3) ===", flush=True)
for p in [2, 3]:
    degs, mult, bmons, to_sp = build_poly_alg_sparse(2, 5, base_nx, p)
    # Try killing every subset of high-degree monomials!
    hi = [m for m in bmons if sum(m) >= 3]
    best = 12
    for r in range(1, 5):
        for ks in itertools.combinations(hi, r):
            d2, m2, b2, ts2 = build_poly_alg_sparse(2, 5, base_nx + [{m:1} for m in ks], p)
            if len(d2) >= best: continue
            h1 = graded_amitsur_H1_sparse(d2, m2, [ts2(c) for c in C_nx], p, max_check_deg=7)
            if h1:
                best = len(d2)
                print(f"  *** SHRUNK k[n,x]/(n^3,x^4) p={p} to dim={len(d2)}! kill={ks}, basis={b2}, H1={h1} ***", flush=True)
    # Also try killing linear combinations in deg 3, 4, 5!
    for td in [3, 4, 5]:
        md = [m for m in bmons if sum(m) == td]
        for coeffs in itertools.product(range(p), repeat=len(md)):
            if not any(coeffs) or next(c for c in coeffs if c) != 1: continue
            rel = {m: c for m, c in zip(md, coeffs) if c}
            d2, m2, b2, ts2 = build_poly_alg_sparse(2, 5, base_nx + [rel], p)
            if len(d2) >= best: continue
            h1 = graded_amitsur_H1_sparse(d2, m2, [ts2(c) for c in C_nx], p, max_check_deg=7)
            if h1:
                best = len(d2)
                print(f"  *** LINEAR SHRUNK k[n,x]/(n^3,x^4) p={p} to dim={len(d2)}! rel={rel}, basis={b2}, H1={h1} ***", flush=True)

# ==========================================================
# 2. Try ALL monomial ideals in k[n, x] of dim <= 11 with ALL C containing n! (p=2, 3)
# ==========================================================
print("\n=== 2. Exhaustive search over 2-var monomial ideals of dim <= 11 with n in C (p=2) ===", flush=True)
# Enumerate all staircases (partitions) of size 7..11 with >= 2 rows and >= 2 cols!
def partitions_of(N, max_part=None):
    if max_part is None: max_part = N
    if N == 0:
        yield ()
        return
    for first in range(min(N, max_part), 0, -1):
        for rest in partitions_of(N - first, first):
            yield (first,) + rest

p = 2
hits_stair = 0
for N in range(7, 12):
    for part in partitions_of(N):
        if len(part) < 2 or part[0] < 2: continue
        # Partition gives basis monomials {(i, j) : 0 <= i < len(part), 0 <= j < part[i]}
        # Also test transpose? Partitions already cover both orientations if we test BOTH x in C and y in C!
        # Wait: let's build ideal generators from staircase
        max_d = max(i + part[i] - 1 for i in range(len(part)))
        keep = {(i, j) for i in range(len(part)) for j in range(part[i])}
        igens = []
        # Boundary monomials
        igens.append({(len(part), 0): 1})
        for i in range(len(part)):
            igens.append({(i, part[i]): 1})
        degs, mult, bmons, to_sp = build_poly_alg_sparse(2, max_d, igens, p)
        assert len(degs) == N
        by_d = defaultdict(list)
        for m in bmons:
            by_d[sum(m)].append(m)
        # Try C containing (1,0) [n], plus 1 homogeneous element of deg 2 or 3 or 4!
        # AND try C containing (0,1) [x], plus 1 homogeneous element of deg 2 or 3 or 4!
        for var_c in [(1,0), (0,1)]:
            for dc in range(2, max_d + 1):
                md = by_d[dc]
                if len(md) < 2: continue # need a non-monomial generator!
                for mask in range(1, 1 << len(md)):
                    if bin(mask).count('1') < 2: continue
                    poly = {md[b]: 1 for b in range(len(md)) if (mask >> b) & 1}
                    h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp({var_c: 1}), to_sp(poly)], p, max_check_deg=max_d + 2)
                    if h1:
                        print(f"  *** STAIRCASE HIT! dim={N}, part={part}, C=<{var_c}, {poly}>, H1={h1} ***", flush=True)
                        hits_stair += 1
                        if hits_stair >= 10: break
                if hits_stair >= 10: break
            if hits_stair >= 10: break
        if hits_stair >= 10: break
    if hits_stair >= 10: break
print(f"Staircase search (dim 7..11, p=2, 1 var + 1 homo gen): hits={hits_stair}", flush=True)

# ALSO test staircase search over p=3 with 1 var + 1 binomial generator!
print("\n=== 2b. Staircase search dim 7..11 over p=3 (1 var + 1 binomial gen) ===", flush=True)
p = 3
hits_stair3 = 0
for N in range(7, 12):
    for part in partitions_of(N):
        if len(part) < 2 or part[0] < 2: continue
        max_d = max(i + part[i] - 1 for i in range(len(part)))
        igens = [{(len(part), 0): 1}] + [{(i, part[i]): 1} for i in range(len(part))]
        degs, mult, bmons, to_sp = build_poly_alg_sparse(2, max_d, igens, p)
        by_d = defaultdict(list)
        for m in bmons: by_d[sum(m)].append(m)
        for var_c in [(1,0), (0,1)]:
            for dc in range(2, max_d + 1):
                md = by_d[dc]
                if len(md) < 2: continue
                for i in range(len(md)):
                    for j in range(i+1, len(md)):
                        for c2 in [1, 2]:
                            poly = {md[i]: 1, md[j]: c2}
                            h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp({var_c: 1}), to_sp(poly)], p, max_check_deg=max_d + 2)
                            if h1:
                                print(f"  *** STAIRCASE HIT (p=3)! dim={N}, part={part}, C=<{var_c}, {poly}>, H1={h1} ***", flush=True)
                                hits_stair3 += 1
                                if hits_stair3 >= 10: break
                        if hits_stair3 >= 10: break
                    if hits_stair3 >= 10: break
                if hits_stair3 >= 10: break
            if hits_stair3 >= 10: break
        if hits_stair3 >= 10: break
    if hits_stair3 >= 10: break
print(f"Staircase search (dim 7..11, p=3): hits={hits_stair3}", flush=True)

# ==========================================================
# 3. Check UNGRADED monogenic A = k[t]/(t^N) for N = 6..12!
# ==========================================================
print("\n=== 3. Testing UNGRADED monogenic A = k[t]/(t^N) (p=2, 3) ===", flush=True)
rng = random.Random(314)
for N in range(7, 13):
    for p in [2, 3]:
        # Build mult table for k[t]/(t^N)
        mult = [[{i+j: 1} if i+j < N else {} for j in range(N)] for i in range(N)]
        hits_mono = 0
        for trial in range(150):
            # Pick 2 or 3 random polynomials in (t) of deg 1..N-1
            c_gens = []
            for _ in range(rng.randint(2, 3)):
                g = {i: rng.randint(0, p-1) for i in range(2, N)}
                g = {k: v for k, v in g.items() if v}
                if g: c_gens.append(g)
            if not c_gens: continue
            h1 = ungraded_amitsur_H1_sparse(N, mult, c_gens, p)
            if h1 > 0:
                print(f"  *** MONOGENIC HIT! N={N}, p={p}, C_gens={c_gens}, H1={h1} ***", flush=True)
                hits_mono += 1
                break
        if hits_mono == 0:
            pass
print("Monogenic test done (N=7..12).", flush=True)
