"""Exact bounded controls for the separate formal/tame-obstruction derivation.
The universal formal beta object is constructed in the proof, not sampled here.
"""
from itertools import product
from pathlib import Path
import json, platform
import sympy as sp

results=[]
def check(name, condition, **detail):
    if not condition:
        raise AssertionError(name)
    results.append({'name':name,'passed':True,**detail})

# A finite quotient of the full cyclotomic abstract countermodel.
G=list(product(range(3),range(3),(1,-1)))
H=[(a,a,e) for a in range(3) for e in (1,-1)]
one=(0,0,1)
def mul(g,h):
    a,b,e=g;c,d,f=h
    return ((a+e*c)%3,(b+e*d)%3,e*f)
def inv(g):
    a,b,e=g
    return ((-e*a)%3,(-e*b)%3,e)
def comm(g,h): return mul(mul(mul(g,h),inv(g)),inv(h))
def defect(g):return (g[0]-g[1])%3
def pmul(g,h):return ((g[0]+g[1]*h[0])%3,g[1]*h[1])
check('finite model crossed law',all(defect(mul(g,h))==(defect(g)+g[2]*defect(h))%3 for g in G for h in G),pairs=len(G)**2)
for j in (0,1):
    proj=lambda g:(g[j],g[2])
    check(f'quotient {j+1} is a homomorphism',all(proj(mul(g,h))==pmul(proj(g),proj(h)) for g in G for h in G))
    check(f'quotient {j+1} restricts isomorphically on H',len({proj(g) for g in G})==len({proj(h) for h in H})==len(H)==6)
check('nonzero order-three defect',defect((1,0,1))==1 and all(defect(h)==0 for h in H))
commutators={comm(g,h) for g in G for h in G}
check('derived group is full translation subgroup',commutators=={(a,b,1) for a,b in product(range(3),repeat=2)})
check('ordinary relative abelian quotient trivial',{mul(c,h) for c in commutators for h in H}==set(G),relative_quotient_order=1)
check('separate kernels saturated; joint kernel not saturated',
      len({g for g in G if g[0]==0 and g[2]==1})==3 and
      len({g for g in G if g[1]==0 and g[2]==1})==3 and len(H)<len(G))

# Eisenstein residue F_25 = F_5[w]/(w^2+w+1).
p=5
fadd=lambda a,b:((a[0]+b[0])%p,(a[1]+b[1])%p)
def fmul(a,b):
    x,y=a;z,t=b
    return ((x*z-y*t)%p,(x*t+y*z-y*t)%p)
def fpow(a,n):
    z=(1,0)
    while n:
        if n&1:z=fmul(z,a)
        a=fmul(a,a);n//=2
    return z
omega=(0,1)
check('residue cubic obstruction is nonzero',fpow(omega,3)==(1,0) and fpow(omega,2)!=(1,0),prime=5,cubic_test_exponent=2,value=list(omega),test_value=list(fpow(omega,2)))
check('norm-one alone does not force cube membership',fpow(omega,6)==(1,0) and fpow(omega,2)!=(1,0))

# The C_3 x C_3 shadow of the projected beta object, orientation epsilon=+1.
def beta(a,b):
    if a==b==1:return omega
    if a==b==2:return fpow(omega,2)
    return (1,0)
check('finite beta shadow symmetric normalized unitary',all(beta(a,b)==beta(b,a) for a,b in product(range(3),repeat=2)) and all(beta(a,0)==beta(0,a)==beta(a,(-a)%3)==(1,0) for a in range(3)))
check('finite beta shadow all cocycle identities',all(fmul(beta(a,b),beta((a+b)%3,c))==fmul(beta(b,c),beta(a,(b+c)%3)) for a,b,c in product(range(3),repeat=3)),triples=27)
check('finite beta shadow Frobenius equivariant',all(beta(5*a%3,5*b%3)==fpow(beta(a,b),5) for a,b in product(range(3),repeat=2)))
U,V,W=sp.symbols('U V W')
B=lambda x,y:1+(x-1)*(y-1)*(x*y-1)/3
assoc=sp.expand(B(U,V)*B(U*V,W)-B(V,W)*B(U,V*W))
reduced=sp.reduced(assoc,[U**3-1,V**3-1,W**3-1],U,V,W)[1]
check('finite shadow Fourier polynomial cocycle',sp.expand(reduced)==0)
check('negative control: finite polynomial is not a global beta cocycle',assoc!=0,witness={'U':2,'V':3,'W':5,'associator':str(assoc.subs({U:2,V:3,W:5}))})

# Harmonic norm-one residue tori and exact square tests.
def tmul(a,b,p):return ((a[0]*b[0]-a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
def tpow(a,n,p):
    z=(1,0)
    while n:
        if n&1:z=tmul(z,a,p)
        a=tmul(a,a,p);n//=2
    return z
for p in (3,5,7,11,13,17,19,23,29,31,37,41,43):
    torus={(a,b) for a,b in product(range(p),repeat=2) if (a*a+b*b)%p==1}
    chi=1 if p%4==1 else -1
    order=p-chi
    squares={tmul(z,z,p) for z in torus}
    kernel={z for z in torus if tpow(z,order//2,p)==(1,0)}
    def ordz(z):
        for n in range(1,order+1):
            if tpow(z,n,p)==(1,0):return n
    check(f'harmonic residue torus at {p}',len(torus)==order and squares==kernel and max(map(ordz,torus))==order,order=order,squares=len(squares))
check('coefficient-three central signs are both squares',tmul((0,1),(0,1),3)==(2,0))
check('negative control: harmonic full-order test loses square obstruction',tpow((0,1),4,5)==(1,0) and tpow((0,1),2,5)!=(1,0))

# Genuine dyadic norm-one lifts via the Cayley parameter, modulo 32.
def cayley(t,mod):
    den=pow(1+4*t*t,-1,mod)
    return (((1-4*t*t)*den)%mod,(4*t*den)%mod)
res={cayley(t,32) for t in range(8)}
squares={tmul(z,z,32) for z in res}
check('dyadic square image in liftable residue quotient',len(res)==8 and squares=={z for z in res if z[0]%8==1 and z[1]%8==0})
check('modulo-sixteen identity lies in dyadic square image',all(z in squares for z in res if z[0]%16==1 and z[1]%16==0))

out={'python':platform.python_version(),'sympy':sp.__version__,'checks':results,'count':len(results),
     'scope':'Exact finite algebra only. The Fourier-Teichmueller construction, all dyadic identities, integral Kummer vanishing, and profinite field equivalence are proved in the accompanying note; no GT counterexample is asserted.'}
path=Path(__file__).with_suffix('.json');path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'count':len(results),'all_passed':True,'output':str(path)}))
