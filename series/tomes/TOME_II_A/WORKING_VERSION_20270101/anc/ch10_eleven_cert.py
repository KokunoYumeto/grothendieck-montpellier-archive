# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the quintic fibres and the good parameters in degree eleven: L-degrees, the multipliers, bidegrees and the resultants (about 80 s).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# GPT-6.3 Astra (OpenAI), Codex at Ultra, supplied the direct modulus check (47). CC0 1.0.
# Run: python3 ch10_eleven_cert.py    Needs: python-flint
# Norm-eleven exact parameter-avoidance certificate (Ch. 10, lem uniform-eleven-quintic-fibres and
# lem uniform-eleven-good-parameters), recomputed independently with python-flint over GF(2).
import flint, time, sys, pickle
T0=time.time()
def log(*a): print(*a, "  [%.1fs]"%(time.time()-T0)); sys.stdout.flush()
ctx=flint.nmod_mpoly_ctx.get(('V','L','T'),modulus=2)
V,L,T=ctx.gens()
ONE=V**0; ZERO=V-V
G10=V**10+V**7+V**5+V**3+1
FAC=[V,V+1,G10]
_pc={}
def fpow(i,k):
    key=(i,k)
    if key not in _pc: _pc[key]=FAC[i]**k
    return _pc[key]
class Fr:
    __slots__=('n','e')
    def __init__(s,n,e=(0,0,0)): s.n=n; s.e=e
    def __add__(s,o):
        if s.n.is_zero(): return o
        if o.n.is_zero(): return s
        e=tuple(max(x,y) for x,y in zip(s.e,o.e))
        n1=s.n; n2=o.n
        for i in range(3):
            if e[i]>s.e[i]: n1=n1*fpow(i,e[i]-s.e[i])
            if e[i]>o.e[i]: n2=n2*fpow(i,e[i]-o.e[i])
        return Fr(n1+n2,e)
    def __mul__(s,o): return Fr(s.n*o.n,tuple(x+y for x,y in zip(s.e,o.e)))
    def __pow__(s,k):
        y=Fr(ONE)
        for _ in range(k): y=y*s
        return y
    def iszero(s): return s.n.is_zero()
    def reduce(s):
        n=s.n; e=list(s.e)
        if n.is_zero(): return Fr(ZERO)
        for i in range(3):
            while e[i]>0:
                q,rm=divmod(n,FAC[i])
                if not rm.is_zero(): break
                n=q; e[i]-=1
        return Fr(n,tuple(e))
def C(x): return Fr(x if not isinstance(x,int) else ONE*x)
# parameters (V = xi)
r=C(V**2+V); rinv=Fr(ONE,(1,1,0)); t=C(V**2); D=r*r
z=(r*r+C(ONE))*rinv**3
a=z*z; b=z*z+z+C(ONE)
alpha=Fr(ONE,(0,2,0)); beta0=alpha+C(ONE); gamma=Fr(G10,(0,4,0))
a4=a*D; a2=(r**6+r*r+C(ONE))*rinv**4; a1=a*D*D
Q=a*t**5+b*t**3+t*t*(z+C(ONE))
LL=C(L)
L0=a*D*D*(LL+t+C(ONE))+Q
A=a4*LL**3+a2*LL+a1
log("parameters built")
# polynomials in Y: lists of Fr
def padd(p,q):
    n=max(len(p),len(q)); return [(p[i] if i<len(p) else C(ZERO))+(q[i] if i<len(q) else C(ZERO)) for i in range(n)]
def pmul(p,q):
    res=[C(ZERO) for _ in range(len(p)+len(q)-1)]
    for i,x in enumerate(p):
        if x.iszero(): continue
        for j,y in enumerate(q):
            if y.iszero(): continue
            res[i+j]=res[i+j]+x*y
    return res
def pscal(c,p): return [c*x for x in p]
Zp=[gamma,beta0,alpha]                      # Z(Y)
CL=padd(pmul(padd([L0],[C(ZERO),C(ONE)]),pmul(Zp,Zp)),[C(ZERO)]*4+[C(ONE)])
print("deg C_L in Y:",len(CL)-1)
# derivative of C_L in Y equals Z^2 (char 2): coefficient i*CL[i] at Y^{i-1}
dCL=[ (CL[i] if i%2==1 else C(ZERO)) for i in range(1,len(CL))]
Z2=pmul(Zp,Zp)
print("dC_L/dY = Z^2:", all((x+y).reduce().iszero() for x,y in zip(padd(dCL,[C(ZERO)]*5),padd(Z2,[C(ZERO)]*5))))
inv_alpha2=C((V+1)**4)
m=[ (inv_alpha2*x).reduce() for x in CL]   # monic quintic
print("m monic:", (m[5]+C(ONE)).reduce().iszero())
def red(p):
    p=list(p)
    while len(p)>5:
        top=p.pop(); s_=len(p)-5
        for i in range(5): p[s_+i]=p[s_+i]+top*m[i]
    p=p+[C(ZERO)]*(5-len(p))
    return [x.reduce() for x in p]
inv_gamma2=Fr((V+1)**8,(0,0,2))
u=pscal(t*t*inv_gamma2,[L0*beta0*beta0, beta0*beta0, LL*C(ZERO)+L0*alpha*alpha+C(ONE), alpha*alpha])
u=red(u)
chk=red(pmul(u,Z2))
target=red([C(ZERO),C(ZERO),t*t])
print("u Z(Y)^2 = t^2 Y^2 in the algebra:", all((x+y).reduce().iszero() for x,y in zip(chk,target)))
log("algebra set up")
Yp=[C(ZERO),C(ONE)]
B=red(padd(padd(Yp,pscal(a4,padd(pscal(LL*LL,u),pmul(u,u)))),pscal(a2,u)))
P=red(padd(padd(pmul(B,B),pscal(LL*A,B)),pscal(A*A,u)))
log("B and P reduced")
def mulmat(x):
    cols=[]; cur=list(x)
    for i in range(5):
        cols.append(cur)
        cur=red(pmul(cur,Yp))
    return [[cols[j][i] for j in range(5)] for i in range(5)]   # M[i][j]
def charpoly(M):
    # det(T I + M) by Laplace expansion along columns with memo over row subsets
    from functools import lru_cache
    n=5
    TI=C(T)
    def entry(i,j): return (M[i][j]+TI) if i==j else M[i][j]
    memo={}
    def det(rows,col):
        if col==n: return C(ONE)
        key=(rows,col)
        if key in memo: return memo[key]
        acc=C(ZERO)
        for i in range(n):
            if rows>>i &1: continue
            e=entry(i,col)
            if e.iszero(): continue
            acc=acc+e*det(rows|(1<<i),col+1)
        memo[key]=acc
        return acc
    return det(0,0)
def tcoeffs(fr):
    n=fr.n; cs={}
    for mono,cf in n.terms():
        if cf%2==0: continue
        i=mono[2]
        cs.setdefault(i,[]).append(mono)
    out=[]
    for i in range(6):
        terms={ (mo[0],mo[1],0):1 for mo in cs.get(i,[]) }
        poly=ctx.from_dict(terms) if terms else ZERO
        out.append(Fr(poly,fr.e).reduce())
    return out
MP=mulmat(P); chiP=charpoly(MP); cP=tcoeffs(chiP)
log("chi_P computed; leading coefficient one:", (cP[5]+C(ONE)).reduce().iszero())
MB=mulmat(B); chiB=charpoly(MB); cB=tcoeffs(chiB)
log("chi_B computed; leading coefficient one:", (cB[5]+C(ONE)).reduce().iszero())
print("deg_L of chi_P coefficients (leading to constant):",[cP[i].n.degrees()[1] for i in range(5,-1,-1)])
print("deg_L of chi_B coefficients (leading to constant):",[cB[i].n.degrees()[1] for i in range(5,-1,-1)])
print("reduced denominators of c_i(P) (V,V+1,G10 exponents):",[cP[i].e for i in range(5,-1,-1)])
c4,c3,c2,c1,c0=cP[4],cP[3],cP[2],cP[1],cP[0]
F1=(c2**4+c3**3*c2**2+c1*c3**4).reduce()
F2=(c2**5+c4*c2**4*c3+c1*c2*c3**4+c0*c3**5).reduce()
log("F1,F2 built")
def clear(fr,mult,name):
    assert all(m_>=e_ for m_,e_ in zip(mult,fr.e)), (name,fr.e,mult)
    n=fr.n
    for i in range(3):
        if mult[i]>fr.e[i]: n=n*fpow(i,mult[i]-fr.e[i])
    print(name,": reduced denominator exponents",fr.e,"; multiplier",mult,"; bidegree (deg_L,deg_V) =",(n.degrees()[1],n.degrees()[0]))
    return n
F1t=clear(F1,(40,56,80),"F1"); F2t=clear(F2,(50,66,96),"F2")
c3t=clear(c3,(4,8,16),"c3"); c2t=clear(c2,(10,14,16),"c2"); At=clear(A.reduce(),(4,4,0),"A")
chiBfr=Fr(ZERO)
for i in range(6): chiBfr=chiBfr+cB[i]*C(T**i)
chiBt=clear(chiBfr.reduce(),(10,18,8),"chi_B")
print("chi_B~ degrees (T,L,V):",(chiBt.degrees()[2],chiBt.degrees()[1],chiBt.degrees()[0]))
pickle.dump({k:str(v) for k,v in dict(F1t=F1t,F2t=F2t,c3t=c3t,c2t=c2t,At=At,chiBt=chiBt).items()},open('eleven_polys.pkl','wb'))
log("cleared polynomials saved")
# ---- resultants, radical, gcd identity ----
def to_upoly(mp):
    # mpoly in V only -> nmod_poly
    d=mp.degrees()
    assert d[1]==0 and d[2]==0
    cs=[0]*(d[0]+1)
    for mono,cf in mp.terms(): cs[mono[0]]=int(cf)%2
    return flint.nmod_poly(cs,2)
R2=c3t.resultant(c2t,'L'); log("R2 computed; deg_V =",R2.degrees()[0])
SB=chiBt.resultant(chiBt.derivative('T'),'T'); log("Res_T(chiB~, d chiB~/dT) degrees (L,V) =",(SB.degrees()[1],SB.degrees()[0]))
R3=At.resultant(SB,'L'); log("R3 computed; deg_V =",R3.degrees()[0])
R1=F1t.resultant(F2t,'L'); log("R1 computed; deg_V =",R1.degrees()[0])
uR1,uR2,uR3=to_upoly(R1),to_upoly(R2),to_upoly(R3)
print("nonzero:",not uR1.is_zero(),not uR2.is_zero(),not uR3.is_zero(),"; degrees:",uR1.degree(),uR2.degree(),uR3.degree())
x=flint.nmod_poly([0,1],2)
def radical_flint(g):
    c,fl=g.factor_squarefree()
    out=flint.nmod_poly([1],2)
    for f,e in fl: out=out*f
    return out
def radical_text(g):
    # recursion described in the text
    if g.degree()<=0: return flint.nmod_poly([1],2)
    a_=g.gcd(g.derivative())
    b_=g//a_
    if b_.degree()==0:
        return radical_text(g.sqrt())
    while True:
        h=a_.gcd(b_)
        if h.degree()==0: break
        a_=a_//h
    return b_*radical_text(a_)
uG10=flint.nmod_poly([1,0,0,1,0,1,0,1,0,0,1],2)
H4f=[x, x+1, x*x+x+1]
def strip_h4(g):
    for f in H4f:
        while True:
            q,rm=divmod(g,f)
            if not rm.is_zero(): break
            g=q
    return g
rads=[radical_flint(p_) for p_ in (uR1,uR2,uR3,uG10)]
rads_t=[radical_text(p_) for p_ in (uR1,uR2,uR3,uG10)]
print("text recursion agrees with flint squarefree radical:",all(p1==p2 for p1,p2 in zip(rads,rads_t)))
Bst=flint.nmod_poly([1],2)
for rd in rads:
    g=Bst.gcd(rd); Bst=Bst*(rd//g)
Bst=strip_h4(Bst)
log("B_* degree:",Bst.degree())
cs=[int(c) for c in Bst.coeffs()]
n=Bst.degree()
B1=flint.nmod_poly([cs[i] if i%3==1 else 0 for i in range(n+1)],2)
B0=flint.nmod_poly([cs[i] if i%3==0 else 0 for i in range(n+1)],2)
B2=flint.nmod_poly([cs[i] if i%3==2 else 0 for i in range(n+1)],2)
Bshift=Bst(x+1)
Brev=flint.nmod_poly(list(reversed(cs)),2)
g=Bst
for q in (Bshift,Brev,B0+B2,B1+B2): g=g.gcd(q)
print("gcd(B_*(V),B_*(V+1),V^n B_*(1/V),B0+B2,B1+B2) =",g)
# Modulus (47) and the F_4 facts. Factor the numerator of z^2+z+1
# over the common denominator r^6. Here x denotes the parameter xi.
rho=x**2+x
a_num=rho**2+1
b_num=a_num**2+a_num*rho**3+rho**6
D12=flint.nmod_poly([1,0,0,1,0,0,1,0,0,1,0,0,1],2); H4=x**4+x
assert b_num==D12 and rho*(rho+1)==H4
# Clear b^5/z^6 = D12^5/H4^12 using z = a_num/rho^3.
assert b_num**5*H4**12==D12**5*rho**12*a_num**6
print("modulus (47) after clearing denominators:",b_num**5*H4**12==D12**5*rho**12*a_num**6)
print("D12*H4 = V^16+V:", D12*H4==x**16+x, "; gcd(D12,H4)=",D12.gcd(H4))
pickle.dump({'R1':[int(c) for c in uR1.coeffs()],'R2':[int(c) for c in uR2.coeffs()],'R3':[int(c) for c in uR3.coeffs()],'Bstar':cs},open('eleven_results.pkl','wb'))
log("done")
