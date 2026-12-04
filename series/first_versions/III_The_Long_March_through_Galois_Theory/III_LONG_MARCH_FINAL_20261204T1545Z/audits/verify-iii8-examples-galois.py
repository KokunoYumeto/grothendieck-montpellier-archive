"""Arithmetic checks from the expert reading of chapter III.8."""
from sympy import Poly, symbols

u, U = symbols("u U")
# a=b=1, r=beta=1 in the exceptional quintic reflection computation.
# Eliminate w, then substitute the proposed coordinate on the quotient.
invariant = U**5 + (u+1)*U**3 + (u+1)**2*U + u**2
# Y = ((1+U)u+U)/U^3. Clear U^6 in Artin-Schreier equation.
numerator = (1+U)*u+U
artin_schreier = numerator**2 + numerator*U**3 + U+U**3+U**5+U**6
assert Poly(artin_schreier - invariant*(U+1), u,U, modulus=2).is_zero
# Kummer counting bound. Riemann-Hurwitz for ramification at 2 points.
for genus in range(2,8):
    for degree in range(1,10):
        assert degree*(2*genus-2)+2*(degree-1)==2*degree*genus-2
        assert 2*degree*genus-2*genus==2*genus*(degree-1)
# Affine transposition example (weighted degree) is involutive.
from fractions import Fraction
for ratio in [Fraction(2,3),Fraction(13,7)]:
    def swap(x,y):
        return y/ratio,ratio*x
    assert swap(*swap(3,5)) == (3,5)
print("Verified the quintic reflection equation in F2[u,U], the two-branch genus formula, and the weighted-coordinate involution.")
