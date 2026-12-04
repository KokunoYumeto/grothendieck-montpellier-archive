"""Exact checks of the existing manuscript's polygon calculations.

This is a bounded independent arithmetic control for the written general
arguments. It does not produce reading or treatment records.
"""
from pathlib import Path
import json
import sympy as s

T, B, x, y = s.symbols('T B x y')
M = s.Matrix([[T, -1, 1], [1, 0, 0], [0, 0, 1]])
r0 = s.Matrix([[-1, T, 1], [0, 1+B, 0], [0, 0, 1]])
r1 = s.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
assert all(s.expand(z)==0 for z in r0*r0-s.eye(3)-s.Matrix([[0,T*B,0],[0,B*(B+2),0],[0,0,0]]))
assert s.expand((r0*r1).det()-(1+B)) == 0
assert (r0*r1).subs(B,0) == M
N = M.subs(T,2)-s.eye(3)
assert N**3 == s.zeros(3) and N**2 != s.zeros(3)

S = {-1:s.Integer(0),0:s.Integer(1)}
for j in range(1,26):
    S[j] = s.expand(T*S[j-1]-S[j-2])
F = {0:s.Integer(0),1:s.Integer(1),2:s.Integer(1)}
for n in range(3,51):
    F[n] = S[n//2]+S[n//2-1] if n%2 else S[n//2-1]
X = {-1:s.Integer(0),0:s.Integer(0),1:s.Integer(1)}
for n in range(2,26):
    X[n]=s.expand(1+T*X[n-1]-X[n-2])
for n in range(1,25):
    assert s.expand(X[n]-F[n]*F[n+1]) == 0
    a,b,c,d=X[n],X[n-1],X[n+1],X[n-2]
    proposed=s.Matrix([[c-a,b-a,a],[a-b,d-b,b],[0,0,1]])
    assert all(s.expand(z)==0 for z in M**n-proposed)
for n in range(2,25):
    assert s.expand(F[n]*F[n+1]+(F[n-2]-T*F[n])*F[n-1]-1)==0

ring_cases=0
for modulus in range(2,13):
    for alpha in range(modulus):
        mat=M.subs(T,alpha); power=s.eye(3)
        for n in range(1,25):
            power=(power*mat).applyfunc(lambda z:int(z)%modulus)
            closed=all(int(z)%modulus==0 for z in power-s.eye(3))
            assert closed == (int(F[n].subs(T,alpha))%modulus==0)
            ring_cases+=1

def det(a,b): return a[0]*b[1]-a[1]*b[0]
field_cases=[]
for p in [2,3,5,7,11,13]:
    for alpha in range(p):
        v=(0,0); orbit=[]
        while v not in orbit:
            orbit.append(v);v=((1+alpha*v[0]-v[1])%p,v[0])
        assert v==(0,0)
        n=len(orbit);assert n>=3
        incidence=[]
        for i in range(n):
            a,b=orbit[i],orbit[(i+1)%n]
            edge=((b[0]-a[0])%p,(b[1]-a[1])%p)
            hits=[j for j,c in enumerate(orbit) if det(edge,((c[0]-a[0])%p,(c[1]-a[1])%p))%p==0]
            assert set(hits)=={i,(i+1)%n},(p,alpha,i,hits)
            incidence.append(hits)
        if alpha==2%p:
            assert n==(4 if p==2 else p)
        elif alpha==-2%p:
            assert n==2*p
        else:
            assert (p-1)%n==0 or (p+1)%n==0
        field_cases.append({'p':p,'alpha':alpha,'period':n,'all_sides_have_only_endpoints':True})

z=s.symbols('z')
C={0:s.Integer(2),1:T}
for j in range(2,25): C[j]=s.expand(T*C[j-1]-C[j-2])
for j in range(1,13):
    assert s.expand(C[j].subs(T,z+1/z)-z**j-z**(-j))==0
for r in range(1,5):
    for t in range(1,5):
        assert s.expand(C[r].subs(T,C[t])-C[r*t])==0

lam,b=s.symbols('lam b')
rank_one=s.Matrix([[-1,1],[0,1]])
h=s.Matrix([[lam,b],[0,lam+2*b]])
assert all(s.expand(z)==0 for z in h*rank_one-rank_one*h)
a,b,c=s.symbols('a b c')
transfer=lambda a:s.Matrix([[a,1],[-1,0]])
assert s.expand(s.trace(transfer(a)*transfer(b)*transfer(c))-(a*b*c-a-b-c))==0

report={'symbolic_coordinate_and_power_checks':24,
        'bezout_checks':23,'residue_ring_closure_cases':ring_cases,
        'finite_field_incidence_cases':field_cases,
        'stellation_compositions':16,
        'scope':'bounded exact controls; general proofs and hypotheses are in the chapter'}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='finite_field_incidence_cases'}))
print('finite field families:',len(field_cases))
