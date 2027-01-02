# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: prop-p3a-primitive-matrix, thm-p3a-primitive-three and the finite checks of the primitive-systems part.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_primitive_systems.py    Needs: sympy
# Fresh check of the finite algebra in the primitive-systems part of Ch. 9 (Tome II.A).
import itertools, math
import sympy as sp
t,u,a,b,x,y=sp.symbols('t u a b x y')
def red(e): return sp.Poly(sp.expand(e),t,u,a,b,x,y,modulus=2)
# 1. Cartier matrix M_s for s=(1,t,u) with beta(e_i,e_j)=e_k, {i,j,k}={0,1,2}
def beta_matrix(s):
    M=sp.zeros(3,3)
    for i in range(3):
        for j in range(3):
            if i!=j:
                k=3-i-j
                M[k,j]+=s[i]
    return M
M=beta_matrix([1,t,u])
assert M==sp.Matrix([[0,u,t],[u,0,1],[t,1,0]])
src=sp.Matrix([t**2*a+u**2*b,a,b]); img=M.T*src
# target frame (t a' + u b', a', b')
ap,bp=img[1],img[2]
assert red(img[0]-(t*ap+u*bp)).is_zero
Phi=sp.Matrix([[sp.Poly(ap,a,b).coeff_monomial(a),sp.Poly(ap,a,b).coeff_monomial(b)],
               [sp.Poly(bp,a,b).coeff_monomial(a),sp.Poly(bp,a,b).coeff_monomial(b)]])
assert all(red(Phi[i,j]-e).is_zero for (i,j),e in zip([(0,0),(0,1),(1,0),(1,1)],[u*t**2,1+u**3,1+t**3,t*u**2]))
assert red(Phi.det()-(1+t**3+u**3)).is_zero
# on the cubic u^3 = 1+t^3: rank one factorization and the second-iterate scalar u t^4 + t u^4
onc=lambda e: sp.rem(sp.expand(e),u**3+1+t**3,u)
F=sp.Matrix([[t**2],[u**2]])*sp.Matrix([[u,t]])
assert all(sp.Poly(onc(Phi[i,j]-F[i,j]),t,u,modulus=2).is_zero for i in range(2) for j in range(2))
assert sp.Poly(onc(u*t**4+t*u**4-u*t),t,u,modulus=2).is_zero
# 2. Lang restrictions
P0=Phi.subs(u,0); assert P0==sp.Matrix([[0,1],[1+t**3,0]])
P1=Phi.subs(u,t); assert red(P1.det()-1).is_zero and red(P1[0,0]-t**3).is_zero and red(P1[0,1]-(1+t**3)).is_zero
v=sp.Matrix([1,1]); assert all(red(e).is_zero for e in (P1*v-v))
X=sp.Matrix([x,x+1]); eq=(P1*sp.Matrix([x**2,(x+1)**2])-X)[0]
assert red(eq-(x**2+x+1+t**3)).is_zero
print("Euler matrix, determinant, wall factorization, second iterate, both Lang restrictions: ok")
# 3. polarization matrix [[m+1,1],[1,2]]
for m in range(1,200):
    Mm=sp.Matrix([[m+1,1],[1,2]]); assert Mm.det()==2*m+1 and math.gcd(m+1,1,2)==1
# intersection numbers L_m^2 = 2(m+m+1)
for m in range(1,50): assert 2*(m*1+m*1+1*1)==2*(2*m+1)
print("polarization matrices m<200: det 2m+1, Smith factors 1,2m+1: ok")
# 4. orbits of S_n on nonzero vectors of F_2^n/F_2*1
def orbit_sizes(n):
    full=(1<<n)-1; seen=set(); sizes=[]
    for v in range(1,full):
        c=min(v,full^v)
        if c in seen: continue
        orb=set([c]); stack=[c]
        while stack:
            w=stack.pop()
            for i in range(n-1):
                for g in ( (lambda z: z^(((z>>i)&1^(z>>(i+1))&1)*(3<<i))), ):
                    z=g(w); z=min(z,full^z)
                    if z not in orb: orb.add(z); stack.append(z)
            # n-cycle
            z=((w<<1)|(w>>(n-1)))&full; z=min(z,full^z)
            if z not in orb: orb.add(z); stack.append(z)
        seen|=orb; sizes.append(len(orb))
    return sorted(sizes)
for n in [3,5,7,9,11,13,17]:
    s=orbit_sizes(n); expect=sorted(math.comb(n,j) for j in range(1,(n-1)//2+1))
    assert s==expect, (n,s,expect)
    print(n, s, "sum", sum(s), "=", 2**(n-1)-1)
# 5. S_5 image in GL_4(F_2) on F_2^5/1 with basis e1..e4 (e5 = e1+e2+e3+e4)
def perm_matrix(p):
    cols=[]
    for i in range(4):
        j=p[i]
        if j<4: col=[1 if r==j else 0 for r in range(4)]
        else: col=[1,1,1,1]
        cols.append(col)
    return tuple(tuple(cols[c][r] for c in range(4)) for r in range(4))
def mul(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(4))%2 for j in range(4)) for i in range(4))
gens=[perm_matrix((1,0,2,3,4)),perm_matrix((1,2,3,4,0))]
I=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
G={I}; frontier=[I]
while frontier:
    nf=[]
    for g in frontier:
        for h in gens:
            k=mul(g,h)
            if k not in G: G.add(k); nf.append(k)
    frontier=nf
print("S_5 image order",len(G),"; |GL_4(F_2)| =",(16-1)*(16-2)*(16-4)*(16-8))
assert len(G)==120
