#!/usr/bin/env python3
"""Root tensor-matrix check from the displayed definition, before author code."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import json
import sympy as sp

B=Path(__file__).resolve().parents[1]
def kron_list(matrices):
    out=sp.ones(1,1)
    for matrix in matrices:out=sp.kronecker_product(out,matrix)
    return out
z=sp.Matrix([[0,0],[1,0]])
checks=[]
for degree in (2,3,4):
    local=[kron_list([z if j==i else sp.eye(2) for j in range(degree)]) for i in range(degree)]
    average=sum(local,sp.zeros(2**degree))/degree
    pair_sum=sum((local[i]*local[j] for i in range(degree) for j in range(degree) if i!=j),sp.zeros(2**degree))
    correct=pair_sum/degree**2
    printed=pair_sum/(degree*(degree-1))
    assert average*average==correct and printed!=correct
    source=sp.zeros(2**degree,1);source[0]=1
    assert (average*average)*source!=printed*source
    checks.append({'degree':degree,'correct_denominator':degree**2,
                   'printed_denominator':degree*(degree-1),'matrix_equality_corrected':True,
                   'printed_matrix_equality_rejected':True,
                   'nonzero_coordinates':[(i,str(v)) for i,v in enumerate(correct*source) if v]})
record={'verified_at_utc':datetime.now(timezone.utc).isoformat(),
        'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; effort not exposed',
        'status':'PASS','checks':checks,
        'exposure':'Author reported the defect and gave its claimed consequence. Root read the primary full proof and viewed pages7–8, then wrote these Kronecker-matrix controls without opening author normalization code. Targeted verification, not independent discovery.',
        'uniform_argument':'The composition of two 1/D-averaged sums has coefficient 1/D^2. Terms on the same position vanish; terms on different positions commute. Using unnormalized sums throughout propagation changes maps only by nonzero scalars and preserves injectivity.',
        'source_pdf':str(B.parents[1]/'work/gct_padded_multi_secant_14/supplement_q5_01/Ikenmeyer_McKay_Propagation_2015.pdf'),
        'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
        'strict_movement_added':0,'central_admission':False}
target=B/'records/IKENMEYER_PROPAGATION_NORMALIZATION_ROOT_CHECK_01.json'
with target.open('x') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),'sha256':sha256(target.read_bytes()).hexdigest()}))
