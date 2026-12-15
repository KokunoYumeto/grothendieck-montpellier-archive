"""Exact cubic graph symmetries, triad relations, and double-sixes.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; Book IV / C8 / root.
Input model from the root's prior352–353 certificate. New assertions are
checked exhaustively; no matching354–360 proof or independent code used.
"""
from pathlib import Path
from datetime import datetime,timezone
from itertools import combinations,permutations,product
from collections import Counter
import json,hashlib
start=datetime.now(timezone.utc).isoformat()
base=json.loads(Path(__file__).with_name('c8_cubic_graph_control.json').read_text())
names=base['line_names'];adj=base['adjacency_bitmasks'];n=27;identity=tuple(range(n))
triads=[frozenset(t) for t in base['independent_triples']]
sixers=[frozenset(t) for t in base['independent_sixes']]
grids=[frozenset(t) for t in base['grids']];grid_lookup={g:i for i,g in enumerate(grids)}
partitions=[frozenset(t) for t in base['three_grid_partitions']]
sections={tuple(k):names.index(v) for k,v in base['partial_section_to_line']}
def edge(a,b):return bool(adj[a]>>b&1)
def comp(p,q):return tuple(p[q[i]] for i in range(n))
def inv(p):
 r=[0]*n
 for i,j in enumerate(p):r[j]=i
 return tuple(r)
def image(p,s):return frozenset(p[x] for x in s)
def closure(gens):
 seen={identity};todo=[identity]
 while todo:
  p=todo.pop()
  for g in gens:
   q=comp(g,p)
   if q not in seen:seen.add(q);todo.append(q)
 return seen
W=closure([tuple(p) for p in base['weyl_generators']]);assert len(W)==51840
canon_grids=[frozenset(v for (c,a,b),v in sections.items() if c==t) for t in ('AB','AC','BC')]
canon_partition=frozenset(grid_lookup[g] for g in canon_grids)
def on_grid(p,g):return grid_lookup[image(p,g)]
H={p for p in W if frozenset(on_grid(p,g) for g in canon_grids)==canon_partition}
assert len(H)==1296
# Nine-point partition automorphisms, with the same labels0,1,2 in each fibre.
letters='ABC'
def bundle_perm(baseperm,inside):
 out=[]
 for i in range(n):
  k=next(k for k,v in sections.items() if v==i);c,a,b=k
  pts=[(baseperm[letters.index(c[0])],inside[letters.index(c[0])][a]),(baseperm[letters.index(c[1])],inside[letters.index(c[1])][b])]
  pts.sort();tag=''.join(letters[f] for f,x in pts);out.append(sections[(tag,pts[0][1],pts[1][1])])
 return tuple(out)
S3=list(permutations(range(3)));id3=(0,1,2);cyc=(1,2,0)
all_bundle={bundle_perm(s,g) for s in S3 for g in product(S3,repeat=3)}
assert all_bundle==H
rots=[bundle_perm(id3,tuple(cyc if j==i else id3 for j in range(3))) for i in range(3)]
basecycle=bundle_perm(cyc,(id3,)*3)
P=closure(rots+[basecycle]);assert len(P)==81
z=bundle_perm(id3,(cyc,)*3)
fixed_grids=[i for i,g in enumerate(grids) if image(z,g)==g]
P_fixed_partitions=[sorted(p) for p in partitions if all(frozenset(on_grid(g,grids[i]) for i in p)==p for g in rots+[basecycle])]
NP=[]
for p in W:
 pi=inv(p)
 if all(comp(comp(p,g),pi) in P for g in rots+[basecycle]):NP.append(p)
NPH=[p for p in NP if p in H]
# Record, rather than assume, these normalizer values before analytic comparison.
# Fibre-swap involutions.
swap_gens=[];byfixed={a:[] for a in range(3)}
for a in range(3):
 b,c=[i for i in range(3) if i!=a]
 sigma=list(id3);sigma[b],sigma[c]=sigma[c],sigma[b]
 for f in S3:
  fi=tuple(f.index(i) for i in range(3));inside=[id3]*3;inside[b]=f;inside[c]=fi
  p=bundle_perm(tuple(sigma),tuple(inside));assert comp(p,p)==identity
  swap_gens.append(p);byfixed[a].append(p)
generated=closure(swap_gens);generated_fixed={a:closure(gs) for a,gs in byfixed.items()}
def sign(p):return (-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
parity_kernel={bundle_perm(s,g) for s in S3 for g in product(S3,repeat=3) if sign(g[0])*sign(g[1])*sign(g[2])==1}
assert generated==parity_kernel and len(generated)==648
assert all(len(g)==36 for g in generated_fixed.values())
# Double-six complements; no pair of different complementary12sets is identified.
doubles=[];opposite={}
for i,a in enumerate(sixers):
 opp=[j for j,b in enumerate(sixers) if a.isdisjoint(b) and all(sum(edge(x,y) for y in b)==5 for x in a)]
 assert len(opp)==1
 opposite[i]=opp[0]
 if i<opp[0]:doubles.append(tuple(sorted(a|sixers[opp[0]])))
assert len(doubles)==36
complements=[tuple(sorted(set(range(n))-set(d))) for d in doubles]
for d,h in zip(doubles,complements):
 assert len(d)==12 and len(h)==15
 assert all(sum(edge(x,y) for y in h)==6 for x in h)
 stars=[frozenset(t) for t in combinations(h,5) if all(not edge(a,b) for a,b in combinations(t,2))]
 assert len(stars)==6 and all(sum(v in t for t in stars)==2 for v in h)
 starpair={v:frozenset(i for i,s in enumerate(stars) if v in s) for v in h}
 assert len(set(starpair.values()))==15
 assert all(edge(a,b)==starpair[a].isdisjoint(starpair[b]) for a,b in combinations(h,2))
 for x in d:
  assert frozenset(y for y in h if edge(x,y)) in stars
# Every triad: exacttwo6extensions; N0=their6remainders; unique double-sixthroughN0.
triad_neighbors=[];link_graph=[set() for t in triads];bilink_graph=[set() for t in triads];opposition=[]
for i,t in enumerate(triads):
 containing=[s for s in sixers if t<=s];assert len(containing)==2
 counts=[frozenset(v for v in range(n) if v not in t and sum(edge(v,x) for x in t)==k) for k in range(4)]
 assert list(map(len,counts))==[6,9,6,3]
 assert counts[0]==(containing[0]-t)|(containing[1]-t)
 assert len([d for d in doubles if counts[0]<=set(d)])==1
 assert counts[3] in triads
 opposition.append(triads.index(counts[3]));triad_neighbors.append([sorted(c) for c in counts])
 for j,u in enumerate(triads):
  if i>=j or not t.isdisjoint(u):continue
  nums=[sum(edge(x,y) for y in u) for x in t]
  if nums==[0]*3:link_graph[i].add(j);link_graph[j].add(i)
  if nums==[2]*3 and all(sum(edge(x,y) for x in t)==2 for y in u):bilink_graph[i].add(j);bilink_graph[j].add(i)
assert all(len(x)==2 for x in link_graph+bilink_graph)
def components(graph):
 seen=set();out=[]
 for i in range(len(graph)):
  if i in seen:continue
  todo=[i];cc={i};seen.add(i)
  while todo:
   a=todo.pop()
   for b in graph[a]:
    if b not in seen:seen.add(b);cc.add(b);todo.append(b)
  out.append(sorted(cc))
 return out
hexagons=components(link_graph);bilink_triangles=components(bilink_graph)
assert len(hexagons)==120 and all(len(c)==6 for c in hexagons)
assert len(bilink_triangles)==240 and all(len(c)==3 for c in bilink_triangles)
hex_to_grid=[]
for cc in hexagons:
 union=frozenset().union(*(triads[i] for i in cc));assert len(union)==18
 g=frozenset(range(n))-union;assert g in grid_lookup
 hex_to_grid.append(grid_lookup[g])
 assert all(frozenset(triad_neighbors[i][1])==g for i in cc)
 for i in cc:
  assert opposition[opposition[i]]==i and opposition[i] in cc
  assert opposition[i] not in link_graph[i]|bilink_graph[i]
assert len(set(hex_to_grid))==120
# Kernel of ambient restriction to one15point complement.
h0=frozenset(i for i,name in enumerate(names) if name.startswith('L'))
stab_h={p for p in W if image(p,h0)==h0};kernel=[p for p in stab_h if all(p[i]==i for i in h0)]
assert len(stab_h)==1440 and len(kernel)==2
report={'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV,C8,root','started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'model_input_sha256':hashlib.sha256(Path(__file__).with_name('c8_cubic_graph_control.json').read_bytes()).hexdigest(),'weyl_order':len(W),'partition_stabilizer_order':len(H),'sylow_order':len(P),'normalizer_in_partition_order':len(NPH),'normalizer_in_full_weyl_order':len(NP),'central_element_fixed_grids':fixed_grids,'sylow_fixed_partitions':P_fixed_partitions,'generated_swap_order':len(generated),'fixed_fibre_generated_orders':{a:len(g) for a,g in generated_fixed.items()},'sylow_generators':rots+[basecycle],'normalizer_generators_candidates':NP,'swap_generators':swap_gens,'double_sixes':doubles,'KG15_complements':complements,'opposite_sixer':opposite,'KG15_stabilizer_order':len(stab_h),'KG15_restriction_kernel':kernel,'triad_neighbor_classes':triad_neighbors,'linked_hexagons':hexagons,'bilinked_triangles':bilink_triangles,'opposite_triads':opposition,'hexagon_to_complementary_grid':hex_to_grid,'all_assertions_passed':True}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['started_at_utc','finished_at_utc','program_sha256','weyl_order','partition_stabilizer_order','sylow_order','normalizer_in_partition_order','normalizer_in_full_weyl_order','central_element_fixed_grids','sylow_fixed_partitions','generated_swap_order','fixed_fibre_generated_orders','KG15_stabilizer_order','all_assertions_passed']},indent=2))
