# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: thm-p3a-fixed-products-123: the witness tables, following the text's procedure.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Odd-degree Krylov and rank checks by GPT-6.3 Astra (OpenAI), Codex at Ultra, 30 December 2026. CC0 1.0.
# Run: python3 ch09_fixed_products_witnesses.py    Needs: none (Python 3)
# Witness tables of thm-p3a-fixed-products-123 (Ch. 9, Tome II.A); fresh code following the text's procedure.
import math, itertools, sys
# ---------- GF(2^m) ----------
class GF:
    def __init__(self,m,poly):
        self.m=m; self.q=1<<m; self.poly=poly
        self.MUL=[[self._mul(a,b) for b in range(self.q)] for a in range(self.q)]
        self.INV=[0]+[next(b for b in range(1,self.q) if self.MUL[a][b]==1) for a in range(1,self.q)]
    def _mul(self,a,b):
        r=0
        for k in range(self.m):
            if b>>k&1: r^=a<<k
        for k in range(2*self.m-2,self.m-1,-1):
            if r>>k&1: r^=self.poly<<(k-self.m)
        return r
F2=GF(1,0b11); F8=GF(3,0b1011)
# ---------- curve function arithmetic over F_2: dict {(a,e):1}, e in {0,1} ----------
def fadd(*fs):
    out={}
    for f in fs:
        for k in f: out[k]=out.get(k,0)^1
    return {k:1 for k,v in out.items() if v}
def mono(a,e): return {(a,e):1}
def fmul(f,g,curve):
    out={}
    for (a,e) in f:
        for (c,gx) in g:
            A=a+c; Ey=e+gx
            if Ey<2: terms=[(A,Ey)]
            elif curve==0: terms=[(A,1),(A+3,0)]          # y^2 = y + x^3
            else: terms=[(A+1,1),(A+3,0),(A,0)]            # y^2 = x y + x^3 + 1
            for t in terms: out[t]=out.get(t,0)^1
    return {k:1 for k,v in out.items() if v}
def deriv(f,curve):
    # E_0: D0 x=1, D0 y=x^2 ; E_1: D1 x=x, D1 y=x^2+y
    out={}
    for (a,e) in f:
        terms=[]
        if curve==0:
            if a%2: terms.append((a-1,e))
            if e: terms.append((a+2,0))
        else:
            if a%2: terms.append((a,e))
            if e: terms+= [(a+2,0),(a,1)]
        for t in terms: out[t]=out.get(t,0)^1
    return {k:1 for k,v in out.items() if v}
def basis(b): return [(i,0) for i in range(0,b//2+1)]+[(i,1) for i in range(0,(b-3)//2+1)]
def solve_f2(cols,target):
    # cols: list of dicts; find mu with sum mu_r cols_r = target (exact)
    keys=sorted(set(k for c in cols for k in c)|set(target))
    kidx={k:n for n,k in enumerate(keys)}
    vec=lambda d: sum(1<<kidx[k] for k in d)
    rows=[vec(c) for c in cols]; t=vec(target)
    # gaussian elimination on bitmasks with tracking
    piv=[]; comb=[]
    basisv=[]
    for r,v in enumerate(rows):
        cm=1<<r
        for (pv,pc,bit) in basisv:
            if v>>bit&1: v^=pv; cm^=pc
        assert v, "basis squares dependent"
        bit=v.bit_length()-1
        basisv.append((v,cm,bit))
    cm=0
    for (pv,pc,bit) in sorted(basisv,key=lambda z:-z[2]):
        if t>>bit&1: t^=pv; cm^=pc
    assert t==0, "not in span"
    return [cm>>r&1 for r in range(len(cols))]
def table(b,curve):
    B=[mono(*m) for m in basis(b)]; n=len(B); assert n==b
    sq=[fmul(f,f,curve) for f in B]
    tab=[[None]*n for _ in range(n)]
    for p in range(n):
        for j in range(n):
            u=fmul(B[p],B[j],curve)
            c=deriv(u,0) if curve==0 else fadd(u,deriv(u,1))
            tab[p][j]=solve_f2(sq,c)
    return tab,B
def Ts(s,b,f,K):
    t1,_=table(b,f); t0,_=table(b,0)
    n=b*b; T=[[0]*n for _ in range(n)]
    for p in range(b):
        for q in range(b):
            sv=s[p*b+q]
            if not sv: continue
            for j in range(b):
                for l in range(b):
                    for r in range(b):
                        if not t1[p][j][r]: continue
                        for t in range(b):
                            if t0[q][l][t]: T[r*b+t][j*b+l]^=sv
    return T
def quotient(T,s,K):
    n=len(T); i=next(k for k in range(n) if s[k])
    s2=[K.MUL[x][x] for x in s]; inv=K.INV[s2[i]]
    P=[[0]*(n-1) for _ in range(n-1)]
    cols=[c for c in range(n) if c!=i]; rows=cols
    for cj,c in enumerate(cols):
        v=[T[r][c] for r in range(n)]
        f=K.MUL[v[i]][inv]
        w=[v[r]^K.MUL[f][s2[r]] for r in range(n)]
        assert w[i]==0
        for rj,r in enumerate(rows): P[rj][cj]=w[r]
    return P,i
def matmul(A,B,K):
    n=len(A); m=len(B[0]); out=[[0]*m for _ in range(n)]
    for a in range(n):
        Aa=A[a]; oa=out[a]
        for k in range(len(B)):
            x=Aa[k]
            if x:
                row=K.MUL[x]; Bk=B[k]
                for c in range(m):
                    y=Bk[c]
                    if y: oa[c]^=row[y]
    return out
def frobm(A,K,times=1):
    for _ in range(times): A=[[K.MUL[x][x] for x in r] for r in A]
    return A
def charpoly(N,K):
    n=len(N); H=[r[:] for r in N]; MUL=K.MUL; INV=K.INV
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
                for q in range(n):
                    if H[j+1][q]: H[i][q]^=MUL[f][H[j+1][q]]
                for q in range(n):
                    if H[q][i]: H[q][j+1]^=MUL[f][H[q][i]]
    def padd(p,q):
        m=max(len(p),len(q)); return [(p[i] if i<len(p) else 0)^(q[i] if i<len(q) else 0) for i in range(m)]
    def pscal(p,a): return [MUL[a][v] for v in p]
    D=[[1]]
    for k in range(1,n+1):
        Dk=padd([0]+D[k-1],pscal(D[k-1],H[k-1][k-1])); prod=1
        for i in range(k-2,-1,-1):
            prod=MUL[prod][H[i+1][i]]
            if prod==0: break
            if H[i][k-1]: Dk=padd(Dk,pscal(D[i],MUL[H[i][k-1]][prod]))
        D.append(Dk)
    return D[n]
def enc(cp):
    assert all(v in (0,1) for v in cp), cp
    return sum(1<<k for k,v in enumerate(cp) if v)
def rank(A,K):
    A=[r[:] for r in A]; n=len(A); m=len(A[0]) if A else 0; rk=0
    for col in range(m):
        piv=next((i for i in range(rk,n) if A[i][col]),None)
        if piv is None: continue
        A[rk],A[piv]=A[piv],A[rk]; inv=K.INV[A[rk][col]]
        A[rk]=[K.MUL[inv][v] for v in A[rk]]
        for i in range(n):
            if i!=rk and A[i][col]:
                f=A[i][col]; A[i]=[A[i][q]^K.MUL[f][A[rk][q]] for q in range(m)]
        rk+=1
    return rk
# binary polys as ints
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
def pdiv(a,m):
    qq=0; dm=m.bit_length()-1
    while a and a.bit_length()-1>=dm:
        sh=a.bit_length()-1-dm; qq|=1<<sh; a^=m<<sh
    return qq,a
def ppowmod(a,e,m):
    r=1; a=pmod(a,m)
    while e:
        if e&1: r=pmod(pmul(r,a),m)
        a=pmod(pmul(a,a),m); e>>=1
    return r
def pgcd(a,b):
    while b: a,b=b,pmod(a,b)
    return a
def primes_of(n):
    out=[]; d=2
    while d*d<=n:
        if n%d==0:
            out.append(d)
            while n%d==0: n//=d
        d+=1
    if n>1: out.append(n)
    return out
def is_primitive(h):
    r=h.bit_length()-1
    if pgcd(h,2)!=1: return False
    for q in primes_of(r):
        if pgcd(h,ppowmod(2,2**(r//q),h)^2)!=1: return False
    if ppowmod(2,2**r,h)!=2: return False
    N=2**r-1
    return ppowmod(2,N,h)==1 and all(ppowmod(2,N//q,h)!=1 for q in primes_of(N))
def squarefree(h):
    # derivative
    d=0
    for k in range(1,h.bit_length()):
        if (h>>k)&1 and k%2: d|=1<<(k-1)
    return pgcd(h,d)==1 if d else False
def transvection_class(h):
    q,r=pdiv(h,pmul(3,3))
    return r==0 and squarefree(q) and pgcd(q,2)==1 and pgcd(q,3)==1
def polyeval_matrix(h,A,K):
    n=len(A); R=[[0]*n for _ in range(n)]
    for k in range(h.bit_length()-1,-1,-1):
        R=matmul(R,A,K)
        if h>>k&1:
            for i in range(n): R[i][i]^=1
    return R
def vec_from_hex(hx,n): v=int(hx,16); assert v.bit_length()<=n; return [v>>k&1 for k in range(n)]
def check_odd_action(P,h,K,first):
    # e_first is numbered from one after quotienting by the parameter.
    from functools import reduce
    n=len(P)
    assert h.bit_length()==n+1
    v=[int(j+1==first) for j in range(n)]
    value=[0]*n
    orbit=[]
    for i in range(n+1):
        if (h>>i)&1:
            value=[x^y for x,y in zip(value,v)]
        if i<n:
            orbit.append(v)
            v=[reduce(int.__xor__,(K.MUL[a][b] for a,b in zip(row,v)),0) for row in P]
    kr=rank(orbit,K)
    assert kr==n and not any(value)
    D=[[a^(i==j) for j,a in enumerate(row)] for i,row in enumerate(P)]
    pair=(rank(D,K),rank(matmul(D,D,K),K))
    expected=(n,n) if is_primitive(h) else (n-1,n-2)
    assert pair==expected
    print(f"odd {h:x}: e{first}, Krylov rank {kr}, relation zero, ranks of P-I and its square {pair}")
    return True
results=[]
# ---- odd degrees on A_1 ----
for b,sv,hx,cls,K in [(3,[0,1,6,4,7,6,1,7,2],'1f5','Singer',F8),(3,[3,1,0,2,3,1,0,5,0],'173','transvection power',F8),
                      (9,'1610734a2f3a3e2ee36d2','158ddfeab87d0ec79967b','Singer',F2),(9,'cfc54854917c88e1e9a3','1e1fb06c8f2022d814ad7','transvection power',F2)]:
    s=sv if isinstance(sv,list) else vec_from_hex(sv,b*b)
    T=Ts(s,b,1,K)
    # T s = 0 (nonordinary)
    assert all( (lambda r: __import__('functools').reduce(lambda x,y:x^y,[K.MUL[T[r][c]][s[c]] for c in range(b*b)],0))(r)==0 for r in range(b*b))
    P,i=quotient(T,s,K)
    k=K.m; Phi=P
    for e in range(1,k): Phi=matmul(frobm(P,K,e),Phi,K)
    cp=charpoly(Phi,K); h=int(hx,16)
    e1=enc(cp); rev=int(bin(e1)[2:][::-1],2)
    ok_cls = is_primitive(h) if cls=='Singer' else transvection_class(h)
    print(f"A_1 b={b}: charpoly {hex(e1)} expected {hx} match={e1==h} (reciprocal {hex(rev)}); class {cls}: {ok_cls}")
    first=2 if b==9 and cls=='transvection power' else 1
    results.append((b,hx,e1==h,ok_cls,check_odd_action(Phi,h,K,first)))
# ---- degree two (b=6) on A_0 and A_1 ----
def labels(s,b,f):
    _,B=table(b,f)
    Bf=[mono(*m) for m in basis(b)]
    def coords(func,curve):
        # express a function in the basis (must lie in span)
        return solve_f2(Bf,func)
    def op(curve,kind,m):
        g=mono(*m)
        if curve==0: return deriv(g,0)              # D0
        if kind=='D1': return deriv(g,1)
        return fadd(g,deriv(g,1))                    # 1+D1
    kinds=[('D0',)] if f==0 else [('D1',),('1+D1',)]
    labs=[]
    for (kind,) in kinds:
        v=[0]*(b*b)
        for p in range(b):
            for q in range(b):
                if not s[p*b+q]: continue
                left=coords(op(f,kind,basis(b)[p]),f)
                right=coords(op(0,'D0',basis(b)[q]),0)
                for r in range(b):
                    if left[r]:
                        for t in range(b):
                            if right[t]: v[r*b+t]^=1
        labs.append(v)
    return labs
def span_rank(vecs,K): return rank([v[:] for v in vecs],K) if vecs else 0
for f,sx,hx,cls in [(0,'a57ecfab2','1786edfa5','Singer'),(0,'39cf888cb','1d785268f','transvection power'),(0,'eca40e178','1d4678fd5','translation 1'),
                    (1,'be1d92ba9','1a3dc2fff','Singer'),(1,'3f5b9a9a6','11c942c27','transvection power'),(1,'7c1e43d29','1930445f7','translation 2'),(1,'d18143f72','145c1920f','translation 3')]:
    b=6; K=F2; s=vec_from_hex(sx,36)
    T=Ts(s,b,f,K)
    P,i=quotient(T,s,K)
    n=len(P)
    # stable image: image of P^35
    Pk=[[int(r==c) for c in range(n)] for r in range(n)]
    for _ in range(35): Pk=matmul(Pk,P,K)
    # column space basis of P^35
    cols=[[Pk[r][c] for r in range(n)] for c in range(n)]
    def colbasis(cols):
        basisv=[]; out=[]
        for v in cols:
            w=v[:]
            for (bv,piv) in basisv:
                if w[piv]: w=[x^y for x,y in zip(w,bv)]
            if any(w):
                piv=next(k for k in range(n) if w[k]); basisv.append((w,piv)); out.append(v)
        return out
    stab=colbasis(cols); dimst=len(stab)
    # labels projected to quotient coordinates
    labs=labels(s,b,f)
    def proj(w):
        lam=w[i]  # s_i = 1 over F_2
        ww=[w[r]^(lam & s[r]) for r in range(36)]
        return [ww[r] for r in range(36) if r!=i]
    plabs=[proj(w) for w in labs]
    fixed=all(all(x==y for x,y in zip([sum(P[r][c]&l[c] for c in range(n))%2 for r in range(n)],l)) for l in plabs)
    in_stab = span_rank(stab+plabs,K)==dimst and span_rank(plabs,K)==len(plabs)
    # basis of stable image beginning with labels
    Bst=plabs[:]
    for v in stab:
        if span_rank(Bst+[v],K)>len(Bst): Bst.append(v)
    assert len(Bst)==dimst
    # coordinates: solve Bst * X = P * Bst
    import copy
    def solve_coords(Bcols,targets):
        # Bcols: list of vectors (columns); returns coordinates for each target (over F_2)
        m=len(Bcols)
        A=[[Bcols[c][r] for c in range(m)]+[t[r] for t in targets] for r in range(n)]
        rk=0; pivs=[]
        for col in range(m):
            piv=next((r for r in range(rk,n) if A[r][col]),None)
            assert piv is not None
            A[rk],A[piv]=A[piv],A[rk]
            for r in range(n):
                if r!=rk and A[r][col]: A[r]=[x^y for x,y in zip(A[r],A[rk])]
            pivs.append(col); rk+=1
        for r in range(rk,n): assert not any(A[r][m:]), "target not in span"
        return [[A[c][m+t] for c in range(m)] for t in range(len(targets))]
    PB=[[sum(P[r][c]&v[c] for c in range(n))%2 for r in range(n)] for v in Bst]
    X=solve_coords(Bst,PB)   # X[t] = coords of P*Bst[t]
    S=[[X[c][r] for c in range(dimst)] for r in range(dimst)]
    L=len(plabs)
    Pq=[row[L:] for row in S[L:]]
    cp=charpoly(Pq,K); e1=enc(cp); h=int(hx,16)
    # cyclicity: Krylov rank
    def cyclic(A):
        m=len(A)
        for v0 in range(1, min(1<<m, 1<<12)):
            v=[v0>>k&1 for k in range(m)]; kry=[v]
            for _ in range(m-1): kry.append([sum(A[r][c]&kry[-1][c] for c in range(m))%2 for r in range(m)])
            if rank(kry,K)==m: return True
        return False
    cyc=cyclic(Pq)
    if cls=='Singer': ok=is_primitive(h)
    elif cls=='transvection power': ok=transvection_class(h)
    else:
        digit=int(cls.split()[1]); comb=[digit>>k&1 for k in range(L)]
        line=[0]*n
        for k in range(L):
            if comb[k]: line=[x^y for x,y in zip(line,plabs[k])]
        hS=polyeval_matrix(h,S,K)   # in Bst coordinates
        imgcols=[[hS[r][c] for r in range(dimst)] for c in range(dimst)]
        target=[1 if (r<L and comb[r]) else 0 for r in range(dimst)]
        ok = squarefree(h) and pmod(h,3)==0 and span_rank(imgcols,K)==1 and span_rank(imgcols+[target],K)==1
    print(f"A_{f} b=6 s={sx}: stable dim {dimst} (expect {32+2**f}); labels fixed {fixed}, in stable image {in_stab}; quotient charpoly {hex(e1)} expected {hx} match={e1==h}; cyclic {cyc}; class {cls}: {ok}")
    results.append((6,hx,e1==h,ok,dimst==32+2**f,fixed,in_stab,cyc))
ok=all(all(r[2:]) for r in results)
print("ALL OK:",ok)
if not ok: raise ArithmeticError("witness mismatch")
