"""
Systematic fast search for non-effective finite equivalence relations / H^1(A/C, G_a) != 0
in dimensions < 12!

Searches:
1. Check our 12-dim Raicu quotient across p=2,3,5,7,11, and try shrinking it further!
2. Exhaustive search over 2-variable graded quotients A = k[x, y]/I of dim <= 11 (deg <= 4 and deg <= 5)
   with ALL possible graded subalgebras C (especially with C_1 = 0 or dim C_1 = 1)!
3. Search over 3-variable and 4-variable graded quotients with m^4 = 0 (deg <= 3) of dim <= 11!
4. Check ungraded m^3 = 0 algebras (random/systematic) to test if m^3 = 0 ALWAYS has H^1 = 0!
"""
import itertools, random, time
from collections import defaultdict
from sparse_amitsur import graded_amitsur_H1_sparse, build_poly_alg_sparse, mon_of, SparseBasisModP

# ==========================================================
# 1. Verify 12-dim Raicu over multiple primes AND test further shrinking
# ==========================================================
print("=== 1. Testing 12-dim Raicu across primes ===")
gens_12 = [
    {(4,0): 1},
    {(3,1): 1, (2,2): -1},          # f1*f2 = x1^3*x2 - x1^2*x2^2
    {(2,2): 1, (1,3): -2, (0,4): 1} # f2^2 = x1^2*x2^2 - 2*x1*x2^3 + x2^4
]
for p in [2, 3, 5, 7, 11]:
    degs, mult, bmons, to_sp = build_poly_alg_sparse(2, 4, gens_12, p)
    C_gens = [to_sp({(2,0): 1}), to_sp({(1,1): 1, (0,2): -1}), to_sp({(0,3): 1})]
    h1 = graded_amitsur_H1_sparse(degs, mult, C_gens, p)
    print(f"  p={p}: dim={len(degs)}, basis={bmons}, H1={h1}", flush=True)

# Try killing ONE MORE deg-4 element from gens_12 (dim 11) over p=2, 3, 5!
print("\n=== 1b. Testing dim 11 quotients of 12-dim Raicu ===")
for p in [2, 3, 5]:
    # In gens_12, A_4 has basis x1^2*x2^2 (=(2,2)) and x1*x2^3 (=(1,3)) [since (3,1)=(2,2), (0,4)=2(1,3)-(2,2)]
    for a, b in [(1,0), (0,1), (1,1), (1,2%p)]:
        if p == 2 and (a,b) == (1,0) and False: pass
        degs, mult, bmons, to_sp = build_poly_alg_sparse(2, 4, gens_12 + [{(2,2): a, (1,3): b}], p)
        C_gens = [to_sp({(2,0): 1}), to_sp({(1,1): 1, (0,2): -1}), to_sp({(0,3): 1})]
        h1 = graded_amitsur_H1_sparse(degs, mult, C_gens, p)
        if h1:
            print(f"  HIT dim={len(degs)} p={p} rel=({a},{b}): H1={h1}", flush=True)

# WAIT! What if we keep a DIFFERENT 3-dimensional ideal in degree 4, or ALSO vary C in k[x,y]/m^4 (dim <= 10)!!
print("\n=== 2. Search ALL 2-variable algebras k[x,y]/I with m^4 = 0 (dim <= 10) ===")
# Wait: for k[x,y]/m^4, dim = 1 + 2 + 3 + 4 = 10!
# What subalgebras C of k[x,y]/m^4 can have H^1 != 0?
# Note: if dim C_1 = 0, then C = k + C_2 + C_3 has C_+^2 = 0 (since 2+2=4 -> 0)!
# Let's test k[x,y]/m^4 (dim 10) with ALL subspaces C_2 <= A_2 (dim 3) and C_3 <= A_3 (dim 4) over F_2 and F_3!
for p in [2, 3]:
    degs, mult, bmons, to_sp = build_poly_alg_sparse(2, 3, [], p)
    # Basis of A_2: (2,0), (1,1), (0,2); A_3: (3,0), (2,1), (1,2), (0,3)
    # Note: if dim C_1 = 0, we can try ALL (C_1, C_2, C_3) with C_1*C_1 <= C_2, C_1*C_2 <= C_3!
    # First: C_1 = 0, dim C_2 = 2 (since dim C_2 = 1 gives a single element? No, try dim C_2 in {1,2}, dim C_3 in {0,1,2,3})
    def all_subspaces(dim, k_dim, p):
        # Generate RREF bases of k_dim-dimensional subspaces of F_p^dim
        res = []
        for pivs in itertools.combinations(range(dim), k_dim):
            free = [c for c in range(dim) if c not in pivs]
            # For each row i, entries in free cols > pivs[i] can be arbitrary in F_p
            slots = []
            for r, pc in enumerate(pivs):
                for fc in free:
                    if fc > pc:
                        slots.append((r, fc))
            for vals in itertools.product(range(p), repeat=len(slots)):
                mat = [[0]*dim for _ in range(k_dim)]
                for r, pc in enumerate(pivs):
                    mat[r][pc] = 1
                for (r, fc), v in zip(slots, vals):
                    mat[r][fc] = v
                res.append(mat)
        return res

    a2_mons = [(2,0), (1,1), (0,2)]
    a3_mons = [(3,0), (2,1), (1,2), (0,3)]
    hits_2var = 0
    t0 = time.time()
    # Case 2a: C_1 = 0
    for d2 in [1, 2]:
        subs2 = all_subspaces(3, d2, p)
        for d3 in [0, 1, 2, 3]:
            subs3 = all_subspaces(4, d3, p)
            for s2 in subs2:
                c2_gens = [to_sp({a2_mons[j]: row[j] for j in range(3) if row[j]}) for row in s2]
                for s3 in subs3:
                    c3_gens = [to_sp({a3_mons[j]: row[j] for j in range(4) if row[j]}) for row in s3]
                    h1 = graded_amitsur_H1_sparse(degs, mult, c2_gens + c3_gens, p, max_check_deg=5)
                    if h1:
                        print(f"  *** HIT k[x,y]/m^4 (p={p}) C1=0 d2={d2} d3={d3}: s2={s2}, s3={s3}, H1={h1} ***", flush=True)
                        hits_2var += 1
                        if hits_2var >= 5: break
                if hits_2var >= 5: break
            if hits_2var >= 5: break
        if hits_2var >= 5: break
    print(f"  k[x,y]/m^4 (p={p}, C1=0) exhaustive check done in {time.time()-t0:.2f}s, hits={hits_2var}", flush=True)

    # Case 2b: dim C_1 = 1 (by GL_2 symmetry, WLOG C_1 = <x>!)
    c1_gen = to_sp({(1,0): 1})
    # C_2 must contain x^2 = (2,0)!
    hits_c1 = 0
    for d2 in [1, 2]:
        # subspaces of A_2 containing (2,0)
        subs2 = [[[1,0,0]]] if d2 == 1 else [[[1,0,0], [0,r[0][0],r[0][1]]] for r in all_subspaces(2, 1, p)]
        for s2 in subs2:
            c2_gens = [to_sp({a2_mons[j]: row[j] for j in range(3) if row[j]}) for row in s2]
            # Required in C_3: x * C_2
            # If d2 == 1: x^3=(3,0). If s2 has (0,a,b): also a*x^2*y + b*x*y^2
            for d3 in [1, 2, 3]:
                for s3 in all_subspaces(4, d3, p):
                    # Check x * s2 <= s3
                    # Just include x*s2 automatically by checking span, or simply add all of s3 + x*s2!
                    c3_gens = [to_sp({a3_mons[j]: row[j] for j in range(4) if row[j]}) for row in s3]
                    # Also add x * c2_gens to guarantee C is a subalgebra!
                    xc2 = [to_sp({(a2_mons[j][0]+1, a2_mons[j][1]): row[j] for j in range(3) if row[j]}) for row in s2]
                    h1 = graded_amitsur_H1_sparse(degs, mult, [c1_gen] + c2_gens + xc2 + c3_gens, p, max_check_deg=5)
                    if h1:
                        print(f"  *** HIT k[x,y]/m^4 (p={p}) C1=<x>: s2={s2}, s3={s3}, H1={h1} ***", flush=True)
                        hits_c1 += 1
                        if hits_c1 >= 5: break
                if hits_c1 >= 5: break
            if hits_c1 >= 5: break
        if hits_c1 >= 5: break
    print(f"  k[x,y]/m^4 (p={p}, C1=<x>) exhaustive check done, hits={hits_c1}", flush=True)

# ==========================================================
# 3. Search 2-variable algebras with deg <= 4 and dim <= 11!
# Wait: in Raicu dim 12, A = k[x,y]/(I_4, m^5) with dim I_4 = 3 (dim A_4 = 2)!
# What if dim I_3 = 1 (so dim A_3 = 3) and dim A_4 = 1 or 2 -> dim A = 1+2+3+3+1 = 10 or 11?!
# Or dim I_2 = 1 (e.g. x^2 = 0 -> dim A_2 = 2, A_3 = 2, A_4 = 2 -> dim = 1+2+2+2+2 = 9!)
# Let's test k[x,y]/(I_3, I_4, m^5) and k[x,y]/(I_2, ...) of dim <= 11!
# ==========================================================
print("\n=== 3. Search 2-variable quotients of dim <= 11 (p=2, 3) ===")
p = 2
rng = random.Random(123)
# First test ALL ideals generated by 1 quadratic form (up to GL_2 over F_2: x^2, xy, x^2+xy+y^2)!
for q_name, q_poly in [("x^2", {(2,0): 1}), ("xy", {(1,1): 1}), ("x^2+xy+y^2", {(2,0): 1, (1,1): 1, (0,2): 1})]:
    for max_d in [4, 5]:
        degs, mult, bmons, to_sp = build_poly_alg_sparse(2, max_d, [q_poly], 2)
        print(f"  Testing k[x,y]/({q_name}, m^{max_d+1}) dim={len(degs)}", flush=True)
        # Try random subalgebras C (generated by 2-4 homogeneous elements of degs 1..max_d)
        by_deg_mons = defaultdict(list)
        for m in bmons:
            by_deg_mons[sum(m)].append(m)
        hits = 0
        for trial in range(400):
            # Pick random generators of C (ensure C is closed by adding products!)
            raw_c = []
            for d_c in range(1, max_d + 1):
                if not by_deg_mons[d_c]: continue
                if d_c == 1 and rng.random() < 0.7: continue
                num_g = rng.randint(0, min(2, len(by_deg_mons[d_c])))
                for _ in range(num_g):
                    poly = {m: rng.randint(0, 1) for m in by_deg_mons[d_c]}
                    poly = {m: v for m, v in poly.items() if v}
                    if poly: raw_c.append(poly)
            if not raw_c: continue
            C_gens = [to_sp(cp) for cp in raw_c]
            # Wait: C_gens ALREADY generates a subalgebra C because J_C is generated by delta(c) for algebra generators!
            h1 = graded_amitsur_H1_sparse(degs, mult, C_gens, 2, max_check_deg=max_d + 2)
            if h1:
                print(f"    *** HIT dim={len(degs)} ({q_name}, max_d={max_d}): C_gens={raw_c}, H1={h1} ***", flush=True)
                hits += 1
                if hits >= 3: break

# ==========================================================
# 4. Search 3-variable & 4-variable algebras with m^4 = 0 (dim 6..11)!
# WAIT A SECOND! Look at Venken's mechanism:
# It had C_1 != 0, C_2 != 0, A_3 != 0, H^1_4 != 0!
# What if we take A = k + A_1 + A_2 + A_3 with small (d1, d2, d3) summing to 7..11?!
# Let's test 3-variable quotients k[x,y,z]/(quadrics, cubics, m^4) and 4-variable quotients!
# ==========================================================
print("\n=== 4. Searching 3-variable and 4-variable algebras (m^4 = 0, dim <= 11) ===")
for nvars, target_max_dim in [(3, 11), (4, 11), (5, 11)]:
    hits = 0
    for trial in range(600):
        # Generate random ideal of monomials + sparse binomials in deg 2 and deg 3
        p = 3
        deg2_mons = [mon_of(c, nvars) for c in itertools.combinations_with_replacement(range(nvars), 2)]
        deg3_mons = [mon_of(c, nvars) for c in itertools.combinations_with_replacement(range(nvars), 3)]
        # Pick how many deg2 monomials to kill so dim A_2 is 2..5, and dim A_3 is 1..3
        keep2 = rng.randint(2, min(5, len(deg2_mons)))
        keep3 = rng.randint(1, min(3, len(deg3_mons)))
        if 1 + nvars + keep2 + keep3 > target_max_dim:
            continue
        gens = []
        chosen2 = set(rng.sample(deg2_mons, keep2))
        for m in deg2_mons:
            if m not in chosen2:
                gens.append({m: 1})
        # Occasionally add a binomial in deg 2 instead of killing one
        chosen3 = set(rng.sample(deg3_mons, keep3))
        for m in deg3_mons:
            if m not in chosen3:
                gens.append({m: 1})
        degs, mult, bmons, to_sp = build_poly_alg_sparse(nvars, 3, gens, p)
        if len(degs) > target_max_dim or len(degs) < 5 or degs.count(3) == 0:
            continue
        # Pick random subalgebra generators C_gens (1-2 in deg 1, 1-3 in deg 2, including binomials!)
        by_deg_mons = defaultdict(list)
        for m in bmons:
            by_deg_mons[sum(m)].append(m)
        for c_trial in range(10):
            raw_c = []
            # deg 1 generators
            n1 = rng.randint(0, min(2, nvars - 1))
            for m in rng.sample(by_deg_mons[1], n1):
                raw_c.append({m: 1})
            # deg 2 generators (monomials and binomials!)
            n2 = rng.randint(1, min(3, len(by_deg_mons[2])))
            for _ in range(n2):
                if rng.random() < 0.5 and len(by_deg_mons[2]) >= 2:
                    m1, m2 = rng.sample(by_deg_mons[2], 2)
                    raw_c.append({m1: 1, m2: rng.choice([1, 2])})
                else:
                    m1 = rng.choice(by_deg_mons[2])
                    raw_c.append({m1: 1})
            C_gens = [to_sp(cp) for cp in raw_c]
            h1 = graded_amitsur_H1_sparse(degs, mult, C_gens, p, max_check_deg=4, min_check_deg=3)
            if h1:
                print(f"  *** HIT {nvars}-var dim={len(degs)} (degs={[degs.count(d) for d in range(4)]}) H1={h1} ***", flush=True)
                print(f"      basis={bmons}", flush=True)
                print(f"      C_gens={raw_c}", flush=True)
                hits += 1
                target_max_dim = min(target_max_dim, len(degs))
                break
        if hits >= 5:
            break
    print(f"  {nvars}-var search done, hits={hits}", flush=True)
