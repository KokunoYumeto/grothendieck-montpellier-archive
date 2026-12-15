"""Exact affine-lattice and finite-sign controls; no GT realizability assertion."""
from pathlib import Path
import json
import sympy as sp

checks=[]
def check(name,condition):
    assert bool(condition),name
    checks.append(name)

I=sp.eye(2)
O=sp.Matrix([[0,-1],[1,-1]])
Z=I+O
e=sp.Matrix([1,0])
def affine(t,A):
    return A.row_join(sp.Matrix(t)).col_join(sp.Matrix([[0,0,1]]))
u=affine([0,0],Z)
v=affine([1,0],Z)
r=u*v
a=r*u**-2
b=u**4*r
x=u**2;y=v**2
comm=x*y*x**-1*y**-1
check('cubic rotation has order three',O**3==I)
check('affine braid relation',u*v*u==v*u*v)
check('first modular translation',a[:2,:2]==I and a[:2,2]==sp.Matrix([1,1]))
check('second modular translation',b[:2,:2]==I and b[:2,2]==sp.Matrix([0,-1]))
P=a[:2,2].row_join(b[:2,2])
J=sp.Matrix([[0,1],[-1,1]])
check('primitive lattice marking',P.det()==-1 and P*J==Z*P)
check('pure commutator translation',comm==affine([-3,0],I))
A,B=sp.symbols('A B')
Rm=A*I+B*O
f=affine(-3*Rm*e,I)
yp=f**-1*y*f
newcomm=x*yp*x**-1*yp**-1
beta=I+(O-I)**2*Rm
check('raw beta scalar from actual positive conjugation',sp.simplify(newcomm[:2,2]+3*beta*e)==sp.zeros(2,1))
check('negative control reverses the positive conjugation',sp.simplify((x*(f*y*f**-1)*x**-1*(f*y*f**-1)**-1)[:2,2]+3*beta*e)!=sp.zeros(2,1))
mu=[sign*O**j for sign in [1,-1] for j in range(3)]
res=lambda m,n:tuple(int(c)%n for c in m)
check('six roots remain distinct modulo four',len({res(m,4) for m in mu})==6)
check('only identity root is one modulo four',[m for m in mu if res(m,4)==res(I,4)]==[I])
check('modulo two alone leaves the sign ambiguous',sum(res(m,2)==res(I,2) for m in mu)==2)
U=sp.Matrix([[1,1],[0,1]])
S=sp.Matrix([[0,1],[-1,0]])
Q=sp.diag(1,-1)
check('harmonic first conjugated input',res(Q*U*Q,3)==res(U**2,3))
check('harmonic second conjugated input',res(Q*S*Q,3)==res(-S,3))
check('even signs survive exponent inversion',all(res(S**(-n),3)==res(S**n,3) for n in [0,2]))
check('odd exponents do not define a central half sign',all(res(S**n,3) not in [res(I,3),res(-I,3)] for n in [1,3]))
out={'scope':__doc__,'passed':len(checks),'checks':checks,'basis_matrix':[list(map(int,P.row(i))) for i in range(2)],'beta_operator':str(beta),'all_assertions_passed':True}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
