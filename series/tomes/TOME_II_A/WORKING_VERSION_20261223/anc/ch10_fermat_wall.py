# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the Fermat wall lemma: the pencil computation for c_0 != 0 and the F_8 point for the all-ones normal form.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_fermat_wall.py    Needs: sympy
# Fermat wall lemma: the pencil computation for c_0 != 0 and the F_8 point for the all-ones normal form.
import sympy as sp
from sympy.polys.matrices import DomainMatrix
def pf(A,rows):
    if not rows: return sp.Integer(1)
    r0=rows[0]; tot=0
    for k in rows[1:]:
        if A[r0,k]!=0: tot+=A[r0,k]*pf(A,[r for r in rows if r not in (r0,k)])
    return sp.expand(tot)
I=[(x,y) for x in range(3) for y in range(3)]; idx={a:i for i,a in enumerate(I)}
al=sp.symbols('al0:4'); z=sp.Symbol('z')
dirs=[(0,1),(1,0),(1,1),(1,2)]   # vertical, slope 0, slope 1, slope 2
def lines_of(d): return {frozenset(((a[0]+t*d[0])%3,(a[1]+t*d[1])%3) for t in range(3)) for a in I}
Tval={}
for k,d in enumerate(dirs):
    for ln in lines_of(d): Tval[ln]=al[k]
def Tf(a,b,c): return 0 if len({a,b,c})<3 else Tval.get(frozenset((a,b,c)),0)
def Mof(s): return sp.Matrix(9,9,lambda i,j: sum(s[idx[c]]*Tf(c,I[j],I[i]) for c in I))
s=[1,1,z,z,0,0,0,0,0]
M=Mof(s)
g=list(al)+[z]; P2=lambda e: sp.Poly(sp.expand(e),*g,modulus=2)
c0=al[0]*(al[1]**3+al[2]**3+al[3]**3)
B=M[1:,1:]
q=pf(B,list(range(8)))
print("q = c_0 z:",(P2(q)-P2(c0*z)).is_zero)
P6=lambda dl: pf(M,[r for r in range(9) if r not in dl])
print("P6(0,1,2) as printed:",(P2(P6((0,1,2)))-P2((al[1]**3+al[2]**3+al[3]**3)*z+al[1]*al[2]*al[3]*z**3)).is_zero)
print("P6(0,1,3) as printed:",(P2(P6((0,1,3)))-P2(al[2]**3*z+al[1]*al[2]*al[3]*z**3)).is_zero)
print("sum = (al1^3+al3^3) z:",(P2(P6((0,1,2))+P6((0,1,3)))-P2((al[1]**3+al[3]**3)*z)).is_zero)
# solve B u' = s'^[2] via adjugate over GF(2)[al,z]
R=sp.GF(2)[g]
Bd=DomainMatrix.from_list_sympy(8,8,B.tolist()).convert_to(R)
detB=R.to_sympy(Bd.det())
adj=sp.Matrix(8,8,lambda i,j: 0)
Bs=B
for i in range(8):
    for j in range(8):
        Mm=Bs.copy(); Mm.row_del(j); Mm.col_del(i)
        adj[i,j]=R.to_sympy(DomainMatrix.from_list_sympy(7,7,Mm.tolist()).convert_to(R).det())
rhs=sp.Matrix([x**2 for x in s[1:]])
num_u=(adj*rhs).applyfunc(sp.expand)   # u' = num_u / detB
N=sum(s[i+1]*num_u[i]**2 for i in range(8))  # s^t u^[2] = N / detB^2
target_num=(z**4+z)*(al[1]**3+al[3]**3)**2*c0**2*z**4   # (z^4+z)((al1^3+al3^3)/c0)^2 * detB^2 with detB=(c0 z)^2
print("det B = q^2:",(P2(detB)-P2(q**2)).is_zero)
print("s^t u^[2] = (z^4+z)((al1^3+al3^3) z/(c0 z))^2:",(P2(N)-P2(target_num)).is_zero)
# ---------- F_8 point, all coefficients one
def f8mul(x,y):
    r=0
    while y:
        if y&1: r^=x
        y>>=1; x<<=1
        if x&8: x^=0b1011
    return r
sF=[0,5,3,3,6,0,4,7,5]; uF=[3,3,3,1,5,7,6,0,0]
def third(a,b): return ((-a[0]-b[0])%3,(-a[1]-b[1])%3)
def Mrow(s,i):
    return [0 if i==j else s[idx[third(I[i],I[j])]] for j in range(9)]
Qv=0
for x in sF: Qv^=f8mul(x,f8mul(x,x))
Mu=[]
for i in range(9):
    acc=0
    for j,mij in enumerate(Mrow(sF,i)): acc^=f8mul(mij,uF[j])
    Mu.append(acc)
s2=[f8mul(x,x) for x in sF]
# q(s) for all alpha=1: q = 1*P_* + sum_i 1*(1+1+1) P_i = P_* + sum_i P_i
Pst=Qv
Psum=0
for d in dirs:
    for ln in lines_of(d):
        p=1
        for pt in ln: p=f8mul(p,sF[idx[pt]])
        Psum^=p
qv=Pst^Psum
pair=0
for x,y in zip(sF,uF): pair^=f8mul(x,f8mul(y,y))
print("F_8 point: Q(s) =",Qv,"; q(s) =",qv,"; Mu = s^[2]:",Mu==s2,"; s^t u^[2] =",pair)
