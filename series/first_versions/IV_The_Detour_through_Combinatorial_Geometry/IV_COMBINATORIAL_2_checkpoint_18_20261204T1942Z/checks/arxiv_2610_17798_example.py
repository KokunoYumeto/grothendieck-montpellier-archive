"""Exact finite check of Gao--Gui Example 3.4, independently from Figure 1."""
from itertools import permutations, combinations

def inv(w):
    return sum(w[i]>w[j] for i,j in combinations(range(4),2))
def leq(x,y):
    return all(all(a<=b for a,b in zip(sorted(x[:k]),sorted(y[:k]))) for k in range(1,5))
def perm(s): return tuple(map(int,s))
x,y,c=map(perm,['1324','4231','3241'])
interval=sorted((w for w in permutations(range(1,5)) if leq(x,w) and leq(w,y)),key=lambda w:(inv(w),w))
atoms=[w for w in interval if inv(w)==inv(x)+1]
coatoms=[w for w in interval if inv(w)==inv(y)-1]
supports={w:frozenset(a for a in atoms if leq(a,w)) for w in interval}
assert inv(y)-inv(x)==4 and len(interval)==16 and len(atoms)==len(coatoms)==4
assert len(set(supports.values()))==16
assert all(leq(v,w)==(supports[v]<=supports[w]) for v in interval for w in interval)

# The paper's Figure 1 expresses a representative of f^c in the simple-root basis.
values={
 '1324':(0,0,0), '1342':(0,0,0), '1423':(0,1,1), '2314':(0,0,0), '3124':(0,0,0),
 '1432':(0,1,0), '2341':(0,0,0), '2413':(0,1,1), '3142':(0,0,0), '3214':(0,0,0), '4123':(1,1,1),
 '2431':(0,1,0), '3241':(0,0,0), '4132':(1,1,0), '4213':(1,1,1), '4231':(1,1,0)
}
values={perm(k):v for k,v in values.items()}
assert set(values)==set(interval)
labels={}
for w in interval:
    for i,j in combinations(range(4),2):
        z=list(w);z[i],z[j]=z[j],z[i];z=tuple(z)
        if z in values and inv(z)>inv(w):
            assert inv(z)-inv(w)==1
            diff=tuple(values[z][k]-values[w][k] for k in range(3))
            scalar=diff[i]
            assert diff==tuple(scalar if i<=k<j else 0 for k in range(3)),(w,z,diff)
            labels[w,z]=scalar
assert all(values[w]==(0,0,0) for w in interval if leq(w,c))
assert labels[c,y]==1
assert {''.join(map(str,a)):labels[x,a] for a in atoms}=={'1342':0,'1423':1,'2314':0,'3124':0}
print('Interval [1324,4231]: rank4, 16 elements, four atoms/four coatoms; exact support-order map identifies B4.')
print('Figure1: every root-section edge constraint verified; vanishes below3241; final-chain coefficient1; only atom1423 has positive value1.')
print('Theorem predictions in this example: section polytope tetrahedron; Richardson moment polytope four-cube; P_x,y(q)=1; H_x,y(q)=(1+q)^4.')
print('PASS')
