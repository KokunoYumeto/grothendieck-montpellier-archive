"""Exact scalar-hyperbolicity obstruction, not an S2 counterexample.
Source exposure: Macias-Marques et al., arXiv:2208.05653v1, Example 5.9.
All derivatives and kernel/sign certificates below are recomputed here.
"""
from pathlib import Path
import sympy as s,json
X,Y,U,V=s.symbols('X Y U V')
p=Y**4-6*X**2*Y**2
G=s.expand((U+V)**2*(U**2+10*U*V+V**2))

def check(F,a,b,ell,coeffs):
 ops=[(2,0),(1,1),(0,2)]
 H=s.Matrix([[s.diff(F,a,I[0]+J[0],b,I[1]+J[1])for J in ops]for I in ops])
 alpha=sum(c*s.diff(F,a,I[0],b,I[1])for c,I in zip(coeffs,ops))
 prim=s.expand(ell[0]*s.diff(alpha,a)+ell[1]*s.diff(alpha,b))
 vec=s.Matrix(coeffs)
 return {'polynomial':str(F),'second_derivative_pairing':H.tolist(),'second_pairing_characteristic_polynomial':str(H.charpoly().as_expr().factor()),'primitive_operator_coefficients':coeffs,'primitive_times_ell_applied_to_polynomial':str(prim),'primitive_is_nonzero_in_apolar_algebra':alpha!=0,'primitive_square_pairing':int((vec.T*H*vec)[0]),'first_hessian_at_ell':s.hessian(F,(a,b)).subs({a:ell[0],b:ell[1]}).tolist()}
res={'original_hyperbolic_example':check(p,X,Y,[0,1],[1,0,1]),'positive_coefficient_stable_transform':check(G,U,V,[1,1],[5,-8,5]),'linear_transform_identity_verified':s.expand(p.subs({X:U-V,Y:3*(U+V)})-27*G)==0,'S2_counterexample':False,'reason_not_S2_counterexample':'No realization as the full quaternionic exterior quotient for an admissible prefix has been supplied.'}
print(json.dumps(res,indent=2,default=str))
Path('/workspace/scratch/5bf771930fc0/TOME_II_B/records/ch04_s2_postfreeze_hyperbolic_apolar_obstruction_2026-12-05.json').write_text(json.dumps(res,indent=2,default=str)+'\n')
