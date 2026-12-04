"""Exact finite certificate for the tetrahedral operation-image exposition.

Authored from the affine group law and the four displayed quotient maps.
No source checker or earlier writer certificate is imported.  SymPy's exact
Schreier--Sims algorithm supplies orders; an independent finite closure below
also enumerates the complete elementary permutation group.
"""
from itertools import product
from collections import deque, Counter
from pathlib import Path
import json
from sympy.combinatorics import Permutation, PermutationGroup

results = []
def check(name, condition, **data):
    assert condition, (name, data)
    results.append(dict(name=name, status="PASS", **data))

def fm(a, b):
    # Multiplication in F_2[w]/(w^2+w+1), in the basis (1,w).
    out = 0
    for k in range(2):
        if (b >> k) & 1:
            out ^= a << k
    return out ^ (7 if out & 4 else 0)

w = (1, 2, 3)
def am(a, b):
    return (a[0] ^ fm(w[a[1]], b[0]), (a[1] + b[1]) % 3)
def ai(a):
    return fm(w[-a[1] % 3], a[0]), -a[1] % 3
def ap(a, n):
    r = (0, 0)
    for _ in range(n): r = am(r, a)
    return r
def conj(a, b): return am(am(a, b), ai(a))
def comm(a, b): return am(am(am(a,b),ai(a)),ai(b))

A4 = list(product(range(4), range(3)))
E = [(a,b) for a,b in product(A4, repeat=2)
     if (a[1],b[1]) != (0,0) and am(a,b) != am(b,a)]
ei = {p:i for i,p in enumerate(E)}
check('Generating pairs and twelve lifts per nonzero multiplier',len(E)==96
      and set(Counter((a[1],b[1]) for a,b in E).values())=={12},pairs=len(E))
def closure(gens, multiply, one):
    found = {one}; queue = [one]
    for a in queue:
        for b in gens:
            c = multiply(a,b)
            if c not in found: found.add(c);queue.append(c)
    return found
check('Generation criterion checked against all 144 pairs', all(
    (len(closure([a,b],am,(0,0)))==12)==((a,b) in ei)
    for a,b in product(A4,repeat=2)),pairs=144)

def perm_from_pairs(f): return Permutation([ei[f(a,b)] for a,b in E])
p = perm_from_pairs(lambda a,b:(ai(a),b))
r = perm_from_pairs(lambda a,b:(ai(b),ai(a)))
c = perm_from_pairs(lambda a,b:(b,am(ai(b),ai(a))))
L = PermutationGroup(p,r,c)
check('Exact elementary Schreier--Sims order',L.order()==110592,order=int(L.order()))
base = [((0,1),(1,0)), ((0,1),(1,1)), ((0,1),(1,2)), ((1,0),(0,1))]
stab=L; factors=[]
for pair in base:
    factors.append(len(stab.orbit(ei[pair]))); stab=stab.stabilizer(ei[pair])
check('Old complete certificate stabilizer chain',factors==[96,72,4,4]
      and stab.order()==1,base=base,indices=factors)

# Explicit 4-factor common quotient.  Coordinates are ordered r,s,r+s,r-s.
chars=((1,0),(0,1),(1,1),(1,2))
T=list(product(range(3),repeat=2))
V=list(product(range(4),repeat=4))
def dot(a,b):return sum(x*y for x,y in zip(a,b))%3
def va(a,b):return tuple(x^y for x,y in zip(a,b))
def tm(t,v):return tuple(fm(w[dot(h,t)],a) for h,a in zip(chars,v))
zero=((0,0,0,0),(0,0))
def gm(a,b):return va(a[0],tm(a[1],b[0])),tuple((x+y)%3 for x,y in zip(a[1],b[1]))
def gi(a):
    nt=tuple(-x%3 for x in a[1]);return tm(nt,a[0]),nt
def gc(a,b):return gm(gm(a,b),gi(a))
def gp(a,n):
    z=zero
    for _ in range(n):z=gm(z,a)
    return z
X=((0,1,0,0),(1,0));Y=((1,0,1,1),(0,1))
G=closure([X,Y],gm,zero)
check('Four specified epimorphisms generate full common quotient',len(G)==2304
      and G==set(product(V,T)),order=len(G))
check('Common quotient has trivial center',sum(gm(g,X)==gm(X,g) and gm(g,Y)==gm(Y,g)
      for g in G)==1)
d=gm(gm(gm(X,Y),gi(X)),gi(Y))
derived=closure([gc(g,d) for g in G],gm,zero)
check('Derived group from actual commutator conjugates',derived=={(v,(0,0)) for v in V},
      order=len(derived),commutator=d[0],conjugacy_orbit=len({gc(g,d) for g in G}))
word=gm(gm(gi(X),gp(Y,3)),X)
check('Nielsen cube fixed inner word on common generators',gc(word,X)==gm(X,gp(Y,3))
      and gc(word,Y)==Y,word=word)
check('Nielsen cube identity on all 96 representations',all(
    conj(am(am(ai(a),ap(b,3)),a),a)==am(a,ap(b,3)) and
    conj(am(am(ai(a),ap(b,3)),a),b)==b for a,b in E),representations=96)

# The augmentation algebra is stored in nine bits, one per t in T.
ti={t:i for i,t in enumerate(T)}
def ringmul(a,b):
    z=0
    for i,t in enumerate(T):
        if a>>i&1:
            for j,u in enumerate(T):
                if b>>j&1:z^=1<<ti[((t[0]+u[0])%3,(t[1]+u[1])%3)]
    return z
def evaluate(a,h):
    z=0
    for i,t in enumerate(T):
        if a>>i&1:z^=w[dot(h,t)]
    return z
I=[a for a in range(512) if a.bit_count()%2==0]
ev={a:tuple(evaluate(a,h) for h in chars) for a in I}
check('Augmentation algebra is F4^4 by actual evaluation',len(set(ev.values()))==256)
J=511
proj=[J^sum(1<<ti[t] for t in T if dot(h,t)==0) for h in chars]
check('Four orthogonal augmentation projectors',all(ringmul(p,p)==p for p in proj)
      and all(ringmul(proj[i],proj[j])==0 for i in range(4) for j in range(i))
      and __import__('functools').reduce(int.__xor__,proj)==(1^J),projectors=proj,
      evaluations=[ev[x] for x in proj])
check('Eight b_t basis vectors and translation rule',len(set(
    __import__('functools').reduce(int.__xor__,[1^(1<<i) for i in range(1,9) if bits>>(i-1)&1],0)
    for bits in range(256)))==256 and all(
    ringmul(1<<ti[u],1^(1<<ti[t]))==(1^(1<<ti[((t[0]+u[0])%3,(t[1]+u[1])%3)]))^(1^(1<<ti[u]))
    for u,t in product(T,repeat=2)))

GL=[m for m in product(range(3),repeat=4) if (m[0]*m[3]-m[1]*m[2])%3]
def linear(m,t):return ((m[0]*t[0]+m[1]*t[1])%3,(m[2]*t[0]+m[3]*t[1])%3)
def lm(m,v):
    out=[]
    for h in chars:
        row=((h[0]*m[0]+h[1]*m[2])%3,(h[0]*m[1]+h[1]*m[3])%3)
        if row in chars:out.append(v[chars.index(row)])
        else:
            j=chars.index(tuple(-x%3 for x in row));out.append(fm(v[j],v[j]))
    return tuple(out)
def phi(m,g):return lm(m,g[0]),linear(m,g[1])
check('All 48 linear intertwiners are the group-algebra permutations',all(
    lm(m,ev[a])==ev[sum(1<<ti[linear(m,t)] for i,t in enumerate(T) if a>>i&1)]
    for m in GL for a in I),linear_maps=len(GL),module_vectors=len(I))
check('Intertwiner covariance for all 48x9x256 inputs',all(
    lm(m,tm(t,v))==tm(linear(m,t),lm(m,v)) for m in GL for t in T for v in V))

# Parameterization of every epimorphism G -> A4: a coordinate and target auto.
def aa(u,lam,e,a):
    z,q=a;eps=1 if e==0 else 2
    nq=eps*q%3;nz=z if e==0 else fm(z,z)
    return fm(lam,nz)^fm(1^w[nq],u),nq
def ep(h,u,lam,e,g):return aa(u,lam,e,(g[0][h],dot(chars[h],g[1])))
epdata=[];pairs=[]
for h,u,lam,e in product(range(4),range(4),w,range(2)):
    epdata.append((h,u,lam,e));pairs.append((ep(h,u,lam,e,X),ep(h,u,lam,e,Y)))
check('Four kernels times 24 target automorphisms give exactly all 96 epis',
      len(set(pairs))==96 and set(pairs)==set(E))
ep_lookup={pair:data for pair,data in zip(pairs,epdata)}
def source_perm(f):
    nx,ny=f(X),f(Y)
    return Permutation([ei[(ep(*ep_lookup[pair],nx),ep(*ep_lookup[pair],ny))] for pair in E])
def wm(exps,g):return tuple(fm(w[k],x) for k,x in zip(exps,g[0])),g[1]
inner=[source_perm(lambda g,z=z:gc(z,g)) for z in (X,Y)]
inners=PermutationGroup(inner)
check('Faithful inner subgroup on 96 epis',inners.order()==2304)
Wgens=[source_perm(lambda g,j=j:wm(tuple(1 if k==j else 0 for k in range(4)),g)) for j in range(4)]
W=PermutationGroup(Wgens)
GLgens=[source_perm(lambda g,m=m:phi(m,g)) for m in [(0,1,1,0),(1,1,0,1),(2,0,0,1)]]
full=PermutationGroup(inner+Wgens+GLgens)
check('Full normalizer and automorphism permutation orders',W.order()==81 and
      PermutationGroup(GLgens).order()==48 and full.order()==995328,
      W_order=int(W.order()),linear_order=int(PermutationGroup(GLgens).order()),full_order=int(full.order()))
check('Elementary containment and index nine',all(full.contains(g) for g in [p,r,c])
      and full.order()//L.order()==9,index=9)
check('Explicit extra automorphism multiplies third coordinate by w',
      full.contains(Wgens[2]) and not L.contains(Wgens[2]),images=[wm((0,0,1,0),X),wm((0,0,1,0),Y)])
TW={tuple(dot(h,t) for h in chars) for t in T}
def coset(a):return frozenset(tuple((x+y)%3 for x,y in zip(a,b)) for b in TW)
reps=[(0,0,a,b) for a,b in T]
check('Nine explicit W/T cosets',len({coset(a) for a in reps})==9
      and set().union(*(coset(a) for a in reps))==set(product(range(3),repeat=4)),representatives=reps)
wi=(0,0,2,1)
inversion=source_perm(lambda g:wm(wi,phi((2,0,0,2),g)))
check('Central -I lift for the chosen four quotient representatives',
      inversion==perm_from_pairs(lambda a,b:(ai(a),ai(b))))
twist=source_perm(lambda g:wm(wi,g))
standard=PermutationGroup(inner+GLgens)
conjugated=PermutationGroup([twist*g*~twist for g in [p,r,c]])
check('Displayed cocycle conjugator gives standard affine subgroup',
      standard.order()==110592 and conjugated.order()==standard.order()
      and all(standard.contains(g) for g in conjugated.generators))

# Quotient actions and transitive stabilizers.
labels=sorted({(a[1],b[1]) for a,b in E});li={t:i for i,t in enumerate(labels)}
inner_quot=PermutationGroup([Permutation([li[linear(m,t)] for t in labels]) for m in GL])
lines=sorted({min(t,tuple(-x%3 for x in t)) for t in labels});linei={t:i for i,t in enumerate(lines)}
outer_quot=PermutationGroup([Permutation([linei[min(linear(m,t),tuple(-x%3 for x in linear(m,t)))] for t in lines]) for m in GL])
check('Marked quotient orders 48 and 24',inner_quot.order()==48 and outer_quot.order()==24)
check('Transitive actions and pair stabilizers',L.is_transitive() and full.is_transitive()
      and L.stabilizer(0).order()==1152 and full.stabilizer(0).order()==10368,
      elementary_pair_stabilizer=1152,full_pair_stabilizer=10368)

# Enumerate the entire older finite image by packed permutation composition.
genbytes=[bytes(g.array_form) for g in [p,r,c]]
translations=[bytes([*g,*range(96,256)]) for g in genbytes]
seen={bytes(range(96))};queue=[bytes(range(96))]
for a in queue:
    for table in translations:
        b=a.translate(table)
        if b not in seen:seen.add(b);queue.append(b)
check('Independent complete elementary permutation enumeration',len(seen)==110592,
      permutations=len(seen),generator_edges=3*len(seen))

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'certificate':'082 exact tetrahedral images','records':results,
                          'record_count':len(results)},indent=2)+'\n')
print(f'{len(results)} exact records PASS; {out}')
