"""Targeted exact check of the printed characteristic-two matrix identities."""
import sympy as s
a,b=s.symbols('a b')
sig=a+b
tau=sig**2/a
I=s.eye(4)
def R(c):
    return s.Matrix([[1,1,0,0],[0,1,0,0],[c,0,1,1],[0,c,0,1]])
r0=R(a)
r2=R(b)
r1=s.Matrix([[1,0,0,0],[0,1,1,0],[0,0,1,0],[0,0,0,1]])
r3=s.Matrix([[0,0,0,1/a],[0,1,0,0],[0,0,1,0],[a,0,0,0]])
T=r0*r1*r2*r1
Tp=r1*T*r1
V=r1*r2*r3*r2
Vp=r2*V*r2
def zero(e):
    num,_=s.fraction(s.cancel(e))
    return s.Poly(num,a,b,modulus=2).is_zero
def verify(name,M):
    assert all(zero(e) for e in M), name
    print(name+': PASS')
for i,r in enumerate([r0,r1,r2,r3]):
    verify(f'involution {i}',r*r-I)
for i,j in [(0,2),(0,3),(1,3)]:
    r=[r0,r1,r2,r3]
    verify(f'distant {i},{j}',r[i]*r[j]-r[j]*r[i])
for i in range(3):
    r=[r0,r1,r2,r3]
    verify(f'adjacent fourth power {i},{i+1}',(r[i]*r[i+1])**4-I)
verify('T quadratic',T*T-sig*T-I)
verify('Tprime quadratic',Tp*Tp-sig*Tp-I)
verify('facet translations commute',T*Tp-Tp*T)
verify('vertex translations commute',V*Vp-Vp*V)
W=V*V+tau*V+I
Wp=Vp*Vp+tau*Vp+I
verify('V annihilator',(V+I)*W)
verify('Vprime annihilator',(Vp+I)*Wp)
verify('cross annihilation',Wp*W)
assert zero((T*V-V*T)[0,1]-sig/a)
assert zero(W[0,0]-tau)
print('nonzero commutator entry and W entry: PASS under a*b*(a+b) != 0')
