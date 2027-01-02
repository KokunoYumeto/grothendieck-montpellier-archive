# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: the two finite certificates of the products of elliptic curves (supersingular (6,3) and the ordinary case).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_elliptic_products_certificates.py    Needs: sympy
# Section app-p3b-product-cert: the two finite certificates, recomputed.
import sympy as sp
from sympy.polys.matrices import DomainMatrix
# (a) supersingular (6,3): C from the eighteen printed columns
cols=[4106,12,16432,4177,40,16660,32848,96,131456,33416,320,133280,12424,49472,82080,65664,164608,66560]
C=[[ (cols[j]>>i)&1 for j in range(18)] for i in range(18)]
C2=[[sum(C[i][k]&C[k][j] for k in range(18))%2 for j in range(18)] for i in range(18)]
I=(0,1,2,3,4,5,6,7,8,9,10,11,12,14,15,16); J=(0,1,2,3,4,5,6,7,8,9,10,11,12,14,15,17)
Mn=[[C2[i][j] for j in J] for i in I]
d=DomainMatrix([[sp.GF(2)(x) for x in r] for r in Mn],(16,16),sp.GF(2)).det()
print("ss minor det:",d)
# elimination certificate with the printed swaps
swaps=[0,2,3,3,4,7,6,7,10,9,12,11,12,13,14,15]
A=[r[:] for r in Mn]; ok=True
for j in range(16):
    A[j],A[swaps[j]]=A[swaps[j]],A[j]
    if A[j][j]!=1: ok=False
    for r in range(j+1,16):
        if A[r][j]: A[r]=[(a^b) for a,b in zip(A[r],A[j])]
print("ss elimination certificate with printed swaps, all pivots one:",ok)
# (b) mixed witness on E_c x E_s
import sympy as sp
from sympy.polys.matrices import DomainMatrix
q,x,y=sp.symbols('q x y'); c=q**2; u=y+q
def std(e):
    # standard form: y-degree <= 1 modulo y^2 = x y + x^3 + c, coefficients reduced mod 2
    e=sp.Poly(sp.expand(e),y)
    while e.degree()>=2:
        deg=e.degree(); lc=e.LC()
        e=sp.Poly(sp.expand(e.as_expr()-lc*y**deg+lc*y**(deg-2)*(x*y+x**3+c)),y)
    P=sp.Poly(e.as_expr(),x,y,q,modulus=2)
    return P
basis1=[(0,0),(1,0),(0,1),(2,0),(1,1),(3,0)]   # 1,x,y,x^2,xy,x^3
mon=lambda ij: x**ij[0]*y**ij[1]
A=[sp.Integer(1),sp.Integer(0),x,x,u,sp.Integer(0)]
xB=[sp.Integer(0),x,u,sp.Integer(0),x**2,x**2]   # x*B_i
# verify decompositions: x*e_i = x*A_i^2 + (xB_i)^2
for k,(a,xb) in enumerate(zip(A,xB)):
    assert std(x*mon(basis1[k]) - x*a**2 - xb**2).is_zero, k
def coords_div_x(P):
    # P = x * f with f in span(basis1); return coordinates of f
    v=[sp.Integer(0)]*6
    for (i,j,k),co in ([] if P.is_zero else P.terms()):
        mono=(i-1,j)
        assert mono in basis1, (i,j)
        v[basis1.index(mono)]+=co*q**k
    return [sp.Poly(t,q,modulus=2).as_expr() if t!=0 else 0 for t in v]
beta=[[coords_div_x(std(x*A[i]*A[j]+xB[i]*xB[j])) for j in range(6)] for i in range(6)]
printed6=[[1,0,x,x,u,0],[0,x,u,0,x**2,x**2],[x,u,y,x**2,0,x*u],[x,0,x**2,x**2,x*u,0],[u,x**2,0,x*u,x*y,x**3],[0,x**2,x*u,0,x**3,x**3]]
pc=[[coords_div_x(std(x*sp.sympify(printed6[i][j]))) for j in range(6)] for i in range(6)]
print("beta6 equals printed:", beta==pc)
# second factor beta_s on (1,z,w): gamma[u][v] = coords over (1,z,w)
gam=[[[0,0,0],[1,0,0],[0,1,0]],[[1,0,0],[0,0,0],[0,0,1]],[[0,1,0],[0,0,1],[0,0,0]]]
S=[0,1,3,4,5,13,16,17]
s=[1 if l in S else 0 for l in range(18)]
T=sp.zeros(18,18)
for r in range(6):
  for t in range(3):
    for j in range(6):
      for v in range(3):
        tot=0
        for i in range(6):
          for uu in range(3):
            if s[3*i+uu]: tot+=beta[i][j][r]*gam[uu][v][t]
        T[3*r+t,3*j+v]=sp.Poly(sp.expand(tot),q,modulus=2).as_expr() if tot!=0 else 0
sq=lambda e: sp.Poly(sp.expand(e**2),q,modulus=2).as_expr() if e!=0 else 0
M=T.applyfunc(sq).T
S2=(M*M.applyfunc(sq)).applyfunc(lambda e: sp.Poly(sp.expand(e),q,modulus=2).as_expr() if e!=0 else 0)
I=(0,7,2,3,8,5,6,9,11,1,10,14,13,15,4,12); J=(0,1,2,3,4,5,6,7,9,10,11,12,13,14,15,16)
B=S2.extract(list(I),list(J))
R=sp.GF(2)[q]
d=DomainMatrix.from_list_sympy(16,16,B.tolist()).convert_to(R).det()
print("mixed minor det:",R.to_sympy(d), " (c^5 = q^10)")
# pivots of elimination without row exchanges over GF(2)(q)
K=R.get_field()
Dm=DomainMatrix.from_list_sympy(16,16,B.tolist()).convert_to(K).to_dense().rep.to_ddm()
Mx=[[K.convert(e) for e in row] for row in Dm]
piv=[]
for j in range(16):
    p=Mx[j][j]; piv.append(p)
    assert p!=K.zero, ("zero pivot",j)
    for r in range(j+1,16):
        if Mx[r][j]!=K.zero:
            f=Mx[r][j]/p
            Mx[r]=[a-f*b for a,b in zip(Mx[r],Mx[j])]
cc=sp.Symbol('c')
A0=1+cc+cc**3; B0=1+cc**2+cc**4+cc**5+cc**6; E0=1+cc+cc**2; D0=E0**2
printed=[A0,cc/A0,cc*B0,1,cc**4/B0,1,D0/cc**2,1/(cc*D0),cc,E0/cc,cc**3/E0,1/cc,cc**2,1/cc,1/cc,1]
okp=True
for k,(p,pp) in enumerate(zip(piv,printed)):
    pe=sp.together(K.to_sympy(p)); ppe=sp.together(pp.subs(cc,q**2) if hasattr(pp,'subs') else sp.Integer(pp))
    diff=sp.together(pe-ppe); num,den=sp.fraction(diff)
    if not (num==0 or sp.Poly(sp.expand(num),q,modulus=2).is_zero): okp=False; print("pivot",k,pe,ppe)
print("pivots equal printed:",okp)
# ranks of M and S2
Kr=lambda Mt: DomainMatrix.from_list_sympy(18,18,Mt.tolist()).convert_to(K).rank()
print("ranks: M",Kr(M),"S",Kr(S2))
