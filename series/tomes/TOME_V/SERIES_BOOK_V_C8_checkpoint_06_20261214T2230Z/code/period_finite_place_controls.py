"""Exact finite controls for CM lattices, finite descent, and Artin transfer.
The arbitrary-field/geometric proofs are in the frozen reconstruction files.
This certificate checks the displayed finite algebra only, including failing controls.
"""
from pathlib import Path
import datetime, hashlib, itertools, json
import sympy as s

p,r=s.symbols('p r',integer=True)
A1=s.Matrix([[0,-5],[1,0]])
A2=s.Matrix([[-1,-3],[2,1]])
P=s.Matrix([[s.Rational(1,2),s.Rational(-1,2)],[0,1]])
assert P*A1==A2*P and P.det()==s.Rational(1,2)
F=s.Matrix([[p,-p-3*r],[r,2*p+r]])
assert F*A1==A2*F
assert s.expand(F.det())==2*p*p+2*p*r+3*r*r
assert s.expand(2*F.det()-(2*p+r)**2-5*r*r)==0
squares5=sorted({x*x%5 for x in range(5)})
assert 2 not in squares5
# F det>0 for nonzero(p,r); det1 gives (2p+r)^2=2 mod5.
Q=s.Matrix([[1,1],[0,1]])
Aq=Q*A1*Q.inv()
assert Q*A1==Aq*Q and Q.det()==1 and Q.inv()*Q==s.eye(2)

# Primitive idempotents of the integral product ring and one common permutation.
def mul(a,b): return tuple(x*y for x,y in zip(a,b))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
e1,e2=(1,0),(0,1)
def swap(x): return x[1],x[0]
def shear(x): return x[0]+x[1],x[1]
vectors=list(itertools.product(range(-2,3),repeat=2))
for a in vectors:
 for x in vectors:
  assert swap(mul(a,x))==mul(swap(a),swap(x))
assert swap((1,1))==(1,1) and swap(swap(e1))==e1
assert mul(e1,e2)==(0,0)
assert mul(shear(e1),shear(e2))==(1,0)
assert shear(mul(e1,e2))==(0,0)
# Swapping A but keeping its module coordinates fixed fails naturality.
assert mul(swap(e1),e1)!=(1,0)

# B=C3, c=C2, action -1 (S3) or +1 (direct product).
def group_mul(x,y,action):
 b,e=x;d,h=y
 return ((b+(action if e else 1)*d)%3,(e+h)%2)
def inv(x,action):
 b,e=x
 return ((-(action if e else 1)*b)%3,e)
reps=[(0,0),(0,1)]
def transfer(g,action):
 total=(0,0)
 for t in reps:
  tg=group_mul(t,g,action)
  representative=(0,tg[1])
  factor=group_mul(tg,inv(representative,action),action)
  assert factor[1]==0
  total=group_mul(total,factor,action)
 return total[0]
groups=list(itertools.product(range(3),range(2)))
s3={str(g):transfer(g,-1) for g in groups}
product={str(g):transfer(g,1) for g in groups}
assert set(s3.values())=={0}
assert transfer((1,0),1)==2
for x,y in itertools.product(groups,repeat=2):
 for action in [-1,1]:
  assert transfer(group_mul(x,y,action),action)==(transfer(x,action)+transfer(y,action))%3

result={
 'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'scope':'Exact displayed algebra and finite controls only; no geometric theorem inferred from finite testing.',
 'cm':{'A1':str(A1),'A2':str(A2),'rational_intertwiner':str(P),'rational_determinant':'1/2','general_integral_intertwiner':str(F),'determinant':str(s.expand(F.det())),'squares_mod5':squares5,'unit_determinant_obstruction':'positive determinant and det1 would give square=2 mod5','positive_unimodular_intertwiner':str(Q),'positive_target_matrix':str(Aq)},
 'descent':{'common_permutation_module_checks':len(vectors)**2,'additive_shear_failure':{'product_of_image_idempotents':[1,0],'image_of_zero_product':[0,0]},'separate_module_permutation_fails':True},
 'transfer':{'generalized_dihedral_C3':s3,'direct_product_C3_C2':product,'positive_all_six_zero':True,'failing_control_b_image':2},
 'all_assertions_passed':True,
}
out=Path(__file__).resolve().parents[1]/'records/work_in_progress/period_finite_place_controls.json'
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False))
