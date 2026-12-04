"""Independent finite calculations from the literal data in the supplied papers."""
from collections import Counter
from functools import lru_cache
from itertools import product
from sympy import Matrix, ZZ, zeros
from sympy.matrices.normalforms import smith_normal_form, hermite_normal_form

# The multiplication order on the second transformation is opposite.
rows = "002 002 010 202 202 202 212".split()
cols = "02200 41144 04034 03300 12211 40044 00334".split()
data = dict(zip("abcdefg", zip(rows, cols)))
data["1"] = ("012", "01234")
data.update({f"x{i}{j}": (str(i)*3, str(j)*5) for i,j in product(range(3),range(5))})
names = list(data)
lookup = {v:k for k,v in data.items()}
def compose(x, y):
    return "".join(x[int(i)] for i in y)
def mul(x, y):
    a,b = data[x]
    c,d = data[y]
    return lookup[compose(a,c),compose(d,b)]
table = {(x,y):mul(x,y) for x,y in product(names,repeat=2)}
def m(x,y):
    return table[x,y]
def u(x,y):
    return {(1,1):1,(1,2):1,(2,2):1,(4,1):1,(3,1):-1}.get(
        (int(data[x][1][0]),int(data[y][0][0])),0)
for x,y,z in product(names,repeat=3):
    assert m(m(x,y),z)==m(x,m(y,z))
    assert u(y,z)-u(m(x,y),z)+u(x,m(y,z))-u(x,y)==0
assert all(m(m(x,x),x)==m(x,x) for x in names)
print('CP2 monoid: 23 distinct actors, 12167 triples associative and cocycle-compatible.')
# Linear combinations of actors; scalar multiples can have either sign.
def vec(*terms):
    z=Counter()
    for t in terms: z[t.lstrip('-')] += -1 if t.startswith('-') else 1
    return z
p,q,r,t=vec('x00'),vec('c','-x00'),vec('1','-c'),vec('a','-x00')
gens=[[p],[q],[p,r],[t,t],[p]]
d=[None,[[vec('x10','-x00')]],[[vec('x03','-x00')],[vec('c','d','-g','-x00')]],
   [[vec('x00','-x20'),vec('b','e','-f','-x01')],[vec(),vec('a','-x00')]],
   [[vec('x02','-x00'),vec('x00','-x02')]]]
def combine(a,b):
    z=Counter()
    for x,c in a.items():
        for y,e in b.items(): z[m(x,y)]+=c*e
    return z
def basis(e):
    return hermite_normal_form(Matrix([[combine(vec(x),e)[y] for x in names] for y in names]))
bases=[[basis(e) for e in gs] for gs in gens]
ranks=[sum(A.cols for A in block) for block in bases]
D=[]
for n in range(1,5):
    columns=[]
    for j,B in enumerate(bases[n]):
        for col in B.columnspace():
            w=dict(zip(names,col))
            coords=[]
            for v,T in zip(d[n][j],bases[n-1]):
                image=combine(w,v)
                sol=T.gauss_jordan_solve(Matrix([image[y] for y in names]))[0]
                assert all(x.is_Integer for x in sol)
                coords.extend(sol)
            columns.append(Matrix(coords))
    D.append(Matrix.hstack(*columns))
for left,right in zip(D,D[1:]):
    assert left*right==zeros(left.rows,right.cols)
sranks=[]
for A in D:
    entries=[abs(x) for x in smith_normal_form(A,domain=ZZ).diagonal() if x]
    assert all(x==1 for x in entries)
    sranks.append(len(entries))
assert all(sranks[i-1]+sranks[i]==ranks[i] for i in [1,2,3])
assert ranks[0]-sranks[0]==1 and sranks[-1]==ranks[-1]
print('Integral projective terms:',ranks,'Smith ranks:',sranks,'all nonzero factors 1.')
@lru_cache(None)
def bar(n,j):
    e=gens[n][j]
    if n==0:return Counter({(a,()):c for a,c in e.items()})
    Z=Counter()
    for i,v in enumerate(d[n][j]):
        for a,c in v.items():
            for (b,word),s in bar(n-1,i).items():
                head=m(a,b)
                if head=='1':continue
                for h,k in e.items():
                    Z[h,(head,)+word]+=k*c*s
    return Counter({key:v for key,v in Z.items() if v})
def augment(Z):
    out=Counter()
    for (a,word),c in Z.items():out[word]+=c
    return {w:c for w,c in out.items() if c}
for n in [2,4]:
    chain=augment(bar(n,0))
    score=sum(c*u(*w[:2])*(u(*w[2:]) if n==4 else 1) for w,c in chain.items())
    print('Bar comparison degree',n,':',len(chain),'nonzero words, pairing',score)
    assert score==(-1 if n==2 else 1)
for n in range(2,18):
    M=zeros(n-1)
    for i in range(n-1):
        M[n-2,i]+=1; M[i,i]+=1
        if i:M[i-1,i]-=1
    factors=[abs(x) for x in smith_normal_form(M,domain=ZZ).diagonal()]
    assert factors==[1]*(n-2)+[n]
print('Moore boundary D_n: Smith factors 1,...,1,n for n=2,...,17.')
