#!/usr/bin/env python3
"""Root read-only replay, frozen bindings and literal diff for GCT reader11."""
from pathlib import Path
from datetime import datetime, timezone
import difflib
import hashlib
import json
import re
import subprocess
import sys

B=Path(__file__).resolve().parents[1]
R=B/'records'
P=R/'independent/GCT_NO_EQUATIONS_DEGREE_TEN_REVIEW_11'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
checked={}
def walk(v):
    if isinstance(v,dict):
        if {'path','bytes','sha256'} <= v.keys():
            p=Path(v['path'])
            assert p.is_absolute()
            assert p.stat().st_size==v['bytes'] and sha(p)==v['sha256'],p
            checked[str(p)]=v
        for x in v.values(): walk(x)
    elif isinstance(v,list):
        for x in v: walk(x)
for name in ('INITIAL_FREEZE.json','FINAL_FREEZE.json','SOURCE_RECEIPTS.json','AI_EXPOSURE.json'):
    walk(json.loads((P/name).read_text()))
old=(P/'INITIAL.md').read_text().splitlines(keepends=True)
new=(P/'FINAL.md').read_text().splitlines(keepends=True)
patch=(P/'INITIAL_TO_FINAL.diff').read_text()
assert patch==''.join(difflib.unified_diff(old,new,fromfile='INITIAL.md',tofile='FINAL.md'))
lines=patch.splitlines(keepends=True)
cursor=0;out=[];i=2;hunks=0;added=0;removed=0
while i<len(lines):
    m=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',lines[i])
    assert m,lines[i]
    start=int(m[1])-1
    assert start>=cursor
    out.extend(old[cursor:start]);cursor=start;i+=1;hunks+=1
    while i<len(lines) and not lines[i].startswith('@@ '):
        line=lines[i];i+=1
        if line.startswith(' '):
            assert old[cursor]==line[1:];out.append(old[cursor]);cursor+=1
        elif line.startswith('-'):
            assert old[cursor]==line[1:];cursor+=1;removed+=1
        elif line.startswith('+'): out.append(line[1:]);added+=1
        else: raise AssertionError(line)
out.extend(old[cursor:]);assert out==new
run=subprocess.run([sys.executable,str(P/'witness_from_definitions.py')],capture_output=True,text=True,check=True)
assert not run.stderr
observed=json.loads(run.stdout)
saved=json.loads((B.parents[1]/'work/gct_degree_ten_review_11/WITNESS_INITIAL.json').read_text())
def normalized(x):
    x=dict(x);x.pop('computed_at_utc',None);return x
assert normalized(observed)==normalized(saved)
own=json.loads((R/'GCT_DEGREE_TEN_ROOT_WITNESS_VERIFICATION_01.json').read_text())
assert all(observed['all_filters'].values()) and all(own['checks'].values())
own_weights={tuple(x['alpha']):x for x in own['alternant_terms']}
assert len(own_weights)==24
for term in observed['weyl_terms']:
    q=own_weights[tuple(term['weight'])]
    assert term['sign']==q['sign']
    assert term['monomial_multiset_count']==term['cycle_index_count']==q['weight_coefficient']
assert observed['ambient_multiplicity']==own['ambient_multiplicity']==276
for x in list(checked.values()): walk(x)
result={
 'verified_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root',
 'verified_bindings':list(checked.values()),
 'final_freeze_sha256':sha(P/'FINAL_FREEZE.json'),
 'diff_regenerated_exactly':True,'diff_applied_exactly':True,
 'diff_hunks':hunks,'diff_added_lines':added,'diff_removed_lines':removed,
 'code_replayed_without_writing_originals':True,
 'all_saved_fields_equal_except_actual_execution_time':True,
 'root_own_24_weights_and_signs_equal':True,
 'root_own_verification_sha256':sha(R/'GCT_DEGREE_TEN_ROOT_WITNESS_VERIFICATION_01.json'),
 'root_reading':'Entire INITIAL, FINAL, actual diff, mathematical code, both freezes, source cards and AI-exposure log read. The decisive human source arguments were separately read by root.',
 'independence_scope':'INITIAL geometry, polarization, exact canonical-map reduction and two finite witness algorithms precede all literature. Unsolicited AI snippets after INITIAL are declared; no unexposed FINAL or independent rediscovery of the conclusion is asserted.',
 'central_approval':False,'strict_movement_added':0,
 'limits':'Exact finite replay does not rerun the human seed rank computation or formally certify the global geometry.'
}
target=R/'GCT_DEGREE_TEN_SECOND_ROOT_PACKET_VERIFICATION_01.json'
with target.open('x') as f: json.dump(result,f,ensure_ascii=False,indent=2);f.write('\n')
target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),'sha256':sha(target),'bindings':len(checked),'hunks':hunks,'added':added,'removed':removed}))
