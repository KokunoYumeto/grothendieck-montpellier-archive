#!/usr/bin/env python3
"""Root integrity, exact-diff and read-only replay of the first GCT packet."""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
import difflib
import hashlib
import json
import re

B = Path(__file__).resolve().parents[1]
R = B / 'records'
P = R / 'independent/GCT_ALL_DEGREE_FRONTIER_REVIEW_10'


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def binding(x):
    p = Path(x['path'])
    assert p.stat().st_size == x['bytes'] and digest(p) == x['sha256'], p
    return x


manifest = json.loads((P/'MANIFEST.json').read_text())
checked = [binding(x) for x in manifest['files']]
seal = json.loads((P/'FINAL.seal.json').read_text())
for k in ('initial','initial_seal','statement','final','true_diff','manifest'):
    binding(seal[k])
old = (P/'INITIAL.md').read_text().splitlines(keepends=True)
new = (P/'FINAL.md').read_text().splitlines(keepends=True)
patch = (P/'INITIAL_TO_FINAL.diff').read_text()
lines = patch.splitlines(keepends=True)
fromfile, fromdate = lines[0][4:].rstrip('\n').split('\t',1)
tofile, todate = lines[1][4:].rstrip('\n').split('\t',1)
generated = ''.join(difflib.unified_diff(old,new,fromfile=fromfile,tofile=tofile,fromfiledate=fromdate,tofiledate=todate))
assert generated == patch
out=[];cursor=0;hunks=0;plus=0;minus=0;i=2
while i < len(lines):
    m=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',lines[i])
    assert m, lines[i]
    start=int(m[1])-1
    assert start >= cursor
    out.extend(old[cursor:start]);cursor=start;i+=1;hunks+=1
    while i < len(lines) and not lines[i].startswith('@@ '):
        line=lines[i];i+=1
        if line.startswith(' '):
            assert old[cursor]==line[1:];out.append(old[cursor]);cursor+=1
        elif line.startswith('-'):
            assert old[cursor]==line[1:];cursor+=1;minus+=1
        elif line.startswith('+'):
            out.append(line[1:]);plus+=1
        else:
            raise AssertionError(line)
out.extend(old[cursor:])
assert out==new

# The mathematical prefix is executed verbatim. The suffix only writes/prints;
# excluding it preserves every sealed original file and execution timestamp.
code=(P/'checks_from_definitions.py').read_text()
marker="(OUT/'CHECKS_OUTPUT.json').write_text"
assert code.count(marker)==1
ns={}
exec(compile(code.split(marker,1)[0],str(P/'checks_from_definitions.py'),'exec'),ns)
observed=ns['result']
saved=json.loads((P/'CHECKS_OUTPUT.json').read_text())
def normalized(q):
    q=json.loads(json.dumps(q))
    q.pop('started_at_utc',None);q.pop('finished_at_utc',None)
    return q
assert normalized(observed)==normalized(saved)
assert json.loads(json.dumps(ns['certificate']))==json.loads((P/'AMBIENT_MULTIPLICITY_CERTIFICATE.json').read_text())

own=json.loads((R/'GCT_DEGREE_TEN_ROOT_WITNESS_VERIFICATION_01.json').read_text())
classes={}
for term in own['alternant_terms']:
    for cycle in term['cycle_terms']:
        key=tuple(cycle['cycles'])
        classes[key]=classes.get(key,Fraction(0))+term['sign']*Fraction(cycle['term'])*cycle['z']
for q in ns['certificate']['class_records']:
    assert classes[tuple(q['cycle_type'])]==q['direct_S4_alternant']==q['Schur_standard_character']
assert own['ambient_multiplicity']==ns['certificate']['direct_cycle_index_Weyl_coefficient']==276
for x in checked:
    binding(x)

report={
    'verified_at_utc':datetime.now(timezone.utc).isoformat(),
    'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root',
    'status':'PASS','material_bindings':checked,
    'final_seal_sha256':digest(P/'FINAL.seal.json'),
    'seal_bindings_verified':6,
    'diff_regenerated_exactly':True,'diff_applied_exactly':True,
    'diff_hunks':hunks,'diff_added_lines':plus,'diff_removed_lines':minus,
    'mathematical_code_replayed_without_writing_sealed_files':True,
    'replay_equal_except_actual_execution_times':True,
    'own_from_definitions_computation_matches_all_11_classes':True,
    'root_own_computation_sha256':digest(R/'GCT_DEGREE_TEN_ROOT_WITNESS_VERIFICATION_01.json'),
    'root_reading':'Complete INITIAL, complete FINAL, entire actual diff and entire 278-line mathematical program have been read; precise imported human arguments read separately.',
    'central_approval':False,'strict_movement_added':0,
    'limits':'Finite witness and replay do not reexecute the human Foulkes-Howe seed computation and do not provide a formal certificate of the geometric proof.'
}
target=R/'GCT_DEGREE_TEN_FIRST_ROOT_PACKET_VERIFICATION_01.json'
with target.open('x') as f:
    json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),'sha256':digest(target),'files':len(checked),'hunks':hunks,'added':plus,'removed':minus}))
