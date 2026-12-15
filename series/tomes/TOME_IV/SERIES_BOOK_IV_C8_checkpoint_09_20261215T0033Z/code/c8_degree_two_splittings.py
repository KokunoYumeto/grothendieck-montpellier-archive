"""Exact post-comparison check of two explicit quaternion coefficient maps."""
from pathlib import Path
from datetime import datetime,timezone
import json,sympy as s
u=s.symbols('u',nonzero=True);z=s.symbols('z0:4');m=s.symbols('a b c d');M=s.Matrix(2,2,m)
pairs=[('u_minus_u',s.Matrix([[0,u],[1,0]]),s.Matrix([[0,-u],[1,0]]),((m[0]+m[3])/2,(m[2]+m[1]/u)/2,(m[2]-m[1]/u)/2,(m[0]-m[3])/(2*u))),('minus_one_two',s.Matrix([[0,-1],[1,0]]),s.Matrix([[1,1],[1,-1]]),((m[0]+m[3])/2,(m[2]-m[1])/2,(m[0]-m[3]+m[1]+m[2])/4,(-m[0]+m[3]+m[1]+m[2])/4))]
out=[]
for name,I,J,iv in pairs:
 B=[s.eye(2),I,J,I*J]
 F=sum((zz*bb for zz,bb in zip(z,B)),s.zeros(2));G=sum((zz*bb for zz,bb in zip(iv,B)),s.zeros(2))
 fg=all(s.simplify(x)==0 for x in G-M)
 gf=all(s.simplify(x.subs(dict(zip(m,list(F))),simultaneous=True)-zz)==0 for x,zz in zip(iv,z))
 det=s.Matrix.hstack(*[s.Matrix(4,1,list(b)) for b in B]).det()
 anti=I*J+J*I==s.zeros(2)
 assert fg and gf and anti
 out.append({'name':name,'basis_determinant':str(det),'forward_after_inverse':fg,'inverse_after_forward':gf,'anticommutation':anti})
r={'completed_utc':datetime.now(timezone.utc).isoformat(),'scope':'Two exact symbolic coefficient-map checks over Z[1/2,u,1/u] and Z[1/2]; no cohomological or general residue theorem is computationally certified.','cases':out}
p=Path(__file__).with_suffix('.json');p.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
