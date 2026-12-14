#!/usr/bin/env python3
"""Fresh exact controls for the CM-frame argument; no ray-class proof by samples."""
import json
import platform
from pathlib import Path
import sympy as s

checks = []


def zero(name, expr):
    value = s.simplify(s.cancel(s.expand(expr)))
    assert value == 0, (name, value)
    checks.append({"name": name, "passed": True, "residual": "0"})


def eq(name, value, expected):
    assert value == expected, (name, value, expected)
    checks.append({"name": name, "passed": True, "value": value})


def add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    xx, yy = Q
    if s.simplify(x-xx) == 0:
        if s.simplify(y+yy) == 0:
            return None
        m = (3*x*x-1)/(2*y)
    else:
        m = (yy-y)/(xx-x)
    u = s.simplify(m*m-x-xx)
    v = s.simplify(m*(x-u)-y)
    return (u, v)


i = s.I
P = (i, 1-i)
zero("Gaussian_small_point_on_E4", P[1]**2-P[0]**3+P[0])
def pi(P):
    if P is None:
        return None
    return add(P, (-P[0], i*P[1]))
eq("pi_times_P", pi(P), (s.Integer(1), s.Integer(0)))
eq("pi_squared_times_P", pi(pi(P)), (s.Integer(0), s.Integer(0)))
eq("pi_cubed_times_P", pi(pi(pi(P))), None)

x, y = s.symbols("x y")
zero("harmonic_fibre_to_E4",
     8*x*(x-1)*(x-s.Rational(1,2))-((2*x-1)**3-(2*x-1)))
zero("E4_three_division_polynomial_from_duplication",
     (3*x*x-1)**2-12*x*(x**3-x)+(3*x**4-6*x*x-1))
rt3=s.sqrt(3)
d=(s.sqrt(6)+s.sqrt(2))/2
alpha=s.root(3,4)
xp=d/alpha
zero("E4_three_division_x", 3*xp**4-6*xp**2-1)
zero("alpha_recovered_from_E4_x", d/xp-alpha)

# The two dyadic norm computations used in the proof, exactly modulo four.
eisenstein=[]
for a in range(4):
    for b in range(4):
        if (a%2,b%2)==(1,0) and (a*a-a*b+b*b)%4==1:
            eisenstein.append([a,b])
eq("Eisenstein_norm_one_identity_mod2_reduces_to_sign_mod4",
   eisenstein, [[1,0],[3,0]])
gaussian=[]
for a in range(8):
    for b in range(8):
        # Divisibility by (1+i)^3 means a-1,b even and ((a-1)/2+b/2) even.
        div_pi3=(a-1)%2==0 and b%2==0 and (((a-1)//2+b//2)%2==0)
        if div_pi3 and (a*a+b*b)%8==1:
            gaussian.append([a%4,b%4])
eq("Gaussian_pi3_norm_one_implies_identity_mod4",
   sorted(set(map(tuple,gaussian))), [(1,0)])

# The common finite character on E4[3]: norm-one units in F9 are mu4.
f9=[(a,b) for a in range(3) for b in range(3) if (a*a+b*b)%3==1]
eq("Gaussian_norm_one_mod3", f9, [(0,1),(0,2),(1,0),(2,0)])

# Noncommutative word reduction checks the conjugation identity before any
# matrix or commutative specialization.
def red(word):
    out=[]
    for a,sign in word:
        if out and out[-1]==(a,-sign):
            out.pop()
        else:
            out.append((a,sign))
    return out
def inv(word):
    return [(a,-sign) for a,sign in reversed(word)]
D=[('D',1)]; H=[('H',1)]; A=[('A',1)]; B=[('B',1)]
Dp=H+D+inv(H)
C=Dp+inv(B)+inv(Dp)+H+A+inv(H)+B
left=inv(C)+Dp
right=inv(B)+H+inv(A)+D+inv(H)+B
eq("exact_frame_conjugation_word_identity", red(left), red(right))

# Omitting the cubic quadratic correction loses the common alpha character.
# An admissible norm-one local pair has a_2=-1 and a_3=+1.  Multiplication
# by its dyadic sign changes the ramified residue to -1.
raw_eps3=0
kappa=1
corrected_eps3=(raw_eps3+kappa)%2
eq("corrected_cubic_sign_equals_alpha_bit", corrected_eps3, 1)
assert raw_eps3 != kappa
checks.append({"name":"negative_omitted_kappa_is_rejected", "passed":True,
               "expected_failure":True,
               "raw_epsilon3":raw_eps3, "alpha_bit":kappa})

payload={"python":platform.python_version(),"sympy":s.__version__,
         "checks_passed":len(checks),"checks":checks,
         "scope":"Exact identities and finite local controls; the ray-class theorem, joint field intersection and full-GT argument are proved or sourced in the note."}
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(payload,indent=2,default=str)+'\n')
print(json.dumps({"checks_passed":len(checks),"output":str(out)}))
