#!/usr/bin/env python3
"""Rebuild universal moment operators from the INITIAL21 definitions, no imported code."""
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
from datetime import datetime, timezone
from hashlib import sha256
import json

B=Path(__file__).resolve().parents[1];R=B/'records'
PRIME=103
PARTITIONS=[(8,1,1),(7,2,1),(6,3,1),(6,2,2),(5,4,1),(5,3,2),(4,4,2),(4,3,3)]
def basis(weight):
    generators=sorted((i,j,k) for i in range(weight[0]+1) for j in range(weight[1]+1)
                      for k in range(weight[2]+1) if i+j+k)
    @lru_cache(None)
    def rec(rem,start,left):
        if not any(rem):return ((),)
        if not left:return ()
        out=[]
        for z in range(start,len(generators)):
            a=generators[z]
            if all(a[i]<=rem[i] for i in range(3)):
                r=tuple(rem[i]-a[i] for i in range(3))
                out.extend((a,)+t for t in rec(r,z,left-1))
        return tuple(out)
    candidates=rec(tuple(weight),0,4)
    def allowed(mon):
        ds=sorted((sum(a) for a in mon),reverse=True)
        return sum(ds[2:])<=2 or ds==[4,3,3]
    return sorted(mon for mon in candidates if allowed(mon))

def act(mon,op):
    out=defaultdict(int)
    for j,a in enumerate(mon):
        aa=list(a)
        if op<3:
            coefficient=aa[op]
            if not coefficient:continue
            aa[op]-=1
        else:
            source=op-2;target=source-1
            coefficient=aa[source]
            if not coefficient:continue
            aa[source]-=1;aa[target]+=1
        new=list(mon[:j]+mon[j+1:])
        if any(aa):new.append(tuple(aa))
        out[tuple(sorted(new))]+=coefficient
    return dict(out)

def control(weight):
    columns=basis(weight);images=[];targetset=set()
    for mon in columns:
        image={}
        for op in range(5):
            for target,value in act(mon,op).items():
                key=(op,target);image[key]=value;targetset.add(key)
        images.append(image)
    targets=sorted(targetset);index={a:i for i,a in enumerate(targets)}
    entries=[];echelon={};pivots=[]
    for j,im in enumerate(images):
        vector={index[key]:value%PRIME for key,value in im.items() if value%PRIME}
        entries.extend((index[key],j,value) for key,value in im.items())
        while vector:
            pivot=min(vector)
            if pivot not in echelon:
                value=vector[pivot];inv=pow(value,-1,PRIME)
                normalized={i:v*inv%PRIME for i,v in vector.items()}
                echelon[pivot]=normalized;pivots.append({'column':j,'row':pivot,'pivot':value,
                                                        'normalized_column':sorted(normalized.items())})
                break
            factor=vector[pivot]
            for i,v in echelon[pivot].items():
                nv=(vector.get(i,0)-factor*v)%PRIME
                if nv:vector[i]=nv
                elif i in vector:del vector[i]
        assert vector,(weight,j,'unexpected dependence')
    assert len(echelon)==len(columns)
    return {'weight':weight,'columns':columns,'targets':targets,'entries':sorted(entries),
            'rows':len(targets),'cols':len(columns),'rank':len(echelon),'prime':PRIME,
            'elimination':pivots,'selected_minor_determinant_mod_prime':
            __import__('functools').reduce(lambda a,p:a*p['pivot']%PRIME,pivots,1)}

assert all(PRIME%k for k in range(2,11))
results=[]
for weight in PARTITIONS:
    c=control(weight);results.append(c)
    print(json.dumps({k:c[k] for k in ['weight','rows','cols','rank','selected_minor_determinant_mod_prime']}),flush=True)
assert [(c['rows'],c['cols']) for c in results]==[(253,97),(447,160),(625,208),(818,257),(730,234),(1080,317),(1191,343),(1387,377)]
out=R/'GCT_NEXT_EVEN_UNIVERSAL_MOMENTS_ROOT_01.json';assert not out.exists()
record={'created_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
        'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I/TOME_I_B; root; effort not exposed',
        'exposure':'INITIAL21 mathematical statements and proof read. No INITIAL21 code or mathematical output opened before writing and executing this independent construction. Root14 alternative uniform proof already written.',
        'method':'enumeration of moment monomials, direct five derivations, sparse column elimination modulo103',
        'all_partitions_of_ten_with_three_positive_parts':PARTITIONS,'controls':results,
        'source_proof_sha256':sha256((R/'independent/GCT_NEXT_EVEN_BORDER_SECOND_REVIEW_21/INITIAL.md').read_bytes()).hexdigest(),
        'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),'central_admission':False}
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'path':str(out),'bytes':out.stat().st_size,'sha256':sha256(out.read_bytes()).hexdigest()},indent=2))
