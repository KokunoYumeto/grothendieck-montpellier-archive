# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the order-four presentation in two-rank zero and the residual divisor identities for the self-isogeny of multiplier five and degree twenty-five.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_norm_five.py    Needs: sympy
import sympy as sp
x,y,z,beta,p,y0,t,mu,nu,A,B,rho=sp.symbols('x y z beta p y0 t mu nu A B rho')
def m2(e,gens):
    P=sp.Poly(sp.expand(e),*gens)
    return sp.Add(*[(cf%2)*sp.Mul(*[g**k for g,k in zip(gens,mo)]) for mo,cf in P.terms()])
def zero_mod(e,rels,gens):
    _,r=sp.reduced(sp.expand(e),rels,*gens,order='lex',modulus=2)
    return sp.Poly(r,*gens,modulus=2).is_zero
# normal form reduction: f(x+t)+A^2x^4+(B^2+A)x^2+Bx coefficients
f=x**5+mu*x**3+nu*x
g=sp.expand(f.subs(x,x+t)+A**2*x**4+(B**2+A)*x**2+B*x)
P=sp.Poly(g,x)
co={k:m2(P.coeff_monomial(x**k),[t,mu,nu,A,B]) for k in range(6)}
print("after shift: x^4:",co[4]," x^2:",co[2]," x^1:",co[1]," x^3:",co[3]," x^5:",co[5])
# with A^2=t, B^2=mu t + A, B=t^4+mu t^2+nu consistent iff t^16+mu^4 t^8+mu^2 t^2+t+nu^4=0
Bv=t**4+mu*t**2+nu
print("B^4 + (mu t + A)^2 with A^2=t equals t^16+mu^4t^8+mu^2t^2+t+nu^4:", m2(Bv**4+mu**2*t**2+t - (t**16+mu**4*t**8+mu**2*t**2+t+nu**4),[t,mu,nu])==0)
# order-four automorphism
a=z**2; b=z**2+z+1
F=lambda X: a*X**5+b*X**3
q=lambda X: z*X**2+(z+1)*X+beta
rels=[beta**2+beta+z+1]
print("q^2+q = F(x+1)+F(x):", zero_mod(q(x)**2+q(x)-F(x+1)-F(x),rels,[beta,x,z]))
print("q(x+1)+q(x) = 1:", zero_mod(q(x+1)+q(x)-1,rels,[beta,x,z]))
# scaling: rho^5=z^2, mu rho^3 = z^2+z+1  => (z^2+z+1)^5 = mu^5 z^6
print("(mu rho^3)^5 = mu^5 rho^15 = mu^5 z^6 when rho^5=z^2:", sp.expand((mu*rho**3)**5).subs(rho**15,(z**2)**3)==mu**5*z**6)
# residual divisor identity
X=x+p
c1=a*p**4+b*p**2
c2=c1+z*p**2+(z+1)*p+beta
v=y0+c1*X+c2*X**2
ell=a*p+c2**2+a
rels2=[y0**2+y0+F(p), beta**2+beta+z+1]
lhs=v**2+v+F(x)
rhs=X**2*(X+1)*(a*X**2+ell*X+b+ell)
print("v^2+v+F = X^2(X+1)(aX^2+ell X+b+ell):", zero_mod(lhs-rhs,rels2,[y0,beta,x,p,z]))
print("v_P(p+1) = y-coordinate of gP:", zero_mod(v.subs(x,p+1)-(y0+q(p)),rels2,[y0,beta,x,p,z]))
U=a*x**2+ell*x+a*p**2+ell*p+b+ell
print("U_P(x) = aX^2+ell X+b+ell:", zero_mod(U-(a*X**2+ell*X+b+ell),rels2,[y0,beta,x,p,z]))
# derivative interpolation at P: d/dx (y+v) at P equals zero, i.e. v'(p) = y'(p) = F'(p) (char 2: y' = F'(x)/(2y+1) = F'(x))
vp=sp.diff(v,x).subs(x,p)
print("v_P'(p) = F'(p):", zero_mod(vp-sp.diff(F(x),x).subs(x,p),rels2,[y0,beta,x,p,z]))
