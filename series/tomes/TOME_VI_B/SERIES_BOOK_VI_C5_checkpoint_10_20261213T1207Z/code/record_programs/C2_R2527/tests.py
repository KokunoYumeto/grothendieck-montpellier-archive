"""Independent finite tests for the two paragraphs. Only Python's standard library."""
from itertools import combinations, permutations, product
from collections import Counter

def linearized_posets(n):
    pairs = tuple(combinations(range(n),2))
    for flags in product((0,1),repeat=len(pairs)):
        R = {(i,i) for i in range(n)} | {uv for uv, flag in zip(pairs,flags) if flag}
        if all((i,l) in R for i,j in R for k,l in R if j==k):
            yield R

def trial25():
    # E=the fork with smaller endpoint a. The contraction above T is tested
    # without replacing either slice by a weakly equivalent model.
    E = 'abc'
    P = {i:int(i=='c') for i in E}
    R = {(i,j) for i in E for j in E if i==j or i=='a'}
    lifts = {i:[j for j in E if (i,j) in R and P[j]==1] for i in 'ab'}
    assert lifts=={'a':['c'],'b':[]}
    values = [[0],[0,1],[0]]
    sections = [(i,j,k) for i,j,k in product(*values) if i==0 and k==0]
    assert (len(sections),len(values[2]))==(2,1)
    # Endpoint inclusion into [1], strict product over two copies of the poset
    # 0<1. An opcartesian lift in the product is the identity in the second factor.
    assert [sum(1 for _ in product((0,1),repeat=int(i==1))) for i in (0,1)]==[1,2]
    for h in product(range(2),repeat=2):
        def le(x,y):
            return all(i<=j for i,j in zip(x,y))
        L = [k for k in product(range(2),repeat=2) if le(h,k)]
        assert [x for x in L if all(le(x,y) for y in L)]==[h]
    counts = Counter()
    for n in range(5):
        for A in linearized_posets(n):
            T=range(n)
            counts['posets']+=1
            for b in product((0,1),repeat=n):
                if any(b[i]>b[j] for i,j in A):
                    continue
                counts['bases']+=1
                Z = [(i,x) for i in T for x in E if b[i]==P[x]]
                L = {(u,v) for u,v in product(Z,repeat=2)
                     if (u[0],v[0]) in A and (u[1],v[1]) in R}
                def section(i):
                    return (i,'ac'[b[i]])
                assert all((section(i),section(j)) in L for i,j in A)
                assert all((section(u[0]),u) in L for u in Z)
                for t in T:
                    fibre = [u for u in Z if u[0]==t]
                    comma = [u for u in Z if (u[0],t) in A]
                    assert section(t) in fibre
                    assert all((section(t),u) in L for u in fibre)
                    assert all((section(u[0]),section(t)) in L for u in comma)
                    counts['slices']+=1
    print('R25 endpoint values 1 2, fork lifts',lifts,'fork limits 2 1')
    print('R25 posets in fixed linear orders with 0–4 points, monotone bases, slices',dict(counts))

def trial27():
    G = tuple(permutations(range(3)))
    def mul(a,b):
        return tuple(a[i] for i in b)
    def inv(a):
        return tuple(a.index(i) for i in range(3))
    unit = tuple(range(3))
    def label(h,k):
        return mul(k,inv(h))
    for h,k,l in product(G,repeat=3):
        assert mul(label(k,l),label(h,k))==label(h,l)
        assert (label(h,k)==unit)==(h==k)
        assert [a for a in G if label(h,a)==l]==[mul(l,h)]
        assert [a for a in G if label(a,k)==l]==[mul(inv(l),k)]
    pairs = tuple(product(G,repeat=2))
    for h,a,k,b in product(G,repeat=4):
        assert (a==mul(b,label(h,k)))==(mul(a,h)==mul(b,k))
        assert (mul(label(h,k),a)==b)==(mul(inv(a),h)==mul(inv(b),k))
    for h,a,g in product(G,repeat=3):
        assert mul(mul(g,a),h)==mul(g,mul(a,h))
        assert mul(inv(mul(a,g)),h)==mul(inv(g),mul(inv(a),h))
    for F in (lambda h,a:mul(a,h),lambda h,a:mul(inv(a),h)):
        assert all(sum(F(h,a)==s for h,a in pairs)==6 for s in G)
        assert all(F(s,unit)==s for s in G)
    print('R27 S3 labels, lifts and two comma actions checked on 216 triples each')
    print('R27 S3 two comma relations checked on 1296 pairs of objects each, six classes of six')
    # Enumerate arrows of the strict pullback on objects i. Distinct arrows in H
    # mapping to the same label remain distinct.
    C = range(4)
    arrows = {(i,u,j) for i,u,j in product(C,repeat=3) if (j-i)%4==2*u%4}
    comp = {frozenset(j for i,u,j in arrows if i==x) for x in C}
    assert comp=={frozenset([0,2]),frozenset([1,3])}
    for x in C:
        assert {u for i,u,j in arrows if i==j==x}=={0,2}
    assert {(i,j) for i,u,j in arrows if u==0}=={(x,x) for x in C}
    print('R27 C4 doubling',len(arrows),'arrows, two components, stabilizers {0,2}, four-point strict fibre')

if __name__=='__main__':
    trial25()
    trial27()
