"""Exact generic apolar cone obstruction, frozen before source comparison.
This is not asserted to be an S2 admissible exterior prefix.
"""
from pathlib import Path
import json
import sympy as sp
u,v,t=sp.symbols('u v t')
p=sp.expand((10*u+v)*(3*u+100*v)*(3*u+10*v)*(u+v)**2)
basis=[(2,0),(1,1),(0,2)]
H=sp.Matrix([[sp.diff(p,u,a[0]+b[0],v,a[1]+b[1]).subs({u:1,v:t})
              for b in basis]for a in basis])
det=sp.factor(H.det())
def op(f,c):
 return sp.expand(sum(c[i]*sp.diff(f,u,a,v,b) for i,(a,b) in enumerate(basis)))
def ell(f,z): return sp.expand(sp.diff(f,u)+z*sp.diff(f,v))
rows=[]
for z in [1,100]:
 F=sp.Matrix([[sp.Poly(ell(ell(sp.diff(p,u,a,v,b),z),z),u,v).coeff_monomial(mon)
               for a,b in basis]for mon in [u,v]])
 ns=F.nullspace();assert len(ns)==1
 alpha=ns[0]
 den=sp.ilcm(*[a.q for a in alpha]);alpha=alpha*den
 g=sp.igcd(*[int(a) for a in alpha]);alpha=alpha/g
 value=op(op(ell(p,z),alpha),alpha)
 assert ell(ell(op(p,alpha),z),z)==0
 h1=sp.hessian(p,(u,v)).subs({u:1,v:z})
 assert h1.det()<0
 if z==1:assert value>0
 else:assert value<0
 rows.append({'ell':[1,z],'primitive_coefficients':list(map(int,alpha)),
              'primitive_square':str(value),'primitive_condition_exact_zero':True,
              'second_pairing_determinant':str(H.subs(t,z).det()),
              'first_hessian_determinant':str(h1.det())})
assert H.subs(t,63).det()*H.subs(t,64).det()<0
result={'p':str(p),'linear_factor_form':'(10u+v)(3u+100v)(3u+10v)(u+v)^2',
        'higher_hessian_determinant':str(det),
        'determinant_at_63':str(H.subs(t,63).det()),
        'determinant_at_64':str(H.subs(t,64).det()),
        'positive_real_singularity_interval':[63,64],
        'primitive_checks':rows,'S2_counterexample':False}
root=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
(root/'records/ch04_s2_postfreeze_quintic_polarizing_cone_obstruction_2026-12-05.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
