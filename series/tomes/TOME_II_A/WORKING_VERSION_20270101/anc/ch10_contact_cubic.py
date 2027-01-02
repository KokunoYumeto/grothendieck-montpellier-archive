# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the contact cubic: A_q and det A_q=1, the plane-cubic determinant (kappa+r^2)(kappa^2+r) and the limit plane cubic.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_contact_cubic.py    Needs: sympy
import sympy as sp
F,T,U,v,h,A,B,r,m,kap,Zj=sp.symbols('F T U v h A B r m kappa Z_j')
q=h*v**2+h**2*v+U**3+h**2*U*B+F**2*T+h*F**2*A+F*T**2
V=[F,T,U,v,h]
def mod2(e,gens):
    P=sp.Poly(sp.expand(e),*gens)
    return sp.Add(*[ (c%2)*sp.Mul(*[g**k for g,k in zip(gens,mon)]) for mon,c in P.terms()])
def frob_matrix(poly,vars_):
    P=sp.Poly(sp.expand(poly),*vars_)   # coefficients are polynomials in the parameters
    n=len(vars_); M=sp.zeros(n,n); rest=[]
    for mon,cf in P.terms():
        idx=[i for i,e in enumerate(mon) if e]
        if len(idx)==1 and mon[idx[0]]==3: M[idx[0],idx[0]]+=cf
        elif len(idx)==2 and sorted([mon[idx[0]],mon[idx[1]]])==[1,2]:
            i,j=idx
            if mon[i]==2: M[i,j]+=cf
            else: M[j,i]+=cf
        else: rest.append((mon,cf))
    return M,rest
params=[A,B,r,m,kap,Zj]
Aq,rest=frob_matrix(q,V)
print("A_q =",Aq.tolist()," other terms:",rest)
print("det A_q mod 2:",mod2(Aq.det(),params))
qp=q.subs({F:kap*h, v:r*T+m*h+Zj*U})
M,rest=frob_matrix(qp,[T,U,h])
rest=[(mo,mod2(c,params)) for mo,c in rest]; rest=[x for x in rest if x[1]!=0]
print("plane matrix (T,U,h):",[[mod2(e,params) for e in row] for row in M.tolist()]," other terms mod 2:",rest)
d=mod2(M.det(),params); print("det mod 2:",d,"  equals (kappa+r^2)(kappa^2+r) mod 2:", mod2(d-(kap+r**2)*(kap**2+r),params)==0)
M2,rest2=frob_matrix(q.subs({h:0,v:0}),[F,T,U]); print("h=v=0 plane matrix:",M2.tolist(),"det",M2.det()%2, rest2)
print("exceptional kernel restriction mod 2:",mod2(q.subs({A:0,B:0,F:kap*h,T:kap*h,v:h}),[U,h,kap]))
