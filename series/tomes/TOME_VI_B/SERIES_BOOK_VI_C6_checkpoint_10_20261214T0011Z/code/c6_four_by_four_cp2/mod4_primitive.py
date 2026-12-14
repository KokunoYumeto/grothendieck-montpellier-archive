#!/usr/bin/env python3
"""A modulo4 primitive for twice the square, sufficient on a CP2 source.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; 2026-12-13.
Source-exposed target; no old projective prefix or comparison is input.
Derivation: lift a binary basis v of ker A, and solve
A y + (A v/2)t = r modulo2. Then X=2y+vt satisfies A X=2r modulo4.
The resulting integer matrix cochain has delta Q=2u^2 modulo4.
"""
from pathlib import Path
from time import monotonic
import json

from matrix_primitives import Problem

HERE=Path(__file__).resolve().parent


def binary_system(rows,variables):
    pivots={};flag=1<<variables
    for coefficients,rhs in rows:
        value=coefficients|((rhs%2)*flag)
        while value&(flag-1):
            pivot=(value&-value).bit_length()-1
            if pivot not in pivots:
                pivots[pivot]=value;break
            value^=pivots[pivot]
        if value==flag:return None
    solution=0
    for pivot,value in sorted(pivots.items(),reverse=True):
        if bool(value&flag)^bool((value&solution).bit_count()%2):solution|=1<<pivot
    return solution,pivots


def main():
    start=monotonic()
    h=next(h for h in json.loads((HERE/'h4_results.json').read_text())['hulls'] if h['orbit']==359)
    problem=Problem(h);rows=list(problem.rows());variables=problem.variables
    homogeneous=binary_system(((sum(1<<j for j,x in row.items() if x%2),0)
                               for row,rhs,position in rows),variables)
    assert homogeneous is not None
    _,pivots=homogeneous
    free=[j for j in range(variables) if j not in pivots]
    kernel=[]
    for j in free:
        vector=1<<j
        for pivot,row in sorted(pivots.items(),reverse=True):
            if (row&vector).bit_count()%2:vector|=1<<pivot
        kernel.append(vector)
    def extended_rows():
        for row,rhs,position in rows:
            bits=sum(1<<j for j,x in row.items() if x%2)
            for index,vector in enumerate(kernel):
                value=sum(x for j,x in row.items() if vector&(1<<j))
                assert value%2==0
                if (value//2)%2:bits|=1<<(variables+index)
            yield bits,rhs
    answer=binary_system(extended_rows(),variables+len(kernel))
    assert answer is not None,'No modulo4 double-square primitive in this matrix ansatz'
    solution,extended_pivots=answer
    values=[]
    active=[j for j in range(len(kernel)) if solution&(1<<(variables+j))]
    for i in range(variables):
        value=2*int(bool(solution&(1<<i)))
        value+=sum(int(bool(kernel[j]&(1<<i))) for j in active)
        values.append(value)
    certificate=problem.verify({'denominator':2,'values':values},4)
    certificate.pop('denominator')
    result={'orbit':359,'order':h['order'],
            'conclusion':'delta Q=2u^2 modulo4; square evaluates evenly on every integral4-cycle',
            'target_multiplier':2,'modulus':4,'binary_kernel_dimension':len(kernel),
            'active_kernel_basis_indices':active,**certificate,
            'seconds':round(monotonic()-start,3)}
    (HERE/'mod4_primitive.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('outside_indices','correction_coefficients')},indent=2))


if __name__=='__main__':main()
