#!/usr/bin/env python3
"""Integral H2 of the three capped linked-action images over C3.

Minimal ideal: normalized non-rank-one 2x2 Rees matrix over additive C3,
P[j,i]=j*i.  Its linked-action envelope has 12 ideal actors and a cyclic
group of 6 units.  Below order17 the outside unit subgroup has order1,2,3.
The exact H2 computation uses ker(V tensor_R U -> eU), not a band formula.
"""
from pathlib import Path
import json
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

HERE=Path(__file__).resolve().parent
IDENTITY=(0,1);SWAP=(1,0)
K=[((i,i),(j,j),g) for i in range(2) for g in range(3) for j in range(2)]
E=((0,0),(0,0),0)
UNITS=[(IDENTITY,IDENTITY,c) for c in range(3)]+[(SWAP,SWAP,c) for c in range(3)]
ONE=(IDENTITY,IDENTITY,0)

def mul(a,b):
    s,t,c=a;u,v,d=b
    return (tuple(s[u[i]] for i in range(2)),
            tuple(v[t[j]] for j in range(2)),(c+d+t[0]*u[0])%3)

RE=[((i,i),(0,0),g) for i in range(2) for g in range(3)]
ER=[((0,0),(j,j),g) for j in range(2) for g in range(3)]
RE=[E]+[x for x in RE if x!=E]
ER=[E]+[x for x in ER if x!=E]

def aug_matrix(images, points):
    lookup={x:i for i,x in enumerate(points)}
    return Matrix([[int(lookup[images[j]]==i)-int(lookup[images[0]]==i)
                    for j in range(1,len(points))]
                   for i in range(1,len(points))])

def calc(subgroup):
    actors=[ONE]+K+[x for x in subgroup if x!=ONE]
    lookup={x:i for i,x in enumerate(actors)}
    table=[[lookup[mul(a,b)] for b in actors] for a in actors]
    relations=[]
    for m in actors:
        A=aug_matrix([mul(m,x) for x in RE],RE)
        B=aug_matrix([mul(x,m) for x in ER],ER)
        for j in range(5):
            for i in range(5):
                relations.append([B[k,j]*int(l==i)-int(k==j)*A[l,i]
                                  for k in range(5) for l in range(5)])
    D=Matrix(25,len(relations),lambda i,j:relations[j][i])
    mu=[]
    for y in ER[1:]:
        for x in RE[1:]:
            terms=[(1,mul(y,x)),(-1,mul(y,E)),(-1,mul(E,x)),(1,E)]
            assert all(a[0]==(0,0) and a[1]==(0,0) for _,a in terms)
            mu.append([sum(sign for sign,a in terms if a[2]==g) for g in (1,2)])
    P=Matrix(2,25,lambda i,j:mu[j][i])
    assert P*D==Matrix.zeros(2,D.cols)
    S=smith_normal_form(D,domain=ZZ)
    diag=[abs(int(S[i,i])) for i in range(25)]
    rank=sum(bool(x) for x in diag)
    torsion=[x for x in diag if x>1]
    image_rank=P.rank()
    return {'order':len(actors),'outside_group_order':len(subgroup),
            'actors':actors,'table':table,
            'tensor_relation_matrix':D.tolist(),
            'tensor_smith_diagonal':diag,
            'multiplication_to_eU':P.tolist(),
            'multiplication_rank':image_rank,
            'H2_free_rank':25-rank-image_rank,'H2_torsion_invariants':torsion}

def main():
    assert len(set(K+UNITS))==18
    cases=[calc([ONE]),calc([ONE,(SWAP,SWAP,1)]),
           calc([(IDENTITY,IDENTITY,c) for c in range(3)])]
    summary=[{k:r[k] for k in ('order','outside_group_order','multiplication_rank','H2_free_rank','H2_torsion_invariants')}
             for r in cases]
    out={'scope':'All faithful linked-action images below order17 for the non-rank-one 2x2 C3 minimal Rees ideal',
         'summary':summary,'cases':cases}
    (HERE/'c3_minimal_images.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
    print(json.dumps(summary,indent=2,default=int))

if __name__=='__main__':main()
