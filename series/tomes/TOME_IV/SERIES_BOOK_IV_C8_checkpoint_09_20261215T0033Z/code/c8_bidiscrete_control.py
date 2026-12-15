from itertools import combinations,permutations
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
start=datetime.now(timezone.utc).isoformat();out=[]
for n in range(5):
 V=tuple(range(2*n));edges={tuple(sorted((i,n+j))) for i in range(n) for j in range(n) if i!=j}
 def adjacent(i,j):return tuple(sorted((i,j))) in edges
 decomp=set()
 for AA in combinations(V,n):
  A=set(AA);B=set(V)-A
  if any(adjacent(i,j) for i,j in combinations(A,2)) or any(adjacent(i,j) for i,j in combinations(B,2)):continue
  if any(sum(not adjacent(a,b) for b in B)!=1 for a in A):continue
  if any(sum(not adjacent(a,b) for a in A)!=1 for b in B):continue
  decomp.add(tuple(sorted((tuple(sorted(A)),tuple(sorted(B))))))
 aut=[];preserving=0;canonical=tuple(sorted((tuple(range(n)),tuple(range(n,2*n)))))
 for p in permutations(V):
  if {tuple(sorted((p[a],p[b]))) for a,b in edges}==edges:
   aut.append(p)
   if tuple(sorted((tuple(sorted(p[a] for a in range(n))),tuple(sorted(p[a] for a in range(n,2*n))))))==canonical:preserving+=1
 expected=[1,2,8,12,48][n];assert len(aut)==expected
 assert len(decomp)==(2 if n==2 else 1)
 assert preserving==([1,2,4,12,48][n])
 out.append(dict(n=n,vertices=len(V),edges=len(edges),admissible_unordered_subset_pairs=len(decomp),automorphisms=len(aut),canonical_decomposition_stabilizer=preserving))
record=dict(started_at_utc=start,finished_at_utc=datetime.now(timezone.utc).isoformat(),program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),rows=out,zero_case='The unique pair(empty,empty) is recorded as a multiset of subsets; it is not an intrinsic two-element set of distinct parts.',all_assertions_passed=True,proof_assistant_verification=False)
Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record))
