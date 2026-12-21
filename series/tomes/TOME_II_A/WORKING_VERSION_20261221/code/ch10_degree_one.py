# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: degree one: the A3 alternating theta tensor and the mixed elliptic product.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_degree_one.py    Needs: sympy
# Chapter 10, degree one: the A3 alternating theta tensor and the mixed elliptic product (explicit algebra).
import sympy as sp, itertools
from sympy.polys.matrices import DomainMatrix
def P2(e,gens): return sp.Poly(sp.expand(e),*gens,modulus=2)
def pf(A,rows):
    if not rows: return sp.Integer(1)
    r0=rows[0]; tot=0
    for k in rows[1:]:
        if A[r0,k]!=0: tot+=A[r0,k]*pf(A,[r for r in rows if r not in (r0,k)])
    return sp.expand(tot)
# ---------- 1. A3 tensor on F_3^2
I=[(x,y) for x in range(3) for y in range(3)]
idx={a:i for i,a in enumerate(I)}
dirs={'0':(1,0),'1':(1,1),'2':(1,2),'inf':(0,1)}
al={k:sp.Symbol('al_'+k) for k in dirs}
s=sp.symbols('s0:9')
def lines_of(d):
    out=set()
    for a in I:
        out.add(frozenset(((a[0]+t*d[0])%3,(a[1]+t*d[1])%3) for t in range(3)))
    return out
Tval={}
for k,d in dirs.items():
    for ln in lines_of(d): Tval[ln]=al[k]
def T(a,b,c):
    if len({a,b,c})<3: return 0
    return Tval.get(frozenset((a,b,c)),0)
M=sp.zeros(9,9)
for a in I:
    for b in I:
        M[idx[a],idx[b]]=sum(s[idx[c]]*T(c,b,a) for c in I)
gens=list(s)+list(al.values())
assert all(P2(e,gens).is_zero for e in M*sp.Matrix(s))
Pstar=sum(x**3 for x in s)
Pi={k:sum(sp.Mul(*[s[idx[p]] for p in ln]) for ln in lines_of(d)) for k,d in dirs.items()}
q=sp.Mul(*al.values())*Pstar+sum(al[i]*sum(al[j]**3 for j in dirs if j!=i)*Pi[i] for i in dirs)
ok=True
for a in range(9):
    rows=[r for r in range(9) if r!=a]
    v=pf(M,rows)
    ok&=(P2(v,gens)-P2(q*s[a],gens)).is_zero
print("A3: every principal 8x8 Pfaffian equals q_alpha s_a:",ok)
x0,x1,x2=sp.symbols('x0 x1 x2'); a0,a1,a2=sp.symbols('a0 a1 a2')
B=sp.Matrix([[a0*x0,a1*x2,a2*x1],[a2*x2,a0*x1,a1*x0],[a1*x1,a2*x0,a0*x2]])
print("A3: det B six-term formula:",(P2(B.det(),[x0,x1,x2,a0,a1,a2])-P2(a0*a1*a2*(x0**3+x1**3+x2**3)+(a0**3+a1**3+a2**3)*x0*x1*x2,[x0,x1,x2,a0,a1,a2])).is_zero)
# relative determinant on s_0=1: entries M_ij + s_j^2 M_i0 (1<=i,j<=8), M symmetric here? check
sym=all(P2(M[i,j]-M[j,i],gens).is_zero for i in range(9) for j in range(9))
print("A3: contraction matrix symmetric (alternating):",sym, all(M[i,i]==0 for i in range(9)))
sub={s[0]:1}
Nm=sp.Matrix(8,8,lambda i,j: M[i+1,j+1].subs(sub)+s[j+1]**2*M[i+1,0].subs(sub))
R=sp.GF(2)[list(s[1:])+list(al.values())]
dN=R.to_sympy(DomainMatrix.from_list_sympy(8,8,Nm.tolist()).convert_to(R).det())
print("A3: h_rel = q^2 sum s^3 on s_0=1:",(P2(dN,gens)-P2((q**2*Pstar).subs(sub),gens)).is_zero)
# ---------- 2. mixed elliptic product
a=sp.Symbol('a'); u0,u1,u2=sp.symbols('u0 u1 u2')
Mo=lambda u: sp.Matrix([[u[0],a*u[2],a*u[1]],[u[2],u[1],u[0]],[0,u[2],u[1]+u[2]]])
M0=lambda u: sp.Matrix([[u[1],u[0],0],[u[2],0,u[0]],[0,u[2],u[1]]])
Ro=sp.Matrix([[1,0,a],[0,0,a],[0,a,a]]); J=sp.Matrix(3,3,lambda i,j: 1 if i==2-j else 0)
Rm=sp.kronecker_product(Ro,J)
g2=[u0,u1,u2,a]
print("mixed: R_o M_o(u) as printed:",all(P2(x-y,g2).is_zero for x,y in zip(Ro*Mo((u0,u1,u2)),sp.Matrix([[u0,0,a*u2],[0,a*u2,a*(u1+u2)],[a*u2,a*(u1+u2),a*(u0+u1+u2)]]))))
print("mixed: det B(u) formula:",(P2((Ro*Mo((u0,u1,u2))).det(),g2)-P2(a**2*(u0**2*u2+u0*u1*u2+u0*u1**2+a*u2**3),g2)).is_zero)
S=sp.symbols('t0:9')   # s_ij lexicographic
Mfull=sp.zeros(9,9)
e3=[sp.Matrix([1,0,0]),sp.Matrix([0,1,0]),sp.Matrix([0,0,1])]
def coef(fun,i): return fun(tuple(e3[i]))
for i in range(3):
    for j in range(3):
        Mfull+=S[3*i+j]*sp.kronecker_product(coef(Mo,i),coef(M0,j))
g3=list(S)+[a]
print("mixed: M(s)s=0:",all(P2(x,g3).is_zero for x in Mfull*sp.Matrix(S)))
A=Rm*Mfull
print("mixed: A(s) alternating:",all(P2(A[i,j]-A[j,i],g3).is_zero for i in range(9) for j in range(9)) and all(P2(A[i,i],g3).is_zero for i in range(9)))
Dm=sp.Matrix(3,3,lambda i,j:S[3*i+j]).det()
okp=all((P2(pf(A,[r for r in range(9) if r!=k]),g3)-P2(a**3*Dm*S[k],g3)).is_zero for k in range(9))
print("mixed: Pf_8(A(s)) = a^3 D(s) s:",okp,"; det R =",sp.factor(Rm.det()) )
Qs=(sp.Matrix(S).T*Rm*sp.Matrix([x**2 for x in S]))[0]
sub={S[0]:1}
N=sp.Matrix(8,8,lambda i,j: Mfull[j+1,i+1].subs(sub)+S[j+1]**2*Mfull[0,i+1].subs(sub))
Rg=sp.GF(2)[list(S[1:])+[a]]
dN=Rg.to_sympy(DomainMatrix.from_list_sympy(8,8,N.tolist()).convert_to(Rg).det())
tgt=(Dm**2*Qs).subs(sub)
print("mixed: chart determinant equals D^2 Q on s_00=1 (mod 2):",(P2(dN,g3)-P2(tgt,g3)).is_zero)
# explicit u
z=sp.Symbol('z')
sv=[z**3/a,z,0,0,1,0,0,0,1]
subs_s={S[k]:sv[k] for k in range(9)}
Ms=Mfull.subs(subs_s)
uv=sp.Matrix([0,z**3/a,a/z,0,(a+z**3)/z**3,(a**2+z**5)/(a*z**2),0,0,a/z**3])
lhs=(Ms*uv-sp.Matrix([x**2 for x in sv])).applyfunc(sp.cancel)
def zero2(e):
    n,d=sp.fraction(sp.cancel(e)); return sp.Poly(sp.expand(n),z,a,modulus=2).is_zero if n!=0 else True
print("mixed: D(s)=z^3/a:",sp.simplify(Dm.subs(subs_s)-z**3/a)==0, "; Q(s)=0:",zero2(Qs.subs(subs_s)))
print("mixed: M(s)u = s^[2]:",all(zero2(e) for e in lhs))
pair=(sp.Matrix(sv).T*Rm*uv.applyfunc(lambda e:e**2))[0]
print("mixed: s^t R u^[2] =",(lambda e: zero2(e-(a**4+a**3*z**4+z**10)/(a**2*z**3)))(pair))
# B(u_1), B(u_2), C e_0
Rot=Ro.T
u_1=Rot.inv()*sp.Matrix([1,0,0]); u_2=Rot.inv()*sp.Matrix([0,1,0])
red=lambda Mx: Mx.applyfunc(lambda e: sp.Poly(sp.expand(sp.cancel(e)*a**2),a,modulus=2).as_expr()/a**2)
print("u_1, u_2 =",list(red(u_1)),list(red(u_2)))
B1=red(Ro*Mo(tuple(u_1))); B2=red(Ro*Mo(tuple(u_2)))
print("B(u_1) =",B1.tolist(),"; B(u_2) = J:",B2==J)
print("C e_0 =",list(red(B2*B1.inv()*sp.Matrix([1,0,0]))))
