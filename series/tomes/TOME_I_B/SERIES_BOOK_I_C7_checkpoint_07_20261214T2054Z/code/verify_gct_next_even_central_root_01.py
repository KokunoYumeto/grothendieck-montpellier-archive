#!/usr/bin/env python3
"""Own central derivative map, before reading author20 mathematical code."""
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
from math import comb, prod, isqrt
from hashlib import sha256
import json

B=Path(__file__).resolve().parents[1];R=B/'records';pmod=1000003
assert all(pmod%j for j in range(2,isqrt(pmod)+1))
def compositions(n,k):
    if k==1:
        yield (n,);return
    for a in range(n+1):
        for rest in compositions(n-a,k-1):yield (a,)+rest
def lower(a,i):return tuple(x-(j==i) for j,x in enumerate(a))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def multinomial_split(g,a):
    return prod(comb(x,y) for x,y in zip(g,a)) if all(x>=y for x,y in zip(g,a)) else 0
records=[]
for dim,s in [(2,3),(2,4),(3,3)]:
    lo=list(compositions(s,dim));hi=list(compositions(s+1,dim));upper=list(compositions(s+2,dim))
    rows=[(i,a,b) for i in range(dim) for a in lo for b in hi];ri={x:j for j,x in enumerate(rows)}
    cols=[('X',a,b) for j,a in enumerate(hi) for b in hi[j:]]+[('Y',a,b) for a in upper for b in lo]
    ci={x:j for j,x in enumerate(cols)};matrix=[{} for _ in rows]
    for j,(kind,a,b) in enumerate(cols):
        terms=[]
        if kind=='X':
            for i in range(dim):
                if a[i]:terms.append(((i,lower(a,i),b),a[i]))
                if b[i]:terms.append(((i,lower(b,i),a),b[i]))
        else:
            for i in range(dim):
                if a[i]:terms.append(((i,b,lower(a,i)),a[i]))
        for row,value in terms:
            row0=matrix[ri[row]];row0[j]=row0.get(j,0)+value
    M=2*s+2;models=[]
    for gamma in compositions(M,dim):
        vector={}
        for a in hi:
            b=tuple(x-y for x,y in zip(gamma,a))
            if min(b)<0:continue
            pair=tuple(sorted((a,b)));j=ci[('X',*pair)]
            vector[j]=vector.get(j,Fraction())+Fraction(multinomial_split(gamma,a),comb(M,s+1))
        for a in upper:
            b=tuple(x-y for x,y in zip(gamma,a))
            if min(b)<0:continue
            j=ci[('Y',a,b)]
            vector[j]=Fraction(-2*(s+1),s+2)*Fraction(multinomial_split(gamma,a),comb(M,s+2))
        vector={j:v for j,v in vector.items() if v}
        assert vector and all(add(cols[j][1],cols[j][2])==gamma for j in vector)
        assert sum(v for j,v in vector.items() if cols[j][0]=='X')==1
        assert all(sum(Fraction(v)*vector.get(j,Fraction()) for j,v in row.items())==0 for row in matrix)
        models.append({'weight':gamma,'vector':[[j,v.numerator,v.denominator] for j,v in sorted(vector.items())]})
    pivots={};pivot_trace=[]
    for row_index,row in enumerate(matrix):
        v={j:x%pmod for j,x in row.items() if x%pmod}
        while v:
            j=min(v)
            if j not in pivots:
                inv=pow(v[j],-1,pmod);v={k:x*inv%pmod for k,x in v.items()}
                pivots[j]=v;pivot_trace.append({'source_row':row_index,'column':j,'normalized_row':sorted(v.items())});break
            a=v[j]
            for k,x in pivots[j].items():
                z=(v.get(k,0)-a*x)%pmod
                if z:v[k]=z
                else:v.pop(k,None)
    assert len(models)==comb(M+dim-1,dim-1)
    assert len(pivots)+len(models)==len(cols)
    records.append({'dimW':dim,'s':s,'rows':rows,'columns':cols,'matrix_sparse_rows':[sorted(x.items()) for x in matrix],
                    'models':models,'rank_mod_prime':len(pivots),'pivot_trace':pivot_trace,
                    'kernel_dimension_over_Q':len(models),'central_scalars':[2*(s+1),s+2],
                    'certificate':'Models have distinct total weights, nonzero X component, and vanish exactly under the rational map. Full complementary rank modulo the certified prime proves they span the rational kernel.'})
out=R/'GCT_NEXT_EVEN_CENTRAL_ROOT_CONTROLS_01.json';assert not out.exists()
j={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','prime':pmod,'cases':records,
   'exposure':'Root read the entire author20 INITIAL proof and its announced scalar normalization after own pre-proof and first HW control program were frozen. No author20 mathematical code was read or imported before this program. Definitions and matrix arithmetic here are newly written; this is a check after proof exposure, not an independent discovery.',
   'scope':'Exact finite derivative maps, full kernels and scalar conventions only. The uniform symmetric-group argument is a separate proof. No central admission.',
   'program_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),'strict_movement':0}
out.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),'status':'PASS','kernel_dimensions':[x['kernel_dimension_over_Q'] for x in records]}))
