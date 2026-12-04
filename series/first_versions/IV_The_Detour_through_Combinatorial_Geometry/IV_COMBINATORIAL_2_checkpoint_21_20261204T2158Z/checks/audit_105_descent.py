"""Independent finite and integral checks for the descent exposition.

Written by the nonauthor root auditor. No writer check code is imported.
The finite enumeration checks the supplied K78-03:M44 example; it is
not evidence for a new planar realization statement. Symbolic checks
support, and do not replace, the proofs in the independent audit.
"""
from itertools import permutations, combinations
from math import gcd
from pathlib import Path
import json
import sympy as s

report = {}

def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))

def inverse(a):
    out = [0]*len(a)
    for i,j in enumerate(a):
        out[j] = i
    return tuple(out)

def powers(a):
    identity = tuple(range(len(a)))
    out, b = [], identity
    while b not in out:
        out.append(b)
        b = compose(a,b)
    assert b == identity
    return set(out)

u = tuple((x+1)%8 for x in range(8))
v = tuple((5*x+1)%8 for x in range(8))
C, D = powers(u), powers(v)
assert len(C) == len(D) == 8 and C != D
assert len({g[0] for g in D}) == 8
NC, ND = set(), set()
for h in permutations(range(8)):
    hi = inverse(h)
    if compose(compose(h,u),hi) in C: NC.add(h)
    if compose(compose(h,v),hi) in D: ND.add(h)
H = {tuple((a*x+b)%8 for x in range(8))
     for a in [1,3,5,7] for b in range(8)}
assert NC == ND == H and len(H) == 32
report['supplied_eight_point_example'] = {
    'permutations_examined':40320,'orders':[len(C),len(D)],
    'normalizer_orders':[len(NC),len(ND)],'normalizers_equal':True,
    'cyclic_groups_distinct':True}

# Integer affine matrices, rather than only their permutations of vertices.
models = {
3: ([(0,0),(1,0),(0,1)],s.Matrix([[-1,-1,1],[1,0,0],[0,0,1]]),
    s.Matrix([[0,1,0],[1,0,0],[0,0,1]])),
4: ([(0,0),(1,0),(1,1),(0,1)],s.Matrix([[0,-1,1],[1,0,0],[0,0,1]]),
    s.Matrix([[0,1,0],[1,0,0],[0,0,1]])),
6: ([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)],
    s.Matrix([[0,-1,0],[1,1,0],[0,0,1]]),
    s.Matrix([[1,1,0],[0,-1,0],[0,0,1]]))}
checks = []
for n,(points,U,J) in models.items():
    assert U**n == J**2 == s.eye(3) and J*U*J == U.inv()
    for i,p in enumerate(points):
        assert tuple((U*s.Matrix([*p,1]))[:2]) == points[(i+1)%n]
    assert tuple((J*s.Matrix([*points[0],1]))[:2]) == points[0]
    diffs = [s.Matrix(points[i])-s.Matrix(points[0]) for i in [1,2]]
    det = int(s.Matrix.hstack(*diffs).det())
    assert abs(det)==1
    ideals = [gcd(abs(a[0]-b[0]),abs(a[1]-b[1]))
              for a,b in combinations(points,2)]
    assert set(ideals) == ({1,2} if n==6 else {1})
    reductions = {}
    for p in [2,3,5,7]:
        reductions[p] = len({(x%p,y%p) for x,y in points})
        assert reductions[p] == (3 if n==6 and p==2 else n)
    checks.append({'degree':n,'frame_determinant':det,
                   'pair_difference_gcds':ideals,'geometric_vertex_counts':reductions})
square = models[4][1]
assert square**2 % 2 == s.Matrix([[1,0,1],[0,1,1],[0,0,1]])
assert square[:2,:2]**2 % 2 == s.eye(2)
report['integral_models'] = checks

# Enumerate the actual inertia subgroup in units mod n, without using
# an order-only bound. Isolate the characteristic-two residual case.
inertia = []
for n in range(3,121):
    for p in s.factorint(n):
        q = p**s.factorint(n)[p]
        m = n//q
        image = {k for k in range(n) if gcd(k,n)==1 and (k-1)%m==0}
        sign_test = image <= {1,n-1}
        char2_obstruction = (p==2 and n%4==2)
        predicted = sign_test and not char2_obstruction
        assert predicted == ((p,n) in [(2,4),(3,3),(3,6)])
        inertia.append({'p':int(p),'n':n,'image_order':len(image),
                        'sign_test':sign_test,'distinct_vertex_test':predicted})
report['inertia_cases'] = len(inertia)
report['inertia_sign_survivors'] = [r for r in inertia if r['sign_test']]

z,U = s.symbols('z U')

def trace_poly(n):
    phi = s.Poly(s.cyclotomic_poly(n,z),z)
    d = phi.degree()//2
    P = [s.Integer(2),U]
    for k in range(2,d+1): P.append(s.expand(U*P[-1]-P[-2]))
    psi = phi.nth(d) + sum(phi.nth(d+k)*P[k] for k in range(1,d+1))
    assert s.expand(z**d*psi.subs(U,z+1/z)-phi.as_expr()) == 0
    return s.Poly(psi,U)

traces = {n:trace_poly(n) for n in range(3,37)}
report['integral_trace_presentations'] = len(traces)
norms = []
for q in range(3,33):
    f = s.factorint(q)
    if len(f)!=1: continue
    p = int(next(iter(f)))
    phi = s.Poly(s.cyclotomic_poly(q,z),z)
    e = phi.degree()
    shifted = s.Poly(phi.as_expr().subs(z,z+1),z)
    assert shifted.LC()==1 and shifted.TC()==p
    assert all(int(shifted.nth(k))%p==0 for k in range(e))
    rem = s.rem(s.Poly((z-1)**e,z),phi)
    assert all(int(c)%p==0 for c in rem.all_coeffs())
    unit = rem.as_expr()/p
    root_norm = s.resultant(phi.as_expr(),z-1,z)
    unit_norm = s.resultant(phi.as_expr(),unit,z)
    assert root_norm==p and unit_norm==1
    psi = traces[q]
    d = psi.degree()
    rem2 = s.rem(s.Poly((U-2)**d,U),psi)
    assert all(int(c)%p==0 for c in rem2.all_coeffs())
    vunit = rem2.as_expr()/p
    delta_norm = s.resultant(psi.as_expr(),U-2,U)
    vnorm = s.resultant(psi.as_expr(),vunit,U)
    assert psi.eval(2)==p and delta_norm==(-1)**d*p
    assert vnorm==(-1)**(d*d)
    norms.append({'conductor':q,'p':p,'root_norm':int(root_norm),
                  'root_unit_norm':int(unit_norm),'trace_norm':int(delta_norm),
                  'trace_unit_norm':int(vnorm)})
report['prime_power_norms'] = norms

# Integral tensor basis: its determinant must be a unit, not just nonzero.
tensor = []
for m in range(2,11):
    for n in range(m+1,13):
        if gcd(m,n)!=1: continue
        if m*n>60: continue
        phi = s.Poly(s.cyclotomic_poly(m*n,z),z)
        cols=[]
        for a in range(int(s.totient(m))):
            for b in range(int(s.totient(n))):
                rem=s.rem(s.Poly(z**(n*a+m*b),z),phi)
                cols.append(s.Matrix([rem.nth(k) for k in range(phi.degree())]))
        det=int(s.Matrix.hstack(*cols).det())
        assert abs(det)==1
        tensor.append({'m':m,'n':n,'rank':phi.degree(),'determinant':det})
report['coprime_integral_tensor_bases'] = tensor

reductions=[]
for p in [2,3,5,7]:
    for a in [1,2,3]:
        for m in range(1,9):
            if gcd(p,m)>1 or p**a*m>100: continue
            left=s.Poly(s.cyclotomic_poly(p**a*m,z),z,modulus=p)
            right=s.Poly(s.cyclotomic_poly(m,z)**int(s.totient(p**a)),z,modulus=p)
            assert left==right
            reductions.append([p,a,m])
report['primitive_root_fiber_identities'] = len(reductions)
report['status']='PASS'
path=Path(__file__).with_suffix('.json')
path.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':'PASS','normalizer_permutations':40320,
                  'inertia_cases':len(inertia),'trace_presentations':len(traces),
                  'prime_power_norms':len(norms),'tensor_bases':len(tensor),
                  'fiber_identities':len(reductions)},indent=2))
