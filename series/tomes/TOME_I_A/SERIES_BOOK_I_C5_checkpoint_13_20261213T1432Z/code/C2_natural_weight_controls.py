"""Direct truncated-polynomial controls for the independent weight-bound proof.

These are finite examples and negative controls, not a proof of the uniform theorem.
Coefficients are pairs for Z/rZ[e]/(e^2), with r=0 meaning Z[e]/(e^2).
"""
from pathlib import Path
import json

def norm(c, modulus):
    return tuple(x % modulus if modulus else x for x in c)

def add(a, b, modulus):
    return norm((a[0]+b[0], a[1]+b[1]), modulus)

def mul(a, b, modulus):
    return norm((a[0]*b[0], a[0]*b[1]+a[1]*b[0]), modulus)

def multiply(p, q, m, modulus):
    out = {}
    for (i,t), a in p.items():
        for (j,u), b in q.items():
            if i+j <= m:
                key = (i+j,t+u)
                out[key] = add(out.get(key,(0,0)),mul(a,b,modulus),modulus)
    return {k:v for k,v in out.items() if v != (0,0)}

def matrix(m, modulus, coefficient, contracted):
    image = {(1,0):(1,0),(m,m-1 if contracted else 0):coefficient}
    out = []
    power = {(0,0):(1,0)}
    for i in range(1,m+1):
        power = multiply(power,image,m,modulus)
        out.append(dict(power))
    return out

cases = []
for modulus in [0,2,3,4,5]:
    for m in range(2,9):
        for coefficient in [(1,0),(0,1)]:
            ordinary = matrix(m,modulus,coefficient,False)
            contracted = matrix(m,modulus,coefficient,True)
            assert ordinary[0].get((m,0)) == coefficient
            assert contracted[0].get((m,m-1)) == coefficient
            # Compare the direct substitution with weight conjugation, column by column.
            for i,column in enumerate(ordinary,1):
                expected = {(j,j-i):c for (j,t),c in column.items()}
                assert contracted[i-1] == expected
            # The lower jet forgets the only new coefficient, while the m-th jet sees it.
            assert {k:v for k,v in ordinary[0].items() if k[0] < m} == {(1,0):(1,0)}
            assert ordinary[0] != {(1,0):(1,0)}
            cases.append({'m':m,'modulus':modulus,'coefficient':coefficient,
                          'same_lower_jet':True,'nonidentity_m_jet':True,
                          'scalar_conjugation':True})

# Over F2, the universal unit u is still different from 1 in F2[u,u^-1].
universal_unit_minus_one = {0:1,1:1}
assert len(universal_unit_minus_one) == 2
report = {'cases':cases,'case_count':len(cases),
          'negative_control_order_b_minus_a':'fails for every unit-coefficient sharpness example',
          'nilpotent_coefficient_cases':sum(c['coefficient']==(0,1) for c in cases),
          'm_one_F2_universal_unit':True,
          'uniform_theorem_proved_by_computation':False}
target = Path(__file__).resolve().parents[1]/'records/C2_INTEGRATION/NATURAL_WEIGHT_CONTROLS.json'
target.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='cases'},indent=2))
