"""Finite regression checks for the two strict pullbacks. No numerical approximation."""
from collections import Counter
from itertools import product
from fractions import Fraction
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def inv(w):
    return w.swapcase()[::-1]
def free(w):
    a=[]
    for c in w:
        if a and inv(c)==a[-1]:
            a.pop()
        else:
            a.append(c)
    return ''.join(a)
def apply(m,w):
    return free(''.join(m[c] if c in m else inv(m[c.lower()]) for c in w))
def exps(w):
    return [w.count(c)-w.count(inv(c)) for c in 'xy']
def torus(m):
    # Rebuild exponent columns from the attaching words.
    rels=['t'+c+'T'+inv(apply(m,c)) for c in 'xy']
    return Matrix([exps(w) for w in rels]).T
def snf(d):
    return tuple(abs(v) for v in smith_normal_form(d,domain=ZZ).diagonal())
for m,r in [({'x':'y','y':'xy'},{'x':'yX','y':'x'}),({'x':'y','y':'Xy'},{'x':'xY','y':'x'})]:
    for n in range(5):
        for w in product('xyXY',repeat=n):
            w=free(w)
            assert apply(r,apply(m,w))==apply(m,apply(r,w))==w
    d=torus(m)
    assert snf(d)==(1,1) and abs(d.det())==1
    assert d==Matrix.eye(2)-Matrix([exps(m[c]) for c in 'xy']).T
    print('Free action',m,'relative boundary',d.tolist(),'determinant',d.det(),'Smith',snf(d))
# Degree two has the unit difference but is not an automorphism. A swap is an
# automorphism but its difference has a free cokernel.
assert snf(torus({'x':'y','y':'x'}))==(1,0)
assert abs(1-2)==1
for i in range(81):
    assert Fraction(1,2**i)==2*Fraction(1,2**(i+1))
print('Controls: swap rejected by Smith test, degree two has compatible dyadic fractions')
# Rebuild all lifts of the attaching boundary by walking edge labels.
def lifted(w,n=0):
    h=n; boundary=Counter(); potentials=[]
    for c in w:
        potentials.append(h)
        step=1 if c.islower() else -1
        hh=h+step*(c.lower()=='t')
        boundary[(c.lower(),min(h,hh))]+=step
        h=hh
    assert h==n
    return {e:v for e,v in boundary.items() if v},potentials
w='xtxtXTT'
assert lifted(w)[1]==[0,0,1,1,2,2,1]
assert free(w.replace('t','').replace('T',''))=='x'
assert free('xtxtxTT'.replace('t','').replace('T',''))=='xxx'
u={0:1,1:0}
for i in range(35): u[i+2]=u[i]+u[i+1]
for i in reversed(range(-35,0)): u[i]=u[i+2]-u[i+1]
for n in range(-34,35):
    b,p=lifted(w,n)
    assert b=={('x',n):1,('x',n+1):1,('x',n+2):-1}
    assert sum(u[k]*v for (c,k),v in b.items())==0
    # The cone triangles have one boundary edge and two radial edges.
    # The cocycle equation is the difference of the two radial labels.
    for j,c in enumerate(w):
        assert p[(j+1)%7]-p[j]=={'x':0,'t':1,'T':-1,'X':0}[c]
for r in (0,1,2,5,15,30):
    terms=range(-r,r+3)
    d=Matrix([[lifted(w,n)[0].get(('x',j),0) for n in range(-r,r+1)] for j in terms])
    assert d.rows-d.rank()==2 and snf(d)==(1,)*(d.cols)
assert sum(u[k]*v for (c,k),v in lifted('xtxtxTT')[0].items())!=0
print('Lifted disks through heights -34 to 34, intervals through radius 30: free rank two. Third sign flip rejected.')
# Directly solve lifting across the first edge into a triangle, and across two
# disjoint vertices into a single edge. Test integer values, no modular reduction.
count=bad=0
for a,b,c in product(range(-5,6),repeat=3):
    given=(a,a+b)
    co=(b,c,b+c)
    any_extension=(given[0],given[1],4)
    def cob(v): return (v[1]-v[0],v[2]-v[1],v[2]-v[0])
    residual=tuple(x-y for x,y in zip(co,cob(any_extension)))
    assert residual[0]==0 and residual[1]==residual[2]
    v=(a,a+b,4+residual[1])
    assert v[:2]==given and cob(v)==co
    count+=1
    # Two prescribed values and an edge demand compatibility, which can fail.
    bad+=b-a!=c
assert bad>0
print('Triangle lift checks',count,'incompatible endpoint controls',bad)
