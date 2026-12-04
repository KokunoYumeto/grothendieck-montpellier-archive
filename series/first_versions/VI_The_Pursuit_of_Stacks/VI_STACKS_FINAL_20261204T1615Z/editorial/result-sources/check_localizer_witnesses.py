from itertools import combinations
def sphere(n):
    faces=set()
    for i in range(n):
        for pole in ('N','S'):
            tri=(pole,i,(i+1)%n)
            for k in range(1,4):
                faces.update(frozenset(s) for s in combinations(tri,k))
    return faces
def image(s,seq):
    return frozenset(seq[v] if isinstance(v,int) else v for v in s)
for n in (3,4,6,8):
    s=sphere(n)
    print(n,len(s),sum(a<=b for a in s for b in s))
L=sphere(6)
K=sphere(3)
inner=sum(a<=b for a in L for b in L)+sum(a<=b for a in K for b in K)
for seq in [(0,0,1,1,2,2),(0,1,2,0,1,2)]:
    n=sum(image(a,seq)<=b for a in L for b in K)
    print(seq,n)
    inner+=n
print('total P morphisms',inner)
