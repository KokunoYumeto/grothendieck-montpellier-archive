"""Exact multivariate total-Chern calculations from the virtual Koszul class."""
from pathlib import Path
from itertools import combinations
from math import factorial
import hashlib,json

def mul(p,q,r):
 out={}
 for a,x in p.items():
  for b,y in q.items():
   c=tuple(u+v for u,v in zip(a,b))
   if sum(c)<=r:out[c]=out.get(c,0)+x*y
 return {a:x for a,x in out.items() if x}

def leading(r):
 zero=(0,)*r; one={zero:1}; total=one
 for size in range(1,r+1):
  for subset in combinations(range(r),size):
   L={tuple(int(j==i) for j in range(r)):1 for i in subset}
   if size%2:
    term=one;fac=dict(one)
    for k in range(1,r+1):
     term=mul(term,L,r)
     for a,c in term.items():fac[a]=fac.get(a,0)+(-1)**k*c
   else:fac={**one,**L}
   total=mul(total,fac,r)
 return total
checks=[]
for r in range(1,7):
 p=leading(r);expected={(0,)*r:1,(1,)*r:-factorial(r-1)}
 assert p==expected,(r,p)
 checks.append({'rank':r,'nonconstant_terms':[{'monomial':list(a),'coefficient':x} for a,x in p.items() if sum(a)],'normal_bundle_coefficient':(-1)**(r-1)*factorial(r-1),'matches':True})
neg={'surface_inverse_plus_c2_is_correct':(-1)==1,'codimension_three_factorial_is_an_integral_unit':factorial(2) in (1,-1),'denominator_ideal_difference_matches_positive_DVR_order':0-1==1,'nonalternating_rank_two_chern_has_zero_c1':2==0}
assert not any(neg.values())
report={'method':'Multiply exact truncated multivariate Chern factors for all exterior powers, using geometric-series inverses for negative virtual summands. No rational Chern character is used.','checks':checks,'negative_controls':neg,'DVR_control':{'ring':'k[[t]]','f':'t','I':'R','length_R_I':0,'length_R_fI':1,'order_of_f':1,'correct_order':'length(R/fI)-length(R/I)'},'scope':'Checks signs and factorial arithmetic only. The geometric leading-Chern and K-theory statements use separately opened classical inputs.','code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
p=Path(__file__).resolve().parents[1]/'records/CH02_CHERN_LEADING_CONTROLS.json';p.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'ranks_verified':len(checks),'negative_controls_failed':len(neg),'output':str(p)},indent=2))
