"""Reconstruct normalized chains integrally from the supplied finite category."""
from collections import Counter
from itertools import combinations, product
import numpy as np

sizes = [2,3,2,1,4,4,2,4,3,2]
hom = {}
end = {}
first = 5
for edge, size in zip(combinations(range(5),2),sizes):
    hom[edge] = list(range(first, first+size))
    end.update(dict.fromkeys(hom[edge],edge))
    first += size
arrays = {
    (0,1,2): [7,7,8,8,8,9,7,9], (0,1,3): [10,10,11,10,10,11,10,10],
    (0,2,3): [10,10,10,11,10,10,11,10,10,11,10,10],
    (1,2,3): [17,17,18,19,17,18,20,19,20,20,19,18,17,18,19,17],
    (1,2,4): [21,21,22,21,22,22,22,22,21,21,22,21],
    (1,3,4): [21,21,21,22,22,21,22,22], (2,3,4): [27,27,27,28,28,29,29,27]}
mul = {}
for i,j,k in combinations(range(5),3):
    pairs = list(product(hom[i,j],hom[j,k]))
    mul.update(zip(pairs,arrays.get((i,j,k),[12]*len(pairs)),strict=True))
chains = [[(i,) for i in range(5)]]
for n in range(1,5):
    words = []
    for verts in combinations(range(5),n+1):
        words.extend(product(*(hom[edge] for edge in zip(verts,verts[1:]))))
    chains.append(sorted(words,reverse=True))
def faces(word):
    if len(word)==1:
        a,b = end[word[0]]
        return [(b,), (a,)]
    return [word[1:]]+[word[:j]+(mul[word[j:j+2]],)+word[j+2:] for j in range(len(word)-1)]+[word[:-1]]
D = [None]
for n in range(1,5):
    b = np.zeros((len(chains[n-1]),len(chains[n])),dtype=object)
    for j,word in enumerate(chains[n]):
        for s,face in enumerate(faces(word)):
            b[chains[n-1].index(face),j] += (-1)**s
    D.append(b)
for a,b,c in chains[3]:
    assert mul[mul[a,b],c] == mul[a,mul[b,c]]
assert all(not (D[j]@D[j+1]).any() for j in range(1,4))
alpha = Counter()
for left,right,value in [([5],[15,16,17,19,21],1),([7,15],[23,26,27],1),([8,13],[24,28],-1),([11,18,24],[30],-1)]:
    alpha.update({pair:value for pair in product(left,right)})
y,z = Counter(),Counter()
for b,r in zip(range(13,17),[1,-2,-1,2]):
    for a,ra in [(5,1),(6,-1)]:
        y[a,b] = r*ra
        for c,s in zip(range(23,27),[3,-1,-1,-1]):
            for d,rd in [(30,1),(31,-1)]: z[a,b,c,d] = r*ra*s*rd
vec = lambda f,n: np.array([f[w] for w in chains[n]],dtype=object)
assert not (vec(alpha,2)@D[3]).any()
assert not (D[2]@vec(y,2)).any() and not (D[4]@vec(z,4)).any()
cup = Counter({w:alpha[w[:2]]*alpha[w[2:]] for w in chains[4]})
assert vec(alpha,2)@vec(y,2)==vec(cup,4)@vec(z,4)==1
pivots=[]
for n in range(1,5):
    count=0
    while (abs(D[n])==1).any():
        i,j = np.argwhere(abs(D[n])==1)[0]
        a=D[n]
        D[n]=np.delete(np.delete(a-np.outer(a[:,j],a[i,:])*a[i,j],i,axis=0),j,axis=1)
        if n>1: D[n-1]=np.delete(D[n-1],i,axis=1)
        if n<4: D[n+1]=np.delete(D[n+1],j,axis=0)
        count+=1
    assert not D[n].any()
    pivots.append(count)
print('chains',list(map(len,chains)),'integral unit pivots',pivots,'pairings',1,1,'all triple associators and cocycle equations vanish')
