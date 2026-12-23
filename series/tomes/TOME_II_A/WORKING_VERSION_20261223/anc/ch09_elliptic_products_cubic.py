# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: prop-p3b-product-cubic.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_elliptic_products_cubic.py    Needs: sympy
# Products of elliptic curves, Prop. prop-p3b-product-cubic: fresh recomputation.
import sympy as sp
q=sp.Symbol('q')   # q = sqrt(c)
c=q**2
# factor pairings in basis (1,x,y): entries are vectors over (1,x,y) with coefficients
def vec(**kw):
    v=[0,0,0]
    for k,val in kw.items(): v['oxy'.index(k)]=val
    return v
# beta_o: [[1,0,x],[0,x,y+q],[x,y+q,y]] ; beta_s: [[0,1,x],[1,0,y],[x,y,0]]
bo=[[vec(o=1),vec(),vec(x=1)],[vec(),vec(x=1),vec(y=1,o=q)],[vec(x=1),vec(y=1,o=q),vec(y=1)]]
bs=[[vec(),vec(o=1),vec(x=1)],[vec(o=1),vec(),vec(y=1)],[vec(x=1),vec(y=1),vec()]]
def red(e): return sp.Poly(sp.expand(e),q,modulus=2).as_expr() if e!=0 else 0
def T_matrix(b1,b2,s):
    # s: dict index->coeff ; T column j = sum_k s_k * beta(e_k,e_j) (Cartier is 1/2-linear: coefficient enters as sqrt;
    # here all s coefficients are 1)
    T=sp.zeros(9,9)
    for j in range(9):
        i1,j1=divmod(j,3)
        for k,co in s.items():
            i2,j2=divmod(k,3)
            v1=b1[i2][i1]; v2=b2[j2][j1]
            for a in range(3):
                for b in range(3):
                    T[3*a+b,j]+=co*v1[a]*v2[b]
    return T.applyfunc(red)
s={6:1,4:1,2:1}   # y + x z + w
res={}
for name,b1 in (('ss',bs),('os',bo)):
    T=T_matrix(b1,bs,s)
    M=(T.applyfunc(lambda e: red(e**2))).T
    M2=(M*M.applyfunc(lambda e: red(e**2))).applyfunc(red)
    res[name]=(T,M,M2)
    # ranks over GF(2)(q): use random-free exact rank via sympy over GF(2) polynomial ring fraction field
    K=sp.GF(2).frac_field(q) if False else None
T,M,M2=res['ss']
Mss=M2.applyfunc(lambda e:int(e)%2)
minor=Mss[[r for r in range(9) if r!=2],[cc for cc in range(9) if cc!=2]]
pos=[ [cc for cc in range(8) if minor[r,cc]%2][0]+1 for r in range(8)]
print("ss: M^2 minor (drop row/col 2) is permutation:", all(sum(int(minor[r,cc])%2 for cc in range(8))==1 for r in range(8)), "positions",pos)
from sympy.polys.matrices import DomainMatrix
R=sp.GF(2)[q]
def rank(Mx):
    return DomainMatrix.from_list_sympy(Mx.rows,Mx.cols,Mx.tolist()).convert_to(R.get_field()).rank()
print("ss ranks: M",rank(M),"M M^[2]",rank(M2))
T,M,M2=res['os']
minor=M2[[r for r in range(9) if r!=2],[cc for cc in range(9) if cc!=0]]
printed=sp.Matrix([[0,1,1,0,0,0,0,0],[0,0,1,1,0,0,0,0],[0,0,1,0,0,0,0,0],[c,0,0,1,0,1,0,0],[c**2,c,c,0,0,1,1,0],[c,0,0,1,0,0,0,0],[c**2,0,0,1,1,1,1,0],[0,c**2,0,c,1,1,1,1]])
print("os minor equals printed:", (minor-printed).applyfunc(red)==sp.zeros(8,8))
d=DomainMatrix.from_list_sympy(8,8,minor.tolist()).convert_to(R).det()
print("os minor det:",R.to_sympy(d))
print("os ranks: M",rank(M),"M M^[2]",rank(M2))
# quotient operator table: columns j in [0,1,3,4,5,6,7,8], reduce e2 -> e4+e6
order=[0,1,3,4,5,6,7,8]
for name in ('ss','os'):
    T=res[name][0]
    rows=[]
    for j in order:
        col=list(T[:,j])
        col[4]=red(col[4]+col[2]); col[6]=red(col[6]+col[2]); col[2]=0
        rows.append(' + '.join(f"{'' if col[i]==1 else str(col[i])+' '}e{i}" for i in range(9) if col[i]!=0))
    print(name, rows)
    Qm=sp.zeros(8,8)
    for a,j in enumerate(order):
        col=list(T[:,j]); col[4]+=col[2]; col[6]+=col[2]
        for b,i in enumerate(order): Qm[b,a]=red(col[i])
    print(name,"quotient det:",R.to_sympy(DomainMatrix.from_list_sympy(8,8,Qm.tolist()).convert_to(R).det()))
