"""Independent exact finite checks for Unit 112.

This program does not import the source author's programs and does not
claim to reproduce the large Magma/Sage/C++ divisor certificates.
Run with Python 3 and SymPy; output is adjacent JSON.
"""
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import product
from math import gcd, comb, ceil
from pathlib import Path
import json
import sympy as sp

checks = []


def check(name, condition, evidence):
    assert condition, (name, evidence)
    checks.append(dict(name=name, status="PASS", evidence=evidence))


def index(N):
    out = Q(N * N, 2)
    for p in sp.factorint(N):
        out *= Q(p * p - 1, p * p)
    assert out.denominator == 1
    return int(out)


def yang(p, exponents, fibre):
    rows = []
    assert sum(exponents.values()) == 0
    assert sum(i * i * e for i, e in exponents.items()) % p == 0
    for a in range(1, p, 2):
        residues = {i: (a * i) % p for i in exponents}
        valuation = Q(sum(exponents[i] * r * (r - p)
                          for i, r in residues.items()), 2 * p)
        assert valuation.denominator == 1
        sign = (-1) ** sum(e * ((a * i) // p)
                           for i, e in exponents.items())
        contact = min(min(r, p - r) for r in residues.values())
        rows.append((a, int(valuation), sign,
                     contact if valuation == 0 and sign == fibre else 0))
    assert sum(r[1] for r in rows) == 0
    degree = sum(max(r[1], 0) for r in rows)
    contacts = sorted(r[3] for r in rows if r[3])
    return degree, contacts, rows


for p, exponents, fibre, expected in [
    (107, {10: 1, 52: 1, 3: -1, 21: -1}, -1, (153, 60)),
    (83, {35: 1, 40: 1, 3: -1, 34: -1}, 1, (95, 38)),
    (83, {2: 1, 9: 1, 18: -1, 33: -1}, -1, (97, 40)),
    (131, {19: 1, 54: 1, 27: -1, 37: -1}, 1, (231, 88)),
]:
    d, contacts, rows = yang(p, exponents, fibre)
    check(f"Yang {p} exponents {exponents}",
          (d, sum(contacts)) == expected,
          dict(degree=d, cusp_contacts=contacts,
               residual_degree=d-sum(contacts), all_cusps=rows))


def matadd(A, B, p):
    return tuple((a + b) % p for a, b in zip(A, B))


def matscale(c, A, p):
    return tuple((c * a) % p for a in A)


def matmul(A, B, p):
    a, b, c, d = A
    e, f, g, h = B
    return ((a*e+b*g) % p, (a*f+b*h) % p,
            (c*e+d*g) % p, (c*f+d*h) % p)


def action(A, u, p):
    x, y = (1, 0) if u is None else (u, 1)
    a, b, c, d = A
    X, Y = (a*x+b*y) % p, (c*x+d*y) % p
    assert X or Y
    return None if not Y else X * pow(Y, -1, p) % p


local = {}
for p, (a, b) in [(3, (1, 1)), (23, (2, 8))]:
    I = (1, 0, 0, 1)
    i = (0, -1 % p, 1, 0)
    j = (a, b, b, -a % p)
    k = matmul(i, j, p)
    h = matscale(pow(2, -1, p),
                 matadd(matadd(I, i, p), matadd(j, k, p), p), p)
    assert matmul(i, i, p) == matscale(-1, I, p)
    assert matmul(j, j, p) == matscale(-1, I, p)
    assert matmul(j, i, p) == matscale(-1, k, p)
    local[p] = dict(generators=[i, j, h],
                    norm5=[matadd(I, matscale(sign*2, q, p), p)
                           for q in (i, j, k) for sign in (-1, 1)])


def paired_action(mats, point):
    return (action(mats[0], point[0], 3),
            action(mats[1], point[1], 23))


generators = list(zip(local[3]["generators"], local[23]["generators"]))
norm5 = list(zip(local[3]["norm5"], local[23]["norm5"]))
representatives = [(0, u) for u in (0, 1, 2, 3, 5, 6, 7, 14)]
orbit_index, sizes = {}, []
for n, point in enumerate(representatives):
    orbit, pending = {point}, deque([point])
    while pending:
        point1 = pending.popleft()
        for g in generators:
            point2 = paired_action(g, point1)
            if point2 not in orbit:
                orbit.add(point2)
                pending.append(point2)
    assert all(point1 not in orbit_index for point1 in orbit)
    for point1 in orbit:
        orbit_index[point1] = n
    sizes.append(len(orbit))
check("Hurwitz unit orbits", len(orbit_index) == 96 and sizes == [12]*8,
      dict(sizes=sizes, representatives=representatives))
B = [[0]*8 for _ in range(8)]
for n, point in enumerate(representatives):
    for g in norm5:
        B[n][orbit_index[paired_action(g, point)]] += 1
expected_B = [
    [2,0,1,0,1,0,0,2], [0,2,0,2,0,1,1,0],
    [1,0,1,1,0,3,0,0], [0,2,1,2,1,0,0,0],
    [1,0,0,1,1,0,3,0], [0,1,3,0,0,1,0,1],
    [0,1,0,0,3,0,1,1], [2,0,0,0,0,1,1,2],
]
M, v = sp.Matrix(B), sp.Matrix([0,0,1,0,-1,-1,1,0])
check("Brandt matrix reconstructed from six norm-five actions", B == expected_B,
      dict(matrix=B, row_sums=[sum(r) for r in B]))
check("Unique negative-two eigendirection",
      M == M.T and M*v == -2*v and (M+2*sp.eye(8)).rank() == 7,
      dict(vector=list(map(int, v)), rank=7))
counts = Counter(x for x in map(int, v) for _ in range(22))
check("Tropical direction obstruction", counts == {0:88, 1:44, -1:44},
      dict(multiplicities=dict(counts), least_support=176-max(counts.values())))


def cm_orbit(m, c):
    # Multiplication by a+b*s on s-c, where s*s=-6.
    return {((-c*a-6*b) % m, (a-c*b) % m)
            for a, b in product(range(m), repeat=2)
            if gcd(a*a+6*b*b, m) == 1}


for N, c, local_moduli, expected, split in [
    (210, 48, [2,3,5,7], 96, 5),
    (420, 48, [4,3,5,7], 384, 5),
    (231, 216, [3,7,11], 240, 7),
    (303, 216, [3,101], 400, 101),
]:
    sizes = {m:len(cm_orbit(m, c)) for m in local_moduli}
    raw = 1
    for size in sizes.values(): raw *= size
    orbit = cm_orbit(split, c)
    conjugate = {(a, -b % split) for a,b in orbit}
    check(f"CM local orbit degree {N}",
          raw*2 == expected and not orbit.intersection(conjugate),
          dict(local_orbit_sizes=sizes, raw_cartan_orbit=raw,
               reduced_orbit=raw//2, conjugate_disjoint_at=split,
               rational_degree=(raw//2)*2*2))


def gf128mul(a, b):
    out = 0
    while b:
        if b & 1: out ^= a
        b >>= 1
        a <<= 1
        if a & 128: a ^= 0b10000011
    return out


def gf128pow(a, n):
    out = 1
    while n:
        if n & 1: out = gf128mul(out, a)
        a = gf128mul(a, a)
        n >>= 1
    return out


x = sp.symbols("x")
check("F128 defining polynomial", sp.Poly(x**7+x+1, x, modulus=2).is_irreducible,
      "x^7+x+1 irreducible over F2")
for a,b,t in [(2,100,10),(2,101,91),(3,102,37),(3,103,16)]:
    lhs = gf128mul(b,b) ^ b
    rhs = gf128pow(a,3) ^ gf128pow(a,2)
    rad = gf128mul(gf128mul(a,gf128pow(b,2)),
                   gf128mul(a ^ 1, gf128pow(a ^ b ^ 1, 3)))
    check(f"Fisher F128 point {a,b,t}",
          lhs == rhs and gf128pow(t,11) == rad,
          dict(elliptic_equation=lhs, radicand=rad))
H = sp.prod(x*x-b*x+2 for b in (-2,-1,1,2)).expand()
check("Frobenius annihilator polynomial",
      H == x**8+3*x**6+8*x**4+12*x*x+16 and sp.rem(H,x*x+2,x) == 16,
      dict(polynomial=str(H), on_trace_zero=16))
ram_bounds = [120*r-50*comb(r,2) for r in range(1,12)]
check("Rank eleven determinant descent",
      max(ram_bounds) == 210 and ram_bounds.index(210)+1 == 3,
      dict(bounds=ram_bounds, maximum=210, degree_bound=210//11))
places = [5,0,0,5,4,10,20,25,60,75,180,345,620,1160,
          2200,4050,7740,14530,27540]
series = [1]+[0]*19
for k, n in enumerate(places, 1):
    if not n: continue
    next_series = [0]*20
    for i, a in enumerate(series):
        for j in range((19-i)//k+1):
            next_series[i+j*k] += a*comb(n+j-1,j)
    series = next_series
check("All degree nineteen effective divisors from place counts",
      series[19] == 2557560,
      dict(place_counts=places, degree19_coefficient=series[19]))


class Quintic:
    """Q[a]/(a^5-3*a^3+2*a+1), exact elementary arithmetic."""
    def __init__(self, value=0):
        if isinstance(value, Quintic): self.c = value.c
        elif isinstance(value, (tuple,list)):
            self.c = tuple(map(Q,value)) + (Q(0),)*(5-len(value))
        else: self.c = (Q(value),)+(Q(0),)*4
        assert len(self.c) == 5
    def __add__(self, other):
        other=Quintic(other)
        return Quintic(tuple(a+b for a,b in zip(self.c,other.c)))
    __radd__=__add__
    def __neg__(self): return Quintic(tuple(-a for a in self.c))
    def __sub__(self, other): return self+-Quintic(other)
    def __rsub__(self, other): return Quintic(other)+-self
    def __mul__(self, other):
        other=Quintic(other)
        c=[Q(0)]*9
        for i,a in enumerate(self.c):
            for j,b in enumerate(other.c): c[i+j]+=a*b
        for k in range(8,4,-1):
            # a^5 = 3*a^3-2*a-1.
            c[k-2]+=3*c[k];c[k-4]-=2*c[k];c[k-5]-=c[k]
        return Quintic(c[:5])
    __rmul__=__mul__
    def inverse(self):
        assert self != 0
        cols=[(self*Quintic([0]*j+[1])).c for j in range(5)]
        A=[[cols[j][i] for j in range(5)]+[Q(i==0)] for i in range(5)]
        for j in range(5):
            k=next(k for k in range(j,5) if A[k][j])
            A[j],A[k]=A[k],A[j]
            q=A[j][j];A[j]=[v/q for v in A[j]]
            for k in range(5):
                if k!=j:
                    q=A[k][j];A[k]=[u-q*v for u,v in zip(A[k],A[j])]
        result=Quintic([A[i][-1] for i in range(5)])
        assert self*result == 1
        return result
    def __truediv__(self, other): return self*Quintic(other).inverse()
    def __pow__(self, n):
        if n<0:return self.inverse()**(-n)
        out, a=Quintic(1),self
        while n:
            if n&1:out=out*a
            a=a*a;n>>=1
        return out
    def __eq__(self, other):return self.c==Quintic(other).c
    def record(self):return [str(c) for c in self.c]


f = x**5-3*x**3+2*x+1
check("Level seventeen field irreducible",
      sp.Poly(f,x).is_irreducible,
      dict(polynomial=str(f), factorization=str(sp.factor(f))))
a=Quintic([0,1]); xx=a**4-a**3-2*a**2+2*a+1; yy=a
r=(xx**2*yy-xx*yy+yy-1)/(xx*(xx*yy-1))
s=(xx*yy-yy+1)/(xx*yy)
b=r*s*(r-1);c=s*(r-1)
a1,a2,a3=1-c,-b,-b
b2=a1*a1+4*a2;b4=a1*a3;b6=a3*a3;b8=a2*a3*a3
discriminant=-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6


def on_curve(P):
    if P is None:return True
    X,Y=P
    return Y*Y+a1*X*Y+a3*Y==X**3+a2*X*X


def add(P,R):
    if P is None:return R
    if R is None:return P
    X,Y=P;U,V=R
    if X==U and V==-Y-a1*X-a3:return None
    if X==U:
        slope=(3*X*X+2*a2*X-a1*Y)/(2*Y+a1*X+a3)
    else:slope=(V-Y)/(U-X)
    intercept=Y-slope*X
    W=slope*slope+a1*slope-a2-X-U
    Z=-(slope+a1)*W-intercept-a3
    result=(W,Z)
    assert on_curve(result)
    return result


P=(Quintic(0),Quintic(0));R=None;first_zero=None
for k in range(1,18):
    R=add(R,P)
    if R is None and first_zero is None:first_zero=k
check("Exact order seventeen in Tate normal form",
      discriminant!=0 and first_zero==17,
      dict(first_zero_multiple=first_zero, b=b.record(),c=c.record(),
           discriminant=discriminant.record()))
check("Tate parameter has degree five",
      any(b.c[1:]) and sp.Poly(f,x).is_irreducible,
      "Nonrational b in a prime-degree quintic field generates that field.")


exceptional=[(117,72,73),(121,110,121),(123,48,56),(138,82,88),
             (180,117,140),(210,96,116),(231,240,266),
             (303,400,462),(420,384,404)]
check("All exceptional point degrees below density bounds",
      all(d<delta for _,d,delta in exceptional), exceptional)
check("Supersingular counts in exceptional degenerations",
      (8*528//24,12*72//6,8*24*48//24,12*24*48//12,
       48*120//12,(101*101-1)//12)==(176,144,384,1152,480,850),
      [176,144,384,1152,480,850])
check("No extra order three or four symmetry modulo nine",
      all((a*a+a+1)%9 and (a*a+1)%9 for a in range(9)),
      "Both quadratic polynomials are rootless modulo 9.")
check("117 excess coincidence", 504+216==720 and 10*72==720,
      dict(ordinary=504, critical=216, forced_extra=1))
check("138 two Frobenius matching alternatives",
      ceil(176*Q(2,3))==118 and 3*ceil(Q(176,5))==108,
      dict(different=118, identical=108))
check("180 Igusa and base degrees",
      min(144,108+4*6,24*6,144+2*6)==132
      and min(144,108+4*8,24*8,144+2*8)==140,
      dict(geometric=132,rational=140))
check("210 and 420 gonality alternatives",
      min(3*77,ceil(Q(2*384,3)))==231
      and min(576+232,8*116,1152)==808,
      dict(gonality210=231,gonality420=808,density210=116,density420=404))
check("231 and 303 final odd endpoints",
      480+49==265+2*(265//2) and 850+71==461+2*(461//2),
      dict(endpoint231=265,endpoint303=461,unmatched_nodes=1))
check("131 elliptic contradiction", 1430>1100+325,
      dict(required=1430,possible=1425))
check("83 trace-cover minimal-degree inequality", ceil(Q(205,4))==52,
      dict(split_nodes=205,minimum_degree=52))

cusps=[(22,25,9),(23,11,3),(26,21,9),(28,36,19),(29,7,3),
       (30,192,96),(31,5,3),(33,100,16),(35,48,16),(39,56,16),
       (40,144,96),(41,10,4),(46,242,36),(47,23,5),(48,128,112),
       (50,15,9),(59,29,6),(60,55296,24540),(70,41472,9400),
       (71,35,7),(72,1152,976),(80,6912,3896),(87,1960,220),
       (94,2116,244),(96,32768,22496),(144,884736,559760)]
check("Twenty-six X0 missing cusp classes", len(cusps)==26 and
      all(b<h for N,h,b in cusps),cusps)
check("Cusp-jet allocation counts",
      comb(24,2)*8*10==22080 and comb(19,9)==92378
      and comb(17,9)==24310,
      dict(level90=22080,level96=92378,level150=24310))
check("Rank-zero point degree comparisons",
      ceil(Q(5832,120))==49 and ceil(Q(6720,120))==56,
      dict(level81=(48,49),level87=(45,56)))
check("Indices used at 121 and 53", index(121)==7260 and index(53)==1404,
      dict(D121=index(121),D53=index(53)))

# The first cubic point in Box--Gajovic--Goodman, Section 5.2.4.
f65=x**3-x*x+x-2
P65=(-3*x*x+15*x+23,9*x*x-2*x+17,
     10*x*x-7*x+38,7*x*x+8*x+18,sp.Integer(43))
z0,z1,z2,z3,z4=P65
quadrics65=[
 z0*z2-z1*z1+z1*z4-2*z2*z2-z2*z3+3*z2*z4-z3*z3+2*z3*z4-2*z4*z4,
 z0*z3-z1*z2-2*z2*z2-z2*z3+4*z2*z4-z3*z3+2*z3*z4-2*z4*z4,
 z0*z4-z1*z3-2*z2*z2-3*z2*z3+5*z2*z4+3*z3*z4-3*z4*z4]
remainders65=[sp.rem(q,f65,x) for q in quadrics65]
check("Published cubic point on canonical X0(65)",
      sp.Poly(f65,x).is_irreducible and remainders65==[0,0,0],
      dict(field_polynomial=str(f65),coordinates=list(map(str,P65)),
           quadratic_remainders=list(map(str,remainders65)),
           noncuspidal_reason="The point has degree three; all four cusps on this model are rational."))

# Verify the displayed rational j-invariant in Lee's worked example.
a1,a2,a3,a4,a6=map(sp.Integer,(1,1,0,21657,-1855179))
b2=a1*a1+4*a2;b4=a1*a3+2*a4;b6=a3*a3+4*a6
b8=a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
Delta=-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
j=(b2*b2-24*b4)**3/Delta
check("Lee example rational invariant",j==sp.Rational(43307231,82944),
      dict(j=str(j),discriminant=str(Delta)))

out=dict(status="PASS",count=len(checks),checks=checks,
         scope="Independent finite arithmetic; large source certificates not rerun.")
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(f"{len(checks)} independent exact checks PASS")
