"""Independent normal-form check of the exact quotient, using SymPy."""
from pathlib import Path
from datetime import datetime, timezone
import sympy as s
import hashlib,json

x,y=s.symbols('x y')
generators=[x**4,y**2-x*y,x**2*y-x**3,x**3*y]
G=s.groebner(generators,y,x,order='lex',domain=s.QQ)
nf=lambda p:s.expand(G.reduce(s.expand(p))[1])
expected=[y**2-x*y,x**2*y-x**3,x**4]
assert set(p.as_expr() for p in G.polys)==set(expected)
basis=[1,x,y,x*x,x*y,x**3]
assert all(nf(b)==b for b in basis)
assert nf(x**3-y**3)==0 and nf(x**3)!=0
assert all(nf(x**a*y**(4-a))==0 for a in range(5))
degree4=[x*x,x*y]
def coordinates(p,bb):
    pp=s.Poly(nf(p),x,y)
    return [pp.coeff_monomial(b) for b in bb]
Mx=s.Matrix.hstack(*[s.Matrix(coordinates(x*b,degree4)) for b in [x,y]])
My=s.Matrix.hstack(*[s.Matrix(coordinates(y*b,degree4)) for b in [x,y]])
pair=s.Matrix([[s.Poly(nf(a*b),x,y).coeff_monomial(x**3) for b in degree4] for a in [x,y]])
assert Mx==s.eye(2) and My==s.Matrix([[0,0],[1,1]]) and (Mx.rank(),My.rank())==(2,1)
assert pair==s.ones(2) and pair.rank()==1
assert nf(x*x-y*y)!=0
# Check the other multiplication maps for x directly, not by a general theorem.
pieces=[[1],[x,y],[x*x,x*y],[x**3]]
ranks=[]
for i in range(4):
    for j in range(i,4):
        mat=s.Matrix.hstack(*[s.Matrix(coordinates(x**(j-i)*b,pieces[j])) for b in pieces[i]])
        assert mat.rank()==min(len(pieces[i]),len(pieces[j]))
        ranks.append({'from_half_degree':i,'to_half_degree':j,'rank':mat.rank()})
result={'at_utc':datetime.now(timezone.utc).isoformat(),'method':'SymPy Groebner normal forms; different from the worker homogeneous-ideal Gaussian elimination',
 'sympy_version':s.__version__,'groebner_basis':[str(p.as_expr()) for p in G.polys],
 'standard_monomials':[str(b) for b in basis],'matrices':{'x':Mx.tolist(),'y':My.tolist(),'pairing':pair.tolist()},
 'equal_nonzero_cubes':True,'squares_distinct':True,
 'all_x_power_maps_have_maximal_rank':ranks,
 'adverse_control':'The same nonzero cube coexists with unequal middle ranks 2 and 1; the claimed implication fails.',
 'all_checks_passed':True,'field_actually_computed':'Q',
 'arbitrary_field_scope':'The written proof and monic overlap argument, not this rational computation, cover arbitrary fields.',
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
print(json.dumps(result,indent=2,default=int))
