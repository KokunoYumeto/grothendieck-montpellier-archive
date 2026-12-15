"""Complete relative positions of triangles, grids, KG15s and sixers.
Original365 / cote74scan64; GPT-6 Astra (OpenAI), ChatGPT Pro mode, C8 root.
Only the root's own previously verified finite model/certificates are inputs.
No matching independent pair-orbit program, output, or new proof was read.
"""
from pathlib import Path
from itertools import combinations
from datetime import datetime,timezone
from collections import Counter
import json,hashlib
start=datetime.now(timezone.utc).isoformat();code=Path(__file__)
b=json.loads(code.with_name('c8_cubic_graph_control.json').read_text());s=json.loads(code.with_name('c8_cubic_symmetry_control.json').read_text())
names=b['line_names'];adj=b['adjacency_bitmasks'];n=27
edge=lambda i,j: bool(adj[i]>>j&1)
configs={
 'triangle':sorted(frozenset(t) for t in combinations(range(n),3) if all(edge(i,j) for i,j in combinations(t,2))),
 'grid':[frozenset(g) for g in b['grids']],
 'KG15':[frozenset(g) for g in s['KG15_complements']],
 'sixer':[frozenset(g) for g in b['independent_sixes']],
}
configs={k:sorted(v,key=lambda t:tuple(sorted(t))) for k,v in configs.items()}
assert {k:len(v) for k,v in configs.items()}=={'triangle':45,'grid':120,'KG15':36,'sixer':72}
index={k:{v:i for i,v in enumerate(vs)} for k,vs in configs.items()}
first={
 'triangle':frozenset(names.index(x) for x in ['E1','L12','Q2']),
 'grid':frozenset(names.index(f'L{i}{j}') for i in [1,2,3] for j in [4,5,6]),
 'KG15':frozenset(i for i,x in enumerate(names) if x.startswith('L')),
 'sixer':frozenset(names.index(f'E{i}') for i in range(1,7)),
}
I=tuple(range(n));gens=[tuple(g) for g in b['weyl_generators']];group={I};todo=[I]
while todo:
 p=todo.pop()
 for g in gens:
  q=tuple(g[p[i]] for i in range(n))
  if q not in group:group.add(q);todo.append(q)
W=sorted(group);assert len(W)==51840
image=lambda g,t:frozenset(g[i] for i in t)
stabs={a:[g for g in W if image(g,t)==t] for a,t in first.items()}
for a in configs:
 assert {image(g,first[a]) for g in W}==set(configs[a])
 assert len(stabs[a])*len(configs[a])==len(W)
relations={};summary={}
for a in ['triangle','grid','KG15','sixer']:
 for c in ['triangle','grid','KG15']:
  remaining=set(range(len(configs[c])));orbits=[]
  while remaining:
   seed=min(remaining);v=configs[c][seed]
   orbit=sorted({index[c][image(g,v)] for g in stabs[a]})
   assert set(orbit)<=remaining
   remaining-=set(orbit)
   inter=first[a]&v;edges=sorted([sorted([i,j]) for i,j in combinations(inter,2) if edge(i,j)])
   stab_size=sum(image(g,v)==v for g in stabs[a]);assert len(orbit)*stab_size==len(stabs[a])
   orbits.append({'representative_second_index':seed,'representative_second_vertices':sorted(v),'representative_second_labels':[names[i] for i in sorted(v)],'second_indices_in_relative_orbit':orbit,'relative_orbit_size':len(orbit),'full_ordered_pair_orbit_size':len(configs[a])*len(orbit),'full_pair_stabilizer_order':stab_size,'intersection_vertices':sorted(inter),'intersection_labels':[names[i] for i in sorted(inter)],'intersection_size':len(inter),'intersection_edges':edges,'intersection_degree_sequence':sorted(sum(edge(i,j) for j in inter if i!=j) for i in inter)})
  assert sum(o['relative_orbit_size'] for o in orbits)==len(configs[c])
  assert sum(o['full_ordered_pair_orbit_size'] for o in orbits)==len(configs[a])*len(configs[c])
  key=a+'__'+c
  relations[key]={'first_representative':[names[i] for i in sorted(first[a])],'first_representative_vertices':sorted(first[a]),'first_orbit_size':len(configs[a]),'first_stabilizer_order':len(stabs[a]),'orbits':orbits}
  summary[key]=[{'relative_size':o['relative_orbit_size'],'pair_stabilizer':o['full_pair_stabilizer_order'],'intersection':o['intersection_size'],'degrees':o['intersection_degree_sequence']} for o in orbits]
# Transpose consistency of the complete ordered-pair classifications.
for a in ['triangle','grid','KG15']:
 for c in ['triangle','grid','KG15']:
  left=Counter((o['full_ordered_pair_orbit_size'],o['full_pair_stabilizer_order'],o['intersection_size'],tuple(o['intersection_degree_sequence'])) for o in relations[a+'__'+c]['orbits'])
  right=Counter((o['full_ordered_pair_orbit_size'],o['full_pair_stabilizer_order'],o['intersection_size'],tuple(o['intersection_degree_sequence'])) for o in relations[c+'__'+a]['orbits'])
  assert left==right
report={'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV,C8,root','started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'program_sha256':hashlib.sha256(code.read_bytes()).hexdigest(),'model_input_sha256':hashlib.sha256(code.with_name('c8_cubic_graph_control.json').read_bytes()).hexdigest(),'symmetry_input_sha256':hashlib.sha256(code.with_name('c8_cubic_symmetry_control.json').read_bytes()).hexdigest(),'scope':'All9 ordered type-pair cases for T_-1 triangles,T0 grids,T1 KG15 plus3 sixer/type cases. Explicit representatives and complete relative orbits classify all pairs. No proof-assistant claim.','line_names':names,'weyl_generators':gens,'weyl_order':len(W),'configurations':{k:[sorted(t) for t in vs] for k,vs in configs.items()},'relations':relations,'summary':summary,'all_assertions_passed':True}
code.with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'started_at_utc':start,'finished_at_utc':report['finished_at_utc'],'program_sha256':report['program_sha256'],'summary':summary,'all_assertions_passed':True},indent=2))
