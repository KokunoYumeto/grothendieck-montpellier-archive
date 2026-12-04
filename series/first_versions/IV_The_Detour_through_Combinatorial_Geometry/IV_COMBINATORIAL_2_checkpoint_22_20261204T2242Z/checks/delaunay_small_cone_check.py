"""Independent exact check of the printed 24-wall, 47-ray cone.

This verifies the finite cone, not that its walls are the complete walls
of the Delaunay tessellation, nor the other 1471 search outputs.
"""
from pathlib import Path
from itertools import combinations
from functools import reduce
from math import gcd, lcm
import hashlib, json, re
import sympy as S

ROOT = Path('/workspace/scratch/af089e6653d6')
src = ROOT/'source/field/hexagon/2611.00678v1/example_101.tex'
blocks = re.findall(r'\\begin\{tabular\}.*?\n(.*?)\\end\{tabular\}', src.read_text(), re.S)
def rows(block):
    return [[int(x.strip()) for x in line.split('&')] for line in block.split('\\\\') if line.strip()]
A = S.Matrix(rows(blocks[0]))
given = rows(blocks[1])
assert A.shape == (24,21) and len(given) == 47
_, pivot_rows = A.T.rref()
chosen = list(pivot_rows)
other = [i for i in range(24) if i not in chosen]
T = A[chosen,:]
Ti = T.inv()
E = A[other,:]*Ti
def integral(v):
    den = lcm(*(int(x.q) for x in v))
    vals = [int(x*den) for x in v]
    g = reduce(gcd, (abs(x) for x in vals), 0)
    return tuple(x//g for x in vals) if g else tuple(vals)
E = S.Matrix([integral(list(E.row(i))) for i in range(E.rows)])
found = set()
for k in range(1,5):
    for supp in combinations(range(21),k):
        for active in combinations(range(3),k-1):
            M = E[list(active),list(supp)]
            if k == 1:
                v = [S.Integer(1)]
            else:
                v = [(-1)**j * M[:,[i for i in range(k) if i!=j]].det() for j in range(k)]
            if all(x<0 for x in v):
                v = [-x for x in v]
            if not all(x>0 for x in v):
                continue
            y = S.zeros(21,1)
            for i,x in zip(supp,v):
                y[i] = x
            if any(x<0 for x in E*y):
                continue
            found.add(integral(Ti*y))
assert found == set(map(tuple,given)), (len(found),len(given),found-set(map(tuple,given)))
positions = [(i,j) for i in range(6) for j in range(i,6)]
def gram(row):
    Q = S.zeros(6)
    for (i,j),x in zip(positions,row):
        Q[i,j] = Q[j,i] = x
    return Q
dets = []
for ray in sorted(found):
    Q = gram(ray)
    minors = [int(Q[:k,:k].det()) for k in range(1,7)]
    assert min(minors)>0
    vals = A*S.Matrix(ray)
    assert min(vals)>=0
    active = [i for i,x in enumerate(vals) if x==0]
    assert A[active,:].rank()==20
    dets.append(minors[-1])
Q0 = S.Matrix([[130,61,-44,-36,-50,-18],[61,131,-36,26,-62,17],[-44,-36,153,-55,-33,67],[-36,26,-55,160,33,34],[-50,-62,-33,33,176,-83],[-18,17,67,34,-83,183]])
q0 = S.Matrix([Q0[i,j] for i,j in positions])
assert min(A*q0)>0
assert all(Q0[:k,:k].det()>0 for k in range(1,7))
out = dict(source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(), ambient_dimension=21, walls=24, complete_extreme_rays=len(found), all_positive_definite=True, determinant_min=min(dets), determinant_max=max(dets), interior_slack_min=int(min(A*q0)), scope='Printed cone completely enumerated by supports of size at most four after an invertible rational coordinate change; Delaunay identification and other domains not checked.')
(ROOT/'deliverables/checks/delaunay_small_cone_check.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
