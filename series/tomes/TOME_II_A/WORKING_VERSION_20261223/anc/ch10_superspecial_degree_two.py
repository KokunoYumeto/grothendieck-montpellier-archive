# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: degree two on E0 x E0: the Cartier table, the stable image, P and h=det(T-P).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_superspecial_degree_two.py    Needs: none (Python 3)
# Degree two on E0 x E0, E0: y^2+y=x^3 over F_2. Recompute the Cartier table, the stable image, P and h=det(T-P).
import sys
def clmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        a<<=1; b>>=1
    return r
def pdeg(a): return a.bit_length()-1
def pdivmod(a,b):
    q=0; db=pdeg(b)
    while a and pdeg(a)>=db:
        s=pdeg(a)-db; q^=1<<s; a^=b<<s
    return q,a
def pmod(a,b): return pdivmod(a,b)[1]
def pgcd(a,b):
    while b: a,b=b,pmod(a,b)
    return a
def pderiv(a):  # formal derivative over F_2
    r=0; i=1
    while (a>>i):
        if (a>>i)&1 and i%2==1: r|=1<<(i-1)
        i+=1
    return r
# function-field elements a(x)+b(x)y as (a,b) polynomial bitmasks in x
X3=0b1000
def fmul(u,v):
    a1,b1=u; a2,b2=v
    bb=clmul(b1,b2)
    return (clmul(a1,a2)^clmul(bb,X3), clmul(a1,b2)^clmul(a2,b1)^bb)
def fdelta(u):  # delta x=1, delta y=x^2
    a,b=u
    return (pderiv(a)^clmul(b,0b100), pderiv(b))
e=[(1,0),(0b10,0),(0b100,0),(0b1000,0),(0,1),(0,0b10)]   # 1,x,x^2,x^3,y,xy
sq=[fmul(t,t) for t in e]
def express(u,basis):
    # solve u = sum c_k basis_k over F_2 by elimination on (a,b) packed as a single int
    def pack(t): return t[0]|(t[1]<<64)
    rows=[(pack(bv),1<<k) for k,bv in enumerate(basis)]
    target=pack(u); piv={}
    for vec,tag in rows:
        for p,(pv,pt) in piv.items():
            if (vec>>p)&1: vec^=pv; tag^=pt
        if vec:
            p=vec.bit_length()-1
            for q in list(piv):
                if (piv[q][0]>>p)&1: piv[q]=(piv[q][0]^vec,piv[q][1]^tag)
            piv[p]=(vec,tag)
    tag=0
    for p,(pv,pt) in piv.items():
        if (target>>p)&1: target^=pv; tag^=pt
    assert target==0, "not in span"
    return tag
# one-factor Cartier table L_i[k][j] : C(e_i e_j dx) = sum_k L_i[k][j] e_k dx  via delta(e_i e_j)=sum_k L_i[k][j] e_k^2
L=[[[0]*6 for _ in range(6)] for _ in range(6)]
for i in range(6):
    for j in range(6):
        tag=express(fdelta(fmul(e[i],e[j])),sq)
        for k in range(6):
            L[i][k][j]=(tag>>k)&1
# sanity: Cartier of x dx = dx etc. (L_0 = C on the basis): print L_0
print("L_0 (Cartier on e_j dx):",["".join(str(L[0][k][j]) for k in range(6)) for j in range(6)])
def A_of(s):
    # 36x36 over F_2 as list of column bitmasks; index 6k+l
    cols=[0]*36
    for i in range(6):
        for j in range(6):
            if not (s>>(6*i+j))&1: continue
            for kp in range(6):
                for lp in range(6):
                    col=0
                    for k in range(6):
                        if not L[i][k][kp]: continue
                        for l in range(6):
                            if L[j][l][lp]: col|=1<<(6*k+l)
                    cols[6*kp+lp]^=col
    return cols
def apply(cols,v):
    r=0; i=0
    while v:
        if v&1: r^=cols[i]
        v>>=1; i+=1
    return r
dl=[0,1<<0,0,1<<2,1<<2,(1<<4)|(1<<3)]   # delta e_i in e-coordinates
def deltadelta(s):
    r=0
    for i in range(6):
        for j in range(6):
            if (s>>(6*i+j))&1:
                a,b=dl[i],dl[j]
                for k in range(6):
                    if (a>>k)&1:
                        for l in range(6):
                            if (b>>l)&1: r^=1<<(6*k+l)
    return r
def rank_and_basis(vecs):
    piv={}; basis=[]
    for v in vecs:
        w=v
        for p in sorted(piv,reverse=True):
            if (w>>p)&1: w^=piv[p]
        if w:
            piv[w.bit_length()-1]=w; basis.append(v)
    return len(piv),basis,piv
def reduce(piv,w):
    for p in sorted(piv,reverse=True):
        if (w>>p)&1: w^=piv[p]
    return w
def charpoly(M,n):
    # M: list of rows (bitmask over columns); det(T I - M) over F_2[T] by Bareiss
    D=[[ (0b10 if i==j else 0) ^ ((M[i]>>j)&1) for j in range(n)] for i in range(n)]
    h=1; size=n
    for kk in range(n-1):
        # find nonzero pivot
        piv=None
        for i in range(kk,n):
            for j in range(kk,n):
                if D[i][j]: piv=(i,j); break
            if piv: break
        if piv is None: return 0
        i,j=piv
        D[kk],D[i]=D[i],D[kk]
        for r in range(n): D[r][kk],D[r][j]=D[r][j],D[r][kk]
        a=D[kk][kk]
        for r in range(kk+1,n):
            for c in range(kk+1,n):
                num=clmul(a,D[r][c])^clmul(D[r][kk],D[kk][c])
                q,rem=pdivmod(num,h); assert rem==0
                D[r][c]=q
        h=a
    return D[n-1][n-1]
def mat_on_basis(cols_func,basisvecs,piv_coords):
    pass
results={}
for s_hex,h_hex,prop in [("a57ecfab2","1786edfa5","primitive"),("39cf888cb","1d785268f","jordan2"),("eca40e178","1d4678fd5","translation")]:
    s=int(s_hex,16)
    A=A_of(s)
    assert apply(A,s)==0, "A_s does not kill s"
    # coordinates on W/<s>: least index i0 with s_i=1; v -> v + v_{i0} s, then drop bit i0
    i0=(s & -s).bit_length()-1
    def q(v):
        if (v>>i0)&1: v^=s
        return v   # bit i0 is now zero; keep 36-bit ints with bit i0 always 0
    # induced map on W/<s>: basis vectors e_m (m != i0)
    def Abar(v): return q(apply(A,q(v)))
    idx=[m for m in range(36) if m!=i0]
    # image of Abar^36 : columns Abar^36(e_m)
    imgcols=[]
    for m in idx:
        v=1<<m
        for _ in range(36): v=Abar(v)
        imgcols.append(v)
    r,_,piv=rank_and_basis(imgcols)
    lam=q(deltadelta(s))
    lam_in=(reduce(piv,lam)==0)
    fixed=(Abar(lam)==lam)
    # basis: lam first, then columns increasing rank
    _,basis,bpiv=rank_and_basis([lam]+imgcols)
    nb=len(basis)
    # coordinates w.r.t. basis: solve via elimination with tags
    def coords(w):
        rows=[(b,1<<t) for t,b in enumerate(basis)]
        pv={}
        for vec,tag in rows:
            for p in sorted(pv,reverse=True):
                if (vec>>p)&1: vec^=pv[p][0]; tag^=pv[p][1]
            if vec: pv[vec.bit_length()-1]=(vec,tag)
        tag=0
        for p in sorted(pv,reverse=True):
            if (w>>p)&1: w^=pv[p][0]; tag^=pv[p][1]
        assert w==0
        return tag
    Scols=[coords(Abar(b)) for b in basis]           # S as columns
    Srows=[sum(((Scols[c]>>rr)&1)<<c for c in range(nb)) for rr in range(nb)]
    # P: induced on quotient by first basis vector (lam): drop row/col 0
    Prows=[ (Srows[rr]>>1) for rr in range(1,nb)]
    h=charpoly(Prows,nb-1)
    ok_h=(h==int(h_hex,16))
    print(f"s={s_hex}: stable image dim={r}, lambda in image={lam_in}, fixed={fixed}, basis size={nb}, h={h:x}, h as printed: {ok_h}")
    results[prop]=(h,Prows,Srows,nb)
    # property checks
    n=32
    if prop=="primitive":
        def powmod(e):
            res=1; base=0b10
            while e:
                if e&1: res=pmod(clmul(res,base),h)
                base=pmod(clmul(base,base),h); e>>=1
            return res
        N=2**32-1
        t1=powmod(N)==1
        t2=all(powmod(N//p)!=1 for p in (3,5,17,257,65537))
        T216=powmod(2**16)
        t3=pgcd(T216^0b10,h)==1
        print("   T^(2^32-1)=1:",t1,"; T^((2^32-1)/p)!=1 for p=3,5,17,257,65537:",t2,"; gcd(T^(2^16)-T,h)=1:",t3, "; 3*5*17*257*65537==2^32-1:",3*5*17*257*65537==N)
    if prop=="jordan2":
        PmI=[Prows[i]^(1<<i) for i in range(n)]
        rk,_,_=rank_and_basis(PmI)
        qq,rem=pdivmod(h,0b101)   # (T+1)^2 = T^2+1
        sqf=pgcd(qq,pderiv(qq))==1
        cop=pgcd(qq,0b110)==1 and pgcd(qq,0b10)==1
        print("   rank(P-I)=",rk,"; (T+1)^2 | h:",rem==0,"; h/(T+1)^2 squarefree:",sqf,"; coprime to T(T+1):",cop)
    if prop=="translation":
        sqf=pgcd(h,pderiv(h))==1
        h1=bin(h).count("1")%2==0
        # h(S) via Horner on 33x33 matrix S (rows)
        def matmul(Ar,Br,m):
            # rows bitmasks: (AB)[i] = xor over k with A[i,k]=1 of B[k]
            out=[]
            for i in range(m):
                acc=0; a=Ar[i]; k=0
                while a:
                    if a&1: acc^=Br[k]
                    a>>=1; k+=1
                out.append(acc)
            return out
        m=nb
        Hm=[0]*m
        for deg in range(pdeg(h),-1,-1):
            Hm=matmul(Hm,Srows,m)
            if (h>>deg)&1:
                Hm=[Hm[i]^(1<<i) for i in range(m)]
        # rank and image of h(S): columns
        Hcols=[sum(((Hm[i]>>c)&1)<<i for i in range(m)) for c in range(m)]
        rk,_,pv=rank_and_basis(Hcols)
        img_is_lambda=all(cc in (0,1) for cc in Hcols)   # first basis vector = lambda -> column bitmask 1
        print("   h squarefree:",sqf,"; h(1)=0:",h1,"; rank h(S)=",rk,"; image = <lambda>:",img_is_lambda)
