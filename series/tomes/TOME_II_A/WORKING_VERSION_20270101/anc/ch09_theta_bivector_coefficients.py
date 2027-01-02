# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: thm-p3a-theta-theta-bivector-obstruction: the six coefficients of Psi and the two special coefficients.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_theta_bivector_coefficients.py    Needs: sympy
import sympy as sp
X=sp.symbols('x0:9')
a,b,c,d=sp.symbols('a b c d')
L=[(i,j) for i in range(3) for j in range(3)]
def idx(r): return 3*(r[0]%3)+(r[1]%3)
def add(r,s): return ((r[0]+s[0])%3,(r[1]+s[1])%3)
def neg(r): return ((-r[0])%3,(-r[1])%3)
def sub(r,s): return add(r,neg(s))
dirs={'a':(1,0),'b':(0,1),'c':(1,1),'d':(1,2)}
par={'a':a,'b':b,'c':c,'d':d}
def dirof(r):
    for k,v in dirs.items():
        if r==v or r==neg(v): return k
    return None
def apar(r):
    if r==(0,0): return 1
    return par[dirof(r)]
w={k:sp.Symbol('w_'+k) for k in dirs}; t={k:sp.Symbol('t_'+k) for k in dirs}
eta={k:sp.Symbol('eta_'+k) for k in dirs}
u={(i,j):sp.Symbol('u_'+i+j) for i in dirs for j in dirs if i!=j}
x=lambda r: X[idx(r)]
def Q0(m): return x(m)**2
def Qi(i,m): return x(add(m,dirs[i]))*x(sub(m,dirs[i]))
M=sp.zeros(9,9); B=sp.zeros(9,9)
for r in L:
    for s in L:
        M[idx(r),idx(s)]=apar(sub(r,s))*x(neg(add(r,s)))
        if r!=s:
            i=dirof(sub(r,s)); m=neg(add(r,s))
            B[idx(r),idx(s)]=w[i]*Q0(m)+t[i]*Qi(i,m)+sum(u[(i,j)]*Qi(j,m) for j in dirs if j!=i)
C=sp.Matrix([sum(eta[i]*Qi(i,r) for i in dirs) for r in L])
x2=sp.Matrix([X[k]**2 for k in range(9)])

PARS=list(w.values())+list(t.values())+list(u.values())+list(eta.values())+[a,b,c,d]
GENS=list(X)+PARS
def Psi(r,s):
    e=sum(M[r,k]*B[k,l]*M[l,s] for k in range(9) for l in range(9))+x2[r]*C[s]+C[r]*x2[s]
    return sp.Poly(sp.expand(e),*GENS,modulus=2)
def coeff(P,mono):
    expo=[0]*9
    for v,e in mono: expo[v]+=e
    out=0
    for mon,cf in P.terms():
        if tuple(mon[:9])==tuple(expo):
            out+=int(cf)%2*sp.prod([g**k for g,k in zip(PARS,mon[9:])])
    return sp.Poly(out,*PARS,modulus=2).as_expr() if out!=0 else 0
P03=Psi(0,3); P04=Psi(0,4); P01=Psi(0,1)
for P,mono,label in [(P03,[(0,1),(3,1),(6,2)],"(0,3) x0x3x6^2"),(P03,[(3,3),(6,1)],"(0,3) x3^3x6"),(P03,[(0,1),(3,1),(7,1),(8,1)],"(0,3) x0x3x7x8"),(P04,[(1,1),(3,1),(8,2)],"(0,4) x1x3x8^2"),(P01,[(2,1),(7,3)],"(0,1) x2x7^3"),(P03,[(2,1),(4,1),(7,1),(8,1)],"(0,3) x2x4x7x8")]:
    print(label,":",coeff(P,mono))
sub0={**{t[k]:1 for k in dirs},**{u[kk]:0 for kk in u},**{w[k]:par[k]**2 for k in dirs},**{eta[k]:par[k]**4+par[k] for k in dirs}}
for mono,label in [([(3,2),(5,1),(7,1)],"x3^2x5x7"),([(2,1),(5,1),(7,2)],"x2x5x7^2")]:
    cf=coeff(P03,mono)
    print("(0,3) special",label,":",sp.Poly(sp.expand(sp.sympify(cf).subs(sub0)),a,b,c,d,modulus=2).as_expr())
# odd-exponent count check: number of nonzero coefficient equations at odd monomials over all entries
