"""Exact finite checks of coset incidence, kernels and commuting symmetries.

This checks small models and left/right conventions. It is not a substitute
for the general subgroup arguments in the accompanying chapter.
"""
from collections import Counter, deque
from itertools import permutations
from pathlib import Path
import json

def mul(p,q): return tuple(p[q[i]] for i in range(len(p)))
def inv(p): return tuple(p.index(i) for i in range(len(p)))
def ident(n): return tuple(range(n))
def cyc(n,*xs):
    p=list(range(n))
    for a,b in zip(xs,xs[1:]+xs[:1]): p[a]=b
    return tuple(p)
def closure(gens,n):
    e=ident(n);ans={e};todo=[e]
    while todo:
        g=todo.pop()
        for a in gens:
            h=mul(g,a)
            if h not in ans:ans.add(h);todo.append(h)
    return frozenset(ans)
def conj(H,g): return frozenset(mul(mul(g,h),inv(g)) for h in H)
def subgroups(G,n):
    one=frozenset({ident(n)});ans={one};todo=[one]
    while todo:
        H=todo.pop()
        for g in G-H:
            K=closure(tuple(H)+(g,),n)
            if K not in ans:ans.add(K);todo.append(K)
    return sorted(ans,key=lambda H:(len(H),sorted(H)))
def cosets(G,H):
    blocks={frozenset(mul(g,h) for h in H) for g in G}
    blocks=sorted(blocks,key=lambda b:min(b))
    index={g:i for i,b in enumerate(blocks) for g in b}
    return blocks,index
def check(G,H,K,r,with_aut=True):
    n=len(r);e=ident(n)
    assert H<=K<=G and conj(H,r)==H and mul(r,r) in H and r not in H
    D,di=cosets(G,H);V,vi=cosets(G,K)
    rep=[min(b) for b in D]
    s=[vi[g] for g in rep];rev=[di[mul(g,r)] for g in rep]
    for j,b in enumerate(D):
        assert all(vi[g]==s[j] and di[mul(g,r)]==rev[j] for g in b)
        assert rev[j]!=j and rev[rev[j]]==j
    pairs=[(s[j],s[rev[j]]) for j in range(len(D))]
    cnt=Counter(pairs);loop=all(a==b for a,b in pairs)
    assert loop==(r in K)
    J=K&conj(K,r)
    assert J==K&conj(K,inv(r)) and H<=J
    assert (len(cnt)==len(D))==(r not in K and J==H)
    assert set(Counter(s).values())=={len(K)//len(H)}
    if not loop:
        assert set(cnt.values())=={len(J)//len(H)}
        assert all(len({b for a,b in pairs if a==v})==len(K)//len(J) for v in range(len(V)))
    adj=[set() for _ in V]
    for a,b in pairs:adj[a].add(b);adj[b].add(a)
    unseen=set(range(len(V)));components=[]
    while unseen:
        start=min(unseen);seen={start};todo=[start]
        while todo:
            v=todo.pop()
            for w in adj[v]-seen:seen.add(w);todo.append(w)
        unseen-=seen;components.append(seen)
    generated=closure(tuple(K)+(r,),n)
    assert len(components)==len(G)//len(generated)
    coreH=set(G);coreK=set(G)
    for g in G:coreH&=conj(H,g);coreK&=conj(K,g)
    kernelD={a for a in G if all(di[mul(a,g)]==j for j,g in enumerate(rep))}
    kernelV={a for a in G if all(vi[mul(a,min(b))]==j for j,b in enumerate(V))}
    assert kernelD==coreH and kernelV==coreK
    if len(cnt)==len(D): assert coreH==coreK
    L=closure(tuple(H)+(r,),n)
    assert len(L)==2*len(H)
    edges={frozenset((j,rev[j])) for j in range(len(D))}
    assert len(edges)==len(G)//len(L)
    aut_count=None
    if with_aut:
        actual=set()
        # An equivariant map is reconstructed from each possible image of H.
        # Well-definedness and incidence are checked on actual coset blocks.
        for q in rep:
            f={};valid=True
            for g in G:
                a,b=di[g],di[mul(g,q)]
                if a in f and f[a]!=b:valid=False;break
                f[a]=b
            if not valid or len(set(f.values()))!=len(D):continue
            if any(f[rev[j]]!=rev[f[j]] for j in range(len(D))):continue
            fv={}
            for j in range(len(D)):
                a,b=s[j],s[f[j]]
                if a in fv and fv[a]!=b:valid=False;break
                fv[a]=b
            if valid and len(set(fv.values()))==len(V): actual.add(tuple(f[j] for j in range(len(D))))
        predicted=set()
        for a in G:
            if conj(H,a)!=H or conj(K,a)!=K:continue
            if di[mul(mul(a,r),inv(a))]!=di[r]:continue
            predicted.add(tuple(di[mul(g,inv(a))] for g in rep))
        assert actual==predicted
        aut_count=len(actual)
    return dict(group_order=len(G),vertices=len(V),darts=len(D),edges=len(edges),
                components=len(components),loop=loop,simple=len(cnt)==len(D),
                dart_kernel=len(coreH),vertex_kernel=len(coreK),equivariant_automorphisms=aut_count)

report={'status':'PASS','scope':'Finite checks, not a proof of all groups','families':[],'examples':{}}
for n in (3,4):
    G=frozenset(permutations(range(n)));subs=subgroups(G,n);total=0
    for H in subs:
        for K in subs:
            if not H<=K:continue
            for r in G-H:
                if mul(r,r) in H and conj(H,r)==H:
                    check(G,H,K,r);total+=1
    report['families'].append({'group':f'S{n}','subgroups':len(subs),'valid_triples':total})
G=frozenset(permutations(range(3)));e=ident(3)
report['examples']['triangle']=check(G,frozenset({e}),closure([cyc(3,1,2)],3),cyc(3,0,1))
G=closure([cyc(5,0,1),cyc(5,2,3),cyc(5,3,4)],5)
K=closure([cyc(5,2,3),cyc(5,3,4)],5);H=closure([cyc(5,3,4)],5)
report['examples']['three_parallel_edges']=check(G,H,K,cyc(5,0,1))
generator=cyc(4,0,1,2,3)
G=closure([generator],4);H=frozenset({ident(4)})
report['examples']['two_disconnected_edges']=check(G,H,H,mul(generator,generator))
G=closure([cyc(6,0,1,2,3,4,5)],6);h=frozenset({ident(6)})
r=mul(mul(cyc(6,0,1,2,3,4,5),cyc(6,0,1,2,3,4,5)),cyc(6,0,1,2,3,4,5))
report['examples']['three_loops']=check(G,h,G,r)
G=frozenset(permutations(range(4)));H=closure([cyc(4,0,1)],4);r=cyc(4,2,3)
D,di=cosets(G,H);rep=[min(b) for b in D]
left_fixed=[j for j,g in enumerate(rep) if di[mul(r,g)]==j]
right_fixed=[j for j,g in enumerate(rep) if di[mul(g,r)]==j]
assert left_fixed and not right_fixed
report['examples']['left_right_reversal']={'left_fixed_cosets':len(left_fixed),'right_fixed_cosets':len(right_fixed)}
sigma=cyc(4,1,2);tau=mul(cyc(4,0,1),cyc(4,2,3));mon=closure([sigma,tau],4)
central=[p for p in permutations(range(4)) if mul(p,sigma)==mul(sigma,p) and mul(p,tau)==mul(tau,p)]
assert len(mon)==8 and set(central)=={ident(4),mul(cyc(4,0,3),cyc(4,1,2))}
assert {tau[1],tau[2]}=={0,3}
report['examples']['path_monodromy']={'monodromy_order':len(mon),'centralizer_order':len(central),'transitive':len({p[0] for p in mon})==4}
out=Path(__file__).with_suffix('.json');out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report))
