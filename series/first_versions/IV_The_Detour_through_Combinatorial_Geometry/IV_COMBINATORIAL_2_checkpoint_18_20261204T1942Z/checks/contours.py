"""Exact contour and class-product examples; ordinary Python, not formal proof."""
from itertools import permutations,product
from collections import Counter
from fractions import Fraction
from math import factorial
from pathlib import Path
import json

def comp(p,q):return tuple(p[q[i]] for i in range(len(p)))
def inv(p):return tuple(p.index(i) for i in range(len(p)))
def cycle_type(p):
    seen=set();lengths=[]
    for x in range(len(p)):
        if x in seen:continue
        cur=x;l=0
        while cur not in seen:seen.add(cur);l+=1;cur=p[cur]
        lengths.append(l)
    return tuple(sorted(lengths,reverse=True))
def sign(p):return (-1)**(len(p)-len(cycle_type(p)))
def cycle(n,letters):
    p=list(range(n))
    for a,b in zip(letters,letters[1:]+letters[:1]):p[a]=b
    return tuple(p)

contours={}
for n in range(2,9):
    endpoint=[{i,(i+1)%n} for i in range(n)]
    orientations=[];successors=[]
    for bits in product((0,1),repeat=n):
        origins=[(i+b)%n for i,b in enumerate(bits)]
        if len(set(origins))!=n:continue
        u=[None]*n
        for i,o in enumerate(origins):u[o]=next(iter(endpoint[i]-{o}))
        ue=tuple(origins.index(u[origins[i]]) for i in range(n))
        orientations.append(origins);successors.append((tuple(u),ue))
    assert len(orientations)==2
    assert (successors[0]==successors[1])==(n==2)
    edges={min((t,e),((t+e)%n,-e)) for t,e in product(range(n),(1,-1))}
    assert len(edges)==n
    incidence={edge:frozenset((edge[0],(edge[0]+edge[1])%n)) for edge in edges}
    assert all(sum(t in ends for ends in incidence.values())==2 for t in range(n))
    graph_actions=set()
    ordered=sorted(edges)
    for b,eps in product(range(n),(1,-1)):
        vp=tuple((b+eps*t)%n for t in range(n));ep=[]
        for t,e in ordered:
            t1=(b+eps*t)%n;e1=eps*e
            edge=min((t1,e1),((t1+e1)%n,-e1))
            ep.append(ordered.index(edge))
        graph_actions.add((vp,tuple(ep)))
    assert len(graph_actions)==2*n
    contours[n]={'vertices':n,'edges':len(edges),'orientations':2,'successor_images':len(set(successors)),
                 'distinct_graph_actions':len(graph_actions)}

square=[]
for kind in ('rotation','reflection'):
    for b in range(4):
        vp=tuple((b+(1 if kind=='rotation' else -1)*i)%4 for i in range(4))
        ep=tuple((i+b if kind=='rotation' else b-i-1)%4 for i in range(4))
        vt=all((vp[i]-i)%4 in (1,3) for i in range(4))
        et=all((ep[i]-i)%4 in (1,3) for i in range(4))
        square.append({'kind':kind,'b':b,'vertex_test':vt,'edge_test':et})
assert sum(r['vertex_test'] and r['edge_test'] for r in square)==2

classes={}
for n in range(2,6):
    sn=list(permutations(range(n)))
    classes[n]={str(k):v for k,v in sorted(Counter(cycle_type(p) for p in sn).items())}
    an={p for p in sn if sign(p)==1};remaining=set(an);acl=[]
    while remaining:
        p=min(remaining)
        cl={comp(comp(g,p),inv(g)) for g in an}
        assert cl<=remaining
        acl.append({'representative':p,'size':len(cl)})
        remaining-=cl
    classes[str(n)+'_alternating']=acl
assert [len(classes[n]) for n in range(2,6)]==[2,3,5,7]
assert sorted(c['size'] for c in classes['4_alternating'])==[1,3,4,4]

products={}
for n in range(4,8):
    sn=list(permutations(range(n)))
    cn=[p for p in sn if cycle_type(p)==(n,)]
    d=[p for p in sn if cycle_type(p)==tuple(sorted((n-2,2),reverse=True))]
    even={p for p in sn if sign(p)==1};odd=set(sn)-even
    cc={comp(p,q) for p,q in product(cn,repeat=2)}
    cd=Counter(comp(p,q) for p,q in product(cn,d))
    assert cc==even and set(cd)==odd
    factor=Fraction(len(cn)*len(d),factorial(n))
    for p,count in cd.items():
        fixed=sum(i==p[i] for i in range(n))
        assert count==factor*(2+Fraction(2*(fixed-1),n-1))
    products[n]={'cycle_class':len(cn),'two_cycle_class':len(d),'even_product_size':len(cc),
                 'odd_product_size':len(cd),'factorization_count_histogram':dict(sorted(Counter(cd.values()).items()))}
assert comp(cycle(4,[0,1,2,3]),comp(cycle(4,[0,1]),cycle(4,[2,3])))==cycle(4,[0,2])
assert comp(cycle(5,[3,4,0]),cycle(5,[0,1,2]))==cycle(5,[0,1,2,3,4])
assert comp(cycle(4,[3,2,1]),cycle(4,[1,0,2]))==comp(cycle(4,[0,1]),cycle(4,[2,3]))

result={'contours':contours,'square':square,'small_classes':classes,'derangement_products':products,
        'status':'All exact assertions passed. This is a bounded ordinary computation; the general proof is in the chapter and cited sources.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result['derangement_products']))
