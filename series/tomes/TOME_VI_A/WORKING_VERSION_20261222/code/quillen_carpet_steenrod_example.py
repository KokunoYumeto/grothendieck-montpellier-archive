# A class x of degree 2 modulo 2 on which all Steenrod operations of positive degree vanish and which is not dual to a submanifold.
# X = L1 x L2 x S1 x S1 x S2,  Li = L^3(4).  Cohomology mod 2 as a commutative algebra with basis monomials.
# generators: t1,t2 (deg 1), w1,w2 (deg 2), s1,s2 (deg 1), al (deg 2); all squares are zero (t_i^2 = 0 because 4 | order, w_i^2 = 0 in dim 3)
from itertools import combinations, product
gens=['t1','w1','t2','w2','s1','s2','al']; deg=dict(t1=1,w1=2,t2=1,w2=2,s1=1,s2=1,al=2)
basis=[frozenset(c) for r in range(8) for c in combinations(gens,r)]
D=lambda m: sum(deg[g] for g in m)
def mul(a,b):
    r=set()
    for m in a:
        for n in b:
            if not (m&n): r^={m|n}
    return r
def d2(a):                       # second order Bockstein: derivation with t_i -> w_i
    r=set()
    for m in a:
        for i in ('1','2'):
            if 't'+i in m and 'w'+i not in m: r^={(m-{'t'+i})|{'w'+i}}
    return r
M=lambda *g: {frozenset(g)}
x=M('t1','s1')^M('t2','s2')^M('al')
assert mul(x,x)==set()
# x~^2 = 2q for the lift x~ = t1 s1 + t2 s2 + al to Z/4: q is the sum of the products of the pairs
q=M('t1','s1','t2','s2')^M('al','t1','s1')^M('al','t2','s2')
B4=[m for m in basis if D(m)==4]
print('dim H^4 =',len(B4),' x*q =',[sorted(m) for m in mul(x,q)])
# reductions of integral classes in degree 4: kernel of d2 (all torsion of H^*(X;Z) has order 4)
import itertools
def rank_kernel(vecs,f):
    rows=[]; 
    piv={}; ker=[]
    for v in vecs:
        img=set(f({v})); combo={v}
        while img:
            p=max(img,key=lambda m:sorted(m))
            if p in piv:
                i2,c2=piv[p]; img^=i2; combo^=c2
            else:
                piv[p]=(set(img),set(combo)); break
        else: ker.append(combo)
    return ker
ker=rank_kernel(B4,d2)
print('dim of the reductions of integral classes in H^4:',len(ker))
# is x*q in x*ker ?
target=mul(x,q); span=[mul(x,k) for k in ker]
piv={}
for v in span:
    v=set(v)
    while v:
        p=max(v,key=lambda m:sorted(m))
        if p in piv: v^=piv[p]
        else: piv[p]=set(v); break
v=set(target)
while v:
    p=max(v,key=lambda m:sorted(m))
    if p in piv: v^=piv[p]
    else: break
print('x*q lies in x*(reductions of integral classes):', not v)
# the same with a class for which the condition is fulfilled, as a control: x' = t1 s1 + al on the same manifold
xp=M('t1','s1')^M('al'); qp=M('al','t1','s1')
v=set(mul(xp,qp)); print('control x\' = t1 s1 + al: x\'q\' =',v)
