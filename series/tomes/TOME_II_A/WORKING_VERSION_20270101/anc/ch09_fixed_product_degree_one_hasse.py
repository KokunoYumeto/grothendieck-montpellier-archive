# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: the degree-one fixed-product Cartier matrix and the Hasse divisor h=D^2Q.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_fixed_product_degree_one_hasse.py    Needs: sympy
# Degree-one fixed-product Cartier matrix and Hasse divisor h = D^2 Q (Ch. 9, Tome II.A); fresh code.
import sympy as sp, time
from sympy.polys.matrices import DomainMatrix
S=sp.symbols('s0:9')
c={(0,1,0),(1,0,0),(0,2,1),(2,0,1),(1,2,2),(2,1,2)}   # (i,j,r): T(u_i u_j) has u_r
def C(i,j,r): return 1 if (i,j,r) in c else 0
def Mmat(s):
    M=sp.zeros(9,9)
    for r in range(3):
        for t in range(3):
            for j in range(3):
                for l in range(3):
                    M[3*r+t,3*j+l]=sum(s[3*i+k]*C(i,j,r)*C(k,l,t) for i in range(3) for k in range(3))
    return M
M=Mmat(S)
# M(s)s = 0 over GF(2)
assert all(sp.Poly(e,*S,modulus=2).is_zero for e in M*sp.Matrix(S))
# chart s0=1: frames g_i=e_i+s_i^2 e_0 (source), f_i=e_i+s_i e_0 (target), i=1..8
s=[1]+list(S[1:])
Ms=M.subs(S[0],1)
G=sp.zeros(9,8)
for i in range(1,9): G[i,i-1]=1; G[0,i-1]=s[i]**2
Phi=(Ms.T*G)[1:,:]
# consistency: target component 0 equals sum s_i * component i
V=Ms.T*G
for col in range(8):
    assert sp.Poly(V[0,col]-sum(s[i]*V[i,col] for i in range(1,9)),*S[1:],modulus=2).is_zero
R=sp.GF(2)[S[1:]]
t0=time.time()
dM=DomainMatrix.from_list_sympy(8,8,Phi.tolist()).convert_to(R)
det=dM.det()
print("det computed in %.1fs"%(time.time()-t0))
Smat=sp.Matrix(3,3,s)
D=Smat.det()
J=[8,7,6,5,4,3,2,1,0]   # (i,j)->(2-i,2-j) on row-ordered index 3i+j
Q=sum(s[k]**2*s[J[k]] for k in range(9))
h=R.from_sympy(sp.expand(D**2*Q))
print("det Phi == D^2 Q :", det==h)
print("det Phi == 0 ?", det==R.zero)
