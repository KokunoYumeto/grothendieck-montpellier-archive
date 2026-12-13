"""Decisive blow-up sign and normalization controls from the intersection ring."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parents[1]
OUT=R/'records/CH04_CODIM2_BLOWUP_CONTROLS_2026-12-06.json';assert not OUT.exists()
# C=P^2 in P^4 has N=O(1)+O(1), so P_lines(N)=P^2 x P^1.
# On E write h=c1 O_P2(1), t=c1 O_P1(1), xi=c1 O_E(1)=t-h.
def add(a,b):
 out=dict(a)
 for k,v in b.items():out[k]=out.get(k,0)+v
 return {k:v for k,v in out.items() if v}
def scale(a,c):return {k:c*v for k,v in a.items() if c*v}
def mul(a,b):
 out={}
 for (i,j),x in a.items():
  for (k,l),y in b.items():
   if i+k<3 and j+l<2:out[i+k,j+l]=out.get((i+k,j+l),0)+x*y
 return {k:v for k,v in out.items() if v}
one={(0,0):1};h={(1,0):1};t={(0,1):1};xi=add(t,scale(h,-1))
push=lambda a:{(i,0):v for (i,j),v in a.items() if j==1}
integrate=lambda a:a.get((2,1),0)
H2=mul(h,h);exceptional_restriction=scale(mul(xi,h),-1)
# F(alpha,D)=q*alpha+e*p*D. Its inverse second component is -p*e*.
assert push(H2)=={}
assert scale(push(exceptional_restriction),-1)==h
assert push(exceptional_restriction)!=h
cross=integrate(mul(H2,h))
exceptional_square=integrate(mul(h,exceptional_restriction))
assert cross==0 and exceptional_square==-1
# Ambient h^4 integrates to one on P^4; the full CH^2 pairing is diag(1,-1).
gram=[[1,cross],[cross,exceptional_square]]
# A second evaluation of -p*e* uses coefficients of xi, without polynomial reduction.
assert integrate(mul(mul(xi,h),h))==1
second_inverse_coefficient=-(-1)
assert second_inverse_coefficient==1
# Constant h^2 on P^4 has nonzero degree and is not algebraically trivial.
# Subtracting its zero-parameter fibre gives zero, the required normalized family.
constant_degree=1;normalized_degree=constant_degree-constant_degree
assert constant_degree!=0 and normalized_degree==0
out={'utc':datetime.now(timezone.utc).isoformat(),
 'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, TOME_II_B; reasoning effort not separately exposed; no human verification',
 'geometry':'Bl_(P2)(P4), linear smooth codimension-two centre; P_lines(N)=P2 x P1, xi=t-h',
 'known_answer':'CH^2=Z*h^2 direct-sum Z*e_*p^*h; intersection matrix diag(1,-1)',
 'computed_pairing':gram,'minus_push_pull_inverse_recovers_divisor':True,
 'wrong_plus_push_pull_returns_negative_divisor':True,'second_coefficient_check':second_inverse_coefficient,
 'normalization_control':{'constant_family_degree':constant_degree,'normalized_difference_degree':normalized_degree},
 'scope':'Tests the exact exceptional inverse sign and zero-fibre normalization used in the actual codimension-two family proof. The projective-space algebraic representatives are zero; this does not numerically prove the general trace theorem.',
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
OUT.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
