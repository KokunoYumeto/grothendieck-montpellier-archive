#!/usr/bin/env python3
"""Replay the second reader's frozen INITIAL and compare all exact terms."""
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
import hashlib,json,subprocess,sys

B=Path(__file__).resolve().parents[1]
R=B/'records';P=R/'independent/GCT_SECANT_AMPLIFICATION_SECOND_REVIEW_13'
code=P/'checks_from_definitions.py'
before=hashlib.sha256(code.read_bytes()).hexdigest()
proc=subprocess.run([sys.executable,str(code)],capture_output=True,text=True,check=True)
assert not proc.stderr
actual=json.loads(proc.stdout)
expected=json.loads((P/'INITIAL_CHECKS.json').read_text())
assert actual==expected
root=json.loads((R/'GCT_SECANT_AMPLIFICATION_ROOT_WITNESS_01.json').read_text())
terms={tuple(t['alpha']):t for t in root['alternant_terms']}
comparison_count=0
calc=actual['ambient_calculation']
for w in calc['signed_weights']:
    own=terms[tuple(w['weight'])]
    assert w['sign']==own['sign'] and w['weight_multiplicity']==own['weight_coefficient']
for cycle in calc['per_cycle_trace']:
    for term in cycle['terms']:
        w=calc['signed_weights'][term['weight_index']]
        own=terms[tuple(w['weight'])]
        trace={tuple(c['cycles']):c for c in own['cycle_terms']}
        c=trace[tuple(cycle['cycle_type'])]
        assert c['z']==cycle['centralizer']
        assert Fraction(c['term'])==Fraction(term['product'],cycle['centralizer'])
        assert term['signed']==w['sign']*term['product']
        comparison_count+=1
assert comparison_count==1344
assert actual['computed']['ambient']==root['ambient_multiplicity']
assert hashlib.sha256(code.read_bytes()).hexdigest()==before
bindings=[]
for p in [P/'INITIAL.md',P/'INITIAL_FREEZE.json',code,P/'INITIAL_CHECKS.json',
          R/'GCT_SECANT_AMPLIFICATION_ROOT_WITNESS_01.json']:
    bindings.append({'path':str(p.relative_to(B)),'bytes':p.stat().st_size,
                     'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
out={'verified_at_utc':datetime.now(timezone.utc).isoformat(),
     'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I / TOME_I_B; /root',
     'reasoning_effort':'not exposed; not inferred','status':'PASS','bindings':bindings,
     'full_program_output_exactly_equal':True,'rational_cycle_weight_terms_compared':comparison_count,
     'weight_multiplicities_compared':24,'ambient_multiplicity':root['ambient_multiplicity'],
     'reading':'Root read complete INITIAL and complete checks_from_definitions.py before this replay.',
     'scope':'Initial finite controls only. FINAL, source audit, seals and POST comparison remain separate.',
     'permanent_multiplicity':'unknown','central_admission':False,'strict_movement_added':0}
target=R/'GCT13_INITIAL_ROOT_CONTROLS_01.json'
with target.open('x') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),
                  'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'terms':comparison_count}))
