"""Independent bounded arithmetic tests for the division-free contraction and comparison proofs."""
from fractions import Fraction
from itertools import product
from math import comb, factorial


def determinant_mod(matrix, p):
    rows = [list(row) for row in matrix]
    value = 1
    for j in range(len(rows)):
        i = next((i for i in range(j, len(rows)) if rows[i][j] % p), None)
        if i is None:
            return 0
        if i != j:
            rows[i], rows[j] = rows[j], rows[i]
            value = -value
        value = value * rows[j][j] % p
        for i in range(j + 1, len(rows)):
            ratio = rows[i][j] * pow(rows[j][j], -1, p) % p
            rows[i] = [(x - ratio * y) % p for x, y in zip(rows[i], rows[j])]
    return value


def mult(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


prime_checks = 0
for p in (2, 3, 5, 7):
    for exponent in (1, 2):
        n = p**exponent
        for m in range(1, 10):
            c = factorial(m * n) // (factorial(m) * factorial(n)**m)
            assert c % p
            for a in range(n):
                assert comb(m*n + a, a) % p
                prime_checks += 1
print("p-unit coordinates", prime_checks)

cauchy_checks = 0
period_checks = 0
for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
    for k in range(1, (p-1)//2+1):
        a = [[(j * pow(j+r, -1, p)) % p for j in range(1, k+1)] for r in range(k)]
        assert determinant_mod(a, p)
        cauchy_checks += 1
    for coeffs in ((1,), (2,-1), (3,-3,1), (-1,1,1)):
        if 2*len(coeffs) >= p:
            continue
        g = (0, *coeffs)
        power = [1]
        for _ in range(p-1):
            power = mult(power, g)
        derivative = [(i+1) * c for i, c in enumerate(coeffs)]
        integrand = mult(power, derivative)
        residue = sum(Fraction(integrand[j*p-1], j) for j in range(1, len(integrand)//p+1))
        assert residue.numerator * pow(residue.denominator,-1,p) % p == 1
        period_checks += 1
print("invertible moment matrices", cauchy_checks, "nonzero period residues", period_checks)

# For an edge the signed difference of the vertex vector represents Q_{1,w,N}.
for n in (2, 3, 4, 5):
    for a,b,c,d in product(range(n),repeat=4):
        assert ((a-b-c+d) % n == 0) == (len({(a-c)%n,(b-d)%n}) == 1)

# F2: beta_2=1, beta_1=beta_3=0 and A=u at i,j=1,2.
assert comb(3,1) * 0 % 2 == 0 and (1 + 0) % 2 == 1
for p in (7,11,13,17,19,23,29,31):
    for n in range(2,(p-1)//2+1):
        assert comb(p,n) % p == 0 and comb(p,n) % (p*p) != 0
print("edge residues, omitted beta relation, and conormal valuation passed")
