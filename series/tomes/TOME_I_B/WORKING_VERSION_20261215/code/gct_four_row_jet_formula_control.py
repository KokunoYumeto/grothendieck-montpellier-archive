#!/usr/bin/env python3
"""Symbolic controls independent of modular inverse-series construction."""
import json,random
from pathlib import Path
import numpy as np
import sympy as sp
from gct_four_row_jet_rank import inverse_det

p=1000003;n=4;rng=random.Random(20261210)
m=np.array([[rng.randrange(1,12) for j in range(n)] for i in range(n)],dtype=np.int64)
b=np.array([[rng.randrange(1,12) for j in range(n)] for i in range(n)],dtype=np.int64)
iv,det=inverse_det(m,p)
t=iv@b%p
ts=[np.eye(n,dtype=np.int64)]
for k in range(3):ts.append(ts[-1]@t%p)
es=[1]
for k in range(1,4):
    es.append(sum((-1)**(j-1)*es[k-j]*(int(np.trace(ts[j]))%p) for j in range(1,k+1))*pow(k,-1,p)%p)
cs=[]
for k in range(4):
    val=sum(((-1)**j*es[k-j]*(ts[j]@iv%p) for j in range(k+1)),np.zeros((n,n),dtype=np.int64))%p
    cs.append(det*val.T%p)
w=sp.Symbol('w');mat=sp.Matrix(m.tolist())+w*sp.Matrix(b.tolist())
checks=0;mutated_failure=False
for i in range(n):
    for j in range(n):
        direct=sp.Poly((-1)**(i+j)*mat.minor_submatrix(i,j).det(),w)
        for k in range(4):
            wanted=int(direct.nth(k))%p
            assert int(cs[k][i,j])==wanted,(i,j,k,wanted,int(cs[k][i,j]))
            if k==3 and wanted:
                assert (-int(cs[k][i,j]))%p!=wanted
                mutated_failure=True
            checks+=1
assert mutated_failure
report={'symbolic_source':'direct 3x3 minor determinants in SymPy, no inverse/trace identity in reference path',
        'tested_cofactor_coefficients':checks,'result':'PASS',
        'must_fail_sign_corruption':{'expected':'FAIL','observed':'FAIL'},
        'base_matrix':m.tolist(),'perturbation_matrix':b.tolist(),'prime':p}
print(json.dumps(report,indent=2))
