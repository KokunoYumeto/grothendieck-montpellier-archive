#!/usr/bin/env python3
"""Fresh exact rational actor-relation closure for the 3-by-4 problem.

The original mathematical argument was seen before this implementation.
No historical program, actor census or certificate is read as input.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B, 2026-12-13.
"""
from collections import Counter, deque
from itertools import permutations, product
from math import gcd,lcm
from pathlib import Path
from time import monotonic
import json
from flint import fmpq_mat
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

HERE=Path(__file__).resolve().parent
ROW=tuple(product(range(3),repeat=3))
COL=tuple(product(range(4),repeat=4))
PAIRS=tuple(product(ROW,COL))
ROW_INDEX={f:i for i,f in enumerate(ROW)}
COL_INDEX={f:i for i,f in enumerate(COL)}
INDEX={p:i for i,p in enumerate(PAIRS)}
IDENTITY=INDEX[((0,1,2),(0,1,2,3))]
BAND=frozenset(INDEX[((i,)*3,(j,)*4)] for i in range(3) for j in range(4))


def comp(f,g):return tuple(f[x] for x in g)


def mul(a,b):
    s,t=PAIRS[a];u,v=PAIRS[b]
    return INDEX[comp(s,u),comp(v,t)]


def aug(f):
    d=len(f)-1
    return tuple(tuple(int(f[j]==i)-int(f[0]==i) for j in range(1,d+1))
                 for i in range(1,d+1))


AR={f:aug(f) for f in ROW}
AC={f:aug(f) for f in COL}


def rref(rows):
    if not rows:return ()
    a,rank=fmpq_mat(rows).rref()
    return tuple(tuple(a[i,j] for j in range(6)) for i in range(rank))


def relation(pair):
    s,t=pair;a,b=AR[s],AC[t]
    return rref([[int(v==i)*b[u][j]-int(u==j)*a[v][i]
                  for u,v in product(range(3),range(2))]
                 for j,i in product(range(3),range(2))])


def conjugations(transforms,index):
    answer=[]
    for p in permutations(range(len(transforms[0]))):
        inverse=tuple(p.index(i) for i in range(len(p)))
        answer.append(tuple(index[comp(comp(p,f),inverse)] for f in transforms))
    return answer


def rational_kernel(space):
    pivots=[next(i for i,x in enumerate(row) if x) for row in space]
    free=[j for j in range(6) if j not in pivots]
    basis=[]
    for j in free:
        v=[sp.Rational(0)]*6;v[j]=sp.Rational(1)
        for i,pivot in enumerate(pivots):
            x=space[i][j];v[pivot]=-sp.Rational(int(x.numerator),int(x.denominator))
        basis.append(v)
    return basis


def integral_kernel(space):
    basis=rational_kernel(space);dimension=len(basis)
    if dimension==1:
        den=lcm(*(x.q for x in basis[0]))
        vector=[int(den*x) for x in basis[0]]
        common=gcd(*vector);vector=[x//common for x in vector]
        if next(x for x in vector if x)<0:vector=[-x for x in vector]
        return [vector]
    if dimension==2:
        den=lcm(*(x.q for v in basis for x in v))
        residues=[]
        for a,b in product(range(den),repeat=2):
            if all((a*x+b*y).q==1 for x,y in zip(*basis)):
                residues.append((a,b))
        parameters=hermite_normal_form(sp.Matrix(residues+[(den,0),(0,den)]).T)
        assert parameters.shape==(2,2)
        answer=[]
        for j in range(2):
            vector=[parameters[0,j]*x+parameters[1,j]*y for x,y in zip(*basis)]
            assert all(x.q==1 for x in vector)
            answer.append(list(map(int,vector)))
        return answer
    return [[str(x) for x in vector] for vector in basis]


def contains(small,large):
    return len(rref(large+small))==len(large)


def rank_one_span(forms):
    if len(forms)==1:return {'all_rank_one':sp.Matrix(3,2,forms[0]).rank()<=1}
    a,b=[sp.Matrix(3,2,v) for v in forms]
    t=sp.Symbol('t')
    minors=[sp.expand((a+t*b).extract(rows,(0,1)).det())
            for rows in ((0,1),(0,2),(1,2))]
    nonzero=[sp.Poly(p,t,domain=sp.QQ) for p in minors if p]
    if not nonzero:return {'all_rank_one':True,'spanned_by_rank_one':True}
    common=nonzero[0]
    for p in nonzero[1:]:common=sp.gcd(common,p)
    degree=common.degree()
    infinity=all(b.extract(rows,(0,1)).det()==0 for rows in ((0,1),(0,2),(1,2)))
    distinct_finite=degree if degree<=1 else (1 if sp.discriminant(common.as_expr(),t)==0 else 2)
    return {'all_rank_one':False,'common_minors_polynomial':str(common.as_expr()),
            'rank_one_at_infinity':infinity,'distinct_finite_roots':distinct_finite,
            'spanned_by_rank_one_over_extension':distinct_finite+int(infinity)>=2}


def repeated_columns(forms):
    values=[tuple(0 for _ in range(2*len(forms)))]
    for j in range(3):values.append(tuple(x for f in forms for x in f[2*j:2*j+2]))
    classes=[]
    for value in dict.fromkeys(values):classes.append([j for j,v in enumerate(values) if v==value])
    return classes


def main():
    start=monotonic();rel=tuple(relation(p) for p in PAIRS)
    unique={}
    for actor,space in enumerate(rel):unique.setdefault(space,actor)
    individual={r:a for r,a in unique.items() if len(r)<6}
    group=[]
    for p,q in product(conjugations(ROW,ROW_INDEX),conjugations(COL,COL_INDEX)):
        group.append(tuple(p[a]*len(COL)+q[b]
                           for a,b in product(range(len(ROW)),range(len(COL)))))
    spaces={():()};representatives=[()];queue=deque([()]);joins=0
    while queue:
        r=queue.popleft();generators=spaces[r]
        for s,actor in individual.items():
            joins+=1;joined=rref(r+s)
            if len(joined)==6 or joined in spaces:continue
            generating=generators+(actor,);orbit={}
            for mapping in group:
                g=tuple(mapping[a] for a in generating)
                transformed=rref(tuple(row for a in g for row in rel[a]))
                orbit.setdefault(transformed,g)
            assert not(set(orbit)&set(spaces))
            spaces.update(orbit)
            canonical=min(orbit);representatives.append(canonical);queue.append(canonical)
    print('closure',len(spaces),'orbits',len(representatives),'seconds',round(monotonic()-start,2),flush=True)
    output=[]
    for number,r in enumerate(sorted(representatives),1):
        hull=[a for a,s in enumerate(rel) if contains(s,r)]
        assert IDENTITY in hull and BAND<=set(hull)
        hull_set=set(hull)
        assert all(mul(a,b) in hull_set for a,b in product(hull,repeat=2))
        assert rref(tuple(row for a in hull for row in rel[a]))==r
        forms=integral_kernel(r)
        orbit={rref(tuple(row for a in spaces[r] for row in rel[mapping[a]]))
               for mapping in group}
        item={'number':number,'relation_rank':len(r),'H2_dimension':6-len(r),
              'relation_space':[[str(x) for x in row] for row in r],
              'generators':list(spaces[r]),'orbit_size':len(orbit),
              'hull_actors':hull,'hull_order':len(hull),'balanced_basis':forms}
        if len(forms) in (1,2):
            item['rank_one_reduction']=rank_one_span(forms)
            item['column_classes']=repeated_columns(forms)
        output.append(item)
    answer={'actor_pairs':len(PAIRS),'proper_individual_counts':dict(Counter(map(len,individual))),
            'proper_join_counts':dict(Counter(map(len,spaces))),
            'proper_join_spaces':len(spaces),'orbits':len(representatives),
            'joins_attempted':joins,'orbit_group_order':len(group),
            'representatives':output,'seconds':round(monotonic()-start,3)}
    (HERE/'classification_output.json').write_text(json.dumps(answer,indent=2)+'\n')
    print({k:v for k,v in answer.items() if k!='representatives'},flush=True)
    for r in output:
        if r['H2_dimension'] in (1,2):
            print(r['number'],r['H2_dimension'],r['hull_order'],r['balanced_basis'],
                  r['rank_one_reduction'],r['column_classes'],flush=True)


if __name__=='__main__':main()
