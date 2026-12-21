# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the exceptional map in degree thirteen over GF(4096): the checks (59), the interpolation (61) and the norm.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_thirteen_exc.py    Needs: python-flint
# Norm-thirteen exceptional modulus mu^5=1 (Ch. 10, lem uniform-thirteen-exceptional-map), recomputed with python-flint.
import flint, time, sys
T0=time.time()
def log(*a): print(*a,"  [%.1fs]"%(time.time()-T0)); sys.stdout.flush()
mod=flint.nmod_poly([1,1,0,1,0,1,1,1,0,0,0,0,1],2)   # c^12+c^7+c^6+c^5+c^3+c+1
print("modulus irreducible:",len(mod.factor()[1])==1 and mod.factor()[1][0][1]==1)
k0=flint.fq_default_ctx(modulus=flint.fmpz_mod_poly_ctx(2)([1,1,0,1,0,1,1,1,0,0,0,0,1]),var='c')
cgen=k0.gen()
def enc(n):
    s=k0(0); pw=k0(1)
    while n:
        if n&1: s=s+pw
        pw=pw*cgen; n>>=1
    return s
def dec(e):
    # encode element back to integer via its polynomial representation
    for n in range(4096):
        if enc(n)==e: return n
_dec={}
def dec_fast(e):
    if not _dec:
        for n in range(4096): _dec[str(enc(n))]=n
    return _dec[str(e)]
z=enc(1971); a=z*z; b=z*z+z+1
print("z^3+z^2+1=0:",z**3+z*z+1==0)
data=[(1,1971,1970,3526),(970,2395,1,2854),(1145,3817,1,3010)]
G=[tuple(enc(v) for v in d) for d in data]
ok=True
for (tau,u,v,be) in G:
    ok&= (u*u==a*tau) and (v*v+u==b*tau) and (v==a*tau**4+b*tau**2) and (be*be+be==a*tau**5+b*tau**3) and (u*tau**2+v*tau==1)
for i in range(3):
    for j in range(3):
        if i!=j:
            ti,ui,vi,_=G[i]; tj,uj,vj,_=G[j]
            ok&= (ui*tj**2+vi*tj+uj*ti**2+vj*ti==1)
print("checks (59) for all i and all pairs i!=j:",ok)
t1,t2,t3=G[0][0],G[1][0],G[2][0]
print("tau's F_2-independent:",all(x_!=0 for x_ in (t1,t2,t3,t1+t2,t1+t3,t2+t3,t1+t2+t3)))
# polynomials in p over k0
R=flint.fq_default_poly_ctx(k0)
P=R([0,1]); ONE=R([1])
def cst(x_): return R([x_])
s=[g[0] for g in G]
Yi=[cst(g[1])*P*P+cst(g[2])*P+cst(g[3]) for g in G]
Di=[cst(a)*(P+cst(si))**4+cst(b)*(P+cst(si))**2 for si in s]
def coeffs_for(lvec):
    l0,l1,l2=lvec
    lof=lambda sv: l0+l1*cst(sv)+l2*cst(sv*sv)
    F=[l1*Yi[i]+lof(s[i])*Di[i] for i in range(3)]
    c3=(F[0]+F[1])*cst((s[0]**2+s[1]**2)**-1)
    c1=F[0]+c3*cst(s[0]**2)
    Vv=[lof(s[i])*Yi[i]+c1*cst(s[i])+c3*cst(s[i]**3) for i in range(2)]
    c4=(Vv[1]*cst(s[0]**2)+Vv[0]*cst(s[1]**2))*cst((s[0]**2*s[1]**4+s[0]**4*s[1]**2)**-1)
    c2=(Vv[0]+c4*cst(s[0]**4))*cst((s[0]**2)**-1)
    der3=F[2]+c1+c3*cst(s[2]**2)
    val3=lof(s[2])*Yi[2]+c1*cst(s[2])+c2*cst(s[2]**2)+c3*cst(s[2]**3)+c4*cst(s[2]**4)
    return (c1,c2,c3,c4),(der3,val3)
cols=[coeffs_for([ONE if m==i else R([0]) for m in range(3)]) for i in range(3)]
der=[cols[i][1][0] for i in range(3)]; val=[cols[i][1][1] for i in range(3)]
l0=der[1]*val[2]+der[2]*val[1]; l1=der[2]*val[0]+der[0]*val[2]; l2=der[0]*val[1]+der[1]*val[0]
g_=l0.gcd(l1).gcd(l2)
print("gcd of the three minors:",g_," ; degrees of l0,l1,l2:",l0.degree(),l1.degree(),l2.degree())
(c1,c2,c3,c4),(d3,v3)=coeffs_for([l0,l1,l2])
print("remaining conditions at g3P vanish for the minor vector:",d3==0 and v3==0)
log("interpolation done")
# norm in X over k0[p]: polynomial in X with coefficients in R
def xadd(u,v):
    n=max(len(u),len(v)); return [(u[i] if i<len(u) else R([0]))+(v[i] if i<len(v) else R([0])) for i in range(n)]
def xmul(u,v):
    res=[R([0]) for _ in range(len(u)+len(v)-1)]
    for i,x_ in enumerate(u):
        if x_==0: continue
        for j,y_ in enumerate(v):
            if y_==0: continue
            res[i+j]=res[i+j]+x_*y_
    return res
# F(x)+F(p) with x = X+p
Xp=[P,ONE]
def xpow(u,k):
    r_=[ONE]
    for _ in range(k): r_=xmul(r_,u)
    return r_
Fx=xadd(xmul([cst(a)],xpow(Xp,5)),xmul([cst(b)],xpow(Xp,3)))
Fp=cst(a)*P**5+cst(b)*P**3
FF=xadd(Fx,[Fp])
lX=[l0,l1,l2]; cX=[R([0]),c1,c2,c3,c4]
norm=xadd(xadd(xmul(xmul(lX,lX),FF),xmul(lX,cX)),xmul(cX,cX))
while len(norm)>1 and norm[-1]==0: norm.pop()
# divide by X * prod (X+s_i)^2
div=[R([0]),ONE]
for si in s: div=xmul(div,xmul([cst(si),ONE],[cst(si),ONE]))
def xdivmod(u,v):
    u=list(u); q=[R([0])]*(len(u)-len(v)+1)
    lv=v[-1]
    while len(u)>=len(v) and any(c_!=0 for c_ in u):
        if u[-1]==0: u.pop(); continue
        qq,rm=divmod(u[-1],lv)
        assert rm==0
        sh=len(u)-len(v); q[sh]=qq
        for i,c_ in enumerate(v): u[sh+i]=u[sh+i]+qq*c_
        u.pop()
    return q,u
quo,rem=xdivmod(norm,div)
print("norm divisible by X prod(X+s_i)^2:",all(c_==0 for c_ in rem)," ; quotient degree in X:",len(quo)-1)
Cc,Bc,Ac=quo[0],quo[1],quo[2]
print("A = a l2^2:",Ac==cst(a)*l2*l2," ; deg A,B,C:",Ac.degree(),Bc.degree(),Cc.degree(),"  (text: 16,24,16)")
def red(n_,d_):
    g=n_.gcd(d_); return n_//g, d_//g
NL,DL=red(Bc,Ac)
NM,DM=red(P*P*Ac+P*Bc+Cc,Ac)
print("reduced (num,den) degrees: L:",(NL.degree(),DL.degree())," M:",(NM.degree(),DM.degree()),"  (text: (24,16),(25,16))")
l2m=l2*cst(l2.leading_coefficient()**-1)
print("denominators vanish exactly at zeros of l2: rad(DL)=rad(DM)=rad(l2):",
      DL.gcd(l2m**4)==DL.gcd(DL) if False else (l2m.gcd(DL)==l2m and l2m.gcd(DM)==l2m and all(f[0].gcd(l2m)!=ONE for f in DL.factor()[1]) and all(f[0].gcd(l2m)!=ONE for f in DM.factor()[1])))
log("norm and residual coefficients done")
import pickle
pickle.dump(dict(NL=[dec_fast(c_) for c_ in NL.coeffs()],DL=[dec_fast(c_) for c_ in DL.coeffs()],
                 NM=[dec_fast(c_) for c_ in NM.coeffs()],DM=[dec_fast(c_) for c_ in DM.coeffs()],
                 l2=[dec_fast(c_) for c_ in l2.coeffs()],c4=[dec_fast(c_) for c_ in c4.coeffs()],
                 B=[dec_fast(c_) for c_ in Bc.coeffs()],C=[dec_fast(c_) for c_ in Cc.coeffs()]),open('thirteen_exc.pkl','wb'))
# poles: l2 squarefree deg 8, coprime to c4, B = c4^2 mod l2, minimal polynomial of x(R)=p+C/B mod l2
print("l2 degree",l2.degree(),"; squarefree:",l2.gcd(l2.derivative()).degree()==0,"; gcd(l2,c4)=1:",l2.gcd(c4).degree()==0)
print("B = c4^2 mod l2:",(Bc+c4*c4)%l2==0)
Binv=Bc.xgcd(l2m)  # (g, s, t) with s*B + t*l2 = g
gg,sB,_=Binv
xr=(P+Cc*sB*cst(gg.leading_coefficient()**-1)) % l2m
pows=[ONE%l2m]
for _ in range(8): pows.append((pows[-1]*xr)%l2m)
# solve sum_{i<8} m_i x^i = x^8 over k0: linear system 8x8
import itertools
def vec(pl):
    cs=list(pl.coeffs()); cs=cs+[k0(0)]*(8-len(cs)); return cs
M=[vec(pows[i]) for i in range(8)]   # rows: powers, columns: basis coefficients
rhs=vec(pows[8])
# Gaussian elimination on the transposed system: sum_i m_i M[i][col] = rhs[col]
A_=[[M[i][col] for i in range(8)]+[rhs[col]] for col in range(8)]
n=8
for colm in range(n):
    piv=next(r_ for r_ in range(colm,n) if A_[r_][colm]!=0)
    A_[colm],A_[piv]=A_[piv],A_[colm]
    inv=A_[colm][colm]**-1
    A_[colm]=[x_*inv for x_ in A_[colm]]
    for r_ in range(n):
        if r_!=colm and A_[r_][colm]!=0:
            f_=A_[r_][colm]; A_[r_]=[x_+f_*y_ for x_,y_ in zip(A_[r_],A_[colm])]
mvec=[A_[i][n] for i in range(n)]
minpoly=[dec_fast(x_) for x_ in mvec]+[1]
print("powers 1..x(R)^7 form a basis (elimination succeeded); minimal polynomial (ascending):",tuple(minpoly),"  (text: (2956,4012,3611,1,3655,2676,2677,0,1))")
mp=R([enc(v) for v in minpoly])
print("minimal polynomial separable:",mp.gcd(mp.derivative()).degree()==0)
log("poles done")
# ---- subresultant identity (65) ----
def Ecoef(Nf,Df):
    n=list(Nf.coeffs()); d=list(Df.coeffs()); m=max(len(n),len(d))
    n=n+[k0(0)]*(m-len(n)); d=d+[k0(0)]*(m-len(d))
    S=[cst(n[i])*Df+cst(d[i])*Nf for i in range(m)]
    # divide by (q+p)
    deg=len(S)-1; Q=[R([0])]*deg
    Q[deg-1]=S[deg]
    for i in range(deg-1,0,-1): Q[i-1]=S[i]+P*Q[i]
    assert S[0]+P*Q[0]==0
    while len(Q)>1 and Q[-1]==0: Q.pop()
    return Q
EL=Ecoef(NL,DL); EM=Ecoef(NM,DM)
print("q-degrees of E_L, E_M:",len(EL)-1,len(EM)-1)
def qtrim(u):
    u=list(u)
    while len(u)>1 and u[-1]==0: u.pop()
    return u
def qdeg(u): return len(qtrim(u))-1
def qscale(cf,u): return [cf*x_ for x_ in u]
def qshift(u,k): return [R([0])]*k+list(u)
def prem(Ft,Gt):
    f,u,v=[list(x_) for x_ in Ft]; g,gu,gv=Gt
    n=qdeg(g); bl=g[n]; m=qdeg(f); used=0
    while qdeg(f)>=n and any(x_!=0 for x_ in f):
        df=qdeg(f); lf=f[df]; k=df-n
        f=xadd(qscale(bl,f),qshift(qscale(lf,g),k)); u=xadd(qscale(bl,u),qshift(qscale(lf,gu),k)); v=xadd(qscale(bl,v),qshift(qscale(lf,gv),k))
        f=qtrim(f); used+=1
        if qdeg(f)<n: break
    for _ in range(m-n+1-used):
        f=qscale(bl,f); u=qscale(bl,u); v=qscale(bl,v)
    return (qtrim(f),qtrim(u),qtrim(v))
def qdiv(u,d):
    out=[]
    for x_ in u:
        qq,rm=divmod(x_,d)
        assert rm==0, "inexact division"
        out.append(qq)
    return out
Ft=(EM,[R([0])],[ONE]); Gt=(EL,[ONE],[R([0])])   # (f, u, v) with f = u*E_L + v*E_M
a_=Gt[0][qdeg(Gt[0])]; c_=a_**(qdeg(Ft[0])-qdeg(Gt[0]))
Ht=prem(Ft,Gt); degs=[qdeg(Ht[0])]
while qdeg(Ht[0])>1:
    Dl=qdeg(Gt[0])-qdeg(Ht[0])
    Ft,Gt=Gt,Ht
    Hn=prem(Ft,Gt)
    den=a_*c_**Dl
    Ht=tuple(qdiv(x_,den) for x_ in Hn)
    an=Gt[0][qdeg(Gt[0])]
    cn=an**Dl
    if Dl>1:
        qq,rm=divmod(cn,c_**(Dl-1)); assert rm==0; cn=qq
    elif Dl==0:
        cn=c_*1  # not expected
    a_,c_=an,cn
    degs.append(qdeg(Ht[0]))
log("PRS done; successive q-degrees of h:",degs)
h,U,Vc=Ht
print("deg_q U, V:",qdeg(U),qdeg(Vc),"  (text: 22,21)")
lhs=xadd(xmul(U,EL),xmul(Vc,EM))
print("identity U*E_L + V*E_M = h holds:",qtrim(lhs)==qtrim(h))
S0,S1=h[0],h[1]
print("deg S0, S1:",S0.degree(),S1.degree(),"  (text: 877,876)")
gS=S0.gcd(S1)
print("monic gcd(S0,S1) has degree",gS.degree(),"; equals l2bar^44:",gS==l2m**44)
log("subresultant identity done")
