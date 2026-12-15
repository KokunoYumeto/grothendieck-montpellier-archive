#!/usr/bin/env python3
"""Exact finite controls for weight cancellation and both relative denominators.
These are algebraic counterchecks, not actual GT elements or profinite certificates.
"""
from itertools import product
import json
from pathlib import Path
from datetime import datetime,timezone
checks={}
checks['cubic_weight_at_three']=(3**3-3==24 and 24%8==0 and 24%16!=0)
checks['wrong_weight_one_fails']=(3-3==0)
checks['integer_three_not_full_unit']=(3%3==0)
for modulus in [8,16,32,64]:
 values={((3**3-3)*a)%modulus for a in range(modulus)}
 checks[f'finite_weight_image_mod_{modulus}']=values==set(range(0,modulus,8))
 checks[f'all_three_kummer_coordinates_cancel_mod_{modulus}']=all(tuple((3*r-3*r)%modulus for r in t)==(0,0,0) for t in product(range(0,modulus,2),repeat=3))
# D8 x C2 with a nonnormal H and a nontrivial E intersection H.
G=set(product(range(4),range(2),range(2)));one=(0,0,0)
def mul(a,b):return ((a[0]+(-1)**a[1]*b[0])%4,(a[1]+b[1])%2,(a[2]+b[2])%2)
def inv(a):return ((-(-1)**a[1]*a[0])%4,a[1],a[2])
def comm(a,b):return mul(mul(mul(a,b),inv(a)),inv(b))
def generated(gens):
 s={one};todo=[one];gens=set(gens)|{inv(x) for x in gens}
 while todo:
  x=todo.pop()
  for y in gens:
   z=mul(x,y)
   if z not in s:s.add(z);todo.append(z)
 return s
E={x for x in G if x[1]==0};H={x for x in G if x[0]==0};K=E&H
C=generated({comm(g,e) for g in G for e in E});CG=generated({comm(g,h) for g in G for h in G})
CE=generated(C|K);CH={mul(c,h) for c in C for h in H};normal_den=generated(CG|H)
checks['factorization_EH']=({mul(e,h) for e in E for h in H}==G)
checks['H_is_not_normal']=any(mul(mul(g,h),inv(g)) not in H for g in G for h in H)
checks['nontrivial_arithmetic_intersection']=(len(K)==2)
checks['relative_denominator_identity']=(CH==normal_den and E&CH==CE)
checks['full_quotient_order']=(len(E)//len(CE)==len(G)//len(normal_den)==2)
checks['omitting_intersection_fails']=(len(E)//len(C)==4)
checks['omitting_commutators_fails']=(len(E)//len(K)==4)
q=lambda g:g[0]%2
checks['actual_quotient_homomorphism']=all(q(mul(a,b))==(q(a)+q(b))%2 for a in G for b in G)
checks['actual_quotient_kernel']={g for g in G if q(g)==0}==normal_den
assert all(checks.values()),checks
out={'checked_at_utc':datetime.now(timezone.utc).isoformat(),'scope':__doc__,'checks':checks,'passed':sum(checks.values()),'total':len(checks),'finite_group_orders':{'G':len(G),'E':len(E),'H':len(H),'K':len(K),'comm_G_E':len(C),'relative_denominator':len(CE)}}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
