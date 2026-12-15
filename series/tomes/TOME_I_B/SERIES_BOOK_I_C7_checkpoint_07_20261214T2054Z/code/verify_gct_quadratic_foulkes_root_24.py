#!/usr/bin/env python3
"""Canonical maps from coefficients of products of linear forms; no contemporary code imports."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product,combinations_with_replacement
from functools import lru_cache
from fractions import Fraction
from math import factorial,prod
from hashlib import sha256
from datetime import datetime,timezone
import json
import sympy as sp

R=Path(__file__).resolve().parents[1]/'records'
@lru_cache(None)
def compositions(total,n):
    if n==1:return ((total,),)
    return tuple((a,)+r for a in range(total+1) for r in compositions(total-a,n-1))
def canon(rows):return tuple(sorted(rows))
def outer_basis(a,b,n):
    return list(combinations_with_replacement(compositions(a,n),b))
@lru_cache(None)
def coefficient_of_product(alpha):
    """Coefficient of X^alpha in product over a rows of sum_j z_ij X_j."""
    a=sum(alpha);n=len(alpha);terms={}
    for choices in product(range(n),repeat=a):
        if tuple(choices.count(j) for j in range(n))!=alpha:continue
        exponent=tuple(int(choices[i]==j) for i in range(a) for j in range(n))
        terms[exponent]=1
    return terms
def mul(p,q):
    out=defaultdict(int)
    for a,v in p.items():
        for b,w in q.items():out[tuple(x+y for x,y in zip(a,b))]+=v*w
    return dict(out)
def rank_mod(rows,cols,entries,prime):
    data=[{} for _ in range(rows)]
    for i,j,v in entries:
        if v%prime:data[i][j]=v%prime
    echelon={};cert=[]
    for original,row in enumerate(data):
        row=dict(row)
        while row:
            pivot=min(row)
            if pivot not in echelon:
                value=row[pivot];inv=pow(value,-1,prime)
                row={j:v*inv%prime for j,v in row.items()}
                echelon[pivot]=row;cert.append({'original_row':original,'pivot_column':pivot,
                                             'pivot_value':value,'normalized_row':sorted(row.items())});break
            factor=row[pivot]
            for j,v in echelon[pivot].items():
                new=(row.get(j,0)-factor*v)%prime
                if new:row[j]=new
                elif j in row:del row[j]
    return {'rank':len(echelon),'prime':prime,'elimination_certificate':cert}
def matrix(a,b,n):
    source=outer_basis(a,b,n);target=outer_basis(b,a,n);lookup={mon:i for i,mon in enumerate(target)}
    entries=[]
    for col,mon in enumerate(source):
        polynomial={(0,)*(a*n):1}
        for alpha in mon:polynomial=mul(polynomial,coefficient_of_product(alpha))
        aggregate=defaultdict(int)
        for exponent,value in polynomial.items():
            rows=canon(tuple(exponent[i*n:(i+1)*n]) for i in range(a))
            aggregate[lookup[rows]]+=value
        factor=prod(factorial(x) for alpha in mon for x in alpha)
        entries.extend((row,col,value*factor) for row,value in aggregate.items())
    entries.sort();denominator=factorial(a)**b
    cert=rank_mod(len(target),len(source),entries,101)
    return {'a':a,'b':b,'dimension':n,'source_basis':source,'target_basis':target,
            'rows':len(target),'cols':len(source),'integer_entries':entries,
            'common_denominator':denominator,'rank_certificate':cert,
            'normalization':'averaging inner tensors; symmetric quotient to target, with all orbit contributions aggregated'}

def pairing_numerator(mon):
    return prod(factorial(c) for c in Counter(mon).values())*prod(factorial(x) for a in mon for x in a)
def transpose_check(A,B):
    assert A['source_basis']==B['target_basis'] and A['target_basis']==B['source_basis']
    aa={(i,j):v for i,j,v in A['integer_entries']};bb={(j,i):v for i,j,v in B['integer_entries']}
    keys=aa.keys()|bb.keys();wrong=0
    for i,j in keys:
        left=aa.get((i,j),0)*pairing_numerator(A['target_basis'][i])*factorial(A['b'])
        right=bb.get((i,j),0)*pairing_numerator(A['source_basis'][j])*factorial(A['a'])
        assert left==right,(A['a'],A['b'],i,j,left,right)
        wrong+=aa.get((i,j),0)*B['common_denominator']!=bb.get((i,j),0)*A['common_denominator']
    return {'all_positions_verified':len(keys),'weighted_transpose':True,'unweighted_transpose_disagreements':wrong}

maps=[];dualities=[]
for a,b,n,expected in [(2,1,2,3),(2,3,3,55),(3,4,3,680),(3,2,3,55)]:
    A=matrix(a,b,n);assert A['rank_certificate']['rank']==expected
    B=matrix(b,a,n);assert B['rank_certificate']['rank']==expected
    dual=transpose_check(A,B);maps.extend([A,B]);dualities.append({'parameters':[a,b,n],**dual})
    print(json.dumps({'parameters':[a,b,n],'shape':[A['rows'],A['cols']],'rank':expected,**dual}),flush=True)

# Exact determinant in the dual monomial basis of ternary quadratic forms.
A=maps[-2];B=maps[-1]
v200=(2,0,0);v020=(0,2,0);v002=(0,0,2);v110=(1,1,0);v101=(1,0,1);v011=(0,1,1)
terms={canon([v200,v020,v002]):1,canon([v110,v101,v011]):2,
       canon([v200,v011,v011]):-1,canon([v020,v101,v101]):-1,canon([v002,v110,v110]):-1}
lookup={mon:i for i,mon in enumerate(B['source_basis'])};vector={lookup[m]:v for m,v in terms.items()}
image=defaultdict(int)
for i,j,value in B['integer_entries']:
    if j in vector:image[i]+=value*vector[j]
assert vector and all(v==0 for v in image.values())
assert A['cols']==55 and A['rows']==56 and A['rank_certificate']['rank']==55

# Full powers of the polarization operator in two coordinates, including sharp failures.
polar=[]
for p,q,k in [(1,0,1),(2,0,2),(3,1,2),(4,1,3),(5,2,3),(2,2,1),(3,2,2),(1,2,1)]:
    source=[u+y for u in compositions(p,2) for y in compositions(q,2)]
    target=[u+y for u in compositions(p-k,2) for y in compositions(q+k,2)] if p>=k else []
    idx={m:i for i,m in enumerate(target)};entries=[]
    for j,mon in enumerate(source):
        poly={mon:1}
        for _ in range(k):
            nxt=defaultdict(int)
            for ex,value in poly.items():
                for i in range(2):
                    if ex[i]:
                        changed=list(ex);changed[i]-=1;changed[2+i]+=1
                        nxt[tuple(changed)]+=value*ex[i]
            poly=dict(nxt)
        entries.extend([idx[mon],j,value] for mon,value in poly.items())
    M=sp.zeros(len(target),len(source))
    for i,j,value in entries:M[i,j]=value
    reduced,pivots=M.rref();rank=len(pivots)
    condition=p-q>=k
    assert (rank==len(source))==condition
    kernel=M.nullspace()
    assert len(kernel)==len(source)-rank and all(M*x==sp.zeros(len(target),1) for x in kernel)
    polar.append({'p':p,'q':q,'power':k,'source_basis':source,'target_basis':target,
                  'integer_entries':entries,'rank':rank,'injectivity_condition':condition,
                  'kernel_basis':[[str(z) for z in v] for v in kernel],
                  'rref_pivots':list(pivots),
                  'rref_nonzero_entries':[[i,j,str(reduced[i,j])] for i in range(reduced.rows) for j in range(reduced.cols) if reduced[i,j]]})
assert next(c for c in polar if (c['p'],c['q'],c['power'])==(3,1,2))['rank']==8
out=R/'GCT_QUADRATIC_FOULKES_ROOT_CONTROLS_24.json';assert not out.exists()
record={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
        'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I/TOME_I_B; root; effort not exposed',
        'exposure':'Root reconstructions sealed before full primary proof readings. Agent24 status supplied finite dimensions and weighted-transpose warning, not code or mathematical data. This code is written solely from coefficient-polynomial definitions and imports no contemporary program.',
        'method':'coefficient polynomials of products of linear forms, full multiplication, exact weighted duality, modular rank and rational polarization kernels',
        'maps':maps,'dualities':dualities,'negative_determinant_vector':sorted(vector.items()),
        'negative_determinant_terms':[[mon,value] for mon,value in terms.items()],
        'power_polarization_controls':polar,'general_bound_not_proved_by_finite_controls':True,
        'program_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),'central_admission':False}
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'path':str(out),'bytes':out.stat().st_size,'sha256':sha256(out.read_bytes()).hexdigest()},indent=2))
