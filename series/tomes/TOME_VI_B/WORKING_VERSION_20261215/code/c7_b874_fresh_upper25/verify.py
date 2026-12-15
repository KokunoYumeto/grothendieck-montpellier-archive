"""Archive of the fresh inline upper-construction check run at 07:37 UTC.

The body below is the code used before the first complete numerical proof
was saved. It was archived as a file only after the required full-target
comparison. No second execution is claimed. Run from the series root.
The assertion before writing preserves an existing first-run result.
The transformation-pair input is embedded explicitly below.
"""

from itertools import product
import json
from datetime import datetime, timezone
from pathlib import Path
I=tuple(range(3)); J=tuple(range(5))
idpair=(I,J)
actors={'a':('002','02200'),'b':('002','41144'),'c':('010','04034'),'d':('202','03300'),'e':('202','12211'),'f':('202','40044'),'g':('212','00334')}
pairs={'1':idpair}
for i in I:
    for j in J:
        pairs[f'x{i}{j}']=((i,)*3,(j,)*5)
for name,(s,t) in actors.items():
    pairs[name]=(tuple(map(int,s)),tuple(map(int,t)))
lookup={v:k for k,v in pairs.items()}
def mul(a,b):
    s,t=pairs[a]; u,v=pairs[b]
    return lookup[(tuple(s[u[i]] for i in I),tuple(v[t[j]] for j in J))]
assert len(pairs)==len(lookup)==23
for a,b in product(pairs, repeat=2): mul(a,b)
U=['1']+[f'x{i}{j}' for i in (0,2) for j in J]+list(actors)
assert len(U)==18 and len(set(U))==18
assert all(mul(a,b) in U for a,b in product(U,repeat=2))
ui={v:i for i,v in enumerate(U)}
def category(n):
    # Source endomorphisms 0..17; sink 18..17+n; cross 18+n..20+n.
    src=[0]*18+[1]*n+[0]*3
    dst=[0]*18+[1]*n+[1]*3
    eA=0; eB=18; base=18+n
    def compose(g,f):
        if dst[f]!=src[g]: return None
        if g<18 and f<18: return ui[mul(U[f],U[g])]
        if 18<=g<base and 18<=f<base:
            if g==18: return f
            if f==18: return g
            return f
        if g>=base and f<18:
            return base+pairs[U[f]][0][g-base]
        if 18<=g<base and f>=base: return f
        raise AssertionError((g,f))
    return src,dst,compose
src,dst,comp=category(4)
src22,dst22,comp22=category(1)
N=len(src)
paircount=triplecount=0
for f in range(N):
    assert comp(f,0 if src[f]==0 else 18)==f
    assert comp(0 if dst[f]==0 else 18,f)==f
for g,f in product(range(N), repeat=2):
    gf=comp(g,f)
    if gf is None: continue
    paircount+=1
    assert src[gf]==src[f] and dst[gf]==dst[g]
for h,g,f in product(range(N), repeat=3):
    if comp(g,f) is None or comp(h,g) is None: continue
    triplecount+=1
    assert comp(h,comp(g,f))==comp(comp(h,g),f)
R=list(range(18))+[18]*4+[19,20,21]
Inc=list(range(19))+[22,23,24]
eta=[0,19]
for g,f in product(range(N), repeat=2):
    if comp(g,f) is not None:
        assert R[comp(g,f)]==comp22(R[g],R[f])
for g,f in product(range(22), repeat=2):
    if comp22(g,f) is not None:
        assert Inc[comp22(g,f)]==comp(Inc[g],Inc[f])
assert all(R[Inc[f]]==f for f in range(22))
for f in range(N):
    assert comp(f,eta[src[f]])==comp(eta[dst[f]],Inc[R[f]])
F=U+['1']*4+[f'x{i}0' for i in I]
for g,f in product(range(N), repeat=2):
    if comp(g,f) is not None:
        assert F[comp(g,f)]==mul(F[f],F[g])
report={
 'task':'B-00874 fresh numerical reproof; literal 25-arrow upper construction only',
 'checked_utc':datetime.now(timezone.utc).isoformat(),
 'source':'Transformation pairs transcribed directly from the permitted included finmon_minimum_consequences.tex; no target or prior-work-notes proof read',
 'source_monoid_order':18,'sink_monoid_order':4,'cross_states':3,'total_arrows':25,
 'composable_pairs':paircount,'composable_triples':triplecount,
 'identities_checked':True,'associativity_checked':True,
 'retraction_functor_R_checked_on_all_pairs':True,'inclusion_functor_I_checked_on_all_pairs':True,
 'R_I_identity_checked':True,'natural_transformation_I_R_to_identity_checked_arrows':25,
 'actual_composite_functor_to_monoid23_op_checked_on_all_pairs':True,
 'homotopy_type_input':'The already proved thm:finmon-cp2-upper22 and thm:finmon-cp23. Their homology, cups, and old censuses were not recomputed.',
 'scope':'This fresh finite check verifies only the newly specified category and its literal maps. The mathematical homotopy equivalence follows from the displayed natural transformation and the established C22 comparison.'
}
path=Path('TOME_VI_B/work_notes/c7_b874_fresh_upper25_check.json')
assert not path.exists()
path.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
