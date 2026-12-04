"""Independent exact check of the recovered SA22 C:K counterexample.

No source-program code was copied. Positive cone membership is checked from
the positive superlevel sets, which characterize a nested-indicator cone.
"""
from itertools import product
from pathlib import Path
G=frozenset(range(4))
chains={}
for t in range(4):
    chains[2*t]=[frozenset([t]),frozenset([(t-1)%4,t,(t+1)%4]),G]
    chains[2*t+1]=[frozenset([t,(t+1)%4]),G]
def shifted(A,s): return frozenset((a+s)%4 for a in A)
def nested(sets): return all(A<=B or B<=A for A,B in product(sets,repeat=2))
def indicator(A): return tuple(int(i in A) for i in range(4))
def conv(a,b): return tuple(sum(a[j]*b[(i-j)%4] for j in range(4)) for i in range(4))
def in_cone(v,chain):
    return all(frozenset(i for i,x in enumerate(v) if x>=h) in chain
               for h in set(v) if h>0)
assert all(nested(c) and c for c in chains.values())
assert set().union(*(set(A) for c in chains.values() for A in c if len(A)==1))==set(G)
assert {len(A) for c in chains.values() for A in c}=={1,2,3,4}
reflections=0
for k,c in chains.items():
    for A in c:
        assert frozenset((k-a)%4 for a in A)==A
        reflections+=1
covariances=0
for k in range(8):
    for u in (0,2):
        assert [shifted(A,u) for A in chains[k]]==chains[(k+2*u)%8]
        covariances+=1
alignments=0
for k,h in product(range(8),repeat=2):
    assert any(nested(chains[k]+[shifted(A,s) for A in chains[h]]) for s in G)
    alignments+=1
convolutions=0
for k,h in product(range(8),repeat=2):
    for A,B in product(chains[k],chains[h]):
        assert in_cone(conv(indicator(A),indicator(B)),chains[(k+h)%8])
        convolutions+=1
f=indicator({0,1});fp=indicator({0,2})
f2=conv(f,f);fp2=conv(fp,fp);f3=conv(f2,f);fp3=conv(fp2,fp)
assert f2==(1,2,1,0) and fp2==(2,0,2,0)
assert f3==(1,3,3,1) and fp3==(4,0,4,0)
assert sum(sorted(f2,reverse=True)[:2])==3
assert sum(sorted(fp2,reverse=True)[:2])==4
report=(f'Exact integer check passed: {len(chains)} chains; {reflections} reflection '
        f'identities; {covariances} kernel covariances; {alignments} pair alignments; '
        f'{convolutions} labelled generator convolutions.\n'
        f'f*f={f2}; fprime*fprime={fp2}.\n'
        f'f*f*f={f3}; fprime*fprime*fprime={fp3}.\n'
        'Two-largest-value sums are3 and4; triple peaks are3 and4.\n')
out=Path('/workspace/scratch/177ff9398e5b/CAMP_WORK/audit')
out.mkdir(exist_ok=True)
(out/'MIDDLE_C4_CERTIFICATE.txt').write_text(report)
print(report)
