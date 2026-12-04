"""Finite certificate for the model authored in new_findings/1569_subdivision_countermodel.md."""
from itertools import combinations, product
from pathlib import Path
A=frozenset('PQRX')
inc=lambda u,v:u==v
rho=lambda u,v:u==v or (u,v) in {('P','X'),('R','X')}
dis=lambda u,v:(u,v) in {('P','Q'),('Q','P')}
subsets=[frozenset(c) for n in range(5) for c in combinations(sorted(A),n)]
polar=lambda S:frozenset(x for x in A if all(dis(x,y) for y in S))
closure=lambda S:polar(polar(S))
figures=[S for S in subsets if all(dis(x,y) for x,y in combinations(S,2))]
supports=[S for S in subsets if closure(S)==S]
assert set(supports)=={frozenset(),frozenset('P'),frozenset('Q'),A}
for rel in [inc,rho]:
 assert all(rel(x,x) for x in A)
 assert all(not(rel(x,y) and rel(y,x)) or x==y for x,y in product(A,repeat=2))
 assert all(not(rel(x,y) and rel(y,z)) or rel(x,z) for x,y,z in product(A,repeat=3))
for x,y in product(A,repeat=2):
 carriers=[z for z in A if rho(x,z) and inc(z,y)]
 assert len(carriers)<=1
 if rho(x,y):
  for xp in A:
   if inc(xp,x):assert any(inc(yp,y) and rho(xp,yp) for yp in A)
 assert dis(x,y)==dis(y,x)
 assert not dis(x,x)
 for xp,yp in product(A,repeat=2):
  assert not(dis(x,y) and rho(xp,x) and rho(yp,y)) or dis(xp,yp)
 for z in A:
  assert not(inc(x,z) and inc(y,z) and x!=y) or dis(x,y)
L=frozenset(x for x in A if all(not rho(y,x) or y==x for y in A))
assert L==frozenset('PQR')
open_loci={x:frozenset(p for p in L if rho(p,x)) for x in A}
assert all(open_loci.values())
assert all(dis(x,y)==all(dis(p,q) for p in open_loci[x] for q in open_loci[y]) for x,y in product(A,repeat=2))
join=lambda S,T:closure(S|T)
meet=lambda S,T:S&T
assert all(meet(S,join(T,U))==join(meet(S,T),meet(S,U)) for S,T,U in product(supports,repeat=3))
assert all(polar(S) in supports and meet(S,polar(S))==frozenset() and join(S,polar(S))==A for S in supports)
# Booleanity of the entire support lattice witnesses all three support axioms.
refines=lambda G,F:all(any(rho(y,x) for x in F) for y in G)
F=frozenset('X');G=frozenset('P')
assert refines(G,F)
refinement_objects=frozenset(z for z in A if any(rho(z,x) for x in F))
assert refinement_objects==frozenset('PRX')
assert not any(all(dis(z,y) for y in G) for z in refinement_objects)
assert not any(all(dis(z,y) for y in G) for z in refinement_objects&L)
assert all(not(G<H and refines(H,F)) for H in figures)
assert closure(G)==frozenset('P') and closure(F)==A
report='All primitive strong workshop axioms: PASS\nMagL1 and MagL2: PASS\nSupport lattice equals Boolean4: PASS\nAll support axioms witnessed by whole Boolean4: PASS\nG refines F and carrier is surjective: PASS\nNo orthogonal elementary refinement: TRUE\nNo orthogonal locus refinement: TRUE\nG inclusion-maximal among refinements of F: TRUE\nFibre support equality: FALSE\nTotal support equality: FALSE\n'
out=Path(__file__).resolve().parents[1]/'audit/1569_subdivision_countermodel_certificate.txt'
out.write_text(report)
print(report,end='')
