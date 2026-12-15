#!/usr/bin/env python3
"""Fresh reconstruction from the attached simplicial cell definitions.

No imported predecessor code. Source-aware referee: the source proof was read
before this independent implementation. Finite checks do not prove all degrees.
0 denotes the idempotent a, 1 the monoid unit.
"""
import itertools
import json
from pathlib import Path
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

OUT=Path('SERIES_BOOK_I/TOME_I_A/records/NERVE_DEFECTS_CELL_CHECKS.json')

def maps(n,m):
    return itertools.combinations_with_replacement(range(m+1),n+1)

def base(word): return ('b',tuple(word))

def restrict(obj,alpha):
    tag,data=obj
    if tag=='b':
        return base(tuple(min(data[alpha[i]:alpha[i+1]],default=1)
                          for i in range(len(alpha)-1)))
    comp=tuple(data[j] for j in alpha)
    dim=2 if tag=='x' else 3
    missing=set(range(dim+1))-set(comp)
    if not missing:
        return (tag,comp)
    if tag=='x':
        return base((1,)*(len(alpha)-1))
    possibilities=[]
    for omitted in missing:
        face=('x',(0,1,2)) if (tag=='y' and omitted in (0,1)) or (tag=='z' and omitted==0) else base((1,1) if tag=='y' else (0,1))
        reduced=tuple(j-(j>omitted) for j in comp)
        possibilities.append(restrict(face,reduced))
    assert all(p==possibilities[0] for p in possibilities), (obj,alpha,possibilities)
    return possibilities[0]

def objects(n):
    answer=[base(w) for w in itertools.product((0,1),repeat=n)]
    for tag,d in [('x',2),('y',3),('z',3)]:
        if n>=d:
            answer.extend((tag,a) for a in maps(n,d) if len(set(a))==d+1)
    return answer

def ell(obj):
    tag,data=obj
    if tag=='b':return obj
    return restrict(base((1,1) if tag=='x' else (1,1,1) if tag=='y' else (0,1,1)),data)

def category(n,flags=(True,True)):
    obs=objects(n); idx={o:i for i,o in enumerate(obs)}
    rel={(i,i) for i in range(len(obs))}
    for i,u in enumerate(obs):
        rel.add((i,idx[ell(u)]))
        if u[0]=='b':
            for j,v in enumerate(obs):
                if v[0]=='b' and all(a<=b for a,b in zip(u[1],v[1])):
                    rel.add((i,j))
    z=('z',(0,1,2,3));sx=('x',(0,0,1,2));y=('y',(0,1,2,3))
    for a in maps(n,3):
        if flags[0]:rel.add((idx[restrict(z,a)],idx[restrict(sx,a)]))
        if flags[1]:rel.add((idx[restrict(z,a)],idx[restrict(y,a)]))
    # Transitive closure, including possible preorder identifications.
    for k in range(len(obs)):
        incoming=[i for i in range(len(obs)) if (i,k) in rel]
        outgoing=[j for j in range(len(obs)) if (k,j) in rel]
        rel.update((i,j) for i in incoming for j in outgoing)
    return obs,idx,rel

def name(obj):
    tag,data=obj
    if tag=='b':return ''.join('a' if j==0 else '1' for j in data) or '*'
    if tag=='x' and len(data)==4:
        return f's{next(i for i in range(3) if data[i]==data[i+1])}x'
    if tuple(data)==tuple(range(len(data))):return tag
    return tag+'['+','.join(map(str,data))+']'

def smith_cokernel(generators,relations):
    m=Matrix.hstack(*[Matrix(v) for v in relations]) if relations else Matrix.zeros(generators,0)
    s=smith_normal_form(m,domain=ZZ)
    diagonal=[abs(int(s[i,i])) for i in range(min(s.rows,s.cols)) if s[i,i]!=0]
    return {'free_rank':generators-len(diagonal), 'torsion':[x for x in diagonal if x>1],
            'relation_rank':len(diagonal),'nonzero_smith_diagonal':diagonal}

def analyze(flags):
    c2,i2,r2=category(2,flags);c3,i3,r3=category(3,flags)
    x=('x',(0,1,2)); ix=i2[x]
    under=[u for u in c2 if (i2[u],ix) in r2]
    comma=[w for w in c3 if restrict(w,(1,2,3)) in under]
    arrows=[(u,v) for u in comma for v in comma if u!=v and (i3[u],i3[v]) in r3]
    covers=[(u,v) for u,v in arrows if not any(t not in (u,v) and (i3[u],i3[t]) in r3 and (i3[t],i3[v]) in r3 for t in comma)]
    q={w:int(restrict(w,(0,1))==base((1,))) for w in comma}
    nz=[w for w in comma if q[w]]; nzi={w:i for i,w in enumerate(nz)}
    rel=[]
    for u,v in arrows:
        if q[u]:
            assert q[v]
            row=[0]*len(nz);row[nzi[v]]+=1;row[nzi[u]]-=1;rel.append(row)
    qcalc=smith_cokernel(len(nz),rel)
    aug=[1]*len(nz)
    assert all(sum(a*b for a,b in zip(aug,row))==0 for row in rel)
    # For this identity-or-zero coefficient, nonzero connected components are
    # an integral basis for the colimit; each basis maps to +1.
    adjacency={w:set() for w in nz}
    for u,v in arrows:
        if q[u] and q[v]:adjacency[u].add(v);adjacency[v].add(u)
    comps=[];seen=set()
    for w in nz:
        if w in seen:continue
        pending=[w];component=set()
        while pending:
            a=pending.pop()
            if a in component:continue
            component.add(a);pending.extend(adjacency[a]-component)
        seen.update(component);comps.append(sorted(map(name,component)))
    constrel=[];ci={w:i for i,w in enumerate(comma)}
    for u,v in arrows:
        row=[0]*len(comma);row[ci[v]]+=1;row[ci[u]]-=1;constrel.append(row)
    return {'extra_relation_families':dict(z_to_s0x=flags[0],z_to_y=flags[1]),
            'degree2_below_x':list(map(name,under)),
            'comma_objects':list(map(name,comma)),
            'comma_cover_relations':[(name(u),name(v)) for u,v in covers],
            'Q_values':{name(w):q[w] for w in comma},
            'Q_colimit':qcalc,'Q_integral_basis_components':comps,
            'Q_augmentation_on_component_basis':[1]*len(comps),
            'constant_colimit':smith_cokernel(len(comma),constrel)}

degree_checks=[]
cats={n:category(n) for n in range(6)}
for n in range(6):
    obs,idx,rel=cats[n]
    checks=0
    # Check every restriction of cells and generating/transitive order pairs
    # for all order maps down to levels <=n. Boundary consistency is checked
    # recursively by restrict, using every missing-face choice.
    for m in range(n+1):
        target,ti,tr=cats[m]
        for a in maps(m,n):
            images=[ti[restrict(o,a)] for o in obs]
            assert all((images[u],images[v]) in tr for u,v in rel)
            checks+=1
    antisymmetric=all(i==j or (j,i) not in rel for i,j in rel)
    degree_checks.append({'degree':n,'objects':len(obs),'order_pairs':len(rel),'restriction_maps_checked':checks,'poset':antisymmetric})

cases=[analyze(flags) for flags in [(True,True),(False,False),(True,False),(False,True)]]
assert len(cases[0]['comma_objects'])==7
assert cases[0]['Q_colimit']['free_rank']==2 and cases[0]['Q_colimit']['torsion']==[]
assert cases[0]['constant_colimit']['free_rank']==1
assert cases[1]['constant_colimit']['free_rank']==3
assert cases[2]['constant_colimit']['free_rank']==2
assert cases[3]['constant_colimit']['free_rank']==2
record={'author':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/sources',
 'method':'Fresh exact enumeration of simplicial cells, all order-map restrictions and generated preorders; no inherited code read or used. Source-aware implementation after reading the printed proof.',
 'limitations':'Degrees 0–5 are finite controls only. The all-degree zigzag proof is separately checked in the written review.',
 'degree_checks':degree_checks,'cases':cases}
OUT.write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'degree_checks':degree_checks,'cases':[{'relations':c['extra_relation_families'],'comma':len(c['comma_objects']),'constant_rank':c['constant_colimit']['free_rank'],'Q_rank':c['Q_colimit']['free_rank']} for c in cases]},indent=2))
