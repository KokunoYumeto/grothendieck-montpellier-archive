"""
Search for H^1(A/C, G_a) != 0 with dim C = 3 (C = k[m,n]/(m,n)^2) or dim C = 4,
and total dim A in {7, 8, 9, 10, 11}!

Idea 1: Take A = k[m, n, x, y] / ((m, n)^2, mx + ny, ...), C = <m, n> (dim C = 3)!
Idea 2: Take ANY quotient of k[m, n, x, y] / ((m, n)^2, (x, y)^3, m^4) with C = <m, n> (dim C = 3)!
Idea 3: Also test 3 variables (m, n, x) with weighted or standard grading, and 2 variables with dim <= 11!
Idea 4: General (even ungraded!) search over C = k[m,n]/(m,n)^2 extensions of dim 7, 8, 9, 10, 11!
"""
import itertools, random
from collections import defaultdict
from sparse_amitsur import graded_amitsur_H1_sparse, build_poly_alg_sparse, mon_of

var4 = ['m', 'n', 'x', 'y']
def m4(m): return ''.join(var4[i]*m[i] for i in range(4)) or '1'

# ==========================================================
# IDEA 1: C = <m, n> (dim C = 3!) inside A = k[m,n,x,y] / ((m,n)^2, mx + ny, ...)
# ==========================================================
print("=== IDEA 1: C = <m, n> (dim C = 3) inside k[m,n,x,y]/((m,n)^2, mx+ny, deg>=4) ===", flush=True)
base4 = [
    {mon_of((0,0),4): 1}, {mon_of((0,1),4): 1}, {mon_of((1,1),4): 1}, # (m,n)^2 = 0
    {mon_of((0,2),4): 1, mon_of((1,3),4): 1}, # mx + ny = 0
]
C_mn = [{mon_of((0,),4): 1}, {mon_of((1,),4): 1}]

for p in [2, 3, 5]:
    # First without killing (x,y)^3
    degs, mult, bmons, to_sp = build_poly_alg_sparse(4, 3, base4, p)
    h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in C_mn], p, max_check_deg=5)
    print(f"  No (x,y)^3 kill (p={p}): dim={len(degs)}, H1={h1}", flush=True)
    # With (x,y)^3 = 0
    xy3 = [{mon_of(c,4): 1} for c in itertools.combinations_with_replacement([2,3], 3)]
    degs, mult, bmons, to_sp = build_poly_alg_sparse(4, 3, base4 + xy3, p)
    h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in C_mn], p, max_check_deg=5)
    print(f"  With (x,y)^3=0 (p={p}): dim={len(degs)}, H1={h1}", flush=True)

# Try degree 4 too (max_deg=4)!
print("\n=== IDEA 1b: Same with max_deg = 4 (m^5 = 0) ===", flush=True)
for p in [2, 3]:
    xy3 = [{mon_of(c,4): 1} for c in itertools.combinations_with_replacement([2,3], 3)]
    # Wait: if (x,y)^3 = 0, then deg 4 has m*(x,y)^3 = 0 so deg 4 is empty!
    # Instead kill (x,y)^4!
    xy4 = [{mon_of(c,4): 1} for c in itertools.combinations_with_replacement([2,3], 4)]
    degs, mult, bmons, to_sp = build_poly_alg_sparse(4, 4, base4 + xy4, p)
    h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in C_mn], p, max_check_deg=5)
    print(f"  With (x,y)^4=0, max_deg=4 (p={p}): dim={len(degs)}, H1={h1}", flush=True)

# ==========================================================
# IDEA 2: C = <m, n> (dim C = 3) with TWO relations in deg 2 (e.g. mx+ny=0 AND my=0 or nx=0 or x^2=0)!
# ==========================================================
print("\n=== IDEA 2: C = <m, n> with random/systematic ideals in k[m,n,x,y]/((m,n)^2, m^4) ===", flush=True)
p = 3
mn2 = [{mon_of((0,0),4): 1}, {mon_of((0,1),4): 1}, {mon_of((1,1),4): 1}]
xy3 = [{mon_of(c,4): 1} for c in itertools.combinations_with_replacement([2,3], 3)]
deg2_mn = [(1,0,1,0), (1,0,0,1), (0,1,1,0), (0,1,0,1)] # mx, my, nx, ny
deg2_xy = [(0,0,2,0), (0,0,1,1), (0,0,0,2)] # x^2, xy, y^2
deg2_all = deg2_mn + deg2_xy

rng = random.Random(2026)
hits2 = 0
for trial in range(1500):
    # Pick 1, 2, or 3 linear relations in deg2_all (mostly involving mx,my,nx,ny!)
    rels = list(mn2) + list(xy3)
    n_rels = rng.randint(1, 4)
    for _ in range(n_rels):
        poly = {}
        for m in rng.sample(deg2_all, rng.randint(1, 3)):
            poly[m] = rng.randint(1, p-1)
        rels.append(poly)
    # Optionally kill some deg 3 mons too
    degs, mult, bmons, to_sp = build_poly_alg_sparse(4, 3, rels, p)
    if len(degs) > 12 or len(degs) < 5:
        continue
    h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in C_mn], p, max_check_deg=5, min_check_deg=2)
    if h1:
        print(f"  *** HIT C=<m,n>! dim={len(degs)}, H1={h1}, basis={[m4(m) for m in bmons]} ***", flush=True)
        print(f"      rels={rels[7:]}", flush=True)
        hits2 += 1
        if hits2 >= 5: break
print(f"IDEA 2 done: hits={hits2}", flush=True)

# ==========================================================
# IDEA 3: What about k[m, n, x, y, z] with C = <m, n> (dim C = 3)?!
# Wait: in 3 variables x,y,z + m,n, we have MORE relations like mx=ny, mz=...
# ==========================================================
print("\n=== IDEA 3: C = <m, n> inside k[m,n,x,y,z]/((m,n)^2, ...) ===", flush=True)
mn2_5 = [{mon_of((0,0),5): 1}, {mon_of((0,1),5): 1}, {mon_of((1,1),5): 1}]
xyz2_5 = [{mon_of(c,5): 1} for c in itertools.combinations_with_replacement([2,3,4], 3)]
C_mn5 = [{mon_of((0,),5): 1}, {mon_of((1,),5): 1}]
deg2_mn5 = [mon_of((i, j), 5) for i in [0,1] for j in [2,3,4]] # mx,my,mz,nx,ny,nz
deg2_xyz5 = [mon_of(c, 5) for c in itertools.combinations_with_replacement([2,3,4], 2)]
hits3 = 0
for trial in range(1000):
    rels = list(mn2_5) + list(xyz2_5)
    # Kill most of deg2_xyz5 so dim stays <= 11!
    for m in rng.sample(deg2_xyz5, rng.randint(3, 6)):
        rels.append({m: 1})
    # Add 2-4 relations among deg2_mn5
    for _ in range(rng.randint(2, 4)):
        poly = {m: rng.randint(1, 2) for m in rng.sample(deg2_mn5, rng.randint(1, 3))}
        rels.append(poly)
    degs, mult, bmons, to_sp = build_poly_alg_sparse(5, 3, rels, 3)
    if len(degs) > 12 or len(degs) < 6:
        continue
    h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in C_mn5], 3, max_check_deg=4, min_check_deg=2)
    if h1:
        print(f"  *** HIT 5-var C=<m,n>! dim={len(degs)}, H1={h1} ***", flush=True)
        hits3 += 1
        if hits3 >= 5: break
print(f"IDEA 3 done: hits={hits3}", flush=True)

# ==========================================================
# IDEA 4: WAIT A SECOND!! Check 12-dim A = k[m,n]/(m,n)^2 x k[x,y]/(x^2,y^2)
# with WEIGHTED grading or killing a NON-HOMOGENEOUS element?!
# Wait: what if we drop the grading on A (just general ungraded local Artin algebra of dim <= 11!)?!
# First test: in 3 variables (x, y, z) with WEIGHTED grading, e.g. deg(x)=1, deg(y)=1, deg(z)=2 (or deg(m)=2, deg(n)=2, deg(x)=1, deg(y)=1)?!
# WAIT A SECOND!! Look at A = k[m,n]/(m,n)^2 x k[x,y]/(x^2,y^2) again!
# What if we deform x^2 = m, y^2 = n?!
# CHECK THAT!!
# If m = x^2 and n = y^2, then A is generated by ONLY TWO VARIABLES x, y!!
# Let's check A = k[x, y] / I with m = x^2, n = y^2, and C = <x^2, y^2, x^3 + y^3>!!
# ==========================================================
print("\n=== IDEA 4: Substituting m=x^2, n=y^2 (and variants!) into 12-dim tensor product! ===", flush=True)
# Wait: in k[x,y], if m=x^2, n=y^2:
#   (m,n)^2 = (x^4, x^2*y^2, y^4) = 0!
#   Wait: in the tensor product we ALSO had x^2=0, y^2=0, which conflicts with m=x^2, n=y^2.
#   Instead, in k[x, y]: what are the monomials of k[x,y] / (x^4, x^2 y^2, y^4, m^5)?
#   dim = 12: 1; x,y; x^2,xy,y^2; x^3,x^2y,xy^2,y^3; x^3y,xy^3!
#   And try C = <x^2, y^2, x^3 + y^3>, or C = <x^2, xy, ...>, or ANY C in ALL 2-var quotients of dim <= 11!
for name, igens, cgens in [
    ("x^4, x^2y^2, y^4; C=<x^2,y^2,x^3+y^3>",
     [{(4,0):1}, {(2,2):1}, {(0,4):1}],
     [{(2,0):1}, {(0,2):1}, {(3,0):1, (0,3):1}]),
    ("x^4, x^2y^2, y^4; C=<x^2,y^2,x^2y+xy^2>",
     [{(4,0):1}, {(2,2):1}, {(0,4):1}],
     [{(2,0):1}, {(0,2):1}, {(2,1):1, (1,2):1}]),
    ("x^4, x^2y^2, y^4; C=<x^2,xy,y^3>",
     [{(4,0):1}, {(2,2):1}, {(0,4):1}],
     [{(2,0):1}, {(1,1):1}, {(0,3):1}]),
    ("x^4, x^3y, y^4; C=<x^2,y^2,x^2y+xy^2>",
     [{(4,0):1}, {(3,1):1}, {(0,4):1}],
     [{(2,0):1}, {(0,2):1}, {(2,1):1, (1,2):1}]),
]:
    for p in [2, 3, 5]:
        degs, mult, bmons, to_sp = build_poly_alg_sparse(2, 4, igens, p)
        h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in cgens], p, max_check_deg=6)
        if h1:
            print(f"  *** HIT {name} (p={p}): dim={len(degs)}, H1={h1} ***", flush=True)

# ==========================================================
# IDEA 5: Systematic search over 2-variable graded quotients of dim 8..11 (max_deg=4 and max_deg=5)!
# In max_deg=4, k[x,y]/m^5 has dim 15 (hilbert 1,2,3,4,5).
# To get dim <= 11, kill 4..7 forms in deg 2, 3, 4!
# Specifically test ALL Hilbert functions with sum <= 11:
#   (1, 2, 3, 3, 2) = 11
#   (1, 2, 3, 3, 1) = 10
#   (1, 2, 3, 2, 2) = 10
#   (1, 2, 3, 4, 1) = 11  <-- LOOK! Raicu was (1,2,3,4,2)=12! What about (1,2,3,4,1)=11?!
# ==========================================================
print("\n=== IDEA 5: Testing Hilbert (1,2,3,4,1) [dim 11] and (1,2,3,3,2) [dim 11] in 2 variables! ===", flush=True)
# For (1,2,3,4,1), A_4 is 1-dimensional, defined by ANY nonzero linear form phi: k[x,y]_4 -> F_p!
# And C_1 = 0, C_2 has dim 2, C_3 has dim 1 (just like Raicu!).
p = 3
deg4_2v = [(4,0), (3,1), (2,2), (1,3), (0,4)]
deg3_2v = [(3,0), (2,1), (1,2), (0,3)]
deg2_2v = [(2,0), (1,1), (0,2)]

# Test Raicu's C = <x^2, xy - y^2, y^3> with EVERY possible 1-dim A_4 over F_3 (all (3^5-1)/2 = 121 choices)!
C_raicu = [{(2,0): 1}, {(1,1): 1, (0,2): -1}, {(0,3): 1}]
hits5a = 0
for phi in itertools.product(range(p), repeat=5):
    if not any(phi): continue
    if next(c for c in phi if c != 0) != 1: continue
    piv = next(i for i, c in enumerate(phi) if c != 0)
    rels4 = []
    for i in range(5):
        if i == piv: continue
        if phi[i] == 0:
            rels4.append({deg4_2v[i]: 1})
        else:
            rels4.append({deg4_2v[i]: 1, deg4_2v[piv]: (-phi[i]) % p})
    degs, mult, bmons, to_sp = build_poly_alg_sparse(2, 4, rels4, p)
    h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in C_raicu], p, max_check_deg=5, min_check_deg=4)
    if h1:
        print(f"  *** HIT (1,2,3,4,1) dim=11 with Raicu C! phi={phi}, H1={h1} ***", flush=True)
        hits5a += 1
        if hits5a >= 5: break
print(f"IDEA 5a (Raicu C + ALL 121 1-dim A_4 over F_3): hits={hits5a}", flush=True)

# ALSO test with DIFFERENT C (not just Raicu's!) on random 1-dim A_4 and (1,2,3,3,2)!
hits5b = 0
for trial in range(1000):
    # Pick random C: 2 gens in deg 2, 1 gen in deg 3 (OR 1 in deg 1, etc.)
    c_gens = []
    # Pick 2 independent forms in deg 2
    for _ in range(2):
        poly = {m: rng.randint(0, p-1) for m in deg2_2v}
        poly = {k: v for k, v in poly.items() if v}
        if poly: c_gens.append(poly)
    poly3 = {m: rng.randint(0, p-1) for m in deg3_2v}
    poly3 = {k: v for k, v in poly3.items() if v}
    if poly3: c_gens.append(poly3)
    if len(c_gens) < 3: continue
    # Pick random 1-dim A_4 (or kill 1 deg-3 form + 2 deg-4 forms)
    if trial % 2 == 0:
        phi = [rng.randint(0, p-1) for _ in range(5)]
        if not any(phi): continue
        piv = next(i for i, c in enumerate(phi) if c != 0)
        rels = []
        for i in range(5):
            if i == piv: continue
            if phi[i] == 0: rels.append({deg4_2v[i]: 1})
            else: rels.append({deg4_2v[i]: 1, deg4_2v[piv]: (-phi[i]*pow(phi[piv], p-2, p)) % p})
    else:
        # Kill 1 deg-3 form -> (1,2,3,3,<=3), plus kill 1 or 2 deg-4 forms -> dim 10 or 11!
        r3 = {m: rng.randint(0, p-1) for m in deg3_2v}
        r3 = {k: v for k, v in r3.items() if v}
        if not r3: continue
        rels = [r3]
        for _ in range(rng.randint(1, 2)):
            r4 = {m: rng.randint(0, p-1) for m in deg4_2v}
            r4 = {k: v for k, v in r4.items() if v}
            if r4: rels.append(r4)
    degs, mult, bmons, to_sp = build_poly_alg_sparse(2, 4, rels, p)
    if len(degs) > 11 or len(degs) < 6: continue
    h1 = graded_amitsur_H1_sparse(degs, mult, [to_sp(c) for c in c_gens], p, max_check_deg=5, min_check_deg=4)
    if h1:
        print(f"  *** HIT 2-var dim={len(degs)} (degs={[degs.count(d) for d in range(5)]}) H1={h1} ***", flush=True)
        print(f"      rels={rels}", flush=True)
        print(f"      C_gens={c_gens}", flush=True)
        hits5b += 1
        if hits5b >= 5: break
print(f"IDEA 5b done: hits={hits5b}", flush=True)
