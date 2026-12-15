#!/usr/bin/env python3
"""Exact control written from graph/vector definitions; no matching code imported."""
from itertools import combinations, permutations
from collections import deque, Counter
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import json


def compose(p,q):
    return tuple(p[q[i]] for i in range(len(p)))


def closure(gens,n):
    ident=tuple(range(n)); found={ident}; queue=deque([ident])
    while queue:
        g=queue.popleft()
        for s in gens:
            h=compose(s,g)
            if h not in found:
                found.add(h);queue.append(h)
    return found


def generated_greedy(gens,n):
    chosen=[]; inds=[]; group={tuple(range(n))}
    for k,g in enumerate(gens):
        if g not in group:
            chosen.append(g);inds.append(k);group=closure(chosen,n)
    assert all(g in group for g in gens)
    return group,inds


def digest_group(group):
    return sha256(b''.join(bytes(p) for p in sorted(group))).hexdigest()


def dot(x,y): return x[0]*y[0]-sum(a*b for a,b in zip(x[1:],y[1:]))

def graph_data(kind):
    if kind=='triangle':
        lab=list(range(3)); adj=[set(range(3))-{i} for i in range(3)]
        gens=[(1,0,2),(0,2,1)]; vectors=None
    elif kind=='grid':
        lab=[(a,b) for a in range(3) for b in range(3)]
        adj=[{j for j,(c,d) in enumerate(lab) if a!=c and b!=d} for a,b in lab]
        idx={x:i for i,x in enumerate(lab)}
        swaps=[(1,0,2),(0,2,1)]
        gens=[tuple(idx[(s[a],b)] for a,b in lab) for s in swaps]
        gens += [tuple(idx[(a,s[b])] for a,b in lab) for s in swaps]
        gens += [tuple(idx[(b,a)] for a,b in lab)]
        vectors=None
    elif kind=='kneser':
        lab=list(combinations(range(6),2))
        adj=[{j for j,y in enumerate(lab) if not set(x)&set(y)} for x in lab]
        idx={x:i for i,x in enumerate(lab)};gens=[]
        for i in range(5):
            s=list(range(6));s[i],s[i+1]=s[i+1],s[i]
            gens.append(tuple(idx[tuple(sorted((s[a],s[b])))] for a,b in lab))
        vectors=None
    elif kind=='cubic':
        vectors=[];lab=[]
        for i in range(6):
            x=[0]*7;x[i+1]=1;vectors.append(tuple(x));lab.append('E'+str(i+1))
        for i,j in combinations(range(6),2):
            x=[0]*7;x[0]=1;x[i+1]=x[j+1]=-1
            vectors.append(tuple(x));lab.append('L'+str(i+1)+str(j+1))
        for i in range(6):
            x=[2]+[-1]*6;x[i+1]=0;vectors.append(tuple(x));lab.append('Q'+str(i+1))
        adj=[{j for j,y in enumerate(vectors) if dot(x,y)==1} for x in vectors]
        idx={x:i for i,x in enumerate(vectors)};roots=[]
        for i in range(5):
            r=[0]*7;r[i+1]=1;r[i+2]=-1;roots.append(tuple(r))
        roots.append((1,-1,-1,-1,0,0,0))
        gens=[]
        for r in roots:
            assert dot(r,r)==-2
            gens.append(tuple(idx[tuple(a+dot(x,r)*b for a,b in zip(x,r))] for x in vectors))
    else: raise ValueError(kind)
    n=len(lab)
    assert all(i not in adj[i] and all(i in adj[j] for j in adj[i]) for i in range(n))
    return lab,adj,gens,vectors


def triangles(adj):
    return [t for t in combinations(range(len(adj)),3) if all(j in adj[i] for i,j in combinations(t,2))]


def symmetry(t,adj):
    T=set(t); p=list(range(len(adj)))
    for x in range(len(adj)):
        if x in T:continue
        near=T&adj[x];assert len(near)==1
        a=next(iter(near));third=adj[x]&adj[a];assert len(third)==1
        p[x]=next(iter(third))
    p=tuple(p)
    assert compose(p,p)==tuple(range(len(adj)))
    assert {i for i in range(len(adj)) if p[i]==i}==T
    assert all({p[j] for j in adj[i]}==adj[p[i]] for i in range(len(adj)))
    return p


def determinant(a):
    a=[list(row) for row in a];n=len(a);sign=1;prev=1
    for k in range(n-1):
        if a[k][k]==0:
            j=next((j for j in range(k+1,n) if a[j][k]),None)
            if j is None:return 0
            a[k],a[j]=a[j],a[k];sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                num=a[i][j]*pivot-a[i][k]*a[k][j]
                assert num%prev==0;a[i][j]=num//prev
        for i in range(k+1,n):a[i][k]=0
        prev=pivot
    return sign*a[-1][-1]


def ambient_determinant(p,vectors,lab):
    # The basis is h,e_1,...,e_6; h=L12+E1+E2.
    h=tuple(vectors[p[lab.index('L12')]][j]+vectors[p[0]][j]+vectors[p[1]][j] for j in range(7))
    cols=[h]+[vectors[p[i]] for i in range(6)]
    mat=[[cols[j][i] for j in range(7)] for i in range(7)]
    assert all(tuple(sum(mat[i][j]*v[j] for j in range(7)) for i in range(7))==vectors[p[k]] for k,v in enumerate(vectors))
    return determinant(mat)


def grid_images(ts,sigmas,adj):
    found=set()
    for t,sigma in zip(ts,sigmas):
        T=set(t)
        for d in ts:
            if T.isdisjoint(d):
                X=frozenset(T|set(d)|{sigma[i] for i in d})
                assert len(X)==9
                assert all(len(adj[i]&X)==4 for i in X)
                assert sum(set(e)<=X for e in ts)==6
                found.add(X)
    return sorted(found,key=lambda s:tuple(sorted(s)))


def components(vertices,adj):
    unseen=set(vertices);out=[]
    while unseen:
        x=min(unseen);seen={x};queue=[x];unseen.remove(x)
        for x in queue:
            for y in adj[x]&unseen:
                seen.add(y);queue.append(y)
            unseen-=seen
        out.append(sorted(seen))
    return out


def main():
    started=datetime.now(timezone.utc).isoformat();data={}
    for kind,q,expected_full,expected_inner in [('triangle',0,6,1),('grid',1,72,36),('kneser',2,720,720),('cubic',4,51840,25920)]:
        lab,adj,gens,vectors=graph_data(kind);n=len(lab);ts=triangles(adj)
        sig=[symmetry(t,adj) for t in ts]
        full=closure(gens,n);inner,chosen=generated_greedy(sig,n)
        assert len(full)==expected_full and len(inner)==expected_inner and inner<=full
        grids=grid_images(ts,sig,adj) if q else []
        assert len(grids)==q*q*(q+1)*(2*q+1)//6
        sections=[]
        for t in ts:
            for a,b in permutations(t,2):
                c=next(x for x in t if x not in (a,b));A=adj[a]-set(t);B=adj[b]-set(t)
                vertical=[i for i,u in enumerate(ts) if b in u and u!=t]
                tau=[sig[i] for i in vertical]
                H=closure([compose(tau[0],s) for s in tau[1:]],n) if tau else {tuple(range(n))}
                assert len(H)==(2**(q-1) if q else 1)
                assert all(all(g[x]==x for x in t) for g in H)
                section_map={x:tuple(sorted(adj[x]&B)) for x in A}
                multiplicities=sorted(Counter(section_map.values()).values())
                common={x:{y for y in A if (adj[x]&adj[y]&B)} for x in A}
                comps=components(A,common)
                maxdist=0
                for x in A:
                    dist={x:0};queue=[x]
                    for z in queue:
                        for y in common[z]:
                            if y not in dist:dist[y]=dist[z]+1;queue.append(y)
                    maxdist=max(maxdist,max(dist.values()))
                orbit_sizes=sorted({len({g[x] for g in H}) for x in A})
                if q==4:
                    assert len(comps)==1 and maxdist<=2 and multiplicities==[1]*8 and orbit_sizes==[8]
                    # An even word of length at most four reaches every point.
                    words={tuple(range(n))}
                    pairs={compose(s,r) for s in tau for r in tau}
                    words|=pairs|{compose(s,r) for s in pairs for r in pairs}
                    assert all({g[x] for g in words}==A for x in A)
                sections.append({'components':sorted(map(len,comps)),'section_fibres':multiplicities,'H_order':len(H),'H_orbit_sizes':orbit_sizes,'common_neighbor_diameter':maxdist})
        uniq=[]
        for r in sections:
            if r not in uniq:uniq.append(r)
        rec={'q':q,'vertices':n,'degree':len(adj[0]),'triangles':len(ts),'full_group_order':len(full),'symmetry_group_order':len(inner),'symmetry_group_generator_triangle_indices':chosen,'symmetry_group_generator_triangles':[[lab[x] for x in ts[i]] for i in chosen],'full_group_sha256':digest_group(full),'symmetry_group_sha256':digest_group(inner),'grids':len(grids),'all_pointing_count':len(sections),'section_and_vertical_group_types':uniq}
        if grids:
            X=grids[0]
            pointwise=sum(all(g[x]==x for x in X) for g in full)
            setwise=sum({g[x] for x in X}==set(X) for g in full)
            rec['grid_pointwise_stabilizer']=pointwise;rec['grid_setwise_stabilizer']=setwise
            rec['marked_grid_embeddings']=72*len(grids)
            assert len(full)//pointwise==rec['marked_grid_embeddings']
        if vectors:
            ds=[ambient_determinant(s,vectors,lab) for s in sig]
            assert set(ds)=={1};assert all(ambient_determinant(s,vectors,lab)==-1 for s in gens)
            rec['triangle_symmetry_determinants']=dict(Counter(ds))
        data[kind]=rec
    out={'started_utc':started,'completed_utc':datetime.now(timezone.utc).isoformat(),'construction':'Definitions only: complement-rook grid, duads, seven-coordinate cubic lattice; exact permutation closure.','results':data}
    target=Path(__file__).with_suffix('.json');target.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'started_utc':started,'completed_utc':out['completed_utc'],'certificate':str(target),'summary':{k:{x:v[x] for x in ('vertices','triangles','full_group_order','symmetry_group_order','grids')} for k,v in data.items()}},indent=2))

if __name__=='__main__':main()
