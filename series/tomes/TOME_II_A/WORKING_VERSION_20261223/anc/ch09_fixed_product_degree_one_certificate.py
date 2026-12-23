# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: the degree-one fixed product: Hessian and adjugate identities and the finite-field certificate.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_fixed_product_degree_one_certificate.py    Needs: sympy
# Degree-one fixed product: Hessian identity, adjugate identity, finite-field certificate (fresh code).
import sympy as sp, json
from sympy.polys.matrices import DomainMatrix
S=sp.symbols('s0:9'); R=sp.GF(2)[S]
c={(0,1,0),(1,0,0),(0,2,1),(2,0,1),(1,2,2),(2,1,2)}
def C(i,j,r): return 1 if (i,j,r) in c else 0
def Mfun(s,add=lambda a,b:a+b,mul=lambda a,b:a*b,zero=0):
    M=[[zero]*9 for _ in range(9)]
    for r in range(3):
        for t in range(3):
            for j in range(3):
                for l in range(3):
                    acc=zero
                    for i in range(3):
                        for k in range(3):
                            if C(i,j,r) and C(k,l,t): acc=add(acc,s[3*i+k])
                    M[3*r+t][3*j+l]=acc
    return M
M=sp.Matrix(Mfun(S))
J=sp.zeros(9,9)
for k in range(9): J[k,8-k]=1
D=sp.Matrix(3,3,S).det()
H=sp.hessian(D,S)
assert all(sp.Poly(e,*S,modulus=2).is_zero for e in (H-J*M))
print("Hessian H(S) = J M(s) over GF(2): ok")
dM=DomainMatrix.from_list_sympy(9,9,M.tolist()).convert_to(R)
# adjugate via cofactors
adj=[[None]*9 for _ in range(9)]
for i in range(9):
    for j in range(9):
        minor=DomainMatrix.from_list_sympy(8,8,M.copy().row_del(j).col_del(i).tolist() if False else sp.Matrix(M).extract([r for r in range(9) if r!=j],[q for q in range(9) if q!=i]).tolist()).convert_to(R)
        adj[i][j]=minor.det()
s=sp.Matrix(S); Js=J*s
rhs=(D**2)*s*Js.T
ok=all(adj[i][j]==R.from_sympy(sp.expand(rhs[i,j])) for i in range(9) for j in range(9))
print("adj M(s) = D^2 s (Js)^T over GF(2):",ok)
# F_8 = F_2[a]/(a^3+a+1), elements as ints 0..7 (bit k = coefficient of a^k)
def gmul(x,y):
    r=0
    for k in range(3):
        if y>>k&1: r^=x<<k
    for k in (4,3):
        if r>>k&1: r^=0b1011<<(k-3)
    return r
def gpow(x,e):
    r=1
    for _ in range(e): r=gmul(r,x)
    return r
def matmul(A,B): 
    n=len(A); m=len(B[0]); K=len(B)
    out=[[0]*m for _ in range(n)]
    for i in range(n):
        for k in range(K):
            if A[i][k]:
                for j in range(m):
                    if B[k][j]: out[i][j]^=gmul(A[i][k],B[k][j])
    return out
def frobm(A,e): return [[gpow(x,e) for x in row] for row in A]
S1=[[5,3,3],[3,0,4],[6,6,2]]; S2=[[0,7,4],[0,7,0],[1,5,7]]
res={}
for name,Sm in (("S1",S1),("S2",S2)):
    sv=[Sm[i][j] for i in range(3) for j in range(3)]
    Mm=Mfun(sv,add=lambda a,b:a^b,zero=0)
    N=matmul(matmul(frobm(Mm,4),frobm(Mm,2)),Mm)
    # charpoly over F_8 via the division-free recurrence d(I) of the text, polynomials as lists of F_8 coeffs
    from functools import lru_cache
    def padd(p,q):
        n=max(len(p),len(q)); return [ (p[i] if i<len(p) else 0)^(q[i] if i<len(q) else 0) for i in range(n)]
    def pscale(p,a): return [gmul(a,x) for x in p]
    def pshift(p): return [0]+p
    @lru_cache(None)
    def d(I):
        if not I: return (1,)
        row=9-len(I); acc=[0]
        for j in I:
            sub=list(d(tuple(x for x in I if x!=j)))
            term=pscale(sub,N[row][j])
            if row==j: term=padd(term,pshift(sub))
            acc=padd(acc,term)
        return tuple(acc)
    cp=list(d(tuple(range(9))))
    cp=cp+[0]*(10-len(cp))
    res[name]={"N":N,"charpoly":cp}
    print(name,"charpoly coefficients T^0..T^9:",cp)
    # semilinear map applied three times to each basis vector: F(v)=M^t v^[2]
    MT=[list(r) for r in zip(*Mm)]
    def F(v): return [x for x in matmul(MT,[[gpow(t,2)] for t in v])]
    NT=[list(r) for r in zip(*N)]
    for b in range(9):
        v=[[1 if i==b else 0] for i in range(9)]
        w=[r[0] for r in v]
        for _ in range(3): w=[r[0] for r in F(w)]
        col=[NT[i][b] for i in range(9)]   # N^t e_b (e_b^[8]=e_b)
        assert w==col
    print(name,"third iterate equals N^t v^[8] on the basis: ok")
json.dump(res,open("fixed_norm_matrices.json","w"))
# binary polynomial arithmetic
def pmod(a,m):
    dm=m.bit_length()-1
    while a and a.bit_length()-1>=dm: a^=m<<(a.bit_length()-1-dm)
    return a
def pmulmod(a,b,m):
    r=0
    while b:
        if b&1: r^=a
        a<<=1; b>>=1
    return pmod(r,m)
def ppowmod(a,e,m):
    r=1; a=pmod(a,m)
    while e:
        if e&1: r=pmulmod(r,a,m)
        a=pmulmod(a,a,m); e>>=1
    return r
def pgcd(a,b):
    while b: a,b=b,pmod(a,b)
    return a
def show(p): return "+".join(("T^%d"%k if k>1 else ("T" if k==1 else "1")) for k in range(p.bit_length()-1,-1,-1) if p>>k&1)
P8=(1<<8)|(1<<6)|(1<<3)|(1<<2)|1; P7=(1<<7)|(1<<5)|(1<<2)|(1<<1)|1
T=2
for P,deg in ((P8,8),(P7,7)):
    print(show(P),": T^(2^deg) mod P =",show(ppowmod(T,2**deg,P)), "; gcds:",[pgcd(P,ppowmod(T,2**j,P)^T) for j in range(1,deg//2+1)])
for e in (85,51,15): print("T^%d mod P8 = %s"%(e,show(ppowmod(T,e,P8))))
print("T^255 mod P8 =",show(ppowmod(T,255,P8)),"; T^127 mod P7 =",show(ppowmod(T,127,P7)))
# check claimed factorizations of the char polys over F_2
def tobits(cp): return sum((1<<k) for k,x in enumerate(cp) if x==1) if all(x in (0,1) for x in cp) else None
print("S1 charpoly == T*P8:", tobits(res["S1"]["charpoly"])==(P8<<1))
TP7=0
# (T+1)*P7*T
def pmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        a<<=1; b>>=1
    return r
print("S2 charpoly == T(T+1)P7:", tobits(res["S2"]["charpoly"])==pmul(pmul(2,3),P7))
