"""Exact checks used in the quadratic chapter and its source-reading notes.
No external libraries. The F4 check addresses only the literal uniqueness
claim in Voight--Wu v2 Proposition 5.2.5, not their main equivalence theorem.
"""
from itertools import permutations
from math import isqrt
from pathlib import Path
import json

def det(A):
    n=len(A);ans=0
    for p in permutations(range(n)):
        sign=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        prod=sign
        for i,j in enumerate(p):prod*=A[i][j]
        ans+=prod
    return ans

G=[[2,-1,0,1,0],[-1,2,-1,0,1],[0,-1,2,0,0],[1,0,0,6,-1],[0,1,0,-1,7]]
minors=[det([r[:n] for r in G[:n]]) for n in range(1,6)]
assert minors==[2,3,4,21,117]
values=sorted({5*5-c*c for c in [1,2]}|{5-c*c for c in [0,3]})
assert values==[-4,5,21,24]
assert not any(v>=0 and isqrt(v)**2==v for v in values)

# F4 = F2[a]/(a*a+a+1); two-bit coordinates c+d*a.
def add(x,y):return x^y
def mul(x,y):
    c,d=x&1,x>>1;e,f=y&1,y>>1
    return ((c*e+d*f)%2)+2*((c*f+d*e+d*f)%2)
def conj(x):return mul(x,x)
def trace(x):return add(x,conj(x))
def norm(x):return mul(x,conj(x))
assert conj(2)==3 and conj(3)==2
assert all(conj(add(x,y))==add(conj(x),conj(y)) and conj(mul(x,y))==mul(conj(x),conj(y)) for x in range(4) for y in range(4))
assert all(conj(x)>>1==x>>1 for x in range(4)) # identity on F4/F2
assert all(trace(conj(x))==trace(x) and norm(conj(x))==norm(x) for x in range(4))
# Chosen generator is exchanged; therefore fixing the generator or the
# faithful module action would exclude conjugation, but these are not the
# literal hypotheses of the quoted proposition.
result={'KKO_5_1':{'leading_principal_minors':minors,'possible_gram_determinants':values,'all_nonsquares':True},'VoightWu_v2_5_2_5_literal_uniqueness':{'quadratic_algebra':'F2[a]/(a^2+a+1)','automorphisms':['identity','Frobenius x -> x^2'],'distinct':True,'same_map_on_quotient_by_scalars':True,'both_preserve_trace_norm':True,'selected_generator_fixed_by_frobenius':False,'scope':'Literal uniqueness from quotient-line map only; no refutation of main equivalence claimed.'}}
p=Path(__file__).resolve().parents[1]/'audit/quadratic_exact_checks.json';p.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','output':str(p)}))
