"""Exact finite control for the specified eight-element cyclic three-net.
All six class permutations and all64 pointings are tested once.
No external dependencies or proof-assistant claims.
"""
from itertools import permutations,product
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
Q=range(8)
# Encode ((u1,u2),central) as 2*(u1+2*u2)+central; s=(1,0).
def mul(x,y):
 u,e=divmod(x,2);v,h=divmod(y,2)
 return 2*(u^v)+(e^h^int(u==1 and v==1))
T=[[mul(x,y) for y in Q] for x in Q]
assert all(sorted(r)==list(Q) for r in T)
assert all(sorted(T[x][y] for x in Q)==list(Q) for y in Q)
assert all(T[0][x]==x==T[x][0] for x in Q)
Gamma=[(x,y,T[x][y]) for x,y in product(Q,repeat=2)]
cases=[]
for perm in permutations(range(3)):
 m={}
 for g in Gamma:
  a,b,c=(g[i] for i in perm)
  assert (a,b) not in m;m[a,b]=c
 assert len(m)==64
 for a,b in product(Q,repeat=2):
  e=m[a,b]
  p={m[x,b]:x for x in Q};q={m[a,y]:y for y in Q}
  assert len(p)==len(q)==8
  L=[[m[p[x],q[y]] for y in Q] for x in Q]
  assert all(L[e][x]==x==L[x][e] for x in Q)
  assert all(len(set(row))==8 for row in L)
  assert all(len({L[x][y] for x in Q})==8 for y in Q)
  left_inv=[next(y for y in Q if L[y][x]==e) for x in Q]
  right_inv=[next(y for y in Q if L[x][y]==e) for x in Q]
  assert left_inv==right_inv
  la=next((dict(x=x,y=y,lhs=L[L[x][x]][y],rhs=L[x][L[x][y]])
           for x,y in product(Q,repeat=2) if L[L[x][x]][y]!=L[x][L[x][y]]),None)
  ra=next((dict(x=x,y=y,lhs=L[y][L[x][x]],rhs=L[L[y][x]][x])
           for x,y in product(Q,repeat=2) if L[y][L[x][x]]!=L[L[y][x]][x]),None)
  assert la is not None and ra is not None
  # Verify the actual source completion-map composite at this base point.
  alpha1={y:m[a,y] for y in Q}
  alpha2={z:x for x in Q for z in [m[x,b]]}
  alpha3={x:next(y for y in Q if m[x,y]==e) for x in Q}
  u3=lambda y:alpha2[alpha1[y]]
  u2=lambda x:alpha1[alpha3[x]]
  u1=lambda z:alpha3[alpha2[z]]
  assert all(u1(u2(u3(y)))==y for y in Q)
  cases.append(dict(permutation=perm,pointing=[a,b,e],left_alternative_failure=la,
                    right_alternative_failure=ra,closure=True,
                    table_sha256=hashlib.sha256(bytes(sum(L,[]))).hexdigest()))
assert len(cases)==384
record=dict(executed_utc=datetime.now(timezone.utc).isoformat(),
 author='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV; SERIES_BOOK_IV_C8; /root',
 scope='Exact eight-element example, six coordinate permutations,64 pointings each. Every normalized loop has coincident inverses and fails both alternative laws. General invariance is proved separately.',
 encoding='element2*u+e withu=u1+2*u2, ecentral; s hasu=1',
 original_table=T,case_count=len(cases),classes=6,pointings_per_class=64,
 code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),cases=cases)
out=Path(__file__).with_suffix('.json');out.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({k:v for k,v in record.items() if k not in ['cases','original_table']},indent=2))
