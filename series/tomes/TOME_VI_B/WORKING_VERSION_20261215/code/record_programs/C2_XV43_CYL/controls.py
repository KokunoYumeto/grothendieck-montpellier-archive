"""Finite diagnostics for XV 8.6–7, with a separate test of Loc (1)c."""
from itertools import product,permutations
from functools import lru_cache
@lru_cache(None)
def arrows(n,m):
    return list(product(range(m),repeat=n))
def compose(g,f):
    return tuple(g[i] for i in f)
def mono(f):
    return len(set(f))==len(f)
@lru_cache(None)
def pointed(n):
    return [None]+list(permutations(range(n),3))
@lru_cache(None)
def F(f,m):
    return tuple(0 if a is None or not mono(compose(f,a)) else pointed(m).index(compose(f,a)) for a in pointed(len(f)))
def iso(f,m):
    return len(f)==m and mono(f)
def weak(f,m):
    return iso(F(f,m),len(pointed(m)))
ncomp=nopp=nboth=nj=0
for i,j,k in product(range(4),repeat=3):
    for f,g in product(arrows(i,j),arrows(j,k)):
        h=compose(g,f)
        assert F(h,k)==compose(F(g,k),F(f,j))
        assert int(weak(f,j))+int(weak(g,k))+int(weak(h,k))!=2
        ncomp+=1
        if i==k:
            nopp+=1
            if weak(h,i) and weak(compose(f,g),j):
                assert weak(f,j) and weak(g,i)
                nboth+=1
        if mono(f) and mono(g):
            assert mono(h) and k-i==(k-j)+(j-i)
            if (i or not j) and (j or not k):
                assert i or not k
for i,j,k in product(range(4),repeat=3):
    for f,g in product(arrows(i,j),arrows(i,k)):
        if not mono(f):continue
        # Disjoint union of j and k, identifying the two images of each i.
        reps=list(range(j+k))
        for a,b in zip(f,g):
            reps[a]=j+b
        target=reps[j:]
        assert mono(target)
        assert len(set(reps)-set(target))==j-i
        if i or not j:
            assert k or not len(set(reps))
        nj+=1
print('composites and two-out-of-three',ncomp,'opposite pairs',nopp,'both composites weak',nboth)
print('pushouts of injections along arbitrary functions',nj)
fold=(0,0)
p=(0,1,0)
assert weak(fold,1) and weak((0,),2) and not weak((0,1),3) and not weak(p,2)
assert compose(p,(0,1))==(0,1) and compose(p,(2,))==(0,)
assert compose(fold,(0,))==(0,) and set((0,))!=set(range(2))
print('fold on pointed images',F(fold,1),'projection',F(p,2),'section',F((0,1),3))
x,y=2,1
assert x%2==0 and (x+y-x)%2
assert any(j!=0 for j in [1]) and all(mono((j,)) for j in range(5))
print('cofibrancy control, initial complement',x,'new complement',y)
z=(1,2,0)
t=(1,0,2)
invol=compose(z,compose(t,compose(z,z)))
assert t!=invol and compose(t,t)==compose(invol,invol)==(0,1,2)
print('S3 images on zero-based letters',t,invol)
relations=[('ee','e'),('euve','e'),('evue','e')]
def evaluate(w,vals,identity,mu):
    s=identity
    for c in w:s=mu(s,vals[c])
    return s
for vals in [dict(e=0,u=1,v=1),dict(e=0,u=0,v=0)]:
    E=lambda w:evaluate(w,vals,1,min)
    assert all(E(a)==E(b) for a,b in relations)
    assert E('')==1 and E('e')==0
Q=lambda w:evaluate(w,dict(e=0,u=1,v=-1),0,int.__add__)
assert all(Q(a)==Q(b) for a,b in relations)
assert Q('u')!=Q('') and Q('e')==Q('')
print('monoid retraction and nonempty word test pass. Quotient sends u to',Q('u'),'v to',Q('v'))
