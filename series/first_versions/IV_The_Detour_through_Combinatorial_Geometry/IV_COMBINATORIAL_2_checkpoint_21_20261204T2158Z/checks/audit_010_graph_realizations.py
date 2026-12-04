"""Independent exact checks of the printed moment-curve example.

This checks the numerical example, not the general existence proof.
"""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json

def determinant(rows):
    a = [[Fraction(x) for x in row] for row in rows]
    ans = Fraction(1)
    for i in range(len(a)):
        pivot = next(j for j in range(i, len(a)) if a[j][i])
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            ans = -ans
        v = a[i][i]
        ans *= v
        for j in range(i + 1, len(a)):
            factor = a[j][i] / v
            a[j] = [x - factor*y for x,y in zip(a[j], a[i])]
    return ans

triples = {str(c): int(determinant([[1,t,t*t] for t in c]))
           for c in combinations(range(5), 3)}
quadruples = {str(c): int(determinant([[1,t,t*t,t*t*t] for t in c]))
              for c in combinations(range(5), 4)}
assert list(quadruples.values()) == [12,48,72,48,12]
assert all(triples.values())
edges = list(combinations(range(5),2))
disjoint = [(e,f) for e,f in combinations(edges,2) if not set(e)&set(f)]
assert len(disjoint) == 15
s,t = Fraction(3,4),Fraction(1,4)
assert (2*s,4*s)==(1+2*t,1+8*t)==(Fraction(3,2),Fraction(3))
heights = [8*s, 1+26*t]
assert heights == [Fraction(6),Fraction(15,2)]
result = {'triple_determinants':triples,'quadruple_determinants':quadruples,
          'disjoint_edge_pairs':len(disjoint),'projected_crossing':['3/2','3'],
          'heights':[str(x) for x in heights],'height_gap':str(heights[1]-heights[0]),
          'outcome':'pass'}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
