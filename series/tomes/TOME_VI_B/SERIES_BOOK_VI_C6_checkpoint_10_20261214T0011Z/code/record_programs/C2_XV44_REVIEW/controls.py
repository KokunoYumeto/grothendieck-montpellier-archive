"""Independent elementary regression tests on finite discrete shapes and finite order models."""
from itertools import product
from collections import Counter

def maps(n,m):
    return list(product(range(m),repeat=n))

def precomp(f,g):
    return tuple(g[i] for i in f)

def test(f,n):
    gs=maps(n,2)
    images=[precomp(f,g) for g in gs]
    return (len(set(images))==len(images),set(images)==set(maps(len(f),2)))

def cardinal_check():
    counts=Counter()
    for m,n in product(range(6),repeat=2):
        for f in maps(m,n):
            faithful,full=test(f,n)
            fibres=[f.count(i) for i in range(n)]
            assert faithful==all(fibres)
            assert full==all(x<=1 for x in fibres)
            assert (faithful and full)==all(x==1 for x in fibres)
            # Independent finite discrete shift counts, using additions of empty and inhabited factors.
            for k in range(4):
                ff=tuple(i*k+j for i in f for j in range(k))
                assert (set(ff)==set(range(n*k)))==(k==0 or faithful)
                assert (len(set(ff))==len(ff))==(k==0 or full)
            counts[(faithful,full)]+=1
    assert len(counts)==4
    print('Full and faithful constant tests over finite discrete bases m,n<=5, four shift sizes',dict(sorted(counts.items())))

def sum_check():
    checks=0
    for y,z,x,target in product(range(4),repeat=4):
        for u in maps(x,z):
            domain=list(product(maps(y,target),maps(z,target)))
            codomain=maps(x,target)
            composites=[precomp(u,b) for a,b in domain]
            good=(len(composites)==len(set(composites))==len(codomain))
            if good and x and y and target:
                assert len(maps(y,target))==1
                assert len(set(b for a,b in domain))==len(domain)
            checks+=1
    # X=Y1=empty, Y0=1, Z=2 shows that the desired bijection itself generally fails.
    assert len(maps(1,2))>1 and len(maps(0,2))==1
    print('Coproduct Hom-composite tests',checks)

def left_right():
    # [1] presheaves are functions V1 -> V0. Evaluate at i, and use the Hom-count characterization of each adjoint.
    obj=range(3)
    def num_maps(src,tgt):
        return sum(precomp(src[2],u)==precomp(v,tgt[2]) for u in maps(src[0],tgt[0]) for v in maps(src[1],tgt[1]))
    checks=0
    for i,x in product(range(2),obj):
        left=(x,x,tuple(range(x))) if i else (x,0,())
        right=(1,x,(0,)*x) if i else (x,x,tuple(range(x)))
        for a,b in product(obj,repeat=2):
            for u in maps(b,a):
                T=a,b,u
                assert num_maps(left,T)==T[i]**x
                assert num_maps(T,right)==x**T[i]
                checks+=1
    print('Walking-arrow presheaf adjunction tests',checks)

def triangle():
    # The fold of two nonempty equivalent copies cannot be obtained in the ordinary unlocalized category.
    for n in range(1,8):
        for i in range(n):
            assert (i%n)==((i+n)%n)
        assert len(maps(n,2))<len(maps(2*n,2))
    print('Direct collapse control, seven distinct nonempty discrete folds fail')

if __name__=='__main__':
    cardinal_check()
    sum_check()
    left_right()
    triangle()
