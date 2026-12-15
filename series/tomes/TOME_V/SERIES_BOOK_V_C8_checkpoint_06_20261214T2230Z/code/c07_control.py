"""Finite definition-based control for C07; no supplied proof/code imported."""
from itertools import combinations
from pathlib import Path
from datetime import datetime, timezone
import json
import argparse

parser=argparse.ArgumentParser()
parser.add_argument('--executor', default='/root/continuation_constraints')
parser.add_argument('--exposure', default='Statement/definitions-only finite enumeration; regularity is proved geometrically in the working note, not inferred merely from homology.')
args=parser.parse_args()

def faces(facets):
    return {tuple(f) for t in facets for k in range(1,len(t)+1) for f in combinations(t,k)}

def subset(a,b):
    return set(a)<set(b)

def chains(vertices):
    verts=sorted(vertices,key=lambda x:(len(x),x))
    return [s for n in range(1,len(verts)+1) for s in combinations(verts,n)
            if all(subset(s[i],s[i+1]) for i in range(len(s)-1))]

def profile(vertices):
    verts=set(vertices)
    cs=chains(verts)
    graph={v:set() for v in verts}
    for a,b in combinations(verts,2):
        if subset(a,b) or subset(b,a):graph[a].add(b);graph[b].add(a)
    todo=set(verts);components=[]
    while todo:
        seed=next(iter(todo));component={seed};stack=[seed];todo.remove(seed)
        while stack:
            for w in graph[stack.pop()]:
                if w in todo:todo.remove(w);component.add(w);stack.append(w)
        components.append(sorted(component))
    dim=max((len(s)-1 for s in cs),default=-1)
    counts=[sum(len(s)==n+1 for s in cs) for n in range(dim+1)]
    edges=counts[1] if len(counts)>1 else 0
    return {'dimension':dim,'f_vector':counts,'components':sorted(components),
            'component_count':len(components),
            'reduced_H0_rank':max(len(components)-1,0) if verts else None,
            'graph_H1_rank':edges-len(verts)+len(components) if dim<=1 else None}

def coefficient(face,cell):
    assert len(cell)==len(face)+1 and set(face)<set(cell)
    return (-1)**next(i for i,v in enumerate(cell) if v not in face)

def examine(facets):
    P=faces(facets)
    boundaries={str(c):profile({a for a in P if subset(a,c)}) for c in sorted(P)}
    links={str(c):profile({a for a in P if subset(a,c) or subset(c,a)}) for c in sorted(P)}
    diamonds=[]
    for top in P:
        for bottom in P:
            if len(top)==len(bottom)+2 and subset(bottom,top):
                middle=[m for m in P if subset(bottom,m) and subset(m,top)]
                signs=[coefficient(bottom,m)*coefficient(m,top) for m in middle]
                assert len(middle)==2 and sum(signs)==0
                diamonds.append({'bottom':bottom,'top':top,'products':sorted(signs)})
    for edge in [c for c in P if len(c)==2]:
        assert sorted(coefficient((v,),edge) for v in edge)==[-1,1]
    for a,b in combinations(P,2):
        common=tuple(sorted(set(a)&set(b)))
        assert not common or common in P
    for c in P:
        q=boundaries[str(c)]
        if len(c)==1:assert q['dimension']==-1 and q['component_count']==0
        if len(c)==2:assert q['f_vector']==[2] and q['component_count']==2
        if len(c)==3:assert q['f_vector']==[6,6] and q['component_count']==1 and q['graph_H1_rank']==1
    return {'cell_count':len(P),'cell_counts_by_dimension':[sum(len(c)==n+1 for c in P) for n in range(3)],
            'order_complex':profile(P),'cell_boundary_profiles':boundaries,'global_vertex_links':links,
            'rank_two_signed_diamonds':diamonds,
            'all_positive_dimensional_global_vertex_links_connected':all(q['component_count']==1 for q in links.values() if q['dimension']>0)}

started=datetime.now(timezone.utc).isoformat()
# Vertex order 0=v, 1=a, 2=b, 3=c, 4=d.
negative=examine([(0,1,2),(0,3,4)])
positive=examine([(0,1,2)])
vlink=negative['global_vertex_links']['(0,)']
assert negative['cell_counts_by_dimension']==[5,6,2]
assert negative['order_complex']['f_vector']==[13,24,12]
assert negative['order_complex']['component_count']==1
assert vlink['dimension']==1 and vlink['f_vector']==[6,4]
assert vlink['component_count']==2 and vlink['reduced_H0_rank']==1 and vlink['graph_H1_rank']==0
assert not negative['all_positive_dimensional_global_vertex_links_connected']
assert positive['all_positive_dimensional_global_vertex_links_connected']
output={'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C6; '+args.executor,
        'program_author':'/root/continuation_constraints',
        'started_utc':started,'completed_utc':datetime.now(timezone.utc).isoformat(),
        'scope':args.exposure,
        'counterexample':negative,'single_triangle_positive_control':positive}
path=Path(__file__).with_name('c07_control_results.json')
path.write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({'started_utc':output['started_utc'],'completed_utc':output['completed_utc'],
                  'cells':negative['cell_counts_by_dimension'],'link':vlink,
                  'negative_and_positive_controls_pass':True},indent=2))
