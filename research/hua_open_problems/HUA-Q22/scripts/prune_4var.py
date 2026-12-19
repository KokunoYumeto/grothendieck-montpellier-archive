"""
Prune the 4-variable hit A = k[m,n,x,y]/((m,n)^2, (x,y)^3, m^4) with C = <m, n, mx + ny>
(and also C = <m, n, my + nx> / C = <m, n, mx - ny>, etc.) to MINIMUM POSSIBLE DIMENSION!
"""
import itertools
from sparse_amitsur import graded_amitsur_H1_sparse, build_poly_alg_sparse, mon_of

var_names = ['m', 'n', 'x', 'y']
def mstr(m):
    return ''.join(var_names[i]*m[i] for i in range(4)) or '1'

# Base 4-var algebra: (m,n)^2 = 0, (x,y)^3 = 0, deg >= 4 = 0
base_gens = [
    {mon_of((0,0),4): 1}, {mon_of((0,1),4): 1}, {mon_of((1,1),4): 1},
    {mon_of((2,2,2),4): 1}, {mon_of((2,2,3),4): 1}, {mon_of((2,3,3),4): 1}, {mon_of((3,3,3),4): 1},
]

# Test C = <m, n, mx + ny> over p=2, 3, 5, 7!
C_3gen = [
    {mon_of((0,),4): 1},
    {mon_of((1,),4): 1},
    {mon_of((0,2),4): 1, mon_of((1,3),4): 1}, # mx + ny
]
print("=== Base 4-var with C = <m, n, mx + ny> ===")
for p in [2, 3, 5, 7]:
    degs, mult, bmons, to_sp = build_poly_alg_sparse(4, 3, base_gens, p)
    h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in C_3gen], p, max_check_deg=4)
    print(f"  p={p}: dim={len(degs)}, H1={h1}", flush=True)

# Now find ALL MINIMAL monomial/binomial/linear quotients of this 18-dim algebra!
# Wait: in base_gens, deg2 has 7 mons: mx, my, nx, ny, x^2, xy, y^2
# and deg3 has 6 mons: mx^2, mxy, my^2, nx^2, nxy, ny^2.
# Note: killing deg3 mons is completely independent of deg2! Let's first find ALL minimal subsets of deg3 mons!
print("\n=== Step 1: Minimal subsets of deg-3 monomials (keeping all 7 deg-2) ===")
deg3_all = [(1,0,2,0), (1,0,1,1), (1,0,0,2), (0,1,2,0), (0,1,1,1), (0,1,0,2)]
deg2_all = [(1,0,1,0), (1,0,0,1), (0,1,1,0), (0,1,0,1), (0,0,2,0), (0,0,1,1), (0,0,0,2)]

# Exhaustive over all 2^6 = 64 subsets of deg3!
good_deg3 = []
for r in range(1, 7):
    for keep3 in itertools.combinations(deg3_all, r):
        kill3 = [{m: 1} for m in deg3_all if m not in keep3]
        degs, mult, bmons, to_sp = build_poly_alg_sparse(4, 3, base_gens + kill3, 3)
        h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in C_3gen], 3, max_check_deg=4, min_check_deg=4)
        if h1:
            good_deg3.append(keep3)
            print(f"  keep3 (size {r}): {[mstr(m) for m in keep3]} -> dim={len(degs)}, H1={h1}", flush=True)
    if good_deg3:
        break

# Now for each minimal keep3 (AND also allowing deg2 killings simultaneously!), search ALL 2^7 subsets of deg2!
print("\n=== Step 2: Exhaustive over ALL 2^7 subsets of deg2 + minimal deg3 ===")
best_dim = 99
best_examples = []
for keep3 in good_deg3:
    kill3 = [{m: 1} for m in deg3_all if m not in keep3]
    for r2 in range(1, 8):
        for keep2 in itertools.combinations(deg2_all, r2):
            kill2 = [{m: 1} for m in deg2_all if m not in keep2]
            degs, mult, bmons, to_sp = build_poly_alg_sparse(4, 3, base_gens + kill2 + kill3, 3)
            if len(degs) > best_dim:
                continue
            h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in C_3gen], 3, max_check_deg=4, min_check_deg=3)
            if h1:
                if len(degs) < best_dim:
                    best_dim = len(degs)
                    best_examples = []
                best_examples.append((len(degs), [mstr(m) for m in bmons], kill2 + kill3, h1))
                print(f"  *** HIT dim={len(degs)}: basis={[mstr(m) for m in bmons]}, H1={h1} ***", flush=True)

# Step 3: Even MORE! Allow LINEAR relations (not just monomials!) in deg 2 and deg 3!
# Specifically, take the smallest monomial hits and try adding ANY linear relation in deg 1, deg 2, or deg 3!
print(f"\n=== Step 3: Trying linear/binomial relations from best dim={best_dim} ===")
if best_examples:
    dim0, basis0, kills0, _ = best_examples[0]
    cur_gens = base_gens + kills0
    for p in [2, 3, 5, 7]:
        degs, mult, bmons, to_sp = build_poly_alg_sparse(4, 3, cur_gens, p)
        h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in C_3gen], p, max_check_deg=4)
        print(f"  Check best monomial hit over p={p}: dim={len(degs)}, H1={h1}", flush=True)

    # Try adding ANY linear relation in deg 2 or deg 3 (over p=3)
    degs, mult, bmons, to_sp = build_poly_alg_sparse(4, 3, cur_gens, 3)
    for target_deg in [3, 2, 1]:
        mons_d = [m for m in bmons if sum(m) == target_deg]
        print(f"  Testing all linear rels in deg {target_deg} (mons={[mstr(m) for m in mons_d]}):", flush=True)
        for coeffs in itertools.product(range(3), repeat=len(mons_d)):
            if not any(coeffs): continue
            if next(c for c in coeffs if c != 0) != 1: continue
            rel = {m: c for m, c in zip(mons_d, coeffs) if c}
            d2, m2, b2, ts2 = build_poly_alg_sparse(4, 3, cur_gens + [rel], 3)
            h1_2 = graded_amitsur_H1_sparse(d2, m2, [ts2(c) for c in C_3gen], 3, max_check_deg=4, min_check_deg=3)
            if h1_2:
                print(f"    *** SHRINK to dim={len(d2)}! rel={ {mstr(k):v for k,v in rel.items()} }, basis={[mstr(m) for m in b2]}, H1={h1_2} ***", flush=True)

# ALSO test linear relations in deg 3 directly on the full 18-dim base! (e.g. mx^2 = ny^2, or 1-dim A_3!)
print("\n=== Step 4: Testing 1-dimensional A_3 (all linear combinations in deg 3) on 4-var base ===")
# Wait: a 1-dim A_3 means killing a 5-dim subspace of A_3 (equivalently choosing a nonzero linear form A_3 -> k)!
# Even faster: test killing 5 out of 6 or identifying pairs of deg-3 mons!
for keep_one in deg3_all:
    # try making all other deg3 mons multiples of keep_one!
    pass
# Better: test 1-dim A_3 defined by a linear form phi: A_3 -> F_3!
# If A_3 = k * e, then every deg3 mon m_i maps to phi(m_i) * e.
# The ideal in deg 3 is ker(phi)!
hits_1dim_A3 = 0
for phi in itertools.product(range(3), repeat=6):
    if not any(phi): continue
    if next(c for c in phi if c != 0) != 1: continue
    # Build kernel generators of phi
    piv = next(i for i, c in enumerate(phi) if c != 0)
    rels3 = []
    for i in range(6):
        if i == piv: continue
        if phi[i] == 0:
            rels3.append({deg3_all[i]: 1})
        else:
            rels3.append({deg3_all[i]: 1, deg3_all[piv]: (-phi[i]) % 3})
    d2, m2, b2, ts2 = build_poly_alg_sparse(4, 3, base_gens + rels3, 3)
    h1_2 = graded_amitsur_H1_sparse(d2, m2, [ts2(c) for c in C_3gen], 3, max_check_deg=4, min_check_deg=4)
    if h1_2:
        print(f"  *** 1-dim A_3 HIT! phi={phi} ({[(mstr(m),c) for m,c in zip(deg3_all,phi) if c]}), dim={len(d2)}, H1={h1_2} ***", flush=True)
        hits_1dim_A3 += 1
        # Immediately try shrinking deg 2 on this hit!
        for r2 in range(1, 7):
            found_r2 = False
            for keep2 in itertools.combinations(deg2_all, r2):
                kill2 = [{m: 1} for m in deg2_all if m not in keep2]
                d3, m3, b3, ts3 = build_poly_alg_sparse(4, 3, base_gens + rels3 + kill2, 3)
                h1_3 = graded_amitsur_H1_sparse(d3, m3, [ts3(c) for c in C_3gen], 3, max_check_deg=4, min_check_deg=3)
                if h1_3:
                    print(f"      -> SHRUNK to dim={len(d3)}! basis={[mstr(m) for m in b3]}, H1={h1_3}", flush=True)
                    found_r2 = True
                    break
            if found_r2: break
        if hits_1dim_A3 >= 5: break
print(f"Step 4 done: hits_1dim_A3={hits_1dim_A3}", flush=True)
