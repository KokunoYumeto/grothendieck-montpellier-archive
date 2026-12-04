"""Exact finite examples for unit008; ordinary Python, not formal verification."""
from itertools import permutations, product
from pathlib import Path
import json

def compose(p,q):
    return tuple(p[q[i]] for i in range(len(p)))
def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))

group=list(permutations(range(3)))
index={g:i for i,g in enumerate(group)}
mul=lambda a,b:index[compose(group[a],group[b])]
right={tuple(mul(x,a) for x in range(6)) for a in range(6)}
normalizer=[]
centralizer=[]
for f in permutations(range(6)):
    fi=inverse(f)
    if {compose(compose(f,r),fi) for r in right}==right:
        normalizer.append(f)
    if all(compose(f,r)==compose(r,f) for r in right):
        centralizer.append(f)
assert len(normalizer)==36 and len(centralizer)==6

reflections={}
for n in range(3,13):
    fixed=[sum((b-a)%n==a for a in range(n)) for b in range(n)]
    assert all(c==1 for c in fixed) if n%2 else sorted(fixed)==[0]*(n//2)+[2]*(n//2)
    for b,c,a in product(range(n),repeat=3):
        assert (c+b-(a-c))%n==(b+2*c-a)%n
    classes={frozenset((b+2*c)%n for c in range(n)) for b in range(n)}
    assert len(classes)==(1 if n%2 else 2)
    reflections[n]={'fixed_counts':fixed,'translation_conjugacy_classes':len(classes)}

pullback={(a,b) for a,b in product(range(4),repeat=2) if (a-b)%2==0}
domain=list(product(range(2),range(4)))
phi=lambda p:((2*p[0]+p[1])%4,p[1])
assert {phi(p) for p in domain}==pullback
for p,q in product(domain,repeat=2):
    s=((p[0]+q[0])%2,(p[1]+q[1])%4)
    assert phi(s)==tuple((x+y)%4 for x,y in zip(phi(p),phi(q)))

contracted={c:[(a,b) for a,b in product(range(3),repeat=2) if (a+b)%3==c] for c in range(3)}
assert all(len(v)==3 for v in contracted.values())

semidirect=list(product(range(3),(1,-1)))
product_sd=lambda g,h:((g[0]+g[1]*h[0])%3,g[1]*h[1])
points=list(product((1,-1),range(3)))
act=lambda p,g:(p[0]*g[1],(p[1]+p[0]*g[0])%3)
for p in points:
    assert {act(p,g) for g in semidirect}==set(points)
    for g,h in product(semidirect,repeat=2):
        assert act(act(p,g),h)==act(p,product_sd(g,h))

result={'S3_holomorph_normalizer':len(normalizer),'S3_regular_centralizer':len(centralizer),
        'cyclic_reflections':reflections,'C4_pullback_size':len(pullback),
        'C3_contracted_sum':contracted,'twisted_triangle_action_checks':6**3,
        'status':'All assertions passed; an ordinary finite calculation, not a proof-assistant certificate.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
