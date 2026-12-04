"""Check every value of the finite frame extension in unit012.

This compares the join-of-rectangles construction with direct inverse image;
it is a finite example certificate, not a proof of the general topos theorem.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import json

X, Y, Z = ('a', 'b'), ('u', 'v', 'w'), tuple(range(4))
XY = tuple(product(X, Y))
s, t = ('a', 'a', 'b', 'b'), ('u', 'v', 'v', 'w')

def subsets(seq):
    return [frozenset(x for i, x in enumerate(seq) if mask >> i & 1)
            for mask in range(1 << len(seq))]

rectangles = [(frozenset(product(u, v)),
               frozenset(z for z in Z if s[z] in u and t[z] in v))
              for u in subsets(X) for v in subsets(Y)]

def by_rectangles(w):
    return frozenset().union(*(value for rect, value in rectangles if rect <= w))

values = {}
for w in subsets(XY):
    values[w] = by_rectangles(w)
    assert values[w] == frozenset(z for z in Z if (s[z], t[z]) in w)
for w, v in product(values, repeat=2):
    assert values[w | v] == values[w] | values[v]
    assert values[w & v] == values[w] & values[v]
assert values[frozenset()] == frozenset()
assert values[frozenset(XY)] == frozenset(Z)
fiber_sizes = Counter(values.values())
assert len(fiber_sizes) == 16 and set(fiber_sizes.values()) == {4}
report = {'subsets_checked':len(values), 'binary_pairs_checked':len(values)**2,
          'distinct_images':len(fiber_sizes), 'each_fiber_size':4,
          'selected_example':sorted(values[frozenset({('a','u'),('b','v')})]),
          'status':'PASS'}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report))
