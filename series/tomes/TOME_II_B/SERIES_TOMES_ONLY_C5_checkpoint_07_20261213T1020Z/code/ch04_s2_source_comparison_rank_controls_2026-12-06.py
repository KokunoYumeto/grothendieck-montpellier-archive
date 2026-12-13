"""Exact post-CP17 controls for source-informed reconstruction.

No proof source is imported. Integer identities are independently computed
from ranks of symplectic multiplication. The joint-coupling control deliberately
compares one common primitive input with two independent inputs.
"""
from math import comb
from itertools import combinations
from pathlib import Path
import json
import sympy as sp

def choose(n,k):
    return comb(n,k) if 0 <= k <= n else 0

def rank_power(d,r,p,k):
    return sum(choose(2*(d-r),t)*min(choose(2*r,k-t),
                                    choose(2*r,k-t+2*p))
               for t in range(2*(d-r)+1))

def negative_index(d,r,k,p=1):
    return sum((-1)**(a-1)*rank_power(d,r,p,k-2*a)
               for a in range(1,k//2+1))

def coefficient_F(t,l):
    return sum((-1)**e*choose(2*t,l-2-2*e)
               for e in range(max(0,l//2)))

checks=0
for d in range(2,15):
    for a in range(2,d+1):
        r=a-1;t=d-a
        pr=choose(2*r,r)-choose(2*r,r-2)
        pr1=choose(2*r,r-1)-choose(2*r,r-3)
        for k in range(d):
            assert (negative_index(d,a,k)-negative_index(d,a-1,k)
                    ==pr*coefficient_F(t,k-r))
            restricted_inverse=(negative_index(d-1,r,k-1)
                -rank_power(d-1,r,2,k-3)+negative_index(d-1,r,k-3,3))
            assert restricted_inverse==pr1*coefficient_F(t,k-r)
            assert (negative_index(d,a-1,k)
                    ==rank_power(d-1,r,1,k-2)+2*negative_index(d-1,r,k-1))
            checks+=3

def wedge(a,b):
    if set(a)&set(b):
        return None,0
    return tuple(sorted(a+b)),(-1)**sum(x>y for x in a for y in b)

basis=list(combinations(range(4),2))
H={(0,1):1,(2,3):1}
row=sp.Matrix([[sum(c*wedge(I,J)[1] for J,c in H.items()
                    if not set(I)&set(J)) for I in basis]])
P=sp.Matrix.hstack(*row.nullspace())

def coupling(w):
    output=[]
    for beta in range(4):
        jbeta=beta^1
        j_sign=1 if beta%2==0 else -1
        values=[]
        for I in basis:
            K,s=wedge(I,(w,))
            _,t=wedge(K,(jbeta,)) if K is not None else (None,0)
            values.append(j_sign*s*t)
        output.append(values)
    return sp.Matrix(output)*P

U=coupling(1);V=coupling(0)
assert U.rank()==3 and V.rank()==3
assert U.col_join(V).rank()==5
assert sp.diag(U,V).rank()==6
result={
    'integer_rank_identities_checked':checks,
    'quaternionic_dimension_range':[2,14],
    'joint_case':{'r0':2,'exterior_degree':4,
                  'shared_primitive_dimension':P.cols,
                  'primitive_basis_matrix':P.tolist(),
                  'v_coupling_matrix':U.tolist(),
                  'jv_coupling_matrix':V.tolist(),
                  'individual_coupling_ranks':[U.rank(),V.rank()],
                  'joint_rank_on_shared_input':U.col_join(V).rank(),
                  'independent_input_control_rank':sp.diag(U,V).rank()},
    'scope':'Exact finite checks of proved rank identities and a sharp shared-map control; not an exhaustive theorem test.'
}
root=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
path=root/'records/ch04_s2_source_comparison_rank_controls_2026-12-06.json'
path.write_text(json.dumps(result,indent=2,default=int)+'\n')
print(json.dumps(result,indent=2,default=int))
