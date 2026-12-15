from itertools import combinations_with_replacement,product
from math import prod
M=tuple(''.join(t) for t in combinations_with_replacement('012',3))
faces='aac ccd dae bbf fbe abg gge'.split()
P=['000']+[s for z in 'abcdefg' for s in ('0'+2*z,z+'0'+z)]+faces
def op(m,n):return ''.join(m[int(i)] for i in n)
def edge(z,i,j):return '0' if i==j else z[{'01':0,'12':1,'02':2}[i+j]]
def act(z,m):return ''.join(edge(z,m[i],m[j]) for i,j in [(0,1),(1,2),(0,2)])
def mul(a,b):return tuple(a[i] for i in b)
labels={'0':tuple(range(5)),'a':(1,2,3,4,0),'b':(4,1,0,3,2)}
for x,y,z in faces:
 labels.setdefault(z,mul(labels[x],labels[y]))
 assert labels[z]==mul(labels[x],labels[y])
def label(z,m):return labels[edge(z,'0',m[0])]
for z,m,n in product(P,M,M):
 assert act(z,m) in P and act(z,op(m,n))==act(act(z,m),n)
 assert label(z,op(m,n))==mul(label(z,m),label(act(z,m),n))
assert act('a0a','000')==act('a0a','111') and label('a0a','000')!=label('a0a','111')
def det(A):
 if not A:return 1
 return sum((-1)**j*a*det([r[:j]+r[j+1:] for r in A[1:]]) for j,a in enumerate(A[0]) if a)
D=det([[int(z==t)-int(x==t)-int(y==t) for t in 'abcdefg'] for x,y,z in faces])
assert abs(D)==1 and len(M)+len(P)+1==33
print('arrows',len(M)+len(P)+1,'action and cocycle triples',len(P)*len(M)**2,'integral edge determinant',D,'loop nonidentity')
