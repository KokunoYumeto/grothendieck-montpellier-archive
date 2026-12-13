#!/usr/bin/env python3
"""Post-freeze independent review of printed Chapter 3 finite data.

Imports only this reviewer's earlier statement-only exact arithmetic module.
The chapter tables are inputs to be checked, not computation certificates.
"""
from pathlib import Path
from collections import deque, Counter
import importlib.util
import hashlib
import json
import re

BASE=Path('/workspace/scratch/ea71791ded4d')
CHAPTER=BASE/'TOME_IV/chapters/03_regular.tex'
TEXT=CHAPTER.read_text()
spec=importlib.util.spec_from_file_location('own_integral',BASE/'work_analysis/integral_models_independent/check_nine_models.py')
own=importlib.util.module_from_spec(spec);spec.loader.exec_module(own)

def integral_lengths():
    out=[]
    expected=[6,9,9,15,15,15,15,9,9]
    for case,L in zip(own.cases,expected):
        name,a,b,quad,counts=case
        ss,gs,invs,words,index=own.close_group(a,b)
        actual=max(map(len,words))
        assert actual==L and len(gs)==counts[-1]
        # Independent closure check of the whole last word ball.
        assert all(own.mm(s,g) in index for s in ss for g in gs)
        out.append({'model':name,'order':len(gs),'greatest_shortest_length':actual,
                    'sphere_sizes':dict(sorted(Counter(map(len,words)).items()))})
    return out

def finite_table(kind):
    label='rf:tab-small-four' if kind==4 else 'rf:tab-small-five'
    end=TEXT.index('\\label{'+label+'}')
    start=TEXT.rfind('\\begin{tabular}',0,end)
    part=TEXT[start:end]
    rows=[]
    pat=r'(\d+)&\\\(\(([^)]*)\)\\\)&\\\(\(([^)]*)\)\\\)&\\\(([^)]*)\\\)'
    for m in re.finditer(pat,part):
        rows.append((int(m[1]),tuple(map(int,m[2].split(','))),tuple(map(int,m[3].split(','))),set(map(int,m[4].split(',')))))
    assert [x[0] for x in rows]==list(range(12)),(label,len(rows))
    def add(x,y):return x^y if kind==4 else (x+y)%5
    def neg(x):return x if kind==4 else -x%5
    def mul(x,y):
        if kind==5:return x*y%5
        z=0
        while y:
            if y&1:z^=x
            y>>=1;x<<=1
            if x&4:x^=7
        return z
    def sub(x,y):return add(x,neg(y))
    def sm(xs):
        z=0
        for x in xs:z=add(z,x)
        return z
    pts=[r[1] for r in rows];idx={p:i for i,p in enumerate(pts)}
    alpha=2
    def s0(p):
        x,y,z=p
        return (sub(sub(sub(1,x),y),z),y,z)
    def s1(p):
        x,y,z=p;b=add(1,alpha)
        return (sub(y,mul(b,z)),add(x,mul(b,z)),z)
    def s2(p):x,y,z=p;return (x,z,y)
    perms=[tuple(idx[f(p)] for p in pts) for f in (s0,s1,s2)]
    objects=[r[2] for r in rows];adj=[r[3] for r in rows]
    assert all(i not in adj[i] and len(adj[i])==5 for i in range(12))
    def traceprod(u,v):return sm([mul(u[0],v[0]),mul(u[1],v[2]),mul(u[2],v[1]),mul(u[3],v[3])])
    def det(u,v):return sub(mul(u[0],v[1]),mul(u[1],v[0]))
    for i in range(12):
        if kind==4:
            a,b,c,d=objects[i]
            assert add(a,d)==1 and sub(mul(a,d),mul(b,c))==alpha
            actual={j for j in range(12) if j!=i and traceprod(objects[i],objects[j])==alpha}
        else:
            actual={j for j in range(12) if j!=i and det(objects[i],objects[j]) in {1,4}}
        assert actual==adj[i],(kind,i,actual,adj[i])
    E={frozenset((i,j)) for i in range(12) for j in adj[i]}
    assert len(E)==30
    base=frozenset((0,5));seen={base};todo=[base]
    while todo:
        e=todo.pop()
        for g in perms:
            h=frozenset(g[i] for i in e)
            if h not in seen:seen.add(h);todo.append(h)
    assert seen==E
    faces={frozenset((i,j,k)) for i in range(12) for j in adj[i] for k in adj[i]&adj[j]}
    assert len(faces)==20
    assert all(sum(e<=f for f in faces)==2 for e in E)
    assert all({frozenset(g[i] for i in f) for f in faces}==faces for g in perms)
    return {'field':kind,'points':12,'edges':len(E),'faces':len(faces),
            'all_displayed_rows_checked':True,'affine_generator_permutations':perms,
            'base_edge_orbit_is_complete_graph':True,'triangle_faces_and_edge_thinness':True}

def coset_table():
    p=13
    def can(g):
        g=tuple(v%p for v in g);u=pow(next(v for v in g if v),-1,p)
        return tuple(u*v%p for v in g)
    def mul(g,h):return can((g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]))
    def inv(g):return can((g[3],-g[1],-g[2],g[0]))
    I=can((1,0,0,1));x=can((0,1,12,0));y=can((1,2,5,11));a=can((1,10,5,12));z=inv(mul(x,y))
    def power(g,n):
        t=I
        for _ in range(n):t=mul(t,g)
        return t
    G={I};todo=[I]
    while todo:
        g=todo.pop()
        for h in (x,y):
            v=mul(g,h)
            if v not in G:G.add(v);todo.append(v)
    assert len(G)==1092
    U={power(z,i) for i in range(7)}
    def cos(g):return min(mul(g,u) for u in U)
    def double(g):return min(mul(u,mul(g,v)) for u in U for v in U)
    S={cos(g) for g in G};assert len(S)==156
    adj={s:{cos(mul(s,mul(u,x))) for u in U} for s in S}
    distances={cos(I):0};q=deque(distances)
    while q:
        s=q.popleft()
        for t in adj[s]:
            if t not in distances:distances[t]=distances[s]+1;q.append(t)
    assert sorted(Counter(distances.values()).items())==list(enumerate([1,7,21,56,63,8]))
    assert distances[cos(a)]==5
    end=TEXT.index('\\label{rf:tab-poly-cosets}')
    start=TEXT.rfind('\\begin{tabular}',0,end)
    rows=[]
    pat=r'(\d+)&\\\(\(([^)]*)\)\\\)&(\d+)&([^\\]+)\\\\'
    for m in re.finditer(pat,TEXT[start:end]):
        rows.append((int(m[1]),tuple(map(int,m[2].split(','))),int(m[3]),set(map(int,m[4].strip().split(',')))))
    assert [r[0] for r in rows]==list(range(24)),len(rows)
    repidx={r[1]:r[0] for r in rows};assert len(repidx)==24
    assert set(repidx)=={double(s) for s in S}
    for i,g,d,nb in rows:
        assert distances[cos(g)]==d
        actual={repidx[double(t)] for t in adj[cos(g)]}
        assert actual==nb,(i,actual,nb)
    word=I
    for g in [x,y,x,inv(y),x,y,x,inv(y),x,inv(y),x,y]:word=mul(word,g)
    assert word==can((1,1,0,1))
    path=I
    for g in [x,power(z,3),x,power(z,3),x,power(z,4),x,power(z,4),x]:path=mul(path,g)
    assert cos(path)==cos(a)
    axa=mul(a,mul(x,inv(a)))
    assert axa==can((1,2,0,12)) and distances[cos(axa)]==4 and repidx[double(axa)]==16
    return {'matrix_group':len(G),'cosets':len(S),'all_double_coset_rows':24,
            'distance_spheres':[1,7,21,56,63,8],'pair_distance':5,
            'displayed_generation_word_verified':True,'displayed_length_five_path_verified':True,
            'paired_edge_nonincidence_witness_verified':True}

if __name__=='__main__':
    result={'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
            'exposure':'New code after strict statement-only freeze and complete chapter reading; not claimed pre-exposure.',
            'chapter_sha256':hashlib.sha256(CHAPTER.read_bytes()).hexdigest(),
            'integral_word_bounds':integral_lengths(),
            'small_field_maps':[finite_table(4),finite_table(5)],
            'coset_distance_table':coset_table()}
    out=BASE/'TOME_IV/records/regular_review_certificate.json'
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
