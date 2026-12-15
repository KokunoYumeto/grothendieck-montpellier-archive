#!/usr/bin/env python3
"""Exact finite checks in F_2[e]/(e^3); geometry is proved in the companion note."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json

def add(a,b):return a^b
def mul(a,b):
    c=0
    for i in range(3):
        for j in range(3-i):
            c^=(((a>>i)&1)*((b>>j)&1))<<(i+j)
    return c
def powr(a,n):
    c=1
    for _ in range(n):c=mul(c,a)
    return c
def curve(x,y,z):
    return add(add(mul(powr(y,2),z),mul(mul(x,y),z)),add(powr(x,3),powr(z,3)))

def main():
    e=2
    assert powr(e,3)==0 and powr(e,2)==4
    assert curve(e,1,0)==0
    assert curve(e,1^e,0)==0
    unit_inverse=1^e^powr(e,2)
    assert mul(1^e,unit_inverse)==1
    minus_e_x=mul(e,unit_inverse)
    assert minus_e_x==(e^powr(e,2)) and minus_e_x!=e
    assert curve(0,1,1)==0
    result={'actual_utc':datetime.now(timezone.utc).isoformat(),
            'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_B; /root',
            'ring':'F_2[e]/(e^3); integers encode coefficient bits',
            'e_x':e,'minus_e_normalized_x':minus_e_x,'nonzero_difference':minus_e_x^e,
            'curve_and_inverse_pass':True,'false_e_equals_minus_e_rejected':True,
            'false_two_c_zero_rejected_by_group_inverse':True,
            'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'geometric_proof_in_companion_note':True,'whole_proposition_6_6_refuted_by_this_test':False,
            'strict_movement':False}
    p=Path(__file__).resolve().parents[1]/'records/PARTSCH_ROOT_AFFINE_FINITE_CHECK_01.json'
    with p.open('x') as h:json.dump(result,h,ensure_ascii=False,indent=2);h.write('\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
