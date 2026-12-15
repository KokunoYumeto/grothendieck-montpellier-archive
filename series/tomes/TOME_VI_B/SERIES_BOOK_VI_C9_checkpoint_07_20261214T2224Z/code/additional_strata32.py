"""Tests independent of the alternating and reconstruction proofs."""
from itertools import product,permutations
from fractions import Fraction as F
from math import gcd
from collections import Counter

# The fork and the interval, using strict comma projection over an identity.
for m in [1,2,3]:
    V=range(m+1)
    edges={(a,b) for a,b in product(V,repeat=2) if a==0 or a==b}
    objs=sorted(edges)
    arrows={(a,b) for a,b in product(objs,repeat=2) if (a[0],b[0]) in edges and (a[1],b[1]) in edges}
    missing={(x,t) for x in objs for t in V if (x[0],t) in edges and not any(y[0]==t and (x,y) in arrows for y in objs)}
    assert len(missing)==m*(m-1)
    assert not any((y,u) not in edges for y,u in edges)
    print('branches',m,'missing',sorted(missing))
# Four-object flags and the corresponding nerves by alternating simplex counts.
for filled in [0,1]:
    E={(0,2),(0,3),(1,2),(1,3)}
    if filled:E.add((2,3))
    assert all((a,d) in E for a,b in E for c,d in E if b==c)
    layers=[{0},{1,2},{3}]
    levels=[{(a,b) for a in A for b in B if (a,b) in E} for A,B in [(layers[0],layers[1]),(layers[0],layers[2]),(layers[1],layers[2])]]
    flags=[(a,b,d) for a,b in levels[0] for c,d in levels[2] if b==c]
    tr=[(a,b,d) for a,b in E for c,d in E if b==c]
    assert [len(t) for t in levels]==[1,1,1+filled] and len(flags)==filled
    assert 4-len(E)+len(tr)==filled
    print('pair counts',[len(t) for t in levels],'flags',flags,'Euler',filled)
# Height and kernel of the homomorphisms fixing the base.
def compose(a,b):return a[0]+F(2)**a[1]*b[0],a[1]+b[1]
def inv(x):return -F(2)**(-x[1])*x[0],-x[1]
def conj(x,y):return compose(compose(x,y),inv(x))
for r in [F(n,8) for n in range(-9,10)]:
    for h in range(-6,7):
        g=(r,h)
        assert (conj(g,(1,0))==(2,0))==(h==1)
        if h==1:
            for i in range(-9,10):
                assert conj(g,(F(2)**i,0))==(F(2)**(i+1),0)
print('dyadic HNN heights tested',19*13)
# Two infinite permutations on the integers numbered from zero.
# A,B,C are labels congruent to 0,1,2. The second permutation maps
# 3k onto the kth element of A union B, and 3k+1,3k+2 onto C.
def permS(i):return i+1 if i%3==0 else i-1 if i%3==1 else i
def permD(i):
    a,b=divmod(i,3)
    return (3*(a//2)+a%2) if b==0 else 3*(2*a+b-1)+2
def inverseD(i):
    a,b=divmod(i,3)
    return 3*(2*a+b) if b!=2 else 3*(a//2)+1+a%2
for i in range(1200):
    assert inverseD(permD(i))==permD(inverseD(i))==permS(permS(i))==i
    assert (i%3==0)==(permS(i)%3==1)==(permD(i)%3!=2)
    for p in [2,3,5,7]:
        g=i%p
        a=lambda j,x:(x+g*(j%3==0))%p
        assert a(inverseD(i),3)==(3+g*(i%3!=2))%p
        assert a(permS(i),3)==(3+g*(i%3==1))%p
assert permD(3)!=permS(3) or permD(0)!=permS(0)
assert any((permS(i)%3!=2)!=(i%3==0) for i in range(30))
print('permutation and conjugacy controls passed, switched diagonal fails')
# Character calculation independently on permutations. Use the action on pair partitions for the quotient of S4.
S=list(permutations(range(4)))
m=lambda a,b:tuple(a[b[i]] for i in range(4))
D=[a for a in S if all((a[i]-a[(i+1)%4])%2==1 for i in range(4))]
assert len(D)==8 and all(m(a,b) in D for a in D for b in D)
parts={frozenset([frozenset(p[:2]),frozenset(p[2:])]) for p in S}
def sym(a):
    e=(-1)**sum(a[i]>a[j] for i in range(4) for j in range(i+1,4))
    u=sum(a[i]==i for i in range(4))-1
    v=sum(frozenset(frozenset(a[i] for i in x) for x in P)==P for P in parts)-1
    return [1,e,u,e*u,v]
def dih(a):
    t=(-1)**a[0];s=1 if (a[1]-a[0])%4==1 else -1
    return [1,t,s,t*s,sum(a[i]==i for i in range(4))-1-t]
for group,fn in [(S,sym),(D,dih)]:
    cols=list(zip(*(fn(x) for x in group)))
    gram=[[sum(a*b for a,b in zip(u,v)) for v in cols] for u in cols]
    assert gram==[[len(group)*int(i==j) for j in range(5)] for i in range(5)]
    assert sum(i*i for i in fn(group[0]))==len(group)
    print('group order',len(group),'rational character dimensions',sorted(fn(group[0])))

