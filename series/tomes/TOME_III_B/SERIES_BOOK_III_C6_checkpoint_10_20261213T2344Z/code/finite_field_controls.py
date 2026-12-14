"""Independent exact finite controls; not a computation of fundamental groups."""
from pathlib import Path
import json

def points(p,a,b):
    return [None]+[(x,y) for x in range(p) for y in range(p)
                   if (y*y-x*x*x-a*x-b)%p==0]

def add(P,Q,p,a):
    if P is None: return Q
    if Q is None: return P
    x,y=P; u,v=Q
    if x==u and (y+v)%p==0: return None
    lam=((v-y)*pow(u-x,-1,p) if x!=u else
         (3*x*x+a)*pow(2*y,-1,p))%p
    z=(lam*lam-x-u)%p
    return z,(lam*(x-z)-y)%p

def multiples(P,p,a):
    out=[]; Q=None
    for _ in range(2*p+5):
        Q=add(Q,P,p,a);out.append(Q)
        if Q is None:return out
    raise AssertionError('order exceeds safe bound for selected control')

small=points(5,3,2)
assert small==[None,(1,1),(1,4),(2,1),(2,4)]
nine=points(5,1,1)
assert len(nine)==9
seq=multiples((0,1),5,1)
assert seq==[(0,1),(4,2),(2,1),(3,4),(3,1),(2,4),(4,3),(0,4),None]
# Over F_2, x^3+x+1 has no rational zero, and x^2+x=0.
# At infinity their ratio tends to zero. Thus RHS of the AS equation
# is 1 at each of the three base rational points; y^2+y is always 0.
rhs=[]
for x in [0,1]:
    denominator=(x**3+x+1)%2
    assert denominator==1
    rhs.append((1+(x*x+x)*pow(denominator,-1,2))%2)
rhs.append(1)
assert rhs==[1,1,1]
assert all((y*y+y)%2==0 for y in range(2))
# Nonzero-degree-only is an intentionally failing test for equality in Pic/3.
# In a cyclic group of order 9, the generator has no preimage under times 3.
triples=sorted({3*i%9 for i in range(9)})
assert triples==[0,3,6] and 1 not in triples
out={
 'elliptic_order_five': {'p':5,'a':3,'b':2,'points':small},
 'elliptic_order_nine': {'p':5,'a':1,'b':1,'points':nine,'T_multiples':seq},
 'arithmetic_Chern_control':{'three_multiples_mod9':triples,
     'T_mod3_nonzero':True,'geometric_degree_of_both_line_bundles':1},
 'artin_schreier_no_F2_points':{'base_points':[0,1,'infinity'],'rhs':rhs},
 'scope':'Exact finite-field arithmetic only. Group/cohomology conclusions require the printed mathematical proofs.'}
target=Path(__file__).resolve().parents[1]/'records/FINITE_FIELD_CONTROLS.json'
target.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
