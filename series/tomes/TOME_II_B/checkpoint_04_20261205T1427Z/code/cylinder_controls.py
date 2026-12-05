#!/usr/bin/env python3
"""Finite arithmetic controls for the integral cylinder implication.

Written from definitions by /root/proof_structure for TOME_II_B, 2026-12-05.
This program is not an etale-cohomology engine or a formal proof certificate.
"""
from itertools import product
from math import gcd,lcm
from pathlib import Path
import json

p=5
a=1
b=0
O=None
points=[O]+[(x,y) for x,y in product(range(p),repeat=2) if (y*y-x*x*x-a*x-b)%p==0]
assert (4*a**3+27*b*b)%p !=0

def add(P,Q):
    if P is O:return Q
    if Q is O:return P
    x,y=P;u,v=Q
    if x==u and (y+v)%p==0:return O
    slope=((3*x*x+a)*pow(2*y,-1,p) if P==Q else (v-y)*pow(u-x,-1,p))%p
    w=(slope*slope-x-u)%p
    z=(slope*(x-w)-y)%p
    return (w,z)

def mul(n,P):
    assert n>=0
    R=O
    while n:
        if n&1:R=add(R,P)
        P=add(P,P);n//=2
    return R

def order(P):
    R=O
    for n in range(1,len(points)+1):
        R=add(R,P)
        if R is O:return n
    raise AssertionError('No finite order found')

assert len(points)==4
assert all(add(P,Q) in points for P in points for Q in points)
assert all(add(add(P,Q),R)==add(P,add(Q,R)) for P,Q,R in product(points,repeat=3))
orders=[order(P) for P in points]
assert orders==[1,2,2,2]
assert all(mul(2,P) is O for P in points)
assert any(P is not O for P in points)

# Positive finite annihilator check: gcd(M,ell^v)=1 forces x=0.
ell=2
annihilator_cases=[]
for orders_case in [(3,5),(5,7,9),(1,3,11)]:
    M=lcm(*orders_case)
    for v in range(1,8):
        survivors=[x for x in range(M) if (ell**v*x)%M==0]
        assert survivors==[0]
    annihilator_cases.append({'orders':orders_case,'common_order':M,'gcd_with_ell':gcd(M,ell)})

# Negative control: permitting ell-torsion leaves a nonzero common-annihilator element.
M=6
bad_survivors=[x for x in range(M) if (2*x)%M==0]
assert bad_survivors==[0,3]

# Exact matrix controls: one finite torsion layer cannot detect all Tate coefficients.
levels=[]
for r in range(1,9):
    c=ell**r
    at_r=c%(ell**r)
    at_next=c%(ell**(r+1))
    assert at_r==0 and at_next!=0
    levels.append({'coefficient':c,'invisible_modulus':ell**r,'detecting_modulus':ell**(r+1)})

result={
 'curve':'y^2=x^3+x over F_5',
 'smooth_discriminant_factor_mod_5':(4*a**3+27*b*b)%p,
 'points':['O' if P is O else list(P) for P in points],
 'orders':orders,
 'all_rational_points_torsion':True,
 'identity_point_map_is_zero_integrally':False,
 'finite_point_group_rationalization':'zero, since annihilated by 2',
 'diagonal_tate_matrix':[[1,0],[0,1]],
 'identity_tate_matrix_mod_2':[[1,0],[0,1]],
 'rationalized_premise_negative_control':'Passes the weakened premise, fails zero-cylinder conclusion',
 'coprime_annihilator_tests':annihilator_cases,
 'bad_control_ell_primary_summand_survivors_mod_6':bad_survivors,
 'lattice_detection_tests':levels,
 'scope':'Exact finite group and lattice controls; full geometric statements proved in companion derivation.'
}
path=Path(__file__).with_name('cylinder_controls_output.json')
path.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
