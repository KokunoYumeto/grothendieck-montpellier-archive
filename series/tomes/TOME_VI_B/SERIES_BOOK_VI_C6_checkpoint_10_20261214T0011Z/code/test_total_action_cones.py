"""Exact controls on sparse integral chains of actual increasing injections."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

def tidy(t):
    return {a:c for a,c in t.items() if c}

def cone(previous,n):
    # Extend successively. Projection onto facet i replaces z_(i+1) by z_i.
    # Every earlier condition is preserved, including the adjacent one.
    poly=Counter()
    m=2**(n+1)-2
    for i in range(n+1):
        correction=Counter()
        for arrow,c in previous.items():
            marks=[-1]+[2*j+1 for j in arrow]+[m+1]
            g=[v-u-1 for u,v in zip(marks,marks[1:])]
            assert min(g)>0
            e=g[:i]+[g[i]-1,0]+g[i+1:]
            correction[tuple(e)]+=c
        for e,c in poly.items():
            correction[e[:i]+(e[i]+e[i+1],0)+e[i+2:]]-=c
        poly.update(correction)
        poly=Counter(tidy(poly))
    t=Counter()
    for e,c in poly.items():
        a=tuple(sum(e[:k+1])+k for k in range(n+1))
        t[a]+=c
    return tidy(t)

def restrict(t,indices):
    out=Counter()
    for a,c in t.items():
        out[tuple(a[i] for i in indices)]+=c
    return tidy(out)

def audit(t,n):
    m=2**(n+1)-2
    assert sum(t.values())==1
    assert all(len(a)==n+1 and 0<=a[0] and a[-1]<=m
               and all(u<v for u,v in zip(a,a[1:])) for a in t)
    comparisons=0
    for size in range(1,n+2):
        standard=restrict(t,range(size))
        for indices in combinations(range(n+1),size):
            if restrict(t,indices)!=standard:return False,indices
            comparisons+=1
    return True,comparisons

def discrete(n):
    arrows=[(i,i) for i in range(n)]
    def compose(f,g):
        assert g[1]==f[0]
        return g[0],f[1]
    assert all(compose(f,f)==f for f in arrows)
    triples=[(h,g,f) for h,g,f in product(arrows,repeat=3)
             if h[0]==g[1] and g[0]==f[1]]
    assert all(compose(h,compose(g,f))==compose(compose(h,g),f) for h,g,f in triples)
    return dict(objects=n,arrows=len(arrows),composable_triples=len(triples),
                degree_zero_rank=n,augmentation_is_iso=n==1)

cases=[]
t={(0,):1}
for n in range(5):
    if n:
        old=t
        t=cone(old,n)
        assert restrict(t,range(n))=={tuple(2*j+1 for j in a):c for a,c in old.items()}
    ok,count=audit(t,n)
    assert ok
    bad=None
    if n:
        damaged=Counter(t)
        damaged[tuple(range(n+1))]+=1
        damaged[tuple(range(1,n+2))]-=1
        fails,bad=audit(tidy(damaged),n)
        assert not fails
    payload=json.dumps(sorted(t.items()),separators=(',',':')).encode()
    cases.append(dict(n=n,target=2**(n+1)-2,nonzero_coefficients=len(t),
        augmentation=sum(t.values()),all_injections_compared=count,
        coefficients_sha256=hashlib.sha256(payload).hexdigest(),
        altered_augmentation_one_failed_at=bad))
record=dict(utc=datetime.now(timezone.utc).isoformat(),cases=cases,
    discrete_categories=[discrete(i) for i in range(3)],
    scope="Exact finite controls, not a deduction for unbounded dimensions. The positive control is the point; the empty and discrete two-point categories fail the augmentation test.")
target=Path(__file__).resolve().parents[1]/"records/total_action_chapter/FINITE_CONTROLS.json"
target.write_text(json.dumps(record,indent=2)+"\n")
print(target.read_text())
