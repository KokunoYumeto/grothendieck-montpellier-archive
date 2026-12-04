"""Independent finite arithmetic for the displayed orientation examples.

This verifies the sign identities by permutations of actual basis positions,
not by evaluating the formula that the text claims.
"""
from itertools import product, permutations
from pathlib import Path
import json

def sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))

block_cases = 0
for count in range(5):
    for dims in product(range(5), repeat=count):
        blocks=[]; offset=0
        for d in dims:
            blocks.append(list(range(offset, offset+d))); offset += d
        odd=[i for i,d in enumerate(dims) if d%2]
        for order in permutations(range(count)):
            actual=sign([v for i in order for v in blocks[i]])
            odd_order=[odd.index(i) for i in order if i in odd]
            assert actual == sign(odd_order), (dims, order, actual)
            block_cases += 1

boundary=[]
for p in range(1,6):
    for q in range(1,6):
        # Move the first-factor inward normal (position p-1) to the end.
        moved=list(range(p-1))+list(range(p,p+q))+[p-1]
        actual=sign(moved)
        assert actual == (-1)**q
        boundary.append({'p':p,'q':q,'first_factor_sign':actual,'second_factor_sign':1})

torsor_classes={frozenset({(a,b),(-a,-b)}) for a,b in product((1,-1),repeat=2)}
assert len(torsor_classes)==2
for cls in torsor_classes:
    assert len({a*b for a,b in cls})==1
report={'basis_permutation_cases':block_cases,'boundary_cases':boundary,
        'doublet_product_classes':[sorted(c) for c in sorted(torsor_classes,key=str)],
        'disconnected_mu2_sections':list(product((1,-1),repeat=2)),
        'empty_and_singleton_orientation_torsors':2,
        'outcome':'All assertions passed; no independent audit is implied.'}
target=Path(__file__).with_suffix('.json')
target.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'basis_permutation_cases':block_cases,'boundary_cases':len(boundary),'outcome':'pass'}))
