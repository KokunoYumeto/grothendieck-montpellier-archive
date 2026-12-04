"""Independent exact reconstructions for the whole unit 070.

Counts are made from finite sets and their ordered differences.  This is not a
Lean execution or a proof of unbounded dimension.  The chapter supplies proofs;
these cases check signs, attainment, endpoint ranges, holes and finite tables.
"""
from __future__ import annotations

from itertools import combinations
from pathlib import Path
from fractions import Fraction
import hashlib
import json
import time

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / "book"
MAIN = BOOK / "chapters/070_ternary_additive_spectra.tex"
START = time.monotonic()
RECORDS = []
CACHE = {}


def record(name, **data):
    RECORDS.append({"name": name, "status": "PASS", **data})


def space(p, n):
    if (p, n) in CACHE:
        return CACHE[p, n]
    size = p**n
    coords = [tuple((a // p**i) % p for i in range(n)) for a in range(size)]
    add = [[sum(((a[i] + b[i]) % p) * p**i for i in range(n))
            for b in coords] for a in coords]
    diff = [[sum(((a[i] - b[i]) % p) * p**i for i in range(n))
             for b in coords] for a in coords]
    CACHE[p, n] = (size, add, diff)
    return CACHE[p, n]


def overlap(B, diff):
    out = [0] * len(diff)
    for x in B:
        for y in B:
            out[diff[x][y]] += 1
    return out


def power_ceiling(x, p=3):
    h = 1
    while h < x:
        h *= p
    return h


def cost(t, N, p=3):
    return max(0, t - ((p - 1) // 2) * (N // p), 2 * t - N)


def integer_interval(a, b):
    return set(range(a, b + 1))


def all_low_dimension_spectra():
    totals = {"ordered_set_pairs": 0, "overlap_vectors": 0,
              "sidon_profiles": 0, "subspace_profiles": 0,
              "endpoint_checks": 0, "spectrum_reflections": 0,
              "global_hole_tests": 0, "direction_selection_tests": 0}
    plane = None
    for n in (1, 2):
        N, add, diff = space(3, n)
        M = N // 3
        subsets = [[x for x in range(N) if mask >> x & 1] for mask in range(1 << N)]
        cards = [len(A) for A in subsets]
        spectra = [[set() for _ in range(N + 1)] for _ in range(N + 1)]
        schur = [set() for _ in range(N + 1)]
        vectors = []
        for bmask, B in enumerate(subsets):
            t = len(B)
            w = overlap(B, diff)
            vectors.append(w)
            assert w[0] == t and sum(w) == t*t
            assert all(w[a] == w[diff[0][a]] for a in range(N))
            comp = [x for x in range(N) if not bmask >> x & 1]
            wc = overlap(comp, diff)
            assert all(wc[a] == N - 2*t + w[a] for a in range(N))
            totals["overlap_vectors"] += 1
            local = [set() for _ in range(N + 1)]
            scores = [0] * (1 << N)
            for amask, A in enumerate(subsets):
                if amask:
                    bit = amask & -amask
                    a = bit.bit_length() - 1
                    scores[amask] = scores[amask ^ bit] + w[a]
                s = cards[amask]
                value = scores[amask]
                spectra[s][t].add(value)
                local[s].add(value)
                if n == 2 and s in (4, 5):
                    u = max((x for x in A if x != 0), key=lambda x: w[x])
                    exceptional = {0, u, diff[0][u]}
                    v = max((x for x in A if x not in exceptional), key=lambda x: w[x])
                    assert v not in exceptional
                    assert value <= t + 2*w[u] + (s-3)*w[v]
                    totals["direction_selection_tests"] += 1
                totals["ordered_set_pairs"] += 1
            schur[t].add(scores[bmask])
            if t and all(v <= 1 for v in w[1:]):
                d = t*(t-1)
                z = N-1-d
                for s in range(N+1):
                    expected = integer_interval(max(0, s-z), min(s, d))
                    expected |= {t+x for x in integer_interval(max(0, s-1-z), min(s-1, d))}
                    assert local[s] == expected
                totals["sidon_profiles"] += 1
            if 0 in B and all(add[x][y] in B for x in B for y in B):
                for s in range(N+1):
                    expected = {j*t for j in range(max(0, s-(N-t)), min(s,t)+1)}
                    assert local[s] == expected
                totals["subspace_profiles"] += 1
        for s in range(N+1):
            for t in range(N+1):
                S = spectra[s][t]
                f, g = min(S), max(S)
                assert S == {t*t-v for v in spectra[N-s][t]}
                assert spectra[s][N-t] == {s*(N-2*t)+v for v in S}
                totals["spectrum_reflections"] += 2
                if s <= 2*M:
                    assert f == s*cost(t,N)
                    totals["endpoint_checks"] += 1
                if s >= M:
                    assert g == t*t-(N-s)*cost(t,N)
                    totals["endpoint_checks"] += 1
                if s:
                    assert (g == s*t) == (t % power_ceiling(s) == 0)
                    totals["endpoint_checks"] += 1
                if t:
                    assert (g == t*t) == (s >= power_ceiling(t))
                    totals["endpoint_checks"] += 1
                if 1 <= s <= 3:
                    assert g == s*t-(s-1)*(0 if t%3==0 else 1)
                    totals["endpoint_checks"] += 1
                u = N-s
                if u and t % power_ceiling(u) == 0:
                    assert f == t*t-u*t
                    totals["endpoint_checks"] += 1
                if s >= 3 and s == power_ceiling(s) and 0 < t < N and t % s == 0:
                    holes = set(range(s*t-s+1, s*t))
                    assert not (holes & S)
                    assert min(S) <= s*t-s and max(S) == s*t
                    totals["global_hole_tests"] += len(holes)
        for t in range(N+1):
            if t <= 2*M:
                assert min(schur[t]) == t*max(0,t-M)
            if t >= M:
                target = M*M+2*(t-M)**2 if t<=2*M else 3*t*t-3*N*t+N*N
                assert max(schur[t]) == target
            if t % 3 == 0:
                assert t-1 not in spectra[1][t]
                totals["global_hole_tests"] += 1
        if n == 2:
            assert spectra[2][3] == {0,1,2,3,4,6}
            assert spectra[2][2] == {0,1,2,3}
            assert spectra[7][2] == {1,2,3,4}
            plane = (subsets, vectors, spectra)
    record("complete F3 and F3^2 spectra, all original endpoint regimes and identities", **totals)
    record("Schur extrema in both complete small spaces; missing-five and two-point spectra",
           schur_sets=520, missing_five_spectrum=[0,1,2,3,4,6])
    return plane


D = {4: [0,3,4,3,5,5,3,4,3], 5: [0,4,6,6,8,8,6,6,4]}


def plane_deficits(plane):
    subsets, vectors, _ = plane
    for s in (4,5):
        maxima = [-1]*10
        for B,w in zip(subsets,vectors):
            m=len(B); score=m+2*w[1]+(s-3)*w[3]
            maxima[m]=max(maxima[m],score)
            assert score <= s*m-D[s][m%9]
        assert maxima == [s*m-D[s][m%9] for m in range(10)]
        for x in range(9):
            for y in range(9):
                assert D[s][(x+y)%9] <= D[s][x]+D[s][y]
        for r in range(9):
            assert s*r-D[s][r] == r*r-(9-s)*max(0,r-3,2*r-9)
        for i in range(10):
            for j in range(10):
                for k in range(10):
                    assert D[s][(i+j+k)%9] <= D[s][i%9]+D[s][j%9]+D[s][k%9]
    record("complete nine-point weighted plane calculation and residue aggregation",
           plane_scores=1024, pair_subadditivity_checks=162,
           three_fibre_occupancy_vectors=2000, deficit_rows=D)


def low_rank_high_dimension_cases():
    N, _, diff = space(3,3)
    tested=0; maxima_checks=0; interior_checks=0
    for size in range(5):
        for B0 in combinations(range(N),size):
            B0=set(B0)
            for B in (B0,set(range(N))-B0):
                w=overlap(B,diff); t=len(B); order=sorted(w,reverse=True)
                for s in (4,5):
                    assert sum(order[:s]) <= s*t-D[s][t%9]
                    maxima_checks+=1
                for s in range(4,9):
                    if t%9:
                        assert sum(order[:s]) <= min(t*t,s*t-s+1)
                        interior_checks+=1
                tested+=1
    record("all F3^3 sets of at most four points and their actual complements",
           point_sets=tested, four_five_top_sum_checks=maxima_checks,
           stabilizer_upper_bound_checks=interior_checks)


def plane_witness(r):
    if r<=3:
        return set(range(r))
    if r==4:
        return {0,1,2,3}
    return set(range(9))-plane_witness(9-r)


def sharp_four_five_witnesses():
    N,_,diff=space(3,3); cases=0
    for t in range(N+1):
        q,r=divmod(t,9)
        B=set(range(q*9))
        B|={9*q+x for x in plane_witness(r)}
        assert len(B)==t
        w=overlap(B,diff)
        for s,A in [(4,{0,1,2,3}),(5,{0,1,2,3,6})]:
            assert sum(w[a] for a in A)==s*t-D[s][t%9]
            cases+=1
    B=set(range(9))|{9,10,11,12};w=overlap(B,diff)
    assert (w[0],w[1],w[3])==(13,12,10)
    assert all(w[a]==4 for a in range(9,27))
    assert 13+2*12+10==47 and 13+2*12+2*10==57
    record("explicit full-plane plus partial-plane witnesses at every size in F3^3",
           attaining_pairs=cases, worked_overlaps=[13,12,10], maxima=[47,57])


def layer_set(p,n,m,T):
    M=p**(n-1);q=(p-1)//2
    order=list(range(0,p,2))+list(range(1,p,2))
    return {x+M*y for y in order[:m] for x in range(M)} | {x+M*order[m] for x in T}


def odd_prime_layers_and_cycles():
    cycle_masks=0; layer_models=0; directions=0
    for p in (3,5,7,11,13):
        minima=[p+1]*(p+1)
        for mask in range(1<<p):
            k=mask.bit_count()
            edges=sum(bool(mask>>i&1) and bool(mask>>((i+1)%p)&1) for i in range(p))
            minima[k]=min(minima[k],edges)
            assert edges>=max(0,k-(p-1)//2,2*k-p)
            cycle_masks+=1
        assert minima==[max(0,2*k-p) for k in range(p+1)]
    for p,n in [(3,3),(5,2),(7,2)]:
        N,_,diff=space(p,n);M=N//p
        for m in range(p):
            for mask in range(1<<M):
                T={x for x in range(M) if mask>>x&1}
                B=layer_set(p,n,m,T);w=overlap(B,diff);t=len(B)
                chosen=list(range(M,2*M))+list(range((p-1)*M,p*M))
                assert all(w[a]==cost(t,N,p) for a in chosen)
                layer_models+=1;directions+=len(chosen)
    N,_,diff=space(5,2)
    B=layer_set(5,2,2,{0,1,2});w=overlap(B,diff)
    low=set(range(5,10))|set(range(20,25))
    assert len(B)==13 and sum(w[a] for a in low)==30
    assert sum(w[a] for a in set(range(25))-low)==139
    record("all binary occupancy patterns on five odd prime cycle lengths",
           primes=[3,5,7,11,13], cycle_patterns=cycle_masks)
    record("every partial horizontal subset in simultaneous odd-prime layer models",
           spaces=["F3^3","F5^2","F7^2"], layer_models=layer_models,
           individual_direction_tests=directions, worked_F5_counts=[30,139])


def interior_coset_constructions():
    tested=0
    for n in (3,4):
        N,_,diff=space(3,n);M=N//3
        for s in range(4,M):
            h=power_ceiling(s);small_M=h//3
            for t in range(1,N):
                q,r=divmod(t,h)
                if not r: continue
                m,r0=divmod(r,small_M)
                partial=set(range(m*small_M))|set(range(m*small_M,m*small_M+r0))
                # The ternary layer order is 0,2,1 for the odd-prime helper;
                # here use the original 0,1,2 construction directly.
                assert len(partial)==r
                outside=list(range(small_M,h))
                excluded=set(outside[:h-s])
                A=set(range(h))-excluded
                B=set(range(q*h))|{q*h+x for x in partial}
                w=overlap(B,diff)
                L=s*(t-r)+r*r-(h-s)*max(0,r-small_M,2*r-h)
                assert len(A)==s and len(B)==t and sum(w[a] for a in A)==L
                assert L<=min(t*t,s*t-s+1)
                if r in (1,h-1) or (s==4 and r==6):
                    assert L==s*t-s+1
                tested+=1
    record("every interior partial-coset lower construction in dimensions three and four",
           actual_attaining_pairs=tested)


def schur_worked_and_old_spectral_route():
    N,_,diff=space(3,2)
    minimum={3,4,5,6}; maximum={0,1,2,3};dense=set(range(9))-{3,4}
    vals=[sum(overlap(B,diff)[a] for a in B) for B in (minimum,maximum,dense)]
    assert vals==[4,11,39]
    M,u,a0,x=sp.symbols('M u a0 x',real=True)
    a=M+u
    spectral=a**3/(3*M)+(u-M/2)*a*(1-a/(3*M))
    assert sp.factor(spectral-sp.Rational(3,2)*a*u)==0
    F=(a-x)*(2*x-M+u)+a0*(3*x+a0-2*a)
    assert sp.diff(F,x,2)==-4
    assert sp.expand(F.subs(x,M)-(a*u+a0*(M+a0-2*u)))==0
    assert sp.expand(F.subs(x,2*M/3)-((M/3+u)**2+a0*(a0-2*u)))==0
    eps=Fraction(1,30);delta=Fraction(1,1000);beta=sp.symbols('beta')
    assert (1+delta)*delta<=eps*eps
    P=sp.expand((2*beta-sp.Rational(1,3))*(beta-sp.Rational(1,10))-beta**2)
    lo=sp.Rational(7,15);hi=sp.Rational(2,3)
    assert P.subs(beta,lo)==sp.Rational(1,450)
    assert sp.diff(P,beta).subs(beta,lo)==sp.Rational(2,5)
    Q=beta**2-beta+sp.Rational(1,10)
    assert Q.subs(beta,lo)<0 and Q.subs(beta,hi)<0
    # Q is convex, hence bounded above by its endpoint maximum on this interval.
    assert sp.diff(Q,beta,2)==2
    c=sp.symbols('c')
    endpoint_margin=sp.Rational(1,9)-c/3-c*c
    assert endpoint_margin.subs(c,sp.Rational(1,1000))>0
    record("worked Schur counts and exact predecessor spectral/concavity/stabilizer arithmetic",
           schur_counts=vals, symbolic_identities=4,
           rational_sign_checks=7, delta=str(delta), epsilon=str(eps))


if __name__ == '__main__':
    plane=all_low_dimension_spectra()
    plane_deficits(plane)
    low_rank_high_dimension_cases()
    sharp_four_five_witnesses()
    odd_prime_layers_and_cycles()
    interior_coset_constructions()
    schur_worked_and_old_spectral_route()
    out={"unit":"070", "date":"2026-12-04", "status":"PASS",
         "method":"fresh direct finite-set reconstructions; no Lean execution",
         "main_sha256_at_execution":hashlib.sha256(MAIN.read_bytes()).hexdigest(),
         "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         "records":RECORDS, "record_count":len(RECORDS),
         "elapsed_seconds":round(time.monotonic()-START,3)}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
