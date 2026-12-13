#!/usr/bin/env python3
"""Exact small controls from definitions, not an implementation mirror."""
import json
from pathlib import Path
from datetime import datetime,timezone
import sympy as s
# Cohomology of projective four-space: basis 1,h,h^2,h^3,h^4.
L=s.zeros(5)
for i in range(4):L[i+1,i]=1
U=L.T
cut=s.diag(0,1,1,1,0);pi=s.diag(0,1,0,0,0)
wrong=U**2*L**2*cut;right=cut*U**2*cut*L**2*cut
assert wrong!=pi and right==pi
# Polynomial primitive lift: (x+y) sum(-x)^a y^(d-a) has only
# its two endpoint terms; x^(d+1)p=0 and y^(d+1)=0 kill these.
x,y=s.symbols('x y')
for d in range(13):
 lift=sum((-1)**a*x**a*y**(d-a) for a in range(d+1))
 assert s.expand((x+y)*lift-y**(d+1)-(-1)**d*x**(d+1))==0
 # coefficient of y^d in square gives (-1)^d(d+1)x^d.
 assert s.expand(lift**2).coeff(y,d)==(-1)**d*(d+1)*x**d
# Rational linear injection (a,b)->a+sqrt(2)b loses injectivity
# after extending scalars; a rational Gram test is an extra input.
k=s.Matrix([[-s.sqrt(2)],[1]])
assert (s.Matrix([[1,s.sqrt(2)]])*k)==s.zeros(1,1)
result={'at_utc':datetime.now(timezone.utc).isoformat(),'P4_single_cut':[[int(v) for v in row] for row in wrong.tolist()],'P4_double_cut':[[int(v) for v in row] for row in right.tolist()],'primitive_lift_values_d':list(range(13)),'scalar_extension_adverse_kernel':['-sqrt(2)','1'],'outcome':'All exact assertions passed. Finite controls, not proofs of the universal statements.'}
print(json.dumps(result,indent=2))
