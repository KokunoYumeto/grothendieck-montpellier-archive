"""Independent finite and symbolic audit of the existing polygon-period claims.

This file imports no writer certificate.  Matrices are multiplied directly;
the polynomial closure invariant is also recovered as a gcd of matrix entries.
Finite checks corroborate the separately read proofs; they do not prove them.
"""
from pathlib import Path
from math import gcd
import itertools
import json
import sympy as s

U, z = s.symbols('U z')
I = s.eye(3)
M = s.Matrix([[U, -1, 1], [1, 0, 0], [0, 0, 1]])
S = [s.Integer(1), U]
for j in range(2, 31):
    S.append(s.expand(U*S[-1]-S[-2]))
F = {1:s.Integer(1), 2:s.Integer(1)}
for n in range(3, 31):
    j=n//2
    F[n] = S[j-1] if n%2==0 else s.expand(S[j]+S[j-1])
Psi = {}
for n in range(3, 31):
    lower=s.prod(Psi[d] for d in s.divisors(n) if 3<=d<n)
    q,r=s.div(F[n],lower,U)
    assert r==0
    Psi[n]=s.expand(q)

stats={}
power=I
symbolic=[]
for n in range(1,19):
    power=(power*M).applyfunc(s.expand)
    entries=[q for q in power-I if q!=0]
    g=s.polys.polytools.terms_gcd(entries[0])
    for q in entries[1:]:g=s.gcd(g,q)
    assert s.Poly(g,U).monic().as_expr()==F[n]
    symbolic.append(n)
stats['matrix_entry_gcd_orders']=symbolic

resultants=[]
for n in range(3,25):
    actual=s.resultant(s.cyclotomic_poly(n,z),z*z-U*z+1,z)
    assert s.expand(actual-Psi[n]**2)==0
    resultants.append(n)
stats['cyclotomic_resultant_orders']=resultants

def mult(a,b,m):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3))%m
                       for j in range(3)) for i in range(3))

identity=((1,0,0),(0,1,0),(0,0,1))
def matrix(a,m):return ((a%m,(-1)%m,1),(1,0,0),(0,0,1))
def values(p,m):return [int(p.subs(U,a))%m for a in range(m)]
finite=0
for m in range(2,31):
    fv={n:values(F[n],m) for n in F}
    pv={n:values(Psi[n],m) for n in Psi}
    primes=list(s.factorint(m))
    for a in range(m):
        pwr=identity
        for n in range(1,31):
            pwr=mult(pwr,matrix(a,m),m)
            closure=pwr==identity
            assert closure==(fv[n][a]==0),(m,a,n,'closure')
            if n>=3:
                lower_unit=all(gcd(fv[d][a],m)==1 for d in s.divisors(n) if d<n)
                if s.isprime(n) and n!=2:localized=1
                elif n==4:localized=1
                elif n%2==0 and s.isprime(n//2) and n//2!=2:localized=2
                else:localized=n
                represented=pv[n][a]==0 and gcd(localized,m)==1
                assert (closure and lower_unit)==represented,(m,a,n,'representing ring')
                # Reconstruct every residue-field order from matrices, independently.
                geometric=True
                for p in primes:
                    gp=identity
                    order=None
                    for k in range(1,n+1):
                        gp=mult(gp,matrix(a,p),p)
                        if gp==identity:
                            order=k
                            break
                    geometric &= order==n
                assert (closure and geometric)==represented,(m,a,n,'geometric order')
                finite+=1
stats['residue_ring_exact_period_cases']=finite

# Dual numbers, encoded as ordered coefficient pairs over F_p.
def addd(a,b,p):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
def muld(a,b,p):return (a[0]*b[0]%p,(a[0]*b[1]+a[1]*b[0])%p)
def md(a,b,p):
    return tuple(tuple(sumd([muld(a[i][k],b[k][j],p) for k in range(3)],p)
                       for j in range(3)) for i in range(3))
def sumd(q,p):
    r=(0,0)
    for x in q:r=addd(r,x,p)
    return r
def pd(poly,a,p):
    result=(0,0)
    for c in s.Poly(poly,U).all_coeffs():result=addd(muld(result,a,p),(int(c)%p,0),p)
    return result
dual=0
for p in [2,3,5,7]:
    one=(1,0);zero=(0,0)
    ident=tuple(tuple(one if i==j else zero for j in range(3)) for i in range(3))
    for a in itertools.product(range(p),repeat=2):
        mat=((a,((-1)%p,0),one),(one,zero,zero),(zero,zero,one))
        power=ident
        for n in range(1,31):
            power=md(power,mat,p)
            assert (power==ident)==(pd(F[n],a,p)==zero),(p,a,n)
            dual+=1
stats['dual_number_closure_cases']=dual

# Direct projective-line equations for the finite field polygons.
def line(v,w,p):
    a=(v[1]-w[1])%p;b=(w[0]-v[0])%p;c=(v[0]*w[1]-v[1]*w[0])%p
    q=[a,b,c];scale=pow(next(x for x in q if x),-1,p)
    return tuple(x*scale%p for x in q)
field=[]
for p in [2,3,5,7,11,13,17,19]:
    for a in range(p):
        points=[];v=(0,0)
        while v not in points:
            points.append(v);v=((1+a*v[0]-v[1])%p,v[0])
        assert v==(0,0)
        n=len(points)
        assert n>=3
        lines=[line(points[i],points[(i+1)%n],p) for i in range(n)]
        assert len(set(lines))==n
        incidences=[[j for j,(x,y) in enumerate(points) if (aa*x+bb*y+cc)%p==0]
                    for aa,bb,cc in lines]
        assert all(vv==sorted([j,(j+1)%n]) for j,vv in enumerate(incidences))
        assert all(sum(j in vv for vv in incidences)==2 for j in range(n))
        if a==2%p:assert n==(4 if p==2 else p)
        elif a==(-2)%p:assert n==2*p
        else:assert gcd(n,p)==1 and ((p-1)%n==0 or (p+1)%n==0)
        field.append([p,a,n])
stats['finite_field_incidence_models']=field

# Rank-one centralizer check in planar bases, including rings with zero divisors.
centralizers=0
for m in range(2,9):
    r=s.Matrix([[-1,1],[0,1]])
    for a,b,c,d in itertools.product(range(m),repeat=4):
        if gcd(a*d-b*c,m)!=1:continue
        h=s.Matrix([[a,b],[c,d]])
        commutes=all(int(x)%m==0 for x in h*r-r*h)
        specified=(c==0 and (d-a-2*b)%m==0)
        assert commutes==specified
        centralizers+=1
stats['invertible_planar_centralizer_cases']=centralizers

# The two boundary examples compare whole matrices, not just traces.
eps=s.symbols('eps')
nil=M.subs(U,-1+eps)**3-I
reduced=nil.applyfunc(lambda x:s.rem(s.expand(x),eps**2,eps))
assert reduced!=s.zeros(3)
assert M.subs(U,-1)**3==I
assert M.subs(U,1)**6==I and M.subs(U,1)**3!=I
stats['rational_dual_number_nonclosure_matrix']=[[str(x) for x in reduced.row(i)] for i in range(3)]

# Two unrelated paths, with coefficients in a non-domain, check determinant signs.
tiling_cases=0
for modulus in [4,6,8,9]:
    def path(coeffs):
        out=[(1,0),(0,1)]
        for a in coeffs:
            out.append(tuple((a*out[-1][k]-out[-2][k])%modulus for k in range(2)))
        return out
    v=path([2,0,3,1,4]);w=path([0,2,1,3,2])
    t=s.Matrix([[(x[0]*y[1]-x[1]*y[0])%modulus for y in w] for x in v])
    for i in range(len(v)-1):
        for j in range(len(w)-1):
            assert int(t[i:i+2,j:j+2].det())%modulus==1
            tiling_cases+=1
    for i in range(len(v)-2):
        for j in range(len(w)-2):assert int(t[i:i+3,j:j+3].det())%modulus==0
stats['tiling_adjacent_determinants']=tiling_cases
stats['outcome']='PASS'
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(stats,indent=2)+'\n')
print(json.dumps({k:v for k,v in stats.items() if k!='finite_field_incidence_models'},indent=2))
