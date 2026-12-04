"""Independent finite convention checks for unit008; no writer code imported.

The general arguments are read and audited separately.  These checks use a
nonabelian kernel to detect left/right, inverse, and twisting errors that the
triangle example alone would not expose.
"""
from itertools import permutations, product
from pathlib import Path
import json

S = list(permutations(range(3)))
def compose(p,q): return tuple(p[q[i]] for i in range(len(p)))
def inverse(p): return tuple(p.index(i) for i in range(len(p)))
mul = [[S.index(compose(a,b)) for b in S] for a in S]
inv = [S.index(inverse(a)) for a in S]
e = S.index((0,1,2))
def conj(k,a): return mul[mul[k][a]][inv[k]]
A = range(6)
right = {tuple(mul[x][a] for x in A) for a in A}
normalizer = set()
centralizer = set()
for f in permutations(A):
    fi = inverse(f)
    conjugates = {compose(compose(f,r),fi) for r in right}
    if conjugates == right: normalizer.add(f)
    if all(compose(f,r)==compose(r,f) for r in right): centralizer.add(f)
aff = {(b,k): tuple(mul[b][conj(k,a)] for a in A) for b,k in product(A,repeat=2)}
assert len(set(aff.values())) == 36
assert set(aff.values()) == normalizer
assert len(centralizer) == 6
for b,k,c,l in product(A,repeat=4):
    assert compose(aff[b,k],aff[c,l]) == aff[mul[b][conj(k,c)],mul[k][l]]
for c,k in product(A,repeat=2):
    left_c = tuple(mul[c][a] for a in A)
    old_section = tuple(conj(k,a) for a in A)
    new_section = tuple(mul[c][conj(k,mul[inv[c]][a])] for a in A)
    assert compose(compose(left_c,old_section),inverse(left_c)) == new_section
    assert new_section[c] == c
    assert all(new_section[mul[a][b]] == mul[new_section[a]][conj(k,b)]
               for a,b in product(A,repeat=2))

# A=S3, Gamma=C2 acting by conjugation with a transposition; |B|=12.
tau = S.index((1,0,2))
def alpha(g,a): return a if g==0 else conj(tau,a)
B = list(product(A,range(2)))
def bm(p,q):
    a,g=p; b,h=q
    return mul[a][alpha(g,b)],(g+h)%2
assert all(bm(bm(p,q),r)==bm(p,bm(q,r)) for p,q,r in product(B,repeat=3))
Asub = [(a,0) for a in A]
Gsub = [(e,g) for g in range(2)]
omega_classes = {frozenset(bm(p,a) for a in Asub) for p in B}
q_classes = {frozenset(bm(p,g) for g in Gsub) for p in B}
assert len(omega_classes)==2 and len(q_classes)==6
def omega(p): return next(c for c in omega_classes if p in c)
def qclass(p): return next(c for c in q_classes if p in c)
def og(c):
    values={g for a,g in c}; assert len(values)==1
    return next(iter(values))
def qa(c):
    values={a for a,g in c}; assert len(values)==1
    return next(iter(values))
twisted_classes = {frozenset(((g,a),((g+1)%2,alpha(1,a))))
                   for g,a in product(range(2),A)}
assert len(twisted_classes)==6
def tc(g,a): return next(c for c in twisted_classes if (g,a) in c)
def ca(c): return next(a for g,a in c if g==0)
for c,d in product(twisted_classes,repeat=2):
    products=[]
    for g in range(2):
        a=next(a for h,a in c if h==g)
        b=next(b for h,b in d if h==g)
        products.append(ca(tc(g,mul[a][b])))
    assert products==[mul[ca(c)][ca(d)]]*2
for q,c in product(q_classes,twisted_classes):
    outcomes=set()
    for p in q:
        g=og(omega(p))
        a=next(a for h,a in c if h==g)
        outcomes.add(qa(qclass(bm(p,(a,0)))))
    assert outcomes=={mul[qa(q)][ca(c)]}
def coordinates(p): return og(omega(p)),qa(qclass(p))
def reconstruct_action(x,b):
    g,q=x; a,h=b
    return (g+h)%2,mul[q][ca(tc(g,a))]
assert len({coordinates(p) for p in B})==12
for p,b in product(B,repeat=2):
    assert coordinates(bm(p,b)) == reconstruct_action(coordinates(p),b)
# All equivariant self-arrows are left translations; their quotient arrows
# must satisfy the semilinear condition for the induced twisted group map.
arrow_pairs=set()
for c,h in B:
    u=tuple((h+g)%2 for g in range(2))
    v=tuple(mul[c][alpha(h,a)] for a in A)
    arrow_pairs.add((u,v))
    for q,a in product(A,repeat=2):
        assert v[mul[q][a]]==mul[v[q]][alpha(h,a)]
    for p in B:
        g,a=coordinates(p)
        assert coordinates(bm((c,h),p))==(u[g],v[a])
assert len(arrow_pairs)==12

# Reflection fixed points, collisions of origin sections, and conjugacy.
parity=[]
for n in range(3,21):
    reflections=[tuple((b-a)%n for a in range(n)) for b in range(n)]
    assert len(set(reflections))==n
    fixed=[sum(r[a]==a for a in range(n)) for r in reflections]
    sections=[reflections[(2*t)%n] for t in range(n)]
    classes={frozenset((b+2*c)%n for c in range(n)) for b in range(n)}
    if n%2:
        assert fixed==[1]*n and len(set(sections))==n and len(classes)==1
    else:
        assert fixed.count(0)==n//2 and fixed.count(2)==n//2
        assert len(set(sections))==n//2 and len(classes)==2
        assert all(sections[t]==sections[(t+n//2)%n] for t in range(n))
    for b,c in product(range(n),repeat=2):
        t=tuple((a+c)%n for a in range(n))
        assert compose(compose(t,reflections[b]),inverse(t))==reflections[(b+2*c)%n]
    parity.append({'n':n,'fixed_counts':fixed,'origin_sections':len(set(sections)),
                   'translation_conjugacy_classes':len(classes)})

# Pullback of C4 -> C2 along itself: no original section, eight new elements.
assert all((2*a)%4!=0 for a in (1,3))
pullback={(a,b) for a,b in product(range(4),repeat=2) if (a-b)%2==0}
f=lambda e,b: ((2*e+b)%4,b)
assert {f(e,b) for e,b in product(range(2),range(4))}==pullback
for e,b,ee,bb in product(range(2),range(4),range(2),range(4)):
    assert f((e+ee)%2,(b+bb)%4)==tuple((x+y)%4 for x,y in zip(f(e,b),f(ee,bb)))

# Contracted addition and inverse from explicit equivalence classes.
contracted=[]
for n in (2,3,5):
    sum_classes={frozenset(((p+a)%n,(q-a)%n) for a in range(n))
                 for p,q in product(range(n),repeat=2)}
    inv_classes={frozenset(((p+a)%n,(q+a)%n) for a in range(n))
                 for p,q in product(range(n),repeat=2)}
    assert len(sum_classes)==len(inv_classes)==n
    assert all(len({(p+q)%n for p,q in c})==1 for c in sum_classes)
    assert all(len({(p-q)%n for p,q in c})==1 for c in inv_classes)
    for a,b,c in product(range(n),repeat=3):
        assert ((a+b)%n+c)%n==(a+(b+c)%n)%n
    contracted.append({'n':n,'pairs':n*n,'classes':n})

report={'S3_holomorph_order':len(normalizer),'regular_centralizer_order':len(centralizer),
        'nonabelian_semidirect_order':len(B),'nonabelian_torsor_arrows':len(arrow_pairs),
        'nonabelian_twisting_checks':'all representatives, products, actions and arrows',
        'reflection_parity':parity,'cyclic_pullback_order':len(pullback),
        'abelian_contracted_sums':contracted,
        'scope':'independent finite convention certificate; general proof audited separately'}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='reflection_parity'}))
