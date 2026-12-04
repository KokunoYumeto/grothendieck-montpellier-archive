"""Independent exact tests for the genus-two threefold example used in chapter III.8."""
import itertools
import sympy as sp
x,y,z=sp.symbols('x y z')
finite=[(0,1),(1,1),(-1,1),(sp.I,1),(-sp.I,1),(1,0)]
coeff={(0,0,0):1,(1,0,0):7,(0,1,0):3,(0,0,1):2,(1,1,0):13,(1,0,1):11,(0,1,1):5,(1,1,1):19}
def form(p):
 return sp.expand(sum(v*sp.prod(q[1-b] for q,b in zip(p,bits)) for bits,v in coeff.items()))
for chart in itertools.product(range(2),repeat=3):
 poly=form([(1,t) if b else (t,1) for t,b in zip((x,y,z),chart)])
 basis=sp.groebner([poly]+[sp.diff(poly,t) for t in (x,y,z)],x,y,z)
 assert list(basis)==[1]
for pos in range(3):
 for b in finite:
  pts=[(x,1),(y,1)]
  pts.insert(pos,b)
  pp=sp.Poly(form(pts),x,y)
  a,b0,c,d=[pp.coeff_monomial(tt) for tt in (x*y,x,y,1)]
  assert sp.expand(a*d-b0*c)!=0
assert all(form(q)!=0 for q in itertools.product(finite,repeat=3))
print('8 affine Jacobian ideals, 18 restricted determinants and 216 branch triples verified exactly.')
