"""Exact checks of finite mathematical examples after reading Hua's proofs.

This program does not summarize pages. Its inputs are the explicit line
equations and adjacent-transposition words read in 2611.00125v3.
"""
from itertools import combinations
from math import gcd
from functools import reduce
import json
from pathlib import Path

def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def primitive(v):
    assert any(v)
    d=reduce(gcd,(abs(x) for x in v))
    w=tuple(x//d for x in v)
    return tuple(-x for x in w) if next(x for x in w if x)<0 else w

def arrangement(labels,forms):
    vertices={primitive(cross(a,b)) for a,b in combinations(forms,2)}
    incid={v:tuple(i for i,f in enumerate(forms) if dot(v,f)==0) for v in vertices}
    determinants={','.join(labels[i] for i in ids):dot(forms[ids[0]],cross(forms[ids[1]],forms[ids[2]])) for ids in combinations(range(len(forms)),3)}
    maxcover=max(len(set(incid[v])|set(incid[w])) for v,w in combinations(vertices,2))
    return {
        'determinants':determinants,
        'vertices':[{'point':v,'lines':[labels[i] for i in ids]} for v,ids in sorted(incid.items())],
        'maximum_lines_covered_by_two_vertices':maxcover,
        'line_vertex_counts':{labels[i]:sum(i in ids for ids in incid.values()) for i in range(len(forms))},
    },incid

labels=('AB','BC','CA','a','b','c')
forms=((0,1,0),(1,1,-1),(1,0,0),(2,-1,0),(3,-1,-3),(5,-1,1))
six,incid=arrangement(labels,forms)
assert len(incid)==9
assert sum(len(v)==3 for v in incid.values())==3
assert sum(len(v)==2 for v in incid.values())==6
assert six['maximum_lines_covered_by_two_vertices']==5
five_subsets=[]
for missing in range(6):
    ids=set(range(6))-{missing}
    triples=[','.join(labels[i] for i in t) for t in combinations(sorted(ids),3) if dot(forms[t[0]],cross(forms[t[1]],forms[t[2]]))==0]
    assert triples
    five_subsets.append({'omitted':labels[missing],'concurrent_triples':triples})
six['all_five_line_subsets']=five_subsets
assert [key for key,v in six['determinants'].items() if v==0]==['AB,BC,b','AB,CA,a','BC,CA,c']

quad_labels=('AB','BC','CD','DA','AC','BD','EF')
quad_forms=((0,1,0),(1,0,-1),(0,1,-1),(1,0,0),(1,-1,0),(1,1,-1),(0,0,1))
quad,qinc=arrangement(quad_labels,quad_forms)
assert sum(len(v)==3 for v in qinc.values())==6
selection=(0,3,4,5,6)
quad['selected_five']=list(quad_labels[i] for i in selection)
quad['selected_five_concurrent_triples']=[','.join(quad_labels[i] for i in ids) for ids in combinations(selection,3) if dot(quad_forms[ids[0]],cross(quad_forms[ids[1]],quad_forms[ids[2]]))==0]
assert quad['selected_five_concurrent_triples']==['AB,DA,AC']

def word_data(word):
    state=list('ABCDEFG')
    states=[''.join(state)]
    pairs=[]
    for i in word:
        pairs.append(''.join(sorted((state[i-1],state[i]))))
        state[i-1],state[i]=state[i],state[i-1]
        states.append(''.join(state))
    inv=sum(state[i]>state[j] for i,j in combinations(range(7),2))
    return {'word':word,'states':states,'crossed_pairs':pairs,'endpoint':states[-1],'inversions':inv}

w142=word_data([4,6,5,4,3,2,3,4,3,5,4,6,1])
assert w142['endpoint']=='GAEDCFB'
assert w142['inversions']==13
assert len(set(w142['crossed_pairs']))==13
w142['table_states']=[w142['states'][i] for i in [0,2,3,4,5,6,7,8,10,13]]
w142['uncrossed_pairs']=sorted(set(''.join(p) for p in combinations('ABCDEFG',2))-set(w142['crossed_pairs']))
assert w142['uncrossed_pairs']==['AB','AC','AD','AE','AF','CF','DF','EF']
w145_8=word_data([3,4,5,2,6,1,5,3])
w145_9=word_data([3,4,5,2,6,1,5,3,6])
shorter=word_data([3,2,1,4,3,6,5])
assert w145_8['inversions']==8
assert w145_9['crossed_pairs'][2]==w145_9['crossed_pairs'][8]=='CF'
assert w145_9['endpoint']==shorter['endpoint']
assert shorter['inversions']==7

result={'six_line_counterexample':six,'complete_quadrilateral':quad,'word142':w142,'word145_8':w145_8,'word145_9':w145_9,'shorter_word':shorter,'status':'all exact assertions passed'}
out=Path('deliverables/logs/v2_hua_finite.json')
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(result['status'])
print('six lines:',len(incid),'vertices; maximum two-vertex cover',six['maximum_lines_covered_by_two_vertices'])
print('word 142 endpoint:',w142['endpoint'],'inversions:',w142['inversions'])
