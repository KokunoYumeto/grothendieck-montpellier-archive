# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the uniform local contact on the supersingular slice: s(P)=s(Q)=0, ds(P), ds(Q), det S, Q_H(S) and the Hessian identity.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_uniform_contact.py    Needs: sympy
import sympy as sp
a,b,c,d,F,T,U,v=sp.symbols('a b c d F T U v')
gens=[b,d,v,a,c,F,T,U]
AS=v**2+v+U**3+U*(c**4+c)+F**2*(T+a**4+a)+F*T**2
rels=[b**2+b+a**3, d**2+d+c**3, AS]
def red(e):
    e=sp.expand(e)
    _,r=sp.reduced(e,rels,*gens,order='lex',modulus=2)
    return sp.Poly(r,*gens,modulus=2)
def zero(e): return red(e).is_zero
C=T+a; E0=U+c**2; D0=v+U*c+d**2+F*a**2; Bm=T*c**2+E0*a; A=T*d**2+D0*a+F*b
S=sp.Matrix([[A,Bm,C],[D0,E0,1],[F,0,0]])
def sval(S,B,D): return sum(S[i,j]*B[i]*D[j] for i in range(3) for j in range(3))
Bq=[1,a,b]; Dq=[1,c,d]
print("s(Q)=0:",zero(sval(S,Bq,Dq)))
dB=[0,1,a**2]; dD=[0,1,c**2]
print("ds(Q)=(v,0):",zero(sval(S,dB,Dq)-v), zero(sval(S,Bq,dD)))
print("s(P)=S_22=0:",S[2,2]==0,"; ds(P)=(S_12,S_21)=(1,0):",(S[1,2],S[2,1])==(1,0))
print("det S = FTU:", sp.Poly(sp.expand(S.det()-F*T*U),*gens,modulus=2).is_zero, "(as polynomials, no relations)")
QH=sum(S[i,j]**2*S[2-i,2-j] for i in range(3) for j in range(3))
print("Q_H(S)=D0^2+D0+E0^3+C^2F+F^2C (polynomial identity):", sp.Poly(sp.expand(QH-(D0**2+D0+E0**3+C**2*F+F**2*C)),*gens,modulus=2).is_zero)
# after the elliptic equations, Q_H equals the AS left side
_,r1=sp.reduced(sp.expand(QH-AS),[b**2+b+a**3,d**2+d+c**3],*gens,order='lex',modulus=2)
print("Q_H(S) = AS left side modulo the elliptic equations:", sp.Poly(r1,*gens,modulus=2).is_zero)
# M(s)
def ME(av):
    a0,a1,a2=av
    return sp.Matrix([[a1,a0,0],[a2,0,a0],[0,a2,a1]])
def Mof(S):
    M=sp.zeros(9,9)
    for i in range(3):
        for j in range(3):
            if S[i,j]==0: continue
            ei=[1 if k==i else 0 for k in range(3)]; ej=[1 if k==j else 0 for k in range(3)]
            M+=S[i,j]*sp.kronecker_product(ME(ei),ME(ej))
    return M
J=sp.Matrix([[0,0,1],[0,1,0],[1,0,0]])
R=J*S.applyfunc(lambda e:e**2)*J
N=S*R.T*S
vecN=sp.Matrix([N[i,j] for i in range(3) for j in range(3)])
s2=sp.Matrix([S[i,j]**2 for i in range(3) for j in range(3)])
M=Mof(S)
res=M*vecN-S.det()*s2
print("M(s) vec(S R^t S) = det(S) s^[2] on the slice:", all(zero(e) for e in res))
print("u(P): (SR^tS)_22 = F:", zero(N[2,2]-F))
uQ=sval(N,Bq,Dq)
print("u(Q) = T v (v^2+F^2(a^4+a)):", zero(uQ - T*v*(v**2+F**2*(a**4+a))))
# universal identities for a generic 3x3 S
Sg=sp.Matrix(3,3,sp.symbols('s0:9'))
sv=list(Sg)
Mg=Mof(Sg)
Hess=sp.Matrix(9,9,lambda p,q: sp.diff(Sg.det(),sv[p],sv[q]))
JJ=sp.kronecker_product(J,J)
print("(J(x)J) M(s) = Hessian of det S (mod 2):", all(sp.Poly(sp.expand(e),*sv,modulus=2).is_zero for e in (JJ*Mg-Hess)))
Rg=J*Sg.applyfunc(lambda e:e**2)*J; Ng=Sg*Rg.T*Sg
vg=sp.Matrix([Ng[i,j] for i in range(3) for j in range(3)])
s2g=sp.Matrix([e**2 for e in sv])
QHg=sp.Poly(sum(Sg[i,j]**2*Sg[2-i,2-j] for i in range(3) for j in range(3)),*sv,modulus=2)
resg=Mg*vg-Sg.det()*s2g
ok=True
for e in resg:
    q,r=sp.div(sp.Poly(sp.expand(e),*sv,modulus=2),QHg)
    if not r.is_zero: ok=False
print("universal: every coefficient of M(s)vec(SR^tS)-det(S)s^[2] divisible by Q_H(S):",ok)
