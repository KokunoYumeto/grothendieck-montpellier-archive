"""Small exact checks for the linear example and the scope of phased limits."""
from itertools import product

def sign(v,s):
    return tuple(s*x%3 for x in v)

def cl(v):
    return min(sign(v,1),sign(v,-1))

# Columns describe linear maps F3 -> F3^d.
vectors = lambda n: product(range(3),repeat=n)
lifts = {cl(u) for u in vectors(2) if cl(u[:1]) == cl(u[1:]) == (1,)}
assert lifts=={(1,1),(1,2)}
assert {cl((x,-y)) for x,y in lifts}==lifts
assert all(cl((x,-y))!=(x,y) for x,y in lifts)
print('PASS F3 line over zero, lifts', sorted(lifts))

# Pull back F3^2 -> F3 <- F3^2, both maps first projections.
# Corner F3^3 with projections (x,y,z) -> (x,y), (x,z).
# A preserving endomorphism has first two rows ±[e1,e2]
# and first and last rows ±[e1,e3], with independent signs before testing.
phases = set()
for s,t in product((1,-1),repeat=2):
    first,second = sign((1,0,0),s),sign((0,1,0),s)
    other,third = sign((1,0,0),t),sign((0,0,1),t)
    if first==other:
        phases.add(cl(first+second+third))
assert phases=={cl((1,0,0,0,1,0,0,0,1))}
lifts = {cl((x,y,z)) for x,y,z in vectors(3)
         if cl((x,y))==cl((x,z))==(0,1)}
assert lifts=={(0,1,1),(0,1,2)}
print('PASS projection cospan has',len(phases),'corner phase and',len(lifts),'lifts of the common cone')
