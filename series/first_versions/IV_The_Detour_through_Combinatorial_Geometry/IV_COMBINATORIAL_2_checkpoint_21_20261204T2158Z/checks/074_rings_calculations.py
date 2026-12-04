"""Exact checks of the authored unit074 examples and all-rank formulas.

This program verifies algebra; it creates no reading or audit judgments.
"""
from pathlib import Path
import json
from itertools import product
import sympy as s

checks=[]
def record(name, value, detail):
    assert value, name
    checks.append(dict(check=name, passed=True, detail=detail))

for m in range(2,7):
    I=s.eye(m+1)
    parameters=s.symbols('p0:'+str(m-1))
    basis=[I[:,j] for j in range(m+1)]
    directions=[basis[j+1]-basis[j] for j in range(m)]
    covectors=[]; generators=[]
    for i in range(m):
        h=s.zeros(1,m+1);h[0,i]=1;h[0,i+1]=-1
        for j in range(i+2,m+1):h[0,j]=1+parameters[i]
        covectors.append(h);generators.append(I+directions[i]*h)
    record(f'm={m} involutions and flag gallery',
           all(g*g==I for g in generators)
           and all(generators[i]*basis[i]==basis[i+1] for i in range(m)),
           'Symbolic matrices over the full polynomial coefficient ring.')
    record(f'm={m} distant commutation',
           all(s.simplify(generators[i]*generators[j]-generators[j]*generators[i])==s.zeros(m+1)
               for i in range(m) for j in range(m) if abs(i-j)>1),
           'Both tail dependence and coordinate displacement checked.')
    for i in range(m-1):
        D=s.Matrix.hstack(directions[i],directions[i+1])
        T=s.Matrix([[parameters[i]+1,-parameters[i]-2],[1,-1]])
        record(f'm={m} adjacent plane {i}',
               s.simplify(generators[i]*generators[i+1]*D-D*T)==s.zeros(m+1,2)
               and T.det()==1 and s.trace(T)==parameters[i],
               'Action on the actual gallery direction basis, including sign convention.')

A=s.Matrix([[1,0,0],[2,-1,1],[0,0,1]])
B=s.Matrix([[1,0,0],[0,1,0],[0,1,-1]])
v0=s.Matrix([1,0,0]);v1=A*v0;v2=B*v1
record('integral gallery determinant',
       A*A==s.eye(3) and B*B==s.eye(3)
       and s.Matrix.hstack(v0,v1,v2).det()==4,
       'The displayed independent vectors fail to be an integral basis.')

x,y,z,w=s.symbols('x y z w')
def q(v):return (v[0]*v[0]+v[0]*v[1]+v[2]*v[3])%2
points=list(product(range(2),repeat=4))
def antipode(v):return ((v[0]+v[1])%2,v[1],v[2],v[3])
record('marked antipode in characteristic two',
       all(q(antipode(v))==q(v) and antipode(antipode(v))==v for v in points)
       and all(antipode(v)==v for v in points if v[1]==0)
       and any(antipode(v)!=v for v in points),
       'q=x^2+xy+zw, pi=(1,0,0,0), ell=y: nontrivial isometry fixes V pointwise.')

u,v=s.symbols('u v')
P0=s.Matrix([0,0,1]);P1=s.Matrix([1,0,1]);P3=s.Matrix([u,v,1])
record('finite incidence minor example',
       s.Matrix.hstack(P0,P1,P3).det()==v,
       'The forbidden vertex-on-edge locus is exactly V(v).')

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'status':'PASS','checks':checks},indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':len(checks),'record':str(out)}))
