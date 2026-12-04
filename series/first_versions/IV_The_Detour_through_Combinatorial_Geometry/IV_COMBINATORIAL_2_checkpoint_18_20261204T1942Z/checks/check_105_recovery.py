"""Exhaustive independent check of the supplied K78-03 Remark M44."""
from itertools import permutations
from pathlib import Path
import json

identity=tuple(range(8))
u=tuple((x+1)%8 for x in range(8))
v=tuple((5*x+1)%8 for x in range(8))
def compose(p,q):return tuple(p[q[x]] for x in range(8))
def inverse(p):return tuple(p.index(x) for x in range(8))
def powers(p):
    out=[identity];q=p
    while q!=identity:
        out.append(q);q=compose(p,q)
    return out
C=set(powers(u));D=set(powers(v))
assert len(C)==len(D)==8 and C!=D
assert {p[0] for p in C}==set(range(8))
assert {p[0] for p in D}==set(range(8))
assert compose(v,v)==tuple((x+6)%8 for x in range(8))
H={tuple((a*x+b)%8 for x in range(8))
   for a in [1,3,5,7] for b in range(8)}
assert len(H)==32
odd_v={powers(v)[i] for i in [1,3,5,7]}
assert odd_v=={tuple((5*x+c)%8 for x in range(8))
              for c in [1,3,5,7]}
for a in [1,3,5,7]:
    for b in range(8):
        h=tuple((a*x+b)%8 for x in range(8))
        conjugate=compose(compose(h,v),inverse(h))
        assert conjugate==tuple((5*x+a-4*b)%8 for x in range(8))
        assert conjugate in odd_v
NC=set();ND=set();count=0
for h in permutations(range(8)):
    ih=inverse(h)
    if compose(compose(h,u),ih) in C:NC.add(h)
    if compose(compose(h,v),ih) in D:ND.add(h)
    count+=1
assert NC==H==ND
report={"status":"PASS","source":"Supplied K78-03 mathematical notes, Remark M44",
        "scope":"Abstract eight-element permutation set; no planar embedding claimed",
        "permutations_examined":count,"group_orders":[len(C),len(D)],
        "distinct_regular_cyclic_groups":True,
        "common_normalizer_order":len(H),
        "v_orbit_of_zero":[p[0] for p in powers(v)],
        "conjugation_formula":"h v h^-1(x)=5x+(a-4b) modulo8"}
Path(__file__).with_suffix(".json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
