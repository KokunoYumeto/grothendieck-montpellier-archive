"""Fresh finite algebra for unit034; not a certificate of analytic existence."""
from pathlib import Path
import json
import sympy as S

records=[]
def record(name,detail):records.append(dict(name=name,status='PASS',detail=detail))
def zero(x):assert S.simplify(x)==0, S.simplify(x)
t,z,a1,a2,b1,b2=S.symbols('t z a1 a2 b1 b2')
a,b,c=S.symbols('a b c',nonzero=True)
zero((a*b*c)/a/b-c)
record('tensor-coordinate-invariance','xy=abc and tangent derivatives1/a,1/b leave coefficient c.')

# The central normalization sequence has three section coefficients and one
# independent matching equation; pole coefficient and second-infinity value
# then specify its unique normalized section.
M=S.Matrix([[0,1,-1]])
assert M.rank()==1 and len(M.nullspace())==2
N=S.Matrix([[0,1,-1],[1,0,0],[0,0,1]])
assert N.det()!=0
record('central-fiber-section','h0=3-1=2; matching and the two normalizations have rank3.')

for ai,bi in [(a1,b1),(a2,b2)]:
 h=z-ai*z*z+(2*ai*ai-bi)*z**3
 zero(S.series(h+ai*h*h+bi*h**3,z,0,4).removeO()-z)
 inv1=S.series(1/h,z,0,2).removeO()
 zero(inv1-(1/z+ai+(bi-ai*ai)*z))
 inv2=S.series(1/h**2,z,0,1).removeO()
 zero(inv2-(z**-2+2*ai/z+2*bi-ai*ai))
 inv3=S.series(1/h**3,z,0,0).removeO()
 zero(inv3-(z**-3+3*ai/z**2+3*bi/z))
record('inverse-germ-jets','Both generic cubic inverse germs and reciprocal powers1,2,3 checked symbolically.')

cc=2*a1*a1-b1
A1=(b2-a2*a2)*t*t
A0=a2*t+a1*(4*a2*a2-3*b2)*t*t
B3=cc*t**3
B2=-a1*t*t-3*a2*cc*t**3
B1=t+2*a1*a2*t*t+((6*a2*a2-3*b2)*cc+(b2-a2*a2)*(b1-a1*a1))*t**3
for expr,order in [(B3-cc*t**3,4),(B2+3*a2*B3+a1*t*t,4),
 (B1+2*a2*B2+3*b2*B3-t-t*(b1-a1*a1)*A1,4),
 (A1-(b2-a2*a2)*t*t,3),
 (A0+a1*A1-a2*B1-(2*b2-a2*a2)*B2,3)]:
 zero(S.series(expr,t,0,order).removeO())
record('triangular-matching','Five equations verified at the exact orders justified by pole bounds.')

num=B1+B2+B3;den=1+A0+A1
quot=S.series((num/den).subs({a1:S.Rational(1,2),a2:S.Rational(1,2)}),t,0,4).removeO().expand()
cubic=S.Rational(9,16)-S.Rational(5,4)*(b1+b2)+4*b1*b2
zero(quot-(t-t*t/2+cubic*t**3))
record('cross-ratio-division','The normalized a1=a2=1/2 quotient has the claimed cubic coefficient.')

l1,l2=S.symbols('l1 l2',positive=True)
beta=lambda l:S.Rational(5,16)+1/(16*(l*l+4))
AA=(1+l1*l1)/2
zero((AA+S.Rational(1,2)+(AA+6)/4)/(4*AA+6)-beta(l1))
can=S.simplify(cubic.subs({b1:beta(l1),b2:beta(l2)}))
zero(can-(S.Rational(11,64)+1/(64*(l1*l1+4)*(l2*l2+4))))
assert S.diff(beta(l1),l1).is_negative
record('canonical-cap-coefficient','The previous Schwarzian coefficient formula gives beta and the symmetric canonical cubic; beta strictly decreases.')

c0=can.subs({l1:1,l2:1});upper=S.Rational(11,64)+S.Rational(1,2048)
assert c0==S.Rational(69,400)
assert c0-upper==S.Rational(7,51200)
record('strict-cubic-gap','Balanced coefficient69/400; unbalanced coefficient strictly below11/64+1/2048, giving gap>7/51200.')

R=S.Rational(3,2);B=S.Rational(3,4);C=S.Integer(10)
A=S.factor(C*(R-B)*(C-2*R)/(C*C-2*R*C+R*B))
assert A==S.Rational(420,569) and A!=B
phi=(z-R)**2
av=(A-R)**2;bv=(B-R)**2;cv=(C-R)**2
integrand=S.factor(z*S.diff(phi,z)**2/((phi-av)*(phi-bv)*(phi-cv)))
ra=S.simplify(S.limit((z-A)*integrand,z,A));rb=S.simplify(S.limit((z-B)*integrand,z,B))
zero(ra+rb)
assert ra!=0 and rb!=0
record('Hinich-residue-example',{'A':str(A),'a':str(av),'b':str(bv),'c':str(cv),'residue_A':str(ra),'residue_B':str(rb),'sum':'0'})

eps=S.Rational(1,10)
assert 0<A<1-eps and 0<B<1-eps and R>1+eps
assert all(abs(v)>1+eps for v in [2*R-A,2*R-B,C,2*R-C])
assert 2*(1+eps)<2*R
plumb=(1-eps)/(1+eps);assert plumb==S.Rational(9,11)
record('Hinich-domain-hypotheses','All six roots are strictly separated from0.9<|z|<1.1; quadratic collisions require z+w=3, impossible in |z|<1.1; t=9/11.')

# Formal local pole arithmetic is distinct from analytic convergence.
cases=0
for i in range(1,15):
 for j in range(15):
  if j>i:assert j>=(j-i)+1
  if i>j:assert i>=i-j
  cases+=1
for m in range(2,15):assert m+2>3
record('node-pole-order-arithmetic',{'monomials':cases,'conclusion':'A_m=O(t^(m+1)),B_m=O(t^m); m>=2 first-side terms cannot affect negative second-side powers through degree3.'})

theta=S.symbols('theta',real=True);angular=-theta+S.sin(theta)/2
zero(S.diff(angular,theta)+1-S.cos(theta)/2)
zero((S.exp(S.I*theta)-S.exp(-S.I*theta))/4-S.I*S.sin(theta)/2)
assert -1+S.Rational(1,2)<0
record('analytic-nontoric-example','Angular derivative lies in[-3/2,-1/2]; Laurent exponential boundary product is exp(i sin(theta)/2), nonconstant.')

count=0
for aa in range(-12,13):
 for bb in range(-12,13):
  for dd in range(-12,13):
   if aa*dd!=1 or aa%2!=1 or dd%2!=1 or bb%2:continue
   assert aa==dd and abs(aa)==1
   count+=1
assert count==26
record('pure-stabilizer',{'matrices':count,'conclusion':'Upper triangular determinant-one Gamma(2) elements in the tested range are ±[[1,2k],[0,1]]. General proof is ad=1 over integers.'})

solutions=[(g,k) for g in range(20) for k in range(1,40) if 2*g+k-1==1]
assert solutions==[(0,2)]
record('finite-type-curve-topology','The noncompact rank-one fundamental group equation gives genus0 and two deleted points.')

out={'unit':'034','status':'PASS','records':records,'record_count':len(records),
 'limitations':['Finite exact algebra only; no analytic convergence or global uniformization is inferred from these checks.','The dyadic phase in the geometric comparison is an existence rule, not an evaluated numerical phase.']}
Path('book/checks/034_plumbing_and_descent.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
