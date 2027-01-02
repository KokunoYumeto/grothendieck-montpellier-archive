# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the uniform interpolation in degree eleven: g, h automorphisms, squares and commutator, the order at P and the elimination.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_eleven_interp_flint.py    Needs: python-flint
# Norm-eleven interpolation identities (Ch. 10, lem uniform-eleven-interpolation; identities used in the quintic-fibre lemma),
# recomputed with python-flint. Ring: F_2(V)[p,x,l,c,k,s] [y0,w,beta] / (y0^2+y0+F(p), w^2+w+F(t), beta^2+beta+z+1),
# elements stored as {(e_y0,e_w,e_beta): Fr} with e in {0,1}; Fr = numerator / (V^i (V+1)^j).
import flint, time, sys
T0=time.time()
def log(*a): print(*a,"  [%.1fs]"%(time.time()-T0)); sys.stdout.flush()
ctx=flint.nmod_mpoly_ctx.get(('V','p','x','l','c','k','s'),modulus=2)
V,p,x,l,c,k,s=ctx.gens(); ONE=V**0; ZERO=V-V
FAC=[V,V+1]
class Fr:
    __slots__=('n','e')
    def __init__(self,n,e=(0,0)): self.n=n; self.e=e
    def __add__(self,o):
        if self.n.is_zero(): return o
        if o.n.is_zero(): return self
        e=(max(self.e[0],o.e[0]),max(self.e[1],o.e[1]))
        n1=self.n*FAC[0]**(e[0]-self.e[0])*FAC[1]**(e[1]-self.e[1])
        n2=o.n*FAC[0]**(e[0]-o.e[0])*FAC[1]**(e[1]-o.e[1])
        return Fr(n1+n2,e)
    def __mul__(self,o): return Fr(self.n*o.n,(self.e[0]+o.e[0],self.e[1]+o.e[1]))
    def iszero(self): return self.n.is_zero()
def F_(n,e=(0,0)): return Fr(n,e)
# parameters
r=F_(V**2+V); rinv=F_(ONE,(1,1)); t=F_(V**2); D=r*r
def frpow(a_,n_):
    y=F_(ONE)
    for _ in range(n_): y=y*a_
    return y
z=(r*r+F_(ONE))*frpow(rinv,3); a=z*z; b=z*z+z+F_(ONE)
def Fpoly(X):  # X is an Fr
    return a*frpow(X,5)+b*frpow(X,3)
P_=F_(p); X_=F_(x)
Fp=Fpoly(P_); Ft=Fpoly(t)
zp1=z+F_(ONE)
# ring elements
class E:
    __slots__=('d',)
    def __init__(self,d=None): self.d=d or {}
    @staticmethod
    def c(fr): return E({(0,0,0):fr})
    def __add__(self,o):
        d=dict(self.d)
        for kk,v in o.d.items(): d[kk]=d[kk]+v if kk in d else v
        return E(d)
    def __mul__(self,o):
        res={}
        for k1,v1 in self.d.items():
            for k2,v2 in o.d.items():
                coef=v1*v2
                # expand the product of basis monomials with reduction
                terms=[((0,0,0),coef)]
                for idx,(e1,e2) in enumerate(zip(k1,k2)):
                    tot=e1+e2
                    new=[]
                    for kk,cf in terms:
                        if tot<=1:
                            kk2=list(kk); kk2[idx]=tot; new.append((tuple(kk2),cf))
                        else:  # v^2 = v + R_v
                            Rv=(Fp,Ft,zp1)[idx]
                            kk2=list(kk); kk2[idx]=1; new.append((tuple(kk2),cf))
                            new.append((kk,cf*Rv))
                    terms=new
                for kk,cf in terms:
                    res[kk]=res[kk]+cf if kk in res else cf
        return E(res)
    def iszero(self): return all(v.iszero() for v in self.d.values())
    def coeff_s(self,j):
        # coefficient of s^j (s a formal variable): returns E
        out={}
        for kk,v in self.d.items():
            terms={}
            for mono,cf in v.n.terms():
                if mono[6]==j:
                    m2=list(mono); m2[6]=0; terms[tuple(m2)]=1
            out[kk]=Fr(ctx.from_dict(terms) if terms else ZERO, v.e)
        return E(out)
def C(fr): return E.c(fr)
def pw(e_,n_):
    y=C(F_(ONE))
    for _ in range(n_): y=y*e_
    return y
y0=E({(1,0,0):F_(ONE)}); w=E({(0,1,0):F_(ONE)}); beta=E({(0,0,1):F_(ONE)})
tt=C(t); DD=C(D); aa=C(a); bb=C(b); zz=C(z); one=C(F_(ONE))
uh=zz*(tt+C(r)); vh=zz*tt*tt+tt+C(rinv*rinv)
def G(X): return zz*X*X+(zz+one)*X+beta
def H(X): return uh*X*X+vh*X+w
Pp=C(P_); Xx=C(X_); ss=C(F_(s))
def Fe(X): return aa*pw(X,5)+bb*pw(X,3)
log("setup")
# checks of the curve maps (g, h automorphisms; squares; commutator)
print("w relation consistent (w^2+w=F(t)):",(w*w+w+C(Ft)).iszero())
print("g automorphism:",(G(Xx)*G(Xx)+G(Xx)+Fe(Xx+one)+Fe(Xx)).iszero()," h automorphism:",(H(Xx)*H(Xx)+H(Xx)+Fe(Xx+tt)+Fe(Xx)).iszero())
print("g^2=iota:",(G(Xx)+G(Xx+one)+one).iszero()," h^2=iota:",(H(Xx)+H(Xx+tt)+one).iszero()," gh=iota hg:",(H(Xx)+G(Xx+tt)+G(Xx)+H(Xx+one)+one).iszero())
alpha=C(F_(ONE,(0,2))); beta0=alpha+one; G10=V**10+V**7+V**5+V**3+1; gamma=C(F_(G10,(0,4)))
print("beta0 = t^2/D:",(beta0*DD+tt*tt).iszero())
d1=aa*pw(Pp,4)+bb*Pp*Pp; d2=d1*d1+bb*Pp
Y=H(Pp)+tt*tt*G(Pp)+DD*d1
Z=Y+tt*DD*(G(Pp)+d1+d2)
Cc=tt*Y
A1=Cc*d1; A2=Z*d1+Cc*d2; A3=Z*(G(Pp)+d1)+Cc*(G(Pp)+d1+d2)
def fP(Xv,Yv): return (Z*Xv+Cc)*Yv+A1*Xv+A2*Xv*Xv+A3*pw(Xv,3)
ser=d1*ss+d2*ss*ss+bb*pw(ss,3)
chk=(y0+ser)*(y0+ser)+(y0+ser)+Fe(Pp+ss)
print("local expansion of y+y0 at P correct through s^3:",all(chk.coeff_s(j).iszero() for j in range(4)))
loc=fP(ss,ser)
print("order >= 3 at P:",loc.coeff_s(0).iszero(),loc.coeff_s(1).iszero(),loc.coeff_s(2).iszero())
print("value at gP:",fP(one,G(Pp)).iszero()," value at hP:",fP(tt,H(Pp)).iszero())
print("(37) Z = alpha Y^2 + beta0 Y + gamma:",(Z+alpha*Y*Y+beta0*Y+gamma).iszero())
print("D A3 = Z(tG(p)+H(p)) + Y^2:",(DD*A3+Z*(tt*G(Pp)+H(Pp))+Y*Y).iszero())
Q=aa*pw(tt,5)+bb*pw(tt,3)+tt*tt*(zz+one)
print("(tG(p)+H(p))^2 = aD^2 p + Y + Q:",((tt*G(Pp)+H(Pp))*(tt*G(Pp)+H(Pp))+aa*DD*DD*Pp+Y+Q).iszero())
a4=aa*DD; a2=C((r*r*r*r*r*r+r*r+F_(ONE))*frpow(rinv,4)); a1=aa*DD*DD; Y0=w+tt*tt*beta
print("Y = a4 p^4 + a2 p^2 + a1 p + Y0:",(Y+a4*pw(Pp,4)+a2*Pp*Pp+a1*Pp+Y0).iszero())
ll=C(F_(l)); cc=C(F_(c)); kk_=C(F_(k))
def sec(Xv,Yv,k_): return (ll*Xv+cc)*Yv+cc*d1*Xv+(ll*d1+cc*d2)*Xv*Xv+k_*pw(Xv,3)
kf=(ll+cc)*(G(Pp)+d1)+cc*d2
print("value at gP with k=(l+c)(G+d1)+c d2 vanishes:",sec(one,G(Pp),kf).iszero())
print("(39) value at hP after k equals tYl+Zc:",(sec(tt,H(Pp),kf)+tt*Y*ll+Z*cc).iszero())
print("A3 = kf at (l,c)=(Z,tY):",(A3+(Z+Cc)*(G(Pp)+d1)+Cc*d2).iszero())
log("interpolation checks")
X=Xx+Pp
Qf=A1*X+A2*X*X+A3*pw(X,3)
norm=(Z*X+Cc)*(Z*X+Cc)*(Fe(Xx)+Fe(Pp))+(Z*X+Cc)*Qf+Qf*Qf
Rb=A3*A3+aa*(Pp+tt+one)*Z*Z
Rc=(bb+aa*((tt+one)*Pp+(tt+one)*(tt+one)+tt))*Z*Z+aa*Cc*Cc+(tt+one)*A3*A3
rhs=pw(X,3)*(X+one)*(X+tt)*(aa*Z*Z*X*X+Rb*X+Rc)
print("(38) norm identity:",(norm+rhs).iszero())
log("done")
