#!/usr/bin/env python3
# GPT-6 Astra (OpenAI), ChatGPT Pro mode.
import itertools as it,json
from pathlib import Path
D=Path(__file__).parent
P=[[0,1,2,3,4,5,6],[1,1,1,3,3,1,1],[2,2,2,4,4,2,2],[3,1,1,3,3,1,1],[4,2,2,4,4,2,2],[5,1,2,3,4,5,5],[6,1,2,3,4,6,6]]
Q=[[0,1,2,3,4,5,6],[1,2,2,2,4,4,1],[2,2,2,2,4,4,2],[3,3,3,3,5,5,3],[4,2,2,2,4,4,2],[5,3,3,3,5,5,3],[6,2,2,3,4,5,6]]
def canonical(m):
 return min(tuple(p.index(m[p[a]][p[b]]) for a,b in it.product(range(7),repeat=2)) for tail in it.permutations(range(1,7)) for p in [(0,)+tail])
def transpose(m):return [list(r) for r in zip(*m)]
results={};keys=[]
for name,m in [('P',P),('P_op',transpose(P)),('Q',Q),('Q_op',transpose(Q))]:
 assert all(m[0][a]==m[a][0]==a for a in range(7))
 assert all(m[m[a][b]][c]==m[a][m[b][c]] for a,b,c in it.product(range(7),repeat=3))
 I=set(range(7))
 for x in range(7):I&={m[m[a][x]][b] for a,b in it.product(range(7),repeat=2)}
 ext=set(range(1,7))-I
 key=canonical(m);keys.append(key)
 results[name]={'minimal_ideal':sorted(I),'idempotent_count':sum(m[a][a]==a for a in range(7)),'nonidentity_external_left_bijections':sum(len({m[a][b] for b in I})==len(I) for a in ext),'canonical_table':[list(key[7*i:7*i+7]) for i in range(7)]}
assert len(set(keys))==4
computed=json.loads((D/'monoid_results.json').read_text())['sphere_classes']
assert set(keys)=={canonical(item['table']) for item in computed}
results['checks']={'all_four_are_associative_monoids':True,'four_pairwise_distinct_full_isomorphism_canonical_forms':True,'exactly_match_independent_enumeration':True}
(D/'given_table_results.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps({name:{k:v for k,v in obj.items() if k!='canonical_table'} for name,obj in results.items()},indent=2))
