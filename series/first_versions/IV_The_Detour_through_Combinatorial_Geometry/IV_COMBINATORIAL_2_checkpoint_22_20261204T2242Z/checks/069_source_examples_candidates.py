#!/usr/bin/env python3
"""Reproduce the two ancillary v1 examples; this is findings-only evidence."""
from pathlib import Path
import hashlib
import json

R=Path(__file__).resolve().parents[2]
pdf=R/'tmp/069_literature/GW2026_v1.pdf'
N=10
A={0,1,5,6}
B={(-a)%N for a in A}
def stab(S):
    return sorted(h for h in range(N)if {(x+h)%N for x in S}==S)
differences={(a-b)%N for a in A for b in A}
r=[sum((g-a)%N in B for a in A)for g in range(N)]
assert stab(A)==stab(differences)==[0,5]
assert r==[4,2,0,0,2,4,2,0,0,2]
assert sum(min(v,3)for v in r)==14==4*4-(2-1)*2
assert 3*4+3*4-1*(2-1)==23!=14
r2=[sum(a^b==g for a in [1,2,3]for b in [1,2,3])for g in range(4)]
assert r2==[3,2,2,2]
assert sum(min(v,2)for v in r2)==8
assert 2*(3+3-4)==4!=8
result={
    'GW_v1_pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),
    'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'status':'two exact admissible witnesses reproduced; independent second reading pending',
    'first_example':{'group':'C10','A':sorted(A),'B':sorted(B),'H':[0,5],
        'H_A':stab(A),'H_A_minus_A':stab(differences),'s':1,'u':1,'t':3,
        'representation':r,'actual_capped':14,'printed_final_expression':23},
    'second_example':{'group':'C2 squared','A':[1,2,3],'B':[1,2,3],
        'H':[0,1,2,3],'t':2,'representation':r2,'actual_capped':8,
        'printed_expression':4},
    'rejected_model':'The initially considered C6 first-example model fails the stabilizer hypothesis and is not evidence.',
    'scope':'NEW_FINDINGS amendment only; no chapter statement is changed.'
}
(R/'book/checks/069_source_examples_candidates.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS: both admissible ancillary-example witnesses; findings only')
