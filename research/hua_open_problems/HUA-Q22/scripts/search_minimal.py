"""
Systematic search for minimal-length graded local Artin k-algebras A with
a graded subalgebra C such that H^1(A/C, G_a) != 0.

Part A: Greedy minimization of Venken's 33-dim example (killing monomials one by one).
Part B: Greedy minimization of Raicu's 12-dim example (and testing all 2-var quotients).
Part C: Search over m^3 = 0 algebras (A = k + A1 + A2) of small dimension (dim 5..12)
        for H^1_3 != 0 or H^1_4 != 0!
Part D: Search over small 2-variable and 3-variable algebras (dim 5..11).
"""
import itertools, random
from collections import defaultdict
from fast_amitsur import graded_amitsur_H1, build_poly_alg, mon_of

# ==========================================================
# PART A: Start from full Venken (dim 33) and greedily prune
# ==========================================================
print("=== PART A: Greedy pruning of Venken's 33-dim algebra (p=3) ===")
# Variables: m=0, n=1, x=2, y=3, z=4, w=5
# Venken's ideal I: M^2, MN, N^2, X^3, Y^3, Z^3, W^3, YZ, NY, MZ, NXY, MYW, and all deg-3 in X,Y,Z,W
# Wait: also note A vanishes in deg >= 4!
def venken_base_gens():
    gens = []
    # M^2, MN, N^2
    for t in [(0,0), (0,1), (1,1)]:
        gens.append({mon_of(t, 6): 1})
    # YZ, NY, MZ
    for t in [(3,4), (1,3), (0,4)]:
        gens.append({mon_of(t, 6): 1})
    # NXY, MYW
    for t in [(1,2,3), (0,3,5)]:
        gens.append({mon_of(t, 6): 1})
    # all deg 3 in X,Y,Z,W (indices 2,3,4,5)
    for comb in itertools.combinations_with_replacement([2,3,4,5], 3):
        gens.append({mon_of(comb, 6): 1})
    return gens

C_v6 = [
    {mon_of((0,),6): 1},
    {mon_of((1,),6): 1},
    {mon_of((0,2),6): 1},
    {mon_of((1,5),6): 1},
    {mon_of((0,3),6): 1, mon_of((1,4),6): -1},
]

# Verify full Venken first (max_deg=3, since deg 4 is 0 in Venken? Wait: M*deg3 is 0 since deg3 in XYZW is 0!)
vg = venken_base_gens()
degs, mult, bmons, to_sp = build_poly_alg(6, 3, vg, 3)
print(f"Full Venken: dim={len(degs)}, deg counts={[degs.count(d) for d in range(4)]}")
# Only check degree 4 of H^1 (where mxy x w lives!)
h1_v = graded_amitsur_H1(degs, mult, [to_sp(cp) for cp in C_v6], 3, max_check_deg=4)
print(f"Full Venken H1 (up to deg 4): {h1_v}")

# Now greedily kill monomials from highest degree down!
cur_gens = list(vg)
var_names = ['m','n','x','y','z','w']
def mon_str(m):
    s = ''.join(var_names[i]*m[i] for i in range(6))
    return s or '1'

for target_deg in [3, 2, 1]:
    changed = True
    while changed:
        changed = False
        degs, mult, bmons, to_sp = build_poly_alg(6, 3, cur_gens, 3)
        cands = [m for m in bmons if sum(m) == target_deg]
        for m in cands:
            test_gens = cur_gens + [{m: 1}]
            d2, m2, b2, ts2 = build_poly_alg(6, 3, test_gens, 3)
            h1_2 = graded_amitsur_H1(d2, m2, [ts2(cp) for cp in C_v6], 3, max_check_deg=4)
            if h1_2:
                cur_gens = test_gens
                print(f"  Killed {mon_str(m)} (deg {target_deg}) -> dim={len(d2)}, H1={h1_2}")
                changed = True
                break

degs, mult, bmons, to_sp = build_poly_alg(6, 3, cur_gens, 3)
print(f"After monomial pruning of Venken: dim={len(degs)}, basis={[mon_str(m) for m in bmons]}")

# Now try killing linear binomials (identifications of basis elements of same degree!)
for target_deg in [1, 2, 3]:
    changed = True
    while changed:
        changed = False
        degs, mult, bmons, to_sp = build_poly_alg(6, 3, cur_gens, 3)
        cands = [m for m in bmons if sum(m) == target_deg]
        found = False
        for i in range(len(cands)):
            for j in range(i+1, len(cands)):
                for sign in [1, -1]:
                    test_gens = cur_gens + [{cands[i]: 1, cands[j]: sign}]
                    d2, m2, b2, ts2 = build_poly_alg(6, 3, test_gens, 3)
                    h1_2 = graded_amitsur_H1(d2, m2, [ts2(cp) for cp in C_v6], 3, max_check_deg=4)
                    if h1_2:
                        cur_gens = test_gens
                        op = '+' if sign == 1 else '-'
                        print(f"  Added {mon_str(cands[i])} {op} {mon_str(cands[j])} = 0 -> dim={len(d2)}, H1={h1_2}")
                        changed = True
                        found = True
                        break
                if found: break
            if found: break

degs, mult, bmons, to_sp = build_poly_alg(6, 3, cur_gens, 3)
print(f"After binomial pruning of Venken: dim={len(degs)}, basis={[mon_str(m) for m in bmons]}")
for p_test in [2, 3, 5, 7]:
    d_t, m_t, b_t, ts_t = build_poly_alg(6, 3, cur_gens, p_test)
    h1_t = graded_amitsur_H1(d_t, m_t, [ts_t(cp) for cp in C_v6], p_test, max_check_deg=4)
    print(f"  Check p={p_test}: dim={len(d_t)}, H1={h1_t}")

# ==========================================================
# PART B: Search m^3 = 0 algebras (A = k + A1 + A2) for H^1 != 0!
# ==========================================================
print("\n=== PART B: Searching m^3 = 0 algebras (A = k + A1 + A2) ===")
# Wait: for A = k + A1 + A2, can H^1_3 != 0 or H^1_4 != 0?
# Wait: in A = k + A1 + A2, we need C = k + C1 + C2 with C1*C1 <= C2.
# Note that to NOT split as a C-module, we need something like c1 * a1 in C2!
# Test random and structured m^3=0 algebras with dim A1 in [3,4,5], dim A2 in [2,3,4,5]!
def test_m3_zero(d1, d2, c1, c2, mult_table, p=3):
    # Basis: 0 is 1; 1..d1 is A1 (first c1 are C1); d1+1..d1+d2 is A2 (first c2 are C2)
    n = 1 + d1 + d2
    degs = [0] + [1]*d1 + [2]*d2
    mult = [[{} for _ in range(n)] for _ in range(n)]
    for i in range(n):
        mult[0][i] = {i: 1}
        mult[i][0] = {i: 1}
    for i in range(d1):
        for j in range(d1):
            res = {}
            for k in range(d2):
                val = mult_table[i][j][k] % p
                if val:
                    res[1 + d1 + k] = val
            mult[1 + i][1 + j] = res
    C_gens = [(1, {1 + i: 1}) for i in range(c1)] + [(2, {1 + d1 + k: 1}) for k in range(c2)]
    h1 = graded_amitsur_H1(degs, mult, C_gens, p, max_check_deg=4)
    return h1

rng = random.Random(42)
best_m3 = 999
for d1, d2, c1, c2 in [
    (3, 2, 1, 2), (3, 2, 2, 1), (3, 2, 2, 2),
    (3, 3, 1, 2), (3, 3, 2, 2), (3, 3, 2, 3),
    (4, 2, 2, 2), (4, 3, 2, 2), (4, 3, 2, 3),
    (4, 4, 2, 2), (4, 4, 2, 3), (4, 4, 3, 3),
    (5, 3, 2, 3), (5, 4, 2, 3), (5, 4, 2, 4),
    (6, 4, 2, 3), (6, 4, 2, 4), (6, 5, 2, 3),
]:
    if 1 + d1 + d2 >= best_m3:
        continue
    hits = 0
    for trial in range(150):
        # random symmetric bilinear map A1 x A1 -> A2 with C1*C1 <= C2
        # (sparse bias helps!)
        mt = [[[0]*d2 for _ in range(d1)] for _ in range(d1)]
        sparse_prob = 0.35 if trial % 2 == 0 else 0.7
        for i in range(d1):
            for j in range(i, d1):
                max_k = c2 if (i < c1 and j < c1) else d2
                # In Venken, C1*C1 = 0! Try C1*C1 = 0 on half the trials
                if i < c1 and j < c1 and trial % 3 != 0:
                    continue
                for k in range(max_k):
                    if rng.random() < sparse_prob:
                        val = rng.choice([1, 2])
                        mt[i][j][k] = val
                        mt[j][i][k] = val
        h1 = test_m3_zero(d1, d2, c1, c2, mt, p=3)
        if h1:
            hits += 1
            best_m3 = min(best_m3, 1 + d1 + d2)
            print(f"  m^3=0 HIT! dim={1+d1+d2} (d1={d1},d2={d2},c1={c1},c2={c2}), H1={h1}")
            # print multiplication table!
            for i in range(d1):
                for j in range(i, d1):
                    nz = [(k, mt[i][j][k]) for k in range(d2) if mt[i][j][k]]
                    if nz:
                        print(f"    e{i+1}*e{j+1} = {nz}")
            break
    if hits == 0 and (1 + d1 + d2) <= 10:
        print(f"  m^3=0 (d1={d1},d2={d2},c1={c1},c2={c2}, dim={1+d1+d2}): 0/150 hits")
