import sympy as s,json
from pathlib import Path
from datetime import datetime,timezone
A=s.Matrix([[0,0,s.I,0],[0,0,-1,0],[-s.I,1,0,0],[0,0,0,0]])
x=s.symbols('x0:4');vec=s.Matrix(x)
v1=s.Matrix([x[3],x[3],x[3],-x[0]-x[1]+x[2]])
v2=s.Matrix([0,x[3],x[3],-x[1]+x[2]])
assert A.T==-A and A.rank()==2 and A**2!=s.zeros(4) and A**3==s.zeros(4)
r=[s.expand((vec.T*v)[0]) for v in [v1,v2]]
assert r==[2*x[2]*x[3]]*2
print({'matrix_rank':2,'A2_nonzero':True,'A3_zero':True,'Euler_values':[str(y) for y in r],'time':datetime.now(timezone.utc).isoformat()})
