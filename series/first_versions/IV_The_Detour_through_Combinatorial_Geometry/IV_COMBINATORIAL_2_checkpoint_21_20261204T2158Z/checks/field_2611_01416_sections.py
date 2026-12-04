"""Independent exact face-interval enumeration for the paper's O3 x O3 example."""
from fractions import Fraction
from itertools import product

def cross_faces(weights):
    ans = []
    for signs in product((-1, 0, 1), repeat=len(weights)):
        vals = [s*w for s,w in zip(signs, weights) if s]
        if vals:
            ans.append((min(vals), max(vals)))
    radius = max(abs(w) for w in weights)
    ans.append((-radius, radius))
    return ans

f = cross_faces((1,0,0))
assert len(f) == 27
for r, expected in [(Fraction(1,2),259),(Fraction(1),243),(Fraction(2),259)]:
    total = sum((a+r*c < 0 < b+r*d) or (a+r*c == b+r*d == 0)
                for (a,b),(c,d) in product(f,f))
    assert total == expected, (r,total)
    print(f"r={r}: {total} nonempty section faces, PASS")
