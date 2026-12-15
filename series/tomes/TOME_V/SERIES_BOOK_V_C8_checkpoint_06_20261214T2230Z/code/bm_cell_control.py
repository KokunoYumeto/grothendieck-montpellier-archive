"""Finite controls for the selected BM cell definitions, calculus and support lemma.

Rectangles use exact rational endpoints.  The finite grid has one representative
for every point/open-interval atom cut out by these endpoints, so the set tests
are exact for these rectangular examples.  This is not a decision procedure
for all o-minimal figures.  The polar block tests a separate finite set-system
lemma, including singleton generators and duplicate set labels.
"""
import argparse
from datetime import datetime, timezone
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--executor', required=True)
parser.add_argument('--exposure', required=True)
args = parser.parse_args()
started = datetime.now(timezone.utc).isoformat()

critical = [Q(0), Q(1, 2), Q(1), Q(2), Q(3)]
axis = sorted(set(critical + [(a+b)/2 for a,b in zip(critical,critical[1:])]))
sample = tuple(product(axis, repeat=2))

def rect(a,b,c,d): return tuple(map(Q,(a,b,c,d)))
@lru_cache(None)
def top(A):
    a,b,c,d=A
    return frozenset(i for i,(x,y) in enumerate(sample)
                     if (x==a if a==b else a<x<b)
                     and (y==c if c==d else c<y<d))
@lru_cache(None)
def closed(A):
    a,b,c,d=A
    return frozenset(i for i,(x,y) in enumerate(sample) if a<=x<=b and c<=y<=d)
def support(F): return frozenset().union(*(top(A) for A in F))
def contains(A,B): return closed(B)<=closed(A)
def elementary(F,A): return frozenset(B for B in F if contains(A,B))
@lru_cache(None)
def members(F): return frozenset(elementary(F,A) for A in F)
def top_stratum(m):
    candidates=[A for A in m if all(contains(A,B) for B in m)]
    assert len(candidates)==1
    return candidates[0]
@lru_cache(None)
def mtop(m): return top(top_stratum(m))
def subfigure(G,F): return G<=F and all(elementary(F,A)<=G for A in G)
@lru_cache(None)
def carrier(G,F):
    mapping={}
    for B in G:
        candidates=[A for A in F if top(B)<=top(A)]
        if not candidates:return None
        assert len(candidates)==1
        mapping[B]=candidates[0]
    return mapping
def refines(G,F): return carrier(G,F) is not None
def primitive(m,n):return mtop(m).isdisjoint(mtop(n))
@lru_cache(None)
def compatible_multistrata(m,n):
    left=members(m)-members(n);right=members(n)-members(m)
    return all(primitive(a,b) for a in left for b in right)
def compatible(F,G):
    return all(compatible_multistrata(m,n) for m in members(F) for n in members(G))
def validate(F):
    assert len({closed(A) for A in F})==len(F)
    assert all(top(A) for A in F)
    assert all(top(A).isdisjoint(top(B)) for A,B in combinations(F,2))
    assert support(F)==frozenset().union(*(closed(A) for A in F))
    for A,B in product(F,repeat=2):
        if top(B)&closed(A):assert top(B)<=closed(A)
    for A in F:
        boundary=frozenset().union(*(closed(B) for B in F if B!=A and contains(A,B)))
        assert closed(A)-boundary==top(A)

def product_figure(intervals):
    return frozenset(rect(a,b,c,d) for (a,b),(c,d) in product(intervals,repeat=2))
coarse=product_figure([(0,0),(0,1),(1,1)])
bottom=rect(0,1,0,0)
split=(coarse-{bottom})|frozenset([rect(0,Q(1,2),0,0),rect(Q(1,2),1,0,0),rect(Q(1,2),Q(1,2),0,0)])
fine=product_figure([(0,0),(0,Q(1,2)),(Q(1,2),Q(1,2)),(Q(1,2),1),(1,1)])
separate=product_figure([(2,2),(2,3),(3,3)])
square=rect(0,1,0,1)
figures={frozenset(),coarse,split,fine,separate,coarse|separate,
         coarse-{square},split-{square},frozenset(A for A in split if A[2:]==(Q(0),Q(0)))}
for F in (coarse,split,fine,separate):figures.update(members(F))
figures=tuple(figures)
M=frozenset().union(*(members(F) for F in figures))
for F in figures:validate(F)

refinement_pairs=0;restriction_cases=0;compatible_pairs=0
for G,F in product(figures,repeat=2):
    assert not subfigure(G,F) or refines(G,F)
    assert not(refines(G,F) and refines(F,G)) or G==F
    cg=carrier(G,F)
    if cg is not None:
        refinement_pairs+=1
        for B,C in product(G,repeat=2):
            if contains(C,B):assert contains(cg[C],cg[B])
        for H in figures:
            if not subfigure(H,F):continue
            restriction_cases+=1
            restriction=frozenset(B for B in G if cg[B] in H)
            validate(restriction)
            assert subfigure(restriction,G) and refines(restriction,H)
            assert support(restriction)==support(G)&support(H)
            for K in figures:
                if subfigure(K,G) and refines(K,H):assert subfigure(K,restriction)
    E=members(F)|members(G)
    expected=all(primitive(m,n) for m,n in combinations(E,2))
    assert compatible(F,G)==expected
    if expected:
        compatible_pairs+=1
        join=F|G
        validate(join)
        assert members(join)==E and subfigure(F,join) and subfigure(G,join)
    whole_disjoint=all(primitive(m,n) for m in members(F) for n in members(G))
    assert whole_disjoint==support(F).isdisjoint(support(G))
for K,G,F in product(figures,repeat=3):
    if refines(K,G) and refines(G,F):
        assert refines(K,F)
        assert carrier(K,F)=={B:carrier(G,F)[carrier(K,G)[B]] for B in K}

internal_pairs=0;intersection_witnesses=0
for m,n in product(M,repeat=2):
    if refines(m,n):
        c=carrier(m,n)[top_stratum(m)]
        least=elementary(n,c)
        assert refines(m,least)
        assert all(not refines(m,q) or subfigure(least,q) for q in members(n))
        internal=least==n
        assert internal==(mtop(m)<=mtop(n))
        internal_pairs+=internal
    overlap=mtop(m)&mtop(n)
    if overlap:
        intersection_witnesses+=1
        x,y=sample[next(iter(overlap))]
        p=frozenset([rect(x,x,y,y)])
        validate(p)
        assert refines(p,m) and refines(p,n)
        assert carrier(p,m)[next(iter(p))]==top_stratum(m)
        assert carrier(p,n)[next(iter(p))]==top_stratum(n)

assert len(coarse)==9 and len(split)==11 and coarse!=split
assert support(coarse)==support(split)
assert mtop(coarse)==mtop(split)
assert refines(split,coarse) and not refines(coarse,split)
assert not compatible(coarse,split)

def subsets(seq):
    seq=tuple(seq)
    for n in range(len(seq)+1):
        for s in combinations(seq,n):yield frozenset(s)
def polar_control(X,tops):
    labels=frozenset(tops)
    A=lambda T:frozenset(m for m in labels if tops[m]<=T)
    U=lambda E:frozenset().union(*(tops[m] for m in E))
    perp=lambda E:frozenset(m for m in labels if all(tops[m].isdisjoint(tops[e]) for e in E))
    checked=0;fixed=set()
    for E in subsets(labels):
        assert perp(E)==A(X-U(E))
        assert perp(perp(E))==A(U(E))
        if perp(perp(E))==E:fixed.add(E)
        checked+=1
    images={A(T) for T in subsets(X)}
    assert fixed==images and len(fixed)==2**len(X)
    for T in subsets(X):
        assert U(A(T))==T and perp(A(T))==A(X-T)
    return {'families_checked':checked,'closed_polar_families':len(fixed),'point_count':len(X)}
polar_nonempty=polar_control(frozenset(range(3)),{'p0':frozenset([0]),'p1':frozenset([1]),'p2':frozenset([2]),'a':frozenset([0,1]),'same_top_different_label':frozenset([0,1]),'b':frozenset([1,2])})
polar_empty=polar_control(frozenset(),{})
without_singletons={frozenset(m for m in ['a'] if frozenset([0,1])<=T) for T in subsets([0,1])}
assert len(without_singletons)==2<4

result={'executor':args.executor,'exposure':args.exposure,
        'program_author':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C6; /root/continuation_constraints',
        'started_utc':started,'completed_utc':datetime.now(timezone.utc).isoformat(),
        'geometric_scope':'Exact finite rational rectangle family and its selected subfigures; all set comparisons constant on critical-coordinate atoms. Not exhaustive over o-minimal figures.',
        'figures':len(figures),'multistrata':len(M),'sample_points':len(sample),
        'refinement_pairs':refinement_pairs,'restriction_cases':restriction_cases,
        'compatible_figure_pairs':compatible_pairs,'internal_refinement_pairs':internal_pairs,
        'nonempty_top_intersection_point_witnesses':intersection_witnesses,
        'same_closed_square_boundary_control':{'coarse_cells':9,'split_cells':11,'same_top_and_whole_support':True,'objects_distinct':True,'reverse_refinement_rejected':True,'compatibility_rejected':True},
        'polar_set_system_with_singletons_and_duplicate_labels':polar_nonempty,
        'empty_ambient_polar_control':polar_empty,
        'negative_control_without_singletons_full_powerset_fails':True,
        'all_assertions_passed':True}
Path(__file__).with_name('bm_cell_control_results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
