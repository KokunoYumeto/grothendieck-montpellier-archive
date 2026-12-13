"""Exact supplementary controls after the root convolution proof was frozen.

Group-algebra products use regular permutation matrices from SymPy;
cyclic products use exact polynomial reduction.  No old certificate is read.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'work_analysis/convolution_root_independent/POST_COMPARISON_CONTROLS.json'
assert not OUT.exists(), 'Preserve the first supplementary control receipt.'

# SymPy's multiplication is used consistently for the abstract group law.
a=Permutation(0,1,size=3)
b=Permutation(1,2,size=3)
elements=sorted(PermutationGroup(a,b).generate_schreier_sims(),key=lambda p:tuple(p.array_form))
identity=Permutation(size=3)
indices={g:i for i,g in enumerate(elements)}
unit=sp.zeros(len(elements),1);unit[indices[identity]]=1
def regular(g):
    matrix=sp.zeros(len(elements))
    for h in elements:matrix[indices[g*h],indices[h]]=1
    return matrix
def algebra(terms):
    return sum((c*regular(g) for g,c in terms),sp.zeros(len(elements)))
def values(matrix):return [int(x) for x in matrix*unit]
def profile(matrix):return sorted(values(matrix),reverse=True)
f=algebra([(identity,1),(a,2)])
g=algebra([(b,1),(~a*b,2)])
forward=profile(f*g);reverse=profile(g*f)
wrong=profile(f*regular(~b)*g)
assert forward==[5,4,0,0,0,0]
assert reverse==[4,2,2,1,0,0]
assert wrong==[4,2,2,1,0,0]
group_record={
 'elements_array_form':[p.array_form for p in elements],
 'a_array_form':a.array_form,'b_array_form':b.array_form,
 'method':'Exact left regular matrices for the SymPy permutation-group law.',
 'forward_values':values(f*g),'reverse_values':values(g*f),
 'forward_profile':forward,'reverse_profile':reverse,
 'wrong_side_translation_profile':wrong,
 'rearrangement_pairing':5,'total_mass':9,
}

X=sp.Symbol('X')
def cyclic_profile(polynomial,modulus):
    reduced=sp.Poly(sp.rem(polynomial,X**modulus-1,X),X)
    return sorted([int(reduced.nth(k)) for k in range(modulus)],reverse=True)
composite_records=[]
for modulus in [4,6,8,9,10,12,15,16,18,21,25]:
    prime=min(sp.factorint(modulus))
    interval=sum(X**i for i in range(prime))
    subgroup=sum(X**(i*(modulus//prime)) for i in range(prime))
    square=cyclic_profile(interval**2,modulus)
    cube=cyclic_profile(interval**3,modulus)
    subgroup_square=cyclic_profile(subgroup**2,modulus)
    subgroup_cube=cyclic_profile(subgroup**3,modulus)
    assert 3*prime-3<modulus
    assert sum(square[:prime])<prime**2==sum(subgroup_square[:prime])
    assert cube[0]<prime**2==subgroup_cube[0]
    composite_records.append({'modulus':modulus,'smallest_prime':prime,
      'interval_square_profile':square,'interval_cube_profile':cube,
      'subgroup_square_profile':subgroup_square,'subgroup_cube_profile':subgroup_cube,
      'square_largest_p_sum':sum(square[:prime]),'subgroup_largest_p_sum':prime**2,
      'no_wrap_degree':3*prime-3})

# The negative control is within an odd prime cyclic universe.
source_one=[1,0,0];source_two=[0,1,0];target=[1,0,0]
sorted_sum=sorted([x+y for x,y in zip(source_one,source_two)],reverse=True)
sum_sorted=[x+y for x,y in zip(sorted(source_one,reverse=True),sorted(source_two,reverse=True))]
target_sum=[2,0,0]
assert sorted_sum[1]>sum_sorted[1]
partial_sums=[{'k':k,'source':sum(sorted_sum[:k]),'target':sum(target_sum[:k])} for k in [1,2,3]]
assert all(r['source']<=r['target'] for r in partial_sums)
mww_record={'prime':3,'source_one':source_one,'source_two':source_two,
 'target_one':target,'target_two':target,'sorted_sum':sorted_sum,
 'sum_of_sorted_sources':sum_sorted,'failed_coordinate_zero_based':1,
 'correct_partial_sum_checks':partial_sums}

record={'checked_at':datetime.now(timezone.utc).isoformat(),
 'checked_by':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
 'exposure':'After immutable root proof and finite controls were frozen, and after the full prepared proof comparison.',
 'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 's3_exact_source_transpositions':group_record,
 'composite_same_input_witnesses':composite_records,
 'mww_entrywise_negative_control':mww_record,
 'all_assertions_passed':True}
OUT.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'checked_at':record['checked_at'],'s3':group_record,
 'composite_moduli_checked':len(composite_records),'mww':mww_record,
 'output_sha256':hashlib.sha256(OUT.read_bytes()).hexdigest()},indent=2))
