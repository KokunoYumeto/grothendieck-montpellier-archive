# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: the rank-eighty certificate of the fixed cubic product.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_fixed_product_rank80.py    Needs: none (Python 3)
# Rank-eighty certificate of the fixed cubic product (Ch. 9, Tome II.A); fresh code.
import json, time, math
# --- one-factor Cartier table in the basis b=(1,x,y,x^2,xy,x^3,x^2y,x^4,x^3y); functions as dict {(a,e):coef} for x^a y^e, e in {0,1}
B=[(0,0),(1,0),(0,1),(2,0),(1,1),(3,0),(2,1),(4,0),(3,1)]
idx={m:i for i,m in enumerate(B)}
def mulmono(m1,m2):
    a=m1[0]+m2[0]; e=m1[1]+m2[1]
    out={}
    def add(mon):
        out[mon]=out.get(mon,0)^1
    if e<2: add((a,e))
    else:  # y^2 = y + x^3
        add((a,1)); add((a+3,0))
    return {k:v for k,v in out.items() if v}
def T(mon):
    a,e=mon
    if e==0: return None if a%2==0 else ((a-1)//2,0)
    return ((a+2)//2,0) if a%2==0 else ((a-1)//2,1)
c=[[[0]*9 for _ in range(9)] for _ in range(9)]   # c[i][j][r]
for i in range(9):
    for j in range(9):
        for mon in mulmono(B[i],B[j]):
            t=T(mon)
            if t is not None:
                assert t in idx, (i,j,mon,t)
                c[i][j][idx[t]]^=1
# second derivation: write f=A0^2+x A1^2; T(fg)=A0 B1 + A1 B0. Verify on all pairs symbolically via sympy over GF(2) in the function field? use explicit decomposition with y=y^2+x^3:
# x^a y = x^a y^2 + x^{a+3}; so every basis element is A0^2 + x A1^2 with A0,A1 polynomials in x,y.
import sympy as sp
x,y=sp.symbols('x y')
def decomp(m):
    a,e=m
    terms=[(a,0,1)] if e==0 else [(a,2,1),(a+3,0,1)]   # x^a y^e rewritten without odd y powers
    A0=0;A1=0
    for (p,q,_) in terms:
        if p%2==0: A0+=x**(p//2)*y**(q//2)
        else: A1+=x**((p-1)//2)*y**(q//2)
    return A0,A1
def tofun(poly):
    # reduce y^2 -> y + x^3 repeatedly and read coordinates in basis B
    P=sp.Poly(sp.expand(poly),x,y,modulus=2)
    changed=True
    while True:
        P=sp.Poly(sp.expand(P.as_expr()),x,y,modulus=2)
        hi=[(m,cf) for m,cf in P.terms() if m[1]>=2]
        if not hi: break
        expr=P.as_expr()
        expr=sp.expand(expr.subs(y**2,y+x**3)) if False else None
        new=0
        for (m,cf) in P.terms():
            a,e=m
            term=x**a*(y+x**3)**(e//2)*y**(e%2)
            new+=term
        P=sp.Poly(sp.expand(new),x,y,modulus=2)
    vec=[0]*9
    for (m,cf) in P.terms():
        vec[idx[m]]^=int(cf)%2
    return vec
for i in range(9):
    for j in range(9):
        A0,A1=decomp(B[i]); B0,B1=decomp(B[j])
        v=tofun(A0*B1+A1*B0)
        assert v==c[i][j], (i,j,v,c[i][j])
print("one-factor table: both derivations agree on all 81 products")
# --- F_8 arithmetic
def gmul(a,b):
    r=0
    for k in range(3):
        if b>>k&1: r^=a<<k
    for k in (4,3):
        if r>>k&1: r^=0b1011<<(k-3)
    return r
MUL=[[gmul(a,b) for b in range(8)] for a in range(8)]
SQ=[MUL[a][a] for a in range(8)]
INV=[0]+[next(b for b in range(1,8) if MUL[a][b]==1) for a in range(1,8)]
def M3(s):
    M=[[0]*81 for _ in range(81)]
    nz=[(i,j,r) for i in range(9) for j in range(9) for r in range(9) if c[i][j][r]]
    for (i,j,r) in nz:
        for (k,l,t) in nz:
            M[9*r+t][9*j+l]^=s[9*i+k]
    return M
def matmul(A,Bm):
    n=len(A); out=[[0]*n for _ in range(n)]
    for i in range(n):
        Ai=A[i]; oi=out[i]
        for k in range(n):
            a=Ai[k]
            if a:
                row=MUL[a]; Bk=Bm[k]
                for j in range(n):
                    b=Bk[j]
                    if b: oi[j]^=row[b]
    return out
def frob(A,times): 
    out=A
    for _ in range(times): out=[[SQ[v] for v in r] for r in out]
    return out
def charpoly_hessenberg(N):
    n=len(N); H=[r[:] for r in N]
    for j in range(n-2):
        piv=next((i for i in range(j+1,n) if H[i][j]),None)
        if piv is None: continue
        if piv!=j+1:
            H[j+1],H[piv]=H[piv],H[j+1]
            for r in H: r[j+1],r[piv]=r[piv],r[j+1]
        inv=INV[H[j+1][j]]
        for i in range(j+2,n):
            if H[i][j]:
                f=MUL[H[i][j]][inv]
                # row_i += f*row_{j+1}
                for q in range(n): 
                    if H[j+1][q]: H[i][q]^=MUL[f][H[j+1][q]]
                # col_{j+1} += f*col_i  (inverse column operation, char 2)
                for q in range(n):
                    if H[q][i]: H[q][j+1]^=MUL[f][H[q][i]]
    # polynomials as lists of F_8 coeffs, index = power
    def padd(p,q):
        m=max(len(p),len(q)); return [(p[i] if i<len(p) else 0)^(q[i] if i<len(q) else 0) for i in range(m)]
    def pscal(p,a): return [MUL[a][v] for v in p]
    D=[[1]]
    for k in range(1,n+1):
        h=H[k-1][k-1]
        Dk=padd([0]+D[k-1],pscal(D[k-1],h))
        prod=1
        for i in range(k-2,-1,-1):
            prod=MUL[prod][H[i+1][i]]
            if prod==0: break
            if H[i][k-1]: Dk=padd(Dk,pscal(D[i],MUL[H[i][k-1]][prod]))
        D.append(Dk)
    return D[n]
S3=[[4,0,2,5,6,3,3,7,1],[2,2,7,2,7,5,5,7,5],[6,0,2,3,5,0,0,4,6],[6,1,5,7,3,1,6,4,1],[3,7,0,3,1,0,2,5,4],[1,1,4,7,4,2,7,7,1],[0,6,2,2,5,4,2,1,6],[0,4,5,7,7,1,7,4,4],[3,0,1,3,3,7,7,4,4]]
S4=[[0,2,5,1,4,5,5,6,1],[1,6,2,5,0,4,4,5,3],[3,2,6,6,3,7,3,0,3],[6,6,6,0,4,0,7,4,7],[2,3,5,5,7,4,7,1,4],[7,3,4,0,1,2,0,6,6],[4,7,1,4,2,6,2,1,5],[7,2,6,1,5,7,0,1,3],[6,4,0,1,1,7,6,3,1]]
P80=1820833520684237166386675; P79=912888032570741061416175; TP79=1529166392989317594848561
def pmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        a<<=1; b>>=1
    return r
def pmod(a,m):
    dm=m.bit_length()-1
    while a and a.bit_length()-1>=dm: a^=m<<(a.bit_length()-1-dm)
    return a
def pmulmod(a,b,m): return pmod(pmul(a,b),m)
def ppowmod(a,e,m):
    r=1; a=pmod(a,m)
    while e:
        if e&1: r=pmulmod(r,a,m)
        a=pmulmod(a,a,m); e>>=1
    return r
def pgcd(a,b):
    while b: a,b=b,pmod(a,b)
    return a
def rank(N):
    A=[r[:] for r in N]; n=len(A); rk=0
    for col in range(n):
        piv=next((i for i in range(rk,n) if A[i][col]),None)
        if piv is None: continue
        A[rk],A[piv]=A[piv],A[rk]; inv=INV[A[rk][col]]
        A[rk]=[MUL[inv][v] for v in A[rk]]
        for i in range(n):
            if i!=rk and A[i][col]:
                f=A[i][col]; A[i]=[A[i][q]^MUL[f][A[rk][q]] for q in range(n)]
        rk+=1
    return rk
out={}
for name,Sm in (("S3",S3),("S4",S4)):
    t0=time.time()
    s=[Sm[i][k] for i in range(9) for k in range(9)]
    M=M3(s)
    # M s = 0
    assert all( (lambda r: (lambda acc: acc)( __import__('functools').reduce(lambda u,v:u^v,[MUL[r[q]][s[q]] for q in range(81)],0)))(M[i])==0 for i in range(81))
    N=matmul(matmul(frob(M,2),frob(M,1)),M)
    cp=charpoly_hessenberg(N)
    assert all(v in (0,1) for v in cp)
    enc=sum(1<<k for k,v in enumerate(cp) if v)
    rel=enc>>1 if enc&1==0 else None
    rk1=rank(N); rk2=rank(matmul(N,N))
    out[name]={"charpoly_encoding":enc,"relative":rel,"rank":rk1,"rank_sq":rk2}
    print(name,"charpoly encoding",enc,"relative (after T):",rel,"rank N, N^2:",rk1,rk2,"(%.1fs)"%(time.time()-t0))
print("S3 relative == P80:",out["S3"]["relative"]==P80)
print("S4 relative == (T+1)P79 :",out["S4"]["relative"]==TP79, "; (T+1)*P79 encoding ==",pmul(3,P79)==TP79)
for P,dg in ((P80,80),(P79,79)):
    assert P.bit_length()-1==dg
    print("deg",dg,": T^(2^deg) mod P == T:",ppowmod(2,2**dg,P)==2, "; all gcds 1 for j<=",dg//2,":",all(pgcd(P,ppowmod(2,2**j,P)^2)==1 for j in range(1,dg//2+1)))
fac=[3,5,5,11,17,31,41,257,61681,4278255361]
print("2^80-1 factorization product ok:",math.prod(fac)==2**80-1, "; primes:",all(all(p%d for d in range(2,math.isqrt(p)+1)) for p in set(fac)))
table={3:122447762839973566925345,5:451041391825165158833085,11:302084391749574531443468,17:542854752905887440535790,31:660457233375433444134327,41:173208690310391339569143,257:372003876660283007123847,61681:1103419830880118622631662,4278255361:28163120451422999412139}
ok=True
for q,val in table.items():
    r=ppowmod(2,(2**80-1)//q,P80)
    ok&= (r==val and r!=1)
print("order residues match the table and differ from 1:",ok, "; T^(2^80-1) mod P80 == 1:",ppowmod(2,2**80-1,P80)==1)
json.dump(out,open("cubic80_result.json","w"))
