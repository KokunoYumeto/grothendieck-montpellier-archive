"""Independent finite tests of the recognition, properness and span arguments."""
from itertools import product, combinations_with_replacement
from collections import Counter
from sympy import Matrix, eye

# In the Boolean square, 1 and 2 denote the two incomparable atoms.
s=range(4)
le=lambda i,j:i|j==j
ar={(a,b) for a,b in product(s,repeat=2) if le(a,b)}
ids={(i,i) for i in s}
def lift(i,p):
    a,b=i
    x,y=p
    return not (le(a,x) and le(b,y)) or le(b,x)
def right(c): return {p for p in ar if all(lift(i,p) for i in c)}
def left(f): return {i for i in ar if all(lift(i,p) for p in f)}
def comp(f,g): return {(a,d) for (a,b),(c,d) in product(g,f) if b==c}
def coc(a,b,c): return (c,b|c)
def pb(a,b,c): return (a&c,a)
tf=right(ar)
assert tf==ids and comp(tf,ar)==ar
nvalid=nproper=nmissing=nwrong=0
for choose in product((False,True), repeat=len(ar-ids)):
    w=ids|{f for f,t in zip(sorted(ar-ids),choose) if t}
    if any(sum(x in w for x in ((a,b),(b,c),(a,c)))==2
           for (a,b),(b1,c) in product(ar,repeat=2) if b==b1):
        continue
    nvalid+=1
    f=right(w)
    assert tf==w&f and comp(tf,w)==w
    po=all(coc(a,b,c) in w for (a,b) in w for c in s if le(a,c))
    assert po==(left(f)==w and comp(f,w)==ar)
    if not po:nmissing+=1
    # Compare the actual and misoriented right-properness tests.
    if po:
        rp=all(pb(a,b,c) in w for a,b in f for c,d in w if b==d)
        wrong=all(pb(a,b,c) in w for a,b in ar for c,d in w if b==d and (a&c,c) in f)
        if rp:nproper+=1
        if rp and not wrong:nwrong+=1
    if w==ids|{(0,1)}:
        assert (2,3) not in comp(f,w) and not lift((0,1),(2,3))
        assert coc(0,1,2)==(2,3) and (2,3) not in w
        print('Diamond control: both equalities true. Missing second factor (2,3).')
print('Diamond weak classes',nvalid,'missing second system',nmissing,'proper',nproper,'reject wrong orientation',nwrong)
assert nvalid>nproper>0 and nmissing>0

def simplex(n):
    return set(combinations_with_replacement(range(2),n+1))
for n in range(7):
    e=[{(i,)*(n+1)} for i in [0,1]]
    assert e[0] | e[1] <= simplex(n)
    assert not e[0] & e[1]
    assert simplex(n) & e[0] == e[0]
    if n:
        for j in range(n+1):
            horn=set().union(*[set(range(n+1))-{k} for k in range(n+1) if k!=j])
            assert horn
assert (0,1) in simplex(1) and (0,1)!=(1,1)
print('Interval through dimension 6: opposite endpoints have empty pullback, identity change preserves a point. Missing edge over (0,1).')

# Presheaves on 0->1 are functions. Compute the actual strings in the
# category of elements, including identities, to check the last vertex.
def functions(n,m): return product(range(m),repeat=n)
def catnum(f,t,k):
    vertices=[(0,j) for j in range(t)]+[(1,i) for i in range(len(f))]
    links={(x,x) for x in vertices}|{((0,j),(1,i)) for i,j in enumerate(f)}
    chains=[(v,) for v in vertices]
    for _ in range(k):
        chains=[p+(b,) for p in chains for a,b in links if p[-1]==a]
    return Counter((tuple(a for a,_ in p),p[-1][1]) for p in chains)
tested=wrong=0
for t,u in product(range(4),repeat=2):
    for f in functions(u,t):
        for k in range(5):
            c=catnum(f,t,k)
            possible=list(combinations_with_replacement(range(2),k+1))
            assert c==Counter((p,j) for p in possible for j in range((t,u)[p[-1]]))
            if c!=Counter((p,j) for p in possible for j in range((t,u)[p[0]])):wrong+=1
            tested+=1
assert wrong>0
print('Simplex strings checked',tested,'wrong endpoint rejected',wrong)

# Recover the exponent columns from the two words, then use matrices for
# permutation actions rather than the supplied loop on tuple powers.
def perm(*cycle):
    d=dict(zip(cycle,cycle[1:]+cycle[:1]))
    return Matrix(5,5,lambda i,j:int(d.get(j+1,j+1)==i+1))
def presentation(words,a,b):
    m=Matrix([[w.count(x)-w.count(x.upper()) for w in words] for x in 'ab'])
    assert abs(m.det())==1 and a!=eye(5)
    for w in words:
        q=eye(5)
        for ch in w: q=q*dict(a=a,b=b,A=a.T,B=b.T)[ch]
        assert q==eye(5)
    print('Presentation columns',m.tolist(),'det',m.det(),'relators hold')
presentation(['aaaaaBBB','bbbBABA'],perm(1,2,3,4,5),perm(1,5,3))
presentation(['aaBBB','bbb'+'bA'*5],perm(1,2)*perm(3,4),perm(1,3,5))
assert (perm(1,2,3,4,5)*perm(1,2,3))**2!=eye(5)
print('Control: changing the 3-cycle breaks the order-two relation.')

# Counts from the incidence graph of the finite collage rather than its formula.
edges=[('v',g) for g in 'ab' for _ in range(2)]
for k,w in enumerate(['aaaaaBBB','bbbBABA']):
    for j,ch in enumerate(w):
        x,y,z,h=(k,j,'x'),(k,j,'y'),(k,(j+1)%len(w),'x'),(k,'c')
        edges.extend([(x,y),(z,y),('v',x),(ch.lower(),y),('v',y),('v',y),(h,x),(h,y)])
nodes=set(sum((list(e) for e in edges),[]))
levels=[[(v,) for v in nodes]]
for n in range(3):
    levels.append([p+(y,) for p in levels[-1] for x,y in edges if p[-1]==x])
counts=list(map(len,levels))
assert counts==[35,124,90,0] and sum(counts[:2])==159 and sum(counts)==249
print('Nondegenerate chains by degree',counts,'arrows',sum(counts[:2]),'faces',sum(counts))
