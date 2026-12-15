#!/usr/bin/env python3
"""Exact rational interval and C2 category-bar signs, including failing controls."""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib

basis=('m','a','b')
deg={'m':0,'a':1,'b':1}
swap={'m':'m','a':'b','b':'a'}
def clean(d):return {k:v for k,v in d.items() if v}
def add(*chains):
    out=defaultdict(Q)
    for chain in chains:
        for k,v in chain.items():out[k]+=v
    return clean(out)
def scale(chain,s):return clean({k:v*s for k,v in chain.items()})
def apply(chain,func):return add(*(scale(func(k),v) for k,v in chain.items()))
def dv_word(word):
    out=defaultdict(Q);prefix=0
    for j,x in enumerate(word):
        if x!='m':
            target=word[:j]+('m',)+word[j+1:]
            out[target]+=(-1)**(prefix+1)
        prefix+=deg[x]
    return clean(out)
def flip_word(word):return tuple(swap[x] for x in word)
def dbar(key):
    p,word=key;out=defaultdict(Q)
    if p:
        out[(p-1,word)]+=1
        out[(p-1,flip_word(word))]+=(-1)**p
    for w,c in dv_word(word).items():out[(p,w)]+=(-1)**p*c
    return clean(out)
def delta(key):
    p,(x,)=key
    return {(p,('m',x)):Q(1)}
def homotopy(key,symmetric=True):
    p,(x,)=key
    if symmetric:return {(p,('a',x)):Q((-1)**(p+1),2),(p,('b',x)):Q((-1)**(p+1),2)}
    return {(p,('a',x)):Q((-1)**(p+1))}
def aw(key):
    p,(u,v)=key;out=defaultdict(Q)
    for r in range(p+1):
        left=swap[u] if (p-r)%2 else u
        out[((r,(left,)),(p-r,(v,)))]+=(-1)**((p-r)*deg[u])
    return clean(out)
def dtensor(key):
    left,right=key;out=defaultdict(Q)
    for a,c in dbar(left).items():out[(a,right)]+=c
    left_degree=left[0]+sum(deg[x] for x in left[1])
    for b,c in dbar(right).items():out[(left,b)]+=(-1)**left_degree*c
    return clean(out)

coefficient_identities=0
for x in basis:
    key=(0,(x,))
    lhs=add(apply(homotopy(key),dbar),apply(dbar(key),homotopy))
    assert lhs==delta(key)
    coefficient_identities+=1

bar_homotopy_identities=aw_identities=full_diagonal_identities=0
for p in range(7):
    for x in basis:
        key=(p,(x,))
        assert add(apply(homotopy(key),dbar),apply(dbar(key),homotopy))==delta(key)
        bar_homotopy_identities+=1
        H=apply(homotopy(key),aw)
        Hd=apply(apply(dbar(key),homotopy),aw)
        assert add(apply(H,dtensor),Hd)==apply(delta(key),aw)
        full_diagonal_identities+=1
    for u,v in product(basis,repeat=2):
        key=(p,(u,v))
        assert apply(aw(key),dtensor)==apply(dbar(key),aw)
        aw_identities+=1

# Without the symmetric mean, the objectwise formula is not natural under flip.
bad_key=(1,('m',))
bad_lhs=add(apply(homotopy(bad_key,False),dbar),
            apply(dbar(bad_key),lambda k:homotopy(k,False)))
assert bad_lhs!=delta(bad_key)
bad_residual=add(bad_lhs,scale(delta(bad_key),-1))

# The power2 map commutes with the reflection and fixes the collapsed endpoints.
power_checks=0
for j in range(48):
    t=Q(j,48)
    assert (2*((-t)%1))%1==(-(2*t))%1
    power_checks+=1
assert (2*Q(0))%1==(2*Q(1))%1==0

report={
 'checked_at_utc':datetime.now(timezone.utc).isoformat(),
 'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'relative_interval_basis':'m in degree0; a,b in degree1; d(a)=d(b)=-m',
 'coefficient_diagonal_homotopy_basis_identities':coefficient_identities,
 'normalized_C2_bar_homotopy_identities_p0_through6':bar_homotopy_identities,
 'horizontal_AW_chain_map_basis_identities_p0_through6':aw_identities,
 'full_reduced_diagonal_homotopy_identities_p0_through6':full_diagonal_identities,
 'unsymmetrized_edge_control_rejected':True,
 'unsymmetrized_residual':[[repr(k),str(v)] for k,v in sorted(bad_residual.items(),key=lambda z:repr(z[0]))],
 'exact_rational_circle_power_reflection_checks':power_checks,
 'collapsed_endpoint_checks':True,
 'scope':'Fresh controls of the displayed coefficient homotopy, total-bar sign and horizontal Alexander–Whitney sign on the actual C2 flip diagram. This finite-range program tests the formulas and a failing nonsymmetric homotopy; the written natural chain identities prove every degree and every finite source category. No integral conclusion or historical computation replay is claimed.'
}
out=Path(__file__).resolve().parents[1]/'work_notes/c7_binary_interval_diagonal_controls.json'
assert not out.exists()
out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
