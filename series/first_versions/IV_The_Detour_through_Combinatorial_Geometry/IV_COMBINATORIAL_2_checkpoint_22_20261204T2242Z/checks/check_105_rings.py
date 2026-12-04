"""Exact checks of the displayed integral cyclic vertex systems.

This checks computations supporting the existing manuscript theorem.  The
general inertia and Cayley--Hamilton proofs are reviewed in the authored text.
"""
from pathlib import Path
from itertools import combinations
from math import gcd
import json
import sympy as s

I = s.eye(3)
models = {
 3: ([(0,0),(1,0),(0,1)],
     s.Matrix([[-1,-1,1],[1,0,0],[0,0,1]]),
     s.Matrix([[0,1,0],[1,0,0],[0,0,1]])),
 4: ([(0,0),(1,0),(1,1),(0,1)],
     s.Matrix([[0,-1,1],[1,0,0],[0,0,1]]),
     s.Matrix([[0,1,0],[1,0,0],[0,0,1]])),
 6: ([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)],
     s.Matrix([[0,-1,0],[1,1,0],[0,0,1]]),
     s.Matrix([[1,1,0],[0,-1,0],[0,0,1]])),
}
out = {'models':{}, 'inertia_tests':[], 'eisenstein':[]}
for n,(vertices,U,J) in models.items():
    assert U**n == I and J**2 == I and J*U*J == U**-1
    assert J*s.Matrix([*vertices[0],1]) == s.Matrix([*vertices[0],1])
    for i,v in enumerate(vertices):
        assert list(U*s.Matrix([*v,1]))[:2] == list(vertices[(i+1)%n])
    a,b,c = map(s.Matrix,vertices[:3])
    determinant = s.Matrix.hstack(b-a,c-a).det()
    assert determinant == 1
    ideals = [gcd(abs(a[0]-b[0]),abs(a[1]-b[1]))
              for a,b in combinations(vertices,2)]
    assert set(ideals) == ({1,2} if n==6 else {1})
    fibers={}
    for p in [2,3,5,7]:
        pts={tuple(t%p for t in v) for v in vertices}
        matrix_order=next(k for k in range(1,n+1)
                          if all(int(t)%p == 0 for t in U**k-I))
        fibers[str(p)]={'distinct_vertices':len(pts),'affine_order':matrix_order}
        if n != 6 or p != 2:
            assert len(pts)==n and matrix_order==n
    out['models'][str(n)]={
        'relations':True,'frame_determinant':int(determinant),
        'pair_ideal_generators':ideals,'fibers':fibers}
square=models[4][1]
assert (square**2).applyfunc(lambda z:z%2)==s.Matrix([[1,0,1],[0,1,1],[0,0,1]])
out['square_characteristic_two_translation']=[1,1]

# Enumerate the exact Chinese-remainder inertia subgroup.  The first sign
# obstruction leaves n=2m at p=2; the separate affine argument removes it.
survivors=[]
for n in range(3,201):
    for p in s.factorint(n):
        pa=1
        m=n
        while m%p==0:
            pa*=p
            m//=p
        inertia=[v for v in range(n) if gcd(v,n)==1 and (v-1)%m==0]
        sign_ok=set(inertia)<={1,n-1}
        expected=(p==3 and n in (3,6)) or (p==2 and (n==4 or n%4==2))
        assert sign_ok==expected,(p,n,inertia)
        final_ok=sign_ok and not (p==2 and n%4==2)
        assert final_ok==((p,n) in ((2,4),(3,3),(3,6)))
        if final_ok:survivors.append([int(p),n])
        out['inertia_tests'].append({'p':int(p),'n':n,'image_size':len(inertia),
                                     'global_sign_obstruction_passed':sign_ok,
                                     'remaining_affine_obstruction_passed':final_ok})
out['wild_survivors_through_200']=survivors
T=s.Symbol('T')
for p in [2,3,5,7]:
    for a in range(1,4):
        f=s.Poly(s.cyclotomic_poly(p**a,T+1),T)
        coeffs=[int(c) for c in f.all_coeffs()]
        assert coeffs[0]==1 and coeffs[-1]==p
        assert all(c%p==0 for c in coeffs[1:])
        out['eisenstein'].append({'p':p,'a':a,'degree':f.degree(),
                                  'constant':coeffs[-1],'checked':True})
out['status']='PASS'
target=Path(__file__).with_suffix('.json')
target.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'models':3,
                  'inertia_cases':len(out['inertia_tests']),
                  'wild_survivors':survivors,
                  'eisenstein_cases':len(out['eisenstein'])}))
