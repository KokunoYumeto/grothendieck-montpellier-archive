"""Finite test of pointed families over the binary field. Standard Python."""
from itertools import product
from functools import cache

# Each finite pointed set has * = 0. Each fibre is 0 or k.
obj=[(0,)+t for n in range(3) for t in product(range(2),repeat=n)]
@cache
def maps(A,B):
    result=[]
    for f in product(range(len(B)),repeat=len(A)-1):
        f=(0,)+f
        for v in product(*(range(1+A[x]*B[f[x]]) for x in range(len(A)))):
            result.append((A,B,f,v))
    return tuple(result)
def make(A):return (A,A,tuple(range(len(A))),A)
def after(g,f):
    A,B,p,u=f
    U,C,q,v=g
    assert U==B
    return A,C,tuple(q[x] for x in p),tuple(v[x]*y for x,y in zip(p,u))
def C(f):
    A,B,p,m=f
    return all(sum(A[x] for x,y in enumerate(p) if y==t)<=1 and
               all(not A[x] or m[x] for x,y in enumerate(p) if y==t)
               for t in range(1,len(B)))
def F(f):
    A,B,p,m=f
    return all(not B[t] or m[x] for x,t in enumerate(p))
def W(f):
    A,B,p,m=f
    return len(A)==len(B)==len(set(p)) and all(A[x]==B[t] for x,t in enumerate(p))
def rlp(i,q):
    A,B,*_=i
    X,Y,*_=q
    sq={(b,c) for b in maps(A,X) for c in maps(B,Y) if after(q,b)==after(c,i)}
    fl={(after(a,i),after(q,a)) for a in maps(B,X)}
    assert fl<=sq
    return len(sq),len(sq)-len(fl)
def rank(columns):
    pivots={}
    for v in columns:
        while v:
            k=v.bit_length()
            if k in pivots:v^=pivots[k]
            else:pivots[k]=v;break
    return len(pivots)
def push(i,h):
    A,B,p,u=i
    A1,Z,q,v=h
    assert A==A1 and C(i)
    lb=len(B)
    parent=list(range(lb+len(Z)))
    def root(x):
        while parent[x]!=x:x=parent[x]
        return x
    for x in range(len(A)):parent[root(lb+q[x])]=root(p[x])
    out={root(y) for y in range(len(parent))}-{root(0)}
    # Check the entire map from each sum over Z by dimensions and rank
    # in the quotient of the total vector space by the gluing relations.
    for t in out:
        xs=[x for x in range(len(A)) if root(p[x])==t and A[x]]
        ys=[y for y in range(lb) if root(y)==t and B[y]]
        zs=[z for z in range(len(Z)) if root(lb+z)==t and Z[z]]
        rel=[(u[x]<<p[x])^(v[x]<<(lb+q[x])) for x in xs]
        rr=rank(rel)
        assert rr==len(xs) and rank(rel+[1<<(lb+z) for z in zs])==rr+len(zs)
        n=len(ys)+len(zs)-rr
        if W(h): assert n%2==len(ys)%2
        if W(i): assert n%2==len(zs)%2
    if W(h): assert len(out)==len(B)-1==len({root(y) for y in range(lb)})-1
    if W(i): assert len(out)==len(Z)-1==len({root(lb+z) for z in range(len(Z))})-1
def pull(q,g):
    A,B,p,u=q
    Z,B1,h,v=g
    assert B==B1 and F(q)
    pairs=[(x,z) for x,t in enumerate(p) for z,t1 in enumerate(h) if t==t1]
    if W(g):assert len(pairs)==len(A)
    if W(q):assert len(pairs)==len(Z)
    for x,z in pairs:
        fibre={(a,b) for a in range(1+A[x]) for b in range(1+Z[z]) if u[x]*a==v[z]*b}
        assert len({b for a,b in fibre})==1+Z[z]
        n=len(fibre).bit_length()-1
        assert len(fibre)==1<<n
        if W(g):assert n%2==A[x]
        if W(q):assert n%2==Z[z]
arr=[f for A in obj for B in obj for f in maps(A,B)]
co=[f for f in arr if C(f)]
fi=[f for f in arr if F(f)]
tc=[f for f in co if W(f)]
tf=[f for f in fi if W(f)]
def check():
    A=(0,0);B=(0,1)
    i=next(f for f in maps(A,B) if f[2]==(0,1))
    r=next(f for f in maps(B,A) if f[2]==(0,1))
    assert after(r,i)==make(A) and W(after(i,r)) and not W(i) and not W(r)
    print('objects, maps, C, F, TC, TF',len(obj),len(arr),len(co),len(fi),len(tc),len(tf))
    # The projection and section to the zero family are natural.
    for f in arr:
        A,B,p,m=f
        zA=(A,A,tuple(range(len(A))),(0,)*len(A))
        zB=(B,B,tuple(range(len(B))),(0,)*len(B))
        assert W(zA) and after(zA,zA)==zA and after(f,zA)==after(zB,f)
        assert W((A,A,(0,)*len(A),(0,)*len(A)))==(len(A)==1)
    cc=po=pb=0
    for f in arr:
        A,B,p,m=f
        for D in obj:
            for g in maps(B,D):
                t=after(g,f);cc+=1
                assert not (C(f) and C(g)) or C(t)
                assert not (F(f) and F(g)) or F(t)
                assert sum(map(W,[g,f,t]))!=2
            if C(f):
                for h in maps(A,D):push(f,h);po+=1
            if F(f):
                for h in maps(D,B):pull(f,h);pb+=1
    print('compositions, pushouts, pullbacks',cc,po,pb)
    # The C/TF and TC/F tests include actual squares of the selected size.
    for I,Q in ((co,tf),(tc,fi)):
        checks=0
        for i in I:
            for q in Q:
                n,k=rlp(i,q)
                assert k==0
                checks+=n
        print('pairs and squares',len(I)*len(Q),checks)
if __name__=='__main__':check()
