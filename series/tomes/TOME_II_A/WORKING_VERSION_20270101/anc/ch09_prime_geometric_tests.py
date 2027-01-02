# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: the two geometric tests of the rank criteria.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_prime_geometric_tests.py    Needs: sympy
# Section "Two geometric tests of the rank criteria": recomputation of the explicit algebra.
import sympy as sp, itertools, random
from sympy.polys.matrices import DomainMatrix
def pf(A,rows):
    if not rows: return sp.Integer(1)
    r0=rows[0]; tot=0
    for k in rows[1:]:
        if A[r0,k]!=0: tot+=A[r0,k]*pf(A,[r for r in rows if r not in (r0,k)])
    return sp.expand(tot)
t=sp.Symbol('t')
# ---- 1. degree five, c1=1, c2=t
l=5; inv2=3
y=sp.symbols('y0:5'); s=sp.symbols('s0:5')
c={1:sp.Integer(1),2:t}
cc=lambda d: c[min(d%5,(-d)%5)] if d%5 else 0
B=sp.Matrix(5,5,lambda i,j: cc(i-j)*y[((i+j)*inv2)%5])
M=sp.Matrix(5,5,lambda k,j: cc(2*(k-j))*s[(2*k-j)%5])
P2=lambda e,g: sp.Poly(sp.expand(e),*g,t,modulus=2)
sigma=[pf(B,[r for r in range(5) if r!=i]) for i in range(5)]
print("sigma_0 as printed:",(P2(sigma[0],y)-P2(t*y[0]**2+y[1]*y[4]+t**2*y[2]*y[3],y)).is_zero)
R=sp.GF(2)[list(s)+[t]]
def minor(i,j):
    Mm=M.copy(); Mm.row_del(i); Mm.col_del(j)
    return R.to_sympy(DomainMatrix.from_list_sympy(4,4,Mm.tolist()).convert_to(R).det())
adj=sp.Matrix(5,5,lambda a,b: minor(b,a))
tau=[sp.div(P2(adj[0,i],s),P2(s[0],s))[0] for i in range(5)]
assert all((P2(adj[i,j],s)-P2(s[i],s)*tau[j]).is_zero for i in range(5) for j in range(5))
tau0_printed=t**2*s[0]**3+s[0]*s[1]*s[4]+t**4*s[0]*s[2]*s[3]+t*(s[1]**2*s[3]+s[2]*s[4]**2)+t**3*(s[1]*s[2]**2+s[3]**2*s[4])
print("tau_0 as printed:",(tau[0]-P2(tau0_printed,s)).is_zero)
Delta=P2(sum(y[i]*sigma[i]**2 for i in range(5)),y)
subs={s[i]:sigma[i] for i in range(5)}
ts=[P2(tau[i].as_expr().subs(subs,simultaneous=True),y) for i in range(5)]
E,rem=sp.div(ts[0],P2(y[0],y)); assert rem.is_zero
assert all((ts[i]-E*P2(y[i],y)).is_zero for i in range(5))
def orbit_table(Pol):
    tab={}
    for mono,co in Pol.terms():
        ey=mono[:5]; et=mono[5]
        rots=[ey[k:]+ey[:k] for k in range(5)]
        rep=min(''.join(map(str,r)) for r in rots)
        tab.setdefault(rep,{}); tab[rep][ey]=tab[rep].get(ey,0)+co*t**et
    out={}
    for rep,d in tab.items():
        vals=set(sp.Poly(sp.expand(v),t,modulus=2).as_expr() for v in d.values())
        assert len(vals)==1, (rep,d)   # cyclic invariance
        out[rep]=vals.pop()
    return out
tD=orbit_table(Delta); tE=orbit_table(E)
printed={'00005':(t**2,t**5),'00131':(0,t**4+t**9),'00212':(1,t**8),'01022':(t**4,t**2),'01103':(0,t+t**6),'11111':(0,1+t**10)}
okD=all(sp.expand(tD.get(k,0)-v[0])==0 for k,v in printed.items()) and set(tD)<=set(printed)
okE=all(sp.expand(tE.get(k,0)-v[1])==0 for k,v in printed.items()) and set(tE)<=set(printed)
print("Delta orbit table as printed:",okD,"; E orbit table as printed:",okE)
# ---- 2. supersingular cross axes
a,b,cv,d,X,Y=sp.symbols('a b c d X Y')
def red(e):
    e=sp.expand(e)
    for _ in range(6):
        e=sp.expand(e.subs({b**2:b+a**3, d**2:d+cv**3}))
    return sp.Poly(e,*e.free_symbols,modulus=2).as_expr() if e.free_symbols else sp.Integer(int(e)%2)
A0=lambda a_,b_: sp.Matrix([[1,a_,0],[a_,0,b_],[0,b_+1,a_]])
A1=sp.Matrix([[0,0,1],[0,1,0],[1,0,0]]); A2=sp.Matrix([[0,0,0],[0,0,1],[0,1,0]])
r_,s_,t_=sp.symbols('r s t_')
dd=red((r_*A0(a,b)+s_*A1+t_*A2).det())
print("det(rA0+sA1+tA2) = r^2 t + r t^2 + s^3:", sp.expand(dd-red(r_**2*t_+r_*t_**2+s_**3))==0)
print("Schur complement A0 R A2 + A2 R A0 as printed:", (A0(a,b)*A1*A2+A2*A1*A0(a,b)).applyfunc(lambda e: red(e))==sp.Matrix([[0,1,a],[1,0,0],[a,0,1]]))
Bel=[sp.Matrix(3,3,lambda i,j: 1 if {i,j}=={p,q} else 0) for p,q in ((0,1),(0,2),(1,2))]
# det C_P(T) = det(T)^3 : test at random points over GF(2^8) with b^2+b=a^3
import functools
class F256:
    P=0x11d
    @staticmethod
    def mul(x,y):
        r=0
        while y:
            if y&1: r^=x
            y>>=1; x<<=1
            if x&0x100: x^=F256.P
        return r
    @staticmethod
    def inv(x):
        r=1; e=254
        while e:
            if e&1: r=F256.mul(r,x)
            x=F256.mul(x,x); e>>=1
        return r
def det256(Mx):
    Mx=[row[:] for row in Mx]; n=len(Mx); dv=1
    for j in range(n):
        p=next((i for i in range(j,n) if Mx[i][j]),None)
        if p is None: return 0
        Mx[j],Mx[p]=Mx[p],Mx[j]; dv=F256.mul(dv,Mx[j][j]); iv=F256.inv(Mx[j][j])
        for i in range(j+1,n):
            if Mx[i][j]:
                f=F256.mul(Mx[i][j],iv); Mx[i]=[x^F256.mul(f,z) for x,z in zip(Mx[i],Mx[j])]
    return dv
def rank256(Mx):
    Mx=[row[:] for row in Mx]; n=len(Mx); m=len(Mx[0]); r=0
    for j in range(m):
        p=next((i for i in range(r,n) if Mx[i][j]),None)
        if p is None: continue
        Mx[r],Mx[p]=Mx[p],Mx[r]; iv=F256.inv(Mx[r][j])
        for i in range(n):
            if i!=r and Mx[i][j]:
                f=F256.mul(Mx[i][j],iv); Mx[i]=[x^F256.mul(f,z) for x,z in zip(Mx[i],Mx[r])]
        r+=1
    return r
def solve_b(av):
    a3=F256.mul(av,F256.mul(av,av))
    for bv in range(256):
        if F256.mul(bv,bv)^bv==a3: return bv
    return None
random.seed(1)
def A0n(av,bv): return [[1,av,0],[av,0,bv],[0,bv^1,av]]
A1n=[[0,0,1],[0,1,0],[1,0,0]]; A2n=[[0,0,0],[0,0,1],[0,1,0]]
Bn=[[[1 if {i,j}=={p,q} else 0 for j in range(3)] for i in range(3)] for p,q in ((0,1),(0,2),(1,2))]
def kron_sum(T,As,Bs):
    C=[[0]*9 for _ in range(9)]
    for i in range(3):
        for j in range(3):
            if T[i][j]==0: continue
            for r in range(3):
                for s2 in range(3):
                    if As[i][r][s2]==0: continue
                    for u in range(3):
                        for v in range(3):
                            if Bs[j][u][v]: C[3*r+u][3*s2+v]^=F256.mul(T[i][j],F256.mul(As[i][r][s2],Bs[j][u][v]))
    return C
ok=True; cnt=0
while cnt<60:
    av=random.randrange(256); bv=solve_b(av)
    if bv is None or (av==0 and bv in (0,1)): continue
    T=[[random.randrange(256) for _ in range(3)] for _ in range(3)]
    C=kron_sum(T,[A0n(av,bv),A1n,A2n],Bn)
    dT=det256(T); lhs=det256(C); rhs=F256.mul(dT,F256.mul(dT,dT))
    ok&=(lhs==rhs); cnt+=1
print("det C_P(T) = det(T)^3 at 60 random points over GF(256):",ok)
# rank-two T gives rank six
ok6=True
for _ in range(30):
    av=random.randrange(1,256); bv=solve_b(av)
    if bv is None: continue
    u1=[random.randrange(256) for _ in range(3)]; u2=[random.randrange(256) for _ in range(3)]
    v1=[random.randrange(256) for _ in range(3)]; v2=[random.randrange(256) for _ in range(3)]
    T=[[F256.mul(u1[i],v1[j])^F256.mul(u2[i],v2[j]) for j in range(3)] for i in range(3)]
    if rank256(T)!=2: continue
    ok6&=(rank256(kron_sum(T,[A0n(av,bv),A1n,A2n],Bn))==6)
print("rank-two T gives rank six (random tests):",ok6)
# ---- both nontrivial: the restricted determinant, exact reduction modulo b^2+b+a^3, d^2+d+c^3
a,b,cv,d,Tt,U=sp.symbols('a b c d T U')
G=[b**2+b+a**3, d**2+d+cv**3]
def red(e):
    q,r=sp.reduced(sp.expand(e),G,b,d,a,cv,Tt,U,modulus=2)
    return sp.expand(r)
A0=lambda a_,b_: sp.Matrix([[1,a_,0],[a_,0,b_],[0,b_+1,a_]])
A1=sp.Matrix([[0,0,1],[0,1,0],[1,0,0]]); A2=sp.Matrix([[0,0,0],[0,0,1],[0,1,0]])
Xm=sp.Matrix([[0,0,Tt],[U,U+Tt,U+Tt],[U+Tt,U,U+Tt]])
Aa=[A0(a,b),A1,A2]; Ac=[A0(cv,d),A1,A2]
D=sp.zeros(9,9)
for i in range(3):
    for j in range(3):
        if Xm[i,j]!=0: D+=Xm[i,j]*sp.kronecker_product(Aa[i],Ac[j])
Rg=sp.GF(2)[a,b,cv,d,Tt,U]
detD=red(Rg.to_sympy(DomainMatrix.from_list_sympy(9,9,D.tolist()).convert_to(Rg).det()))
P=sp.Poly(detD,Tt,U)
for (i,j),co in sorted(P.terms(),reverse=True):
    print(f"T^{i} U^{j}:", co)
u=b+d+a*cv+a+1; v=cv*(a+1); w=a*cv+a+cv
F=u**2*Tt**9+v**2*Tt**8*U+w**2*(Tt**7*U**2+Tt**6*U**3)+Tt*U**8+U**9
print("F (printed formula) equals det:", red(F-detD)==0)
print("u^2 reduced:",red(u**2))

# ---- corollary: sum B_i (x) B_i has rank eight
S=sum((sp.kronecker_product(Bm,Bm) for Bm in Bel),sp.zeros(9,9))
print("rank of sum B_i (x) B_i over GF(2):", DomainMatrix.from_list_sympy(9,9,S.tolist()).convert_to(sp.GF(2)).rank())
# ---- example height-two base, m=2,3,4
for m in (2,3,4):
    N=2*m+1; xs=sp.symbols(f'x0:{N}'); ys=sp.symbols(f'y0:{N}')
    Bx=sp.zeros(N,N)
    for i in range(1,N): Bx[0,i]=Bx[i,0]=xs[i]
    partner=lambda i: i+1 if i%2==1 else i-1
    for p in range(m):
        i,j=2*p+1,2*p+2
        val=xs[1] if p==m-1 else xs[0]
        Bx[i,j]=Bx[j,i]=val
    sig=[sp.cancel(pf(Bx,[r for r in range(N) if r!=i])/xs[0]**(m-2)) for i in range(N)]
    exp=[xs[0]*xs[1]]+[xs[1]*xs[partner(i)] if i<=2*m-2 else xs[0]*xs[partner(i)] for i in range(1,N)]
    okS=all(sp.Poly(sp.expand(a1-b1),*xs,modulus=2).is_zero for a1,b1 in zip(sig,exp))
    tau=[ys[0]**2]+[ys[0]*ys[partner(i)] if i<=2*m-2 else ys[2]*ys[partner(i)] for i in range(1,N)]
    ts=[sp.expand(tt.subs({ys[k]:sig[k] for k in range(N)},simultaneous=True)) for tt in tau]
    ok1=all(sp.Poly(sp.expand(ts[i]-xs[0]*xs[1]**2*xs[i]),*xs,modulus=2).is_zero for i in range(N))
    st=[sp.expand(ss.subs({xs[k]:tau[k] for k in range(N)},simultaneous=True)) for ss in sig]
    ok2=all(sp.Poly(sp.expand(st[i]-ys[0]**2*ys[2]*ys[i]),*ys,modulus=2).is_zero for i in range(N))
    print(f"height-two example N={N}: Pfaffians as printed {okS}, tau(sigma(x))=x0 x1^2 x {ok1}, sigma(tau(y))=y0^2 y2 y {ok2}")
