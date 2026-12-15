"""Exact checks of the explicit model, torsor, and cohomology maps.

These computations verify compositions and polynomial identities.  They
do not replace the transcendence, descent, or Haar arguments in the text.
"""
from pathlib import Path
import json, datetime, hashlib
import sympy as S

x,y,X,Y,u,v,s,a,t,A,B=S.symbols('x y X Y u v s a t A B')
O,pi=S.symbols('Omega pi', nonzero=True)
res={}
def zero(name, value):
    value=S.simplify(value)
    assert value == 0, (name,value)
    res[name]={'residual':str(value),'passed':True}

# Seed model: (x,y) -> (x,y/2), including inverse composition.
zero('seed_equation', (y/2)**2-x**3+x-(y*y-4*x**3+4*x)/4)
zero('seed_inverse_y', 2*(y/2)-y)
zero('seed_first_differential', 1/(y/2)-2/y)
zero('seed_second_differential', x/(y/2)-2*x/y)

# Added model: (x,y) -> (2*x,sqrt(2)*y), with exact base field.
zero('added_equation', (S.sqrt(2)*y)**2-(2*x)**3+3*a*(2*x)+2*a-2*(y*y-4*x**3+3*a*x+a))
zero('added_inverse_x', (2*x)/2-x)
zero('added_inverse_y', (S.sqrt(2)*y)/S.sqrt(2)-y)
zero('added_first_differential', 2/(S.sqrt(2)*y)-S.sqrt(2)/y)
zero('added_second_differential', (2*x)*2/(S.sqrt(2)*y)-2*S.sqrt(2)*x/y)
ar=s/(s-1728)
zero('source_j', (1728*4*(-3*a)**3/(4*(-3*a)**3+27*(-2*a)**2)).subs(a,ar)-s)
zero('reconstructed_j', (1728*(3*a)**3/((3*a)**3-27*a*a)).subs(a,ar)-s)

B0=S.Matrix([[1,-1],[S.I,S.I]])
P=S.Matrix([[O,-pi/O],[S.I*O,S.I*pi/O]])
for i,z in enumerate(P-B0*S.diag(O,pi/O)):zero('period_factor_'+str(i),z)
zero('period_determinant',P.det()-2*S.I*pi)
for i,z in enumerate(B0.inv()*P-S.diag(O,pi/O)):zero('period_inverse_'+str(i),z)

# Torsor curve from U+V=s and inversion on the torus.
zero('left_curve',u*(X/u)+v*((s-X)/v)-s)
zero('inverse_curve', (u*Y+v*X-s*X*Y).subs({X:u/t,Y:v/(s-t)}, simultaneous=True))
zero('curve_inversion', (u/Y+v/X-s/(X*Y))*X*Y-(u*X+v*Y-s))

# The homogeneous nodal normalization has no affine chart dependence.
nx=v*(u*u-v*v); ny=u*(u*u-v*v); nz=v**3
zero('nodal_homogeneous_equation',ny*ny*nz-nx*nx*(nx+nz))
zero('nodal_rational_inverse', (ny/nx)-(u/v))
for sign in [1,-1]:
    zero('node_x_'+str(sign), nx.subs({u:sign,v:1}))
    zero('node_y_'+str(sign), ny.subs({u:sign,v:1}))
d1=S.zeros(1,2)
d2=S.Matrix([[1,-1],[-1,1]])
assert d1*d2==S.zeros(1,2)
assert d2.rank()==1 and 2-d1.rank()-d2.rank()==1
assert d2.T*S.Matrix([1,1])==S.zeros(2,1)
res['cellular_h1']={'dimension':1,'connecting_cocycle':[1,1],'passed':True}

# Exact interpolation inverse and idempotents of the joint image algebra.
f=A*(2-t)+B*(t-1)
zero('interpolation_at_one',f.subs(t,1)-A)
zero('interpolation_at_two',f.subs(t,2)-B)
mod=(t-1)*(t-2)
zero('idempotent_one',S.rem((2-t)**2-(2-t),mod,t))
zero('idempotent_two',S.rem((t-1)**2-(t-1),mod,t))
zero('orthogonal_idempotents',S.rem((2-t)*(t-1),mod,t))

root=Path(__file__).resolve().parents[1]
out={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
     'sympy':S.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'scope':'Exact map compositions, model equations, comparison matrices, curve inversion, nodal morphism, cellular cohomology and joint-algebra interpolation; no transcendence claim is delegated to computation.',
     'checks':res,'passed':True}
(root/'records/work_in_progress/period_orbit_frame_symbolic.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'at':out['at'],'checks':len(res),'passed':True}))
