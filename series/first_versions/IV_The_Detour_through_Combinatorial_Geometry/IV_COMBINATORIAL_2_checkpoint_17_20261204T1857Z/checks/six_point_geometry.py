"""Exact checks for the worked examples of Sections 004 and 005.

The permutation enumeration is a finite example/certificate, not a substitute
for the natural duality argument written in the book.
"""
from itertools import combinations, permutations
from fractions import Fraction as Q
import json

def matching(xs):
    if not xs:
        yield ()
        return
    a, *rest = xs
    for b in rest:
        for tail in matching([x for x in rest if x != b]):
            yield tuple(sorted(((a,b),) + tail))

M = sorted(matching(list(range(1,7))))
assert len(M) == 15
P = []
for c in combinations(range(15),5):
    if len({e for k in c for e in M[k]}) == 15:
        P.append(c)
assert len(P) == 6
named = ['AEIKM','AFHJN','BDHLM','BFGKO','CDIJO','CEGLN']
P = [tuple(ord(a)-65 for a in s) for s in named]
assert len(set(P)) == 6
assert all(len({e for k in c for e in M[k]}) == 15 for c in P)

def action(p):
    ms = [M.index(tuple(sorted(tuple(sorted((p[a-1],p[b-1])))
                              for a,b in m))) for m in M]
    return tuple(P.index(tuple(sorted(ms[k] for k in c)))+1 for c in P)

images = {action(p) for p in permutations(range(1,7))}
assert len(images) == 720
transposition = action((2,1,3,4,5,6))
assert transposition == (2,1,4,3,6,5)
assert action((2,3,1,4,5,6)) == (4,6,2,5,1,3)
assert action((1,2,3,5,6,4)) == (4,3,6,5,1,2)
# Each syntheme belongs to two pentads; hence its dual is a duad.
dual_duads = [tuple(i+1 for i,p in enumerate(P) if k in p)
              for k in range(15)]
assert all(len(d) == 2 for d in dual_duads)
assert len(set(dual_duads)) == 15
# Each original duad gives three disjoint pairs in the dual set.
dual_matchings = {}
for e in combinations(range(1,7),2):
    ds = [dual_duads[k] for k,m in enumerate(M) if e in m]
    assert len(ds) == 3 and len({i for d in ds for i in d}) == 6
    dual_matchings[e] = ds
# Each original point gives five dual synthemes partitioning all dual duads.
for x in range(1,7):
    ds = [d for e,ms in dual_matchings.items() if x in e for d in ms]
    assert len(ds) == len(set(ds)) == 15

z = list(map(Q,(-6,-3,-2,1,5,5)))
assert sum(z) == sum(x**3 for x in z) == 0
sq = sum(x*x for x in z)
w = [x*x-sq/6 for x in z]
assert w == [Q(x,3) for x in (58,-23,-38,-47,25,25)]
wsq = sum(x*x for x in w)
assert wsq == Q(2932,3)
assert wsq**2 == 4*sum(x**4 for x in w)
back = [wsq*x-4*x**3+Q(2,3)*sum(t**3 for t in w) for x in w]
assert back == [1440*x for x in z]

points = [(0,0,1),(0,1,0),(0,1,-1),(1,0,0),(1,0,-1),(1,-1,0)]
def det(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            -a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))
minors = {''.join(str(i+1) for i in ix):det(*(points[i] for i in ix))
          for ix in combinations(range(6),3)}
zero = [k for k,v in minors.items() if v == 0]
assert zero == ['123','145','246','356']
assert all(len(set(a)&set(b)) == 1 for a,b in combinations(zero,2))
print(json.dumps({'matchings':15,'pentads':6,'faithful_action_order':len(images),
                  'transposition_on_pentads':transposition,
                  'dual_duads':dual_duads,'polar_back_factor':1440,
                  'four_node_example_minors':minors,
                  'conclusion':'All exact checks passed.'},indent=2))
