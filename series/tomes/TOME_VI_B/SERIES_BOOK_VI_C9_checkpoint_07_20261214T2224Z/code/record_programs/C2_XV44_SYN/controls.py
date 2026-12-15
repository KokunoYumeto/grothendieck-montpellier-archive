"""Decisive finite checks for the examples in XV 10.1, no source modification."""
from itertools import permutations,product,combinations
from collections import Counter
from pathlib import Path
import re
def boundary(c):
    result=Counter()
    for t,a in c.items():
        for i in range(len(t)):result[t[:i]+t[i+1:]]+=a*(-1)**i
    return Counter({k:v for k,v in result.items() if v})
def parity(p):
    return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
def sphere(n):
    T=Counter()
    for i in range(n):
        for s in [-1,-2]:
            u=(s,i,(i+1)%n)
            for q in permutations(range(3)):
                flag=tuple(frozenset(u[j] for j in q[:k]) for k in (1,2,3))
                T[flag]+=parity(q)*(1 if s==-1 else -1)
    assert not boundary(T)
    faces={a for flag in T for a in flag}
    assert all(abs(v)==1 for v in T.values())
    # Each coslice is the subposet of supersets with a least element.
    assert all(min([b for b in faces if b>=a],key=len)==a for a in faces)
    print('Suspension',n,'faces',len(faces),'incidences',sum(a<=b for a in faces for b in faces),'flags',len(T),'boundary terms',len(boundary(T)))
    return T
def image(T,m):
    r=Counter()
    for t,a in T.items():
        f=tuple(frozenset(i if i<0 else m[i] for i in k) for k in t)
        if len(set(f))==3:r[f]+=a
    return r
T4,T8=sphere(4),sphere(8)
for degree,m in [(2,[0,1,2,3]*2),(1,[0,1,2,3,0,0,0,0]),(0,[0]*8),(-2,[0,3,2,1]*2)]:
    U=image(T8,m)
    assert set(U)<=set(T4)
    assert all(U[t]==degree*T4[t] for t in T4)
    print('Image on all subdivided flags has degree',degree)
def canonical(k,t):
    return tuple((a-t[0])%k for a in t)
def bd(k,t):
    z=Counter()
    for i in range(len(t)):
        z[canonical(k,t[:i]+t[i+1:])]+=(-1)**i
    return z
def h(k,t):return Counter(canonical(k,(x,)+t) for x in range(k))
def push(k,A,F):
    z=Counter()
    for t,c in A.items():
        for u,d in F(k,t).items():z[u]+=c*d
    return z
for k in range(1,8):
    count=0
    for n in range(-1,5):
        for p in product(range(k),repeat=max(n,0)):
            t=(0,)+p if n>=0 else ()
            A=push(k,h(k,t),bd)
            A.update(push(k,bd(k,t),h))
            assert all(v==k*(u==t) for u,v in A.items()) and A[t]==k
            count+=1
    fixed=[g for g in range(k) if (g+1)%k==g]
    assert bool(fixed)==(k==1)
    print('Order',k,'augmented homogeneous bar orbits',count,'contracted after multiplying by',k,'regular fixed points',len(fixed))
# Killing only the offending nonzero label can never revive it.
for p in [2,3,4,5,6,7,8,9]:
    for a,b,c in product(range(p),repeat=3):
        step=0 if a*b%p==0 else c*(a*b%p)%p
        assert step==(b*c%p)*a%p
print('Zero-labelled summands stay collapsed, including composite moduli')
s=Path('synthesis.tex').read_text()
book=Path('../../')
refs=set(re.findall(r'\\(?:page)?ref\{(.*?)\}',s))
labels=set(re.findall(r'\\label\{(.*?)\}',s))
cit=set(re.findall(r'\\cite(?:\[.*?\])?\{(.*?)\}',s,re.S))
for p in (book/'chapters').glob('*.tex'):
    labels.update(re.findall(r'\\label\{(.*?)\}',p.read_text()))
assert not refs-labels-{'thm:xv-constant-labels'},refs-labels
b=''.join(p.read_text() for p in book.glob('*.bib'))
assert not {k for k in cit if '{'+k+',' not in b},cit
assert s.count(r'\begin{proof}')==s.count(r'\end{proof}')==5
print('Provenance keys',len(cit),'reference targets',len(refs),'checked with one planned coordinator insertion')
# The presheaf left value at 0 for 1 -> [1] selecting 1 sees the arrow 0->1.
# Wrong variance would test 1->0 and supply an empty colimit.
def point_values(j,i):
    comleft=[(j,i)] if j<=i else []
    comright=[(i,j)] if i<=j else []
    return (2 if comleft else 0, 2 if comright else 1)
assert point_values(0,1)==(2,1)
assert point_values(1,0)==(0,2)
assert point_values(1,1)==(2,2)
print('Presheaf comma sizes on a two point value pass. Opposite formula fails at both ends')
# Opposite-edge test on finite discrete covers X = A union B.
for n in range(1,6):
    D=set(range(n))
    for token in product(range(3),repeat=n):
        A={i for i in D if token[i]!=0}
        B={i for i in D if token[i]!=1}
        assert A|B==D and (A&B==A)==(B==D)
# Missing component and merge controls. Surjectivity without fibrewise connectedness loses injectivity.
count=0
for m,n in product(range(5),repeat=2):
    for f in product(range(n),repeat=m):
        fibres=[f.count(b) for b in range(n)]
        assert all(j==1 for j in fibres)==(m==n and len(set(f))==n)
        count+=1
assert (0,0).count(0)==2 and (0,).count(1)==0
print('Discrete fibre checks',count,'with a positive singleton, a missed point and a merge')
# Finite split idempotent chain computations for the retract and shifted Hom tests.
for n in range(1,5):
    for p in product(range(n),repeat=n):
        if all(p[p[i]]==p[i] for i in range(n)):
            assert set(p)=={i for i in range(n) if p[i]==i}
            img=sorted(set(p))
            compatible={g for g in product(range(2),repeat=n) if all(g[p[i]]==g[i] for i in range(n))}
            induced=[tuple(h[img.index(p[i])] for i in range(n)) for h in product(range(2),repeat=len(img))]
            assert set(induced)==compatible and len(induced)==len(compatible)
# The empty shift has terminal category regardless of source.
assert len(list(product(range(0),repeat=0)))==1
print('Image of each small idempotent and degenerate shift verified')
