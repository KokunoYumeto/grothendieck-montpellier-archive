"""Supplement to grid.js and sieve.js, using integral matrices in SymPy.
Run from any cwd. Output is compared against the replay/ subdirectory.
"""
from collections import Counter
from itertools import product, combinations_with_replacement
import json
from pathlib import Path
from sympy import Matrix
data = Path(__file__).parent / 'replay'
stats=Counter()
def lower(i): return (i-1, i, i+1) if i%2 else (i,)
def below(t): return set(product(*(lower(i) for i in t)))
def ends(A,lower_lookup):
    starts=set.intersection(A,*(lower_lookup[t] for t in A))
    finishes={t for t in A if A<=lower_lookup[t]}
    return starts, finishes
for a,b in product(range(2,9),repeat=2):
    stats['gridCount']+=1
    X=set(product(range(2*a+1),range(2*b+1)))
    down={t:below(t) for t in X}
    U={(i,j) for i,j in X if i in (0,2*a) or j in (0,2*b)}
    right={}
    for t in X:
        stats['pointCount']+=1
        i,j=t
        A=down[t]&U
        assert bool(A)==(min(i,2*a-i,j,2*b-j)<=1)
        if not A:continue
        S,F=ends(A,down)
        if not F:
            assert not S
            assert i in (1,2*a-1) and j in (1,2*b-1)
            E=[(x,y) for y in A for x in A&down[y] if x!=y]
            D=Counter(v for e in E for v in e)
            assert sorted(D.values())==[1,1,2,2,2]
            seen={min(A)}
            while True:
                T={v for e in E if seen.intersection(e) for v in e}
                if T<=seen:break
                seen |= T
            assert seen==A
            stats['noTerminal']+=1
        else:
            assert len(F)==1
            right[t]=F.pop()
    assert all(right[s] in down[right[t]] for t in right for s in down[t]&right.keys())
    V={(0,0),(0,1),(1,0)}
    for H,Y,sizes in [(V,U,[1,1]),(V|{(1,1)},X,[1,1,1,2,2])]:
        assert all(down[t].isdisjoint(H) for t in Y-H)
        Z=set.union(*(down[t] for t in H))&Y
        left={}
        counts=[]
        for z in Z:
            B={h for h in H if z in down[h]}
            starts,_=ends(B,down)
            assert len(starts)==1
            left[z]=starts.pop()
            if z not in H:counts.append(len(B))
        assert sorted(counts)==sizes
        assert all(left[s] in down[left[t]] for t in left for s in down[t]&left.keys())
        stats['adjointChecks']+=1
    if a==b==2:assert set(X)-right.keys()=={(1,1),(1,3),(3,1),(3,3),(2,2)}
replayed=json.loads((data/'grid.out').read_text())
assert all(v==stats[k] for k,v in replayed.items())
M=list(combinations_with_replacement(range(3),3))
L='abcdefg'
R='aac ccd dae bbf fbe abg gge'.split()
P=['000']+['0'+x+x for x in L]+[x+'0'+x for x in L]+R
assert len(set(P))==22 and len(M)+len(P)+1==33
def multiply(x,y):return tuple(x[i] for i in y)
def edges(z):
    x,y,w=z
    return (('0',x,w),(None,'0',y),(None,None,'0'))
def image(z,u):
    e=edges(z)
    return ''.join(e[u[i]][u[j]] for i,j in [(0,1),(1,2),(0,2)])
def cycles(*c):
    p=list(range(5))
    for i,j in zip(c,c[1:]+c[:1]):p[i-1]=j-1
    return tuple(p)
G={'0':cycles(),'a':cycles(1,2,3,4,5),'b':cycles(1,5,3)}
for x,y,z in R:
    assert G.setdefault(z,multiply(G[x],G[y]))==multiply(G[x],G[y])
assert G['e']==G['0']!=G['g']
def loop(z,u):return G[edges(z)[0][u[0]]]
for z,u,v in product(P,M,M):
    y=image(z,u)
    w=multiply(u,v)
    assert y in P and image(y,v)==image(z,w)
    assert loop(z,w)==multiply(loop(z,u),loop(y,v))
    stats['associativityAndCocycle']+=1
    if loop(z,w)!=multiply(loop(y,v),loop(z,u)):stats['wrongOrderFails']+=1
assert stats['wrongOrderFails']
assert image('a0a',(0,0,0))==image('a0a',(1,1,1))=='000'
assert loop('a0a',(0,0,0))!=loop('a0a',(1,1,1))
q={(0,1,2):1,(0,1,1):-1,(1,1,2):-1,(1,1,1):1}
def qrow(z,mul,basis):
    return [sum(c for t,c in q.items() if mul(t,z)==v) for v in basis]
Q=Matrix([qrow(m,multiply,M) for m in M])
assert Q*Q==Q and Q.rank()==3
B=[(0,0,2),(0,2,2),(0,1,2)]
for m in M:assert bool(Q.row(M.index(m)).norm())==(m in B)
def dets(laws):
    AB=Matrix([[int(x==t)+int(y==t)-int(z==t) for t in L] for x,y,z in laws])
    rows=[[1]+[0]*21]
    for z in laws:
        for m in B:rows.append(qrow(m,lambda t,v:image(image(z,t),v),P))
    return int(AB.det(method='domain-ge')),int(Matrix(rows).det(method='domain-ge'))
a,b=dets(R)
c,d=dets(R[:-1]+R[-2:-1])
assert (a,b,c,d)==(-1,-1,0,0)
r=json.loads((data/'sieve.out').read_text())
assert (int(r['abelianDet']),int(r['moduleDet']),int(r['negativeDet']))==(a,b,c)
assert r['tests']==r['cocycleTests']==stats['associativityAndCocycle']
assert r['arrows']==len(M)+len(P)+1 and r['P']==P
assert r['permutations']=={k:''.join(str(i+1) for i in v) for k,v in G.items()}
print(json.dumps(dict(stats,qrank=Q.rank(),relation_det=a,module_det=b,duplicate_relation=c,duplicate_module=d),indent=2,sort_keys=True))
