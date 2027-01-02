# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 6: prop-p2-small-nine-witness and the small-prime witnesses: multiples tables, the 9-isogeny identity, divisor identities.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch06_witness.py    Needs: sympy
import sympy as sp
x,y,X,L=sp.symbols('x y X L')
def mk(a1,a2,a3,a4,a6,red=lambda e:sp.simplify(e)):
    def neg(P):
        if P is None: return None
        return (P[0], red(-P[1]-a1*P[0]-a3))
    def add(P,Q):
        if P is None: return Q
        if Q is None: return P
        x1,y1=P; x2,y2=Q
        if red(x1-x2)==0:
            if red(y1+y2+a1*x2+a3)==0: return None
            lam=red((3*x1**2+2*a2*x1+a4-a1*y1)/(2*y1+a1*x1+a3))
        else:
            lam=red((y2-y1)/(x2-x1))
        nu=red(y1-lam*x1)
        x3=red(lam**2+a1*lam-a2-x1-x2)
        y3=red(-(lam+a1)*x3-nu-a3)
        return (x3,y3)
    return add,neg
def inv(a1,a2,a3,a4,a6):
    b2=a1**2+4*a2; b4=2*a4+a1*a3; b6=a3**2+4*a6
    b8=a1**2*a6+4*a2*a6-a1*a3*a4+a2*a3**2-a4**2
    c4=b2**2-24*b4; c6=-b2**3+36*b2*b4-216*b6
    D=-b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    return c4,c6,D
print("=== p=3 witness ===")
a=( -3,-12,-12,0,0)
add,neg=mk(*a)
P=(sp.Integer(0),sp.Integer(0)); Q=P; tab=[]
for n in range(1,10):
    tab.append(Q); Q=add(Q,P)
print([ (q[0],q[1]) if q else None for q in tab]); print("10P:",Q)
# short form
Xs=x-sp.Rational(13,4)
rhs=sp.expand(x**3-12*x**2+(-3*x-12)**2/4)
F=sp.expand(rhs.subs(x,X+sp.Rational(13,4)))
print("F(X)=",F)
A=sp.Rational(-219,16); C=sp.Rational(827,32)
Rs=[sp.Rational(-13,4),sp.Rational(35,4),sp.Rational(3,4),sp.Rational(11,4)]
print("x(kP)-13/4:",sorted(set([q[0]-sp.Rational(13,4) for q in tab[:8]])))
R=X+sum(2*(3*r**2+A)/(X-r)+4*(r**3+A*r+C)/(X-r)**2 for r in Rs)
lhs=sp.together(F*sp.diff(R,X)**2-(R**3-sp.Rational(37179,16)*R-sp.Rational(1397493,32)))
print("isogeny identity:",sp.simplify(lhs)==0)
num,den=sp.fraction(sp.together(R)); print("deg num, den:",sp.degree(num,X),sp.degree(den,X))
# E' short form vs given
a1,a2,a3,a4,a6=-3,-12,-12,-2310,-36190
rhs2=sp.expand(x**3+a2*x**2+a4*x+a6+(a1*x+a3)**2/4)
F2=sp.expand(rhs2.subs(x,X+sp.Rational(13,4)))
print("E' short:",F2, " target:",X**3-sp.Rational(37179,16)*X-sp.Rational(1397493,32))
# B from E'
x1,y1=sp.symbols('x1 y1')
Ep=y**2-3*x*y-12*y-(x**3-12*x**2-2310*x-36190)
Bq=sp.expand(Ep.subs({x:9*x1+1,y:27*y1+21})/729)
print("E' in (x1,y1):",Bq)
print("B target:",sp.expand(y1**2-x1*y1+y1-(x1**3-x1**2-28*x1-53)))
# divisor checks
curve=y**2-3*x*y-12*y-(x**3-12*x**2)
print("y(y-4x)-(x-12)(x^2-y) mod curve:",sp.rem(sp.expand(y*(y-4*x)-(x-12)*(x**2-y)),curve,y))
print("subst y=3x-4:",sp.factor(curve.subs(y,3*x-4)))
f=(x**2-y)**3*(y-3*x+4)/(x-4)**3
v5=f.subs({x:tab[4][0],y:tab[4][1]}); v4=f.subs({x:tab[3][0],y:tab[3][1]})
print("f(5P),f(4P),ratio:",v5,v4,sp.nsimplify(v5/v4)); print("q/ratio:",sp.Rational(23328)/(v5/v4), "(-3)^9=",(-3)**9)
print("B invariants c4,c6,D:",inv(-1,-1,1,-28,-53), sp.factorint(abs(inv(-1,-1,1,-28,-53)[2])))
c4,c6,D=inv(-1,-1,1,-28,-53); print("j=",sp.Rational(c4**3,D), sp.factorint(c4))
print("=== p=2 witness over Q(lambda) ===")
red=lambda e: sp.simplify(sp.expand(sp.together(e)).subs(L**2,-3)) 
lam=sp.sqrt(-3)
def red2(e):
    e=sp.radsimp(sp.expand(e)); return sp.nsimplify(sp.simplify(e))
a=(5-lam,-2*lam,-4*lam,0,0)
add,neg=mk(*a,red=lambda e: sp.radsimp(sp.simplify(e)))
P=(sp.Integer(0),sp.Integer(0)); Q=P; tab2=[]
for n in range(1,9):
    tab2.append(Q); Q=add(Q,P)
for n,q in enumerate(tab2,1): print(n, q if q is None else (sp.simplify(q[0]),sp.simplify(q[1])))
print("9P:",Q)
claim=[(0,0),(2*lam,-6-6*lam),(-6+2*lam,12),((-3+lam)/2,3),(-6+2*lam,12-12*lam),(2*lam,0),(0,4*lam)]
print("table matches:",all(sp.simplify(tab2[i][0]-claim[i][0])==0 and sp.simplify(tab2[i][1]-claim[i][1])==0 for i in range(7)), tab2[7])
curve2=y**2+(5-lam)*x*y-4*lam*y-(x**3-2*lam*x**2)
l2=y-(-9+lam)/2*x-(-3+3*lam)
x2=2*lam; x4=(-3+lam)/2
poly=x**4-4*lam*x**3-8*x**2+(2*lam-6)*x**2*y+(12*lam+4)*x*y+16*y
diff=sp.expand(y**4*l2**2-poly*(x-x2)**4*(x-x4))
r=sp.rem(sp.Poly(diff,y),sp.Poly(curve2,y))
print("f identity (remainder zero):",all(sp.simplify(c)==0 for c in r.all_coeffs()))
fv=lambda P: sp.simplify(poly.subs({x:P[0],y:P[1]}))
f3=fv(claim[2]); f2=fv(claim[1]); print("f(3P),f(2P):",f3,f2, "ratio:",sp.simplify(f3/f2))
print("fig8 check:",sp.simplify(lam**7*(lam-1)**6*(lam+1)**4/(-4*lam/3)-(-3-lam)**8))
c4,c6,D=inv(5-lam,-2*lam,-4*lam,0,0); print("c4,c6,D:",sp.simplify(sp.expand(c4)),sp.simplify(sp.expand(c6)),sp.simplify(sp.expand(D)))
w=sp.Rational(-1,2)+lam/2
print("c4 vs -16(32+39w):",sp.simplify(c4+16*(32+39*w)), " lambda-2 vs -1+2w:",sp.simplify(lam-2-(-1+2*w)))
print("=== p=2 rational witness ===")
a=(-2,-6,-24,0,0); add,neg=mk(*a)
P=(sp.Integer(0),sp.Integer(0)); Q=P; tab3=[]
for n in range(1,9): tab3.append(Q); Q=add(Q,P)
print(tab3)
curve3=y**2-2*x*y-24*y-(x**3-6*x**2)
poly3=x**4-32*x**2+32*x*y+128*y
d3=sp.expand(y**4*(y-3*x-18)**2-poly3*(x-6)**4*(x+3))
print("f identity:",sp.rem(sp.Poly(d3,y),sp.Poly(curve3,y)).is_zero)
g=lambda P: poly3.subs({x:P[0],y:P[1]})
print("f(3P),f(2P):",g(tab3[2]),g(tab3[1]),sp.Rational(g(tab3[2]),g(tab3[1])))
print("fig8 lambda=3 / (64/3):",sp.Rational(3**7*2**6*4**4)/sp.Rational(64,3), 6**8)
c4,c6,D=inv(-2,-6,-24,0,0); print("c4,D:",c4,D,sp.factorint(D))
