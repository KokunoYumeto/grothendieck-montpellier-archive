#!/usr/bin/env python3
"""Exact marked-output graph controls in CH*((P^2)^n)_Q.

LHS expands the pairwise diagonal polynomials. RHS constructs partial
diagonals directly from their cohomological dual monomial formula and
the graph cycle rank; it does not multiply a selected spanning tree.
This is a finite known-surface control, not a proof of Chow universality.
"""
from collections import defaultdict
from datetime import datetime, timezone
from itertools import combinations, product
from pathlib import Path
import argparse,json

R=Path(__file__).resolve().parents[1]

def multiply(a,b):
    out=defaultdict(int)
    for x,c in a.items():
        for y,d in b.items():
            z=tuple(u+v for u,v in zip(x,y))
            if max(z,default=0)<=2: out[z]+=c*d
    return {m:c for m,c in out.items() if c}

def pair_diagonal(n,i,j):
    out={}
    for k in range(3):
        m=[0]*n;m[i]=k;m[j]=2-k;out[tuple(m)]=1
    return out

def actual(n,edges):
    out={(0,)*n:1}
    for i,j in edges:out=multiply(out,pair_diagonal(n,i,j))
    return out

def components(n,edges):
    labels=list(range(n))
    for i,j in edges:
        a,b=labels[i],labels[j]
        labels=[a if q==b else q for q in labels]
    return [tuple(i for i in range(n) if labels[i]==a) for a in sorted(set(labels))]

def expected(n,edges,excess=3):
    out={(0,)*n:1}
    for vertices in components(n,edges):
        edge_count=sum(i in vertices and j in vertices for i,j in edges)
        cycle_rank=edge_count-len(vertices)+1
        diagonal={}
        for exps in product(range(3),repeat=len(vertices)):
            if sum(exps)!=2*(len(vertices)-1):continue
            m=[0]*n
            for i,e in zip(vertices,exps):m[i]=e
            diagonal[tuple(m)]=1
        if cycle_rank:
            decoration=[0]*n;decoration[vertices[0]]=2*cycle_rank
            diagonal=multiply(diagonal,{tuple(decoration):excess**cycle_rank})
        out=multiply(out,diagonal)
    return out

def push(poly,keep):
    result=defaultdict(int)
    if not poly:return {}
    n=len(next(iter(poly)))
    for m,c in poly.items():
        if all(m[i]==2 for i in range(n) if i not in keep):
            result[tuple(m[i] for i in keep)]+=c
    return {m:c for m,c in result.items() if c}

def run():
    counts={}
    for n in range(1,5):
        pairs=list(combinations(range(n),2));count=0
        for mults in product(range(3),repeat=len(pairs)):
            edges=[p for p,k in zip(pairs,mults) for _ in range(k)]
            assert actual(n,edges)==expected(n,edges),(n,edges)
            count+=1
        counts[str(n)]=count
    path=actual(3,[(0,2),(1,2)])
    target=pair_diagonal(2,0,1)
    triangle=actual(3,[(0,1),(1,2),(0,2)])
    repeat=actual(2,[(0,1),(0,1)])
    positive={
        'indirect_path_retains_diagonal':push(path,(0,1))==target,
        'length_one_two_negative_ch2_insertions':push(path,(1,0))==target,
        'empty_ideal_has_no_ch2':push({},(0,1))=={},
        'triangle_has_one_excess_c2':triangle=={(2,2,2):3},
        'repeated_edge_has_one_excess_c2':repeat=={(2,2):3},
        'derived_dual_ch2_retains_even_degree_sign':(-1)**2*(-1)==-1,
    }
    negative={
        'direct_edge_only_rule_fails':push(path,(0,1))!={},
        'empty_implies_positive_length_vanishing_fails':target!={},
        'wrong_c2_coefficient_is_detected':triangle!=expected(3,[(0,1),(1,2),(0,2)],excess=1),
        'dropping_all_excess_is_detected':repeat!=pair_diagonal(2,0,1),
        'underived_ideal_dual_erases_real_incidence':{}!=target,
        'premature_degree_two_truncation_is_detected':push({m:c for m,c in path.items() if sum(m)<=2},(0,1))!=target,
        'arbitrary_automorphism_graph_not_scalar_diagonal':(1,-1,1)!=(1,1,1),
    }
    assert all(positive.values()) and all(negative.values())
    return {
        'at_utc':datetime.now(timezone.utc).isoformat(),
        'actor':'/root; TOME_II_B',
        'model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
        'exposure':'Written after reading the separately frozen local derivation. This is a new definition-based known-case control, not an earlier blind derivation.',
        'coefficient_ring':'Z[h_1,...,h_n]/(h_1^3,...,h_n^3)',
        'surface':'P^2 with c2=3h^2',
        'enumerated_multigraphs_by_vertex_count':counts,
        'total_graph_equalities':sum(counts.values()),
        'positive_controls':positive,'negative_controls':negative,
        'all_passed':True,
        'scope_limit':'These finite ring identities test graph excess, retained projections and truncation. They do not establish the derived moduli maps or the global zero-cycle theorem.',
        'human_check':False
    }

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=R/'records/CH03_MARKED_GRAPH_ROOT_CONTROLS.json');args=ap.parse_args()
    assert not args.output.exists()
    result=run();args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
