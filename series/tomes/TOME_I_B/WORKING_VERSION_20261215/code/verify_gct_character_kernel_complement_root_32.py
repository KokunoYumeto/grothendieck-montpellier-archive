#!/usr/bin/env python3
"""Second exact route: complementary Schur partitions for an odd rectangle.

Exposed targeted check after the root Weyl-convolution result, not an independent
reader. Newton trace recurrence replaces the earlier geometric-series product.
"""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import prod,factorial
import json
B=Path(__file__).resolve().parents[1];R=B/'records'

def partitions(k,maximum=None):
    if k==0:
        yield ()
        return
    for first in range(min(k,maximum if maximum is not None else k),0,-1):
        for rest in partitions(k-first,first):
            yield (first,)+rest

def character_average(size,delta,standard,sign_twist=False):
    delta=tuple(delta)+(0,)*(3-len(delta));cap=max(delta)+2
    rows=[];result=Fraction(0)
    for cycles in partitions(size):
        counts=Counter(cycles);z=prod(j**v*factorial(v) for j,v in counts.items())
        powers=[None]+[sum(j*v for j,v in counts.items() if k%j==0)-int(standard) for k in range(1,cap+1)]
        complete=[1]
        for k in range(1,cap+1):
            numerator=sum(powers[j]*complete[k-j] for j in range(1,k+1))
            assert numerator%k==0
            complete.append(numerator//k)
        terms=[]
        for p in permutations(range(3)):
            epsilon=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
            degrees=[delta[i]-i+p[i] for i in range(3)]
            value=epsilon*prod(complete[k] if k>=0 else 0 for k in degrees)
            terms.append({'permutation':p,'degrees':degrees,'sign':epsilon,'term':value})
        trace=sum(t['term'] for t in terms)
        twist=(-1)**(size-len(cycles)) if sign_twist else 1
        contribution=Fraction(trace*twist,z);result+=contribution
        rows.append({'cycles':cycles,'z':z,'power_sums':powers,'complete_functions':complete,
                     'all_six_determinant_terms':terms,'trace':trace,'twist':twist,'contribution':str(contribution)})
    assert result.denominator==1 and result>=0
    return int(result),rows

a=53;d=11;K=3*a;terms=[]
for j in range(7):
    for delta in partitions(j):
        if len(delta)>3:continue
        padded=delta+(0,)*(3-len(delta))
        eta=tuple(a-x for x in padded[::-1])
        inside,inside_rows=character_average(4,delta,True,True)
        outside,outside_rows=character_average(d-4,delta,False)
        terms.append({'j':j,'delta':padded,'eta':eta,'inside_sign_multiplicity':inside,
                      'outside_invariant_multiplicity':outside,'product':inside*outside,
                      'all_inside_classes':inside_rows,'all_outside_classes':outside_rows})
values={str(s):sum(t['product'] for t in terms if t['j']<=K-(4*s+1)) for s in [38,39,40]}
assert values=={'38':39,'39':0,'40':0}
previous=R/'GCT_CHARACTER_KERNEL_ROOT_WITNESS_32.json'
actual=json.loads(previous.read_text())
assert all(values[str(row['s'])]==row['majorant'] for row in actual['kernel_majorants'])
out=R/'GCT_CHARACTER_KERNEL_COMPLEMENT_ROOT_32.json';assert not out.exists()
result={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS targeted distinct formula',
        'exposure':'Root already knows its Weyl-convolution values; no separate reader32 results received. This is a second formula, not a blind calculation.',
        'a':a,'d':d,'K':K,'all_complementary_partition_terms':terms,'majorants':values,
        'derivation':'Multiplicity of det^a in S_eta(V) tensor S_delta(V) is one exactly for complementary eta, and zero otherwise. Since a is odd and det(W4)=sign, inside invariants equal sign multiplicity of S_delta(W4). This gives an actual sum of nonnegative integers.',
        'first_result':{'path':str(previous),'sha256':sha256(previous.read_bytes()).hexdigest()},
        'program_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
        'central_admission':False,'new_progress_units':0,'actual_kernel_dimension_not_asserted':True}
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),'bytes':out.stat().st_size,
 'majorants':values,'nonzero_terms':[{k:t[k] for k in ['j','delta','eta','inside_sign_multiplicity','outside_invariant_multiplicity','product']} for t in terms if t['product']]},indent=2))
