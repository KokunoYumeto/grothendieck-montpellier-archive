#!/usr/bin/env python3
"""Definition-only contrary control for the B636 dual-number hypothesis.

Uses the already checked even-Hopf23 neutral actors/form/table. It neither
computes homology nor repeats an action-space classification. Nonzero cup
cohomology is the previously proved even-Hopf23 result, not an inference
from this cochain residual alone.
"""
from itertools import product
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
source=HERE.parent/'c6_rank_two/even_hopf23_definition.json'
d=json.loads(source.read_text())
actors=d['actors'];T=d['multiplication_table'];L=d['L']


def augmentation(f):
    return [[int(f[j]==i)-int(f[0]==i) for j in range(1,len(f))]
            for i in range(1,len(f))]


def mv(A,v):
    return [sum(x*y for x,y in zip(row,v)) for row in A]


def form(w,v):
    return sum(w[i]*L[i][j]*v[j] for i in range(3) for j in range(2))


A=[augmentation(a[0]) for a in actors]
alpha=[[int(a[0][0]==i) for i in (1,2)] for a in actors]
beta=[[int(a[1][0]==i) for i in (1,2,3)] for a in actors]
u=[[form(beta[a],alpha[b]) for b in range(23)] for a in range(23)]


def G(a,b,c):
    return u[a][b]*u[b][c]


witness=None
for m,n,p,q in product(range(23),repeat=4):
    error_factors=[form(beta[m],mv(A[n],alpha[p])),
                   form(beta[n],mv(A[p],alpha[q]))]
    if not error_factors[0]*error_factors[1]:
        continue
    terms=[G(n,p,q),-G(T[m][n],p,q),G(m,T[n][p],q),
           -G(m,n,T[p][q]),G(m,n,p)]
    cup=u[m][n]*u[p][q]
    error=sum(terms)-cup
    assert error==error_factors[0]*error_factors[1] and error
    witness=dict(tuple=[m,n,p,q],literal_actors=[actors[a] for a in (m,n,p,q)],
                 coboundary_terms=terms,coboundary=sum(terms),cup=cup,
                 residual=error,error_factors=error_factors)
    break
assert witness is not None

identity=[[1,0],[0,1]]
zero=[[0,0],[0,0]]
idempotent=None
for a,matrix in enumerate(A):
    square=[[sum(matrix[i][k]*matrix[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]
    if matrix not in (zero,identity) and square==matrix:
        idempotent=dict(actor=a,literal_actor=actors[a],row_augmentation=matrix,
                        square=square)
        break
assert idempotent is not None
result=dict(scope='Definition-only B636 contrary control; no homology or classification rerun',
            input=str(source.relative_to(HERE.parent.parent)),balanced_form=L,
            established_topological_input='prop:finmon-even-hopf23: primitive x has x^2=2y != 0',
            cochain_witness=witness,nontrivial_row_idempotent=idempotent,
            conclusion='The row image is not the dual-number algebra, and the proposed universal short cochain has nonzero error on this tuple')
(HERE/'contrary_control.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
