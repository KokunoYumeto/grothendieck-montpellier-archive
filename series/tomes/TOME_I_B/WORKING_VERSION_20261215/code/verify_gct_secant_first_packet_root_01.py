#!/usr/bin/env python3
"""Root integrity, exact diff, code replay, and 24 by 56 coefficient comparison."""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
import hashlib
import difflib
import json
import re
import subprocess

B=Path(__file__).resolve().parents[1]
R=B/'records'
P=R/'independent/GCT_SECANT_AMPLIFICATION_REVIEW_12'
bindings=[]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def binding(q):
    p=Path(q['path'])
    assert p.stat().st_size==q['bytes'] and digest(p)==q['sha256'],p
    bindings.append(q)
manifest=json.loads((P/'FINAL_MANIFEST.json').read_text())
for q in manifest['files']+manifest['reused_prior_primary_bindings']:
    binding(q)
seal=json.loads((P/'FINAL.seal.json').read_text())
for key in ('final','actual_diff','manifest','diff_validation'):
    binding(seal[key])
for q in json.loads((P/'INITIAL.seal.json').read_text())['files']:
    binding(q)

old=(P/'INITIAL.md').read_text().splitlines(keepends=True)
new=(P/'FINAL.md').read_text().splitlines(keepends=True)
patch=(P/'INITIAL_TO_FINAL.diff').read_text()
lines=patch.splitlines(keepends=True)
regenerated=''.join(difflib.unified_diff(old,new,
    fromfile=lines[0][4:].rstrip('\n'),tofile=lines[1][4:].rstrip('\n')))
assert regenerated==patch
cursor=0;out=[];hunks=added=removed=0;i=2
while i<len(lines):
    m=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',lines[i])
    assert m,lines[i]
    start=int(m[1])-1
    assert start>=cursor
    out.extend(old[cursor:start]);cursor=start;i+=1;hunks+=1
    while i<len(lines) and not lines[i].startswith('@@ '):
        line=lines[i];i+=1
        if line.startswith(' '):
            assert old[cursor]==line[1:]
            out.append(old[cursor]);cursor+=1
        elif line.startswith('-'):
            assert old[cursor]==line[1:]
            cursor+=1;removed+=1
        elif line.startswith('+'):
            out.append(line[1:]);added+=1
        else:raise AssertionError(line)
out.extend(old[cursor:]);assert out==new

def normal(o):
    o=json.loads(json.dumps(o))
    o.pop('started_at_utc',None);o.pop('finished_at_utc',None)
    return o
replays=[]
for program,output in [('check_witness_initial.py','INITIAL_WITNESS_OUTPUT.json'),
                       ('check_final_audit.py','FINAL_AUDIT_OUTPUT.json')]:
    code=(P/program).read_text()
    marker=f"(OUT/'{output}').write_text"
    assert code.count(marker)==1
    ns={'__file__':str(P/program)}
    exec(compile(code.split(marker,1)[0],str(P/program),'exec'),ns)
    assert normal(ns['result'])==normal(json.loads((P/output).read_text()))
    replays.append({'program':program,'output':output,'equal_except_actual_execution_times':True})

own=json.loads((R/'GCT_SECANT_AMPLIFICATION_ROOT_WITNESS_01.json').read_text())
author=json.loads((P/'INITIAL_WITNESS_OUTPUT.json').read_text())
assert own['ambient_multiplicity']==author['ambient_multiplicity']==17948594672198410475317
assert [x['alpha'] for x in own['alternant_terms']]==author['all_24_shifted_weights']
compared=0
for row in author['class_records']:
    cycle=tuple(row['cycle_type'])
    values=[]
    for term in own['alternant_terms']:
        found=[c for c in term['cycle_terms'] if tuple(c['cycles'])==cycle]
        assert len(found)==1
        value=term['sign']*Fraction(found[0]['term'])*found[0]['z']
        assert value.denominator==1
        values.append(int(value))
    assert values==row['all_24_signed_terms']
    assert sum(values)==row['alternant_character']==row['standard_character']
    compared+=len(values)
assert compared==24*56
assert own['values']['Npar_table']==author['Npar_table']
for j in ('2','3','4'):
    root_min=own['values']['T_minimizers'][j]
    author_min=author['values']['T_minimizers'][j]
    assert root_min[0]==author_min[0] and root_min[1:] in author_min[1]
for q in list(bindings):
    p=Path(q['path'])
    assert p.stat().st_size==q['bytes'] and digest(p)==q['sha256']

report={
    'verified_at_utc':datetime.now(timezone.utc).isoformat(),
    'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root',
    'reasoning_effort':'not exposed; not inferred',
    'status':'PASS','material_bindings':bindings,'binding_count':len(bindings),
    'diff_regenerated_exactly':True,'diff_applied_exactly':True,
    'diff_generator':'Python difflib.unified_diff, matching the frozen author diff; GNU diff uses different valid repeated-blank-line alignments.',
    'verifier_correction':'Initial root attempt required the GNU alignment unnecessarily and stopped before any report or frozen-file mutation. Corrected to the actual generator and independently applies every patch hunk.',
    'diff_hunks':hunks,'diff_added_lines':added,'diff_removed_lines':removed,
    'read_only_mathematical_replays':replays,
    'root_own_from_definitions_comparison':{'weight_count':24,'cycle_classes':56,
        'all_signed_contributions_compared':compared,'Npar_full_table_equal':True,'all_T_minimizers_valid':True,
        'own_receipt_sha256':digest(R/'GCT_SECANT_AMPLIFICATION_ROOT_WITNESS_01.json')},
    'root_reading':'Entire INITIAL, FINAL, actual diff, both mathematical programs, exposure record and import record read. Earlier approved Brion/Iarrobino and Landsberg/Simis-Ulrich root primary reads retained; no new literature re-proof claimed.',
    'scope':'First candidate packet only; second statement-only reconstruction and POST confrontation still required.',
    'central_admission':False,'strict_movement_added':0,
    'permanent_multiplicity':'unknown; no positivity or zero value asserted',
    'limits':'Finite replay and integrity do not formally certify the uniform geometric theorem. Raw primary source copies stay in scratch work only.'
}
target=R/'GCT_SECANT_FIRST_ROOT_PACKET_VERIFICATION_01.json'
with target.open('x') as f:
    json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),'sha256':digest(target),
    'bindings':len(bindings),'diff_hunks':hunks,'added':added,'removed':removed,'contributions':compared}))
