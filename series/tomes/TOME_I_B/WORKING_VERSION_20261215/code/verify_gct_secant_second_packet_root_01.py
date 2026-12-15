#!/usr/bin/env python3
"""Root verification of the second frozen half-degree packet; no author writes."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re, difflib, subprocess, sys

B=Path(__file__).resolve().parents[1]
R=B/'records'
P=R/'independent/GCT_SECANT_AMPLIFICATION_SECOND_REVIEW_13'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def bind(p):
    p=Path(p)
    return {'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)}
manifest=json.loads((P/'FINAL_FREEZE.json').read_text())
assert sha(P/'FINAL_FREEZE.json')=='fede59de80a7980102f7a1d15f817ddf751f9e069838b0a0c8684f63c8b8feb3'
bindings=manifest['file_bindings']
for item in bindings: assert bind(item['path'])==item,item['path']
initial=json.loads((P/'INITIAL_FREEZE.json').read_text())
for item in initial['file_bindings']: assert bind(item['path'])==item,item['path']
old=(P/'INITIAL.md').read_text().splitlines(keepends=True)
new=(P/'FINAL.md').read_text().splitlines(keepends=True)
patch=(P/'INITIAL_TO_FINAL.diff').read_text()
assert patch==''.join(difflib.unified_diff(old,new,fromfile='INITIAL.md',tofile='FINAL.md'))
lines=patch.splitlines(keepends=True);i=2;cursor=0;out=[];hunks=added=removed=0
while i<len(lines):
    m=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',lines[i]);assert m,lines[i]
    start=int(m[1])-1;assert start>=cursor
    out.extend(old[cursor:start]);cursor=start;i+=1;hunks+=1
    while i<len(lines) and not lines[i].startswith('@@ '):
        line=lines[i];i+=1
        if line.startswith(' '): assert old[cursor]==line[1:];out.append(old[cursor]);cursor+=1
        elif line.startswith('-'): assert old[cursor]==line[1:];cursor+=1;removed+=1
        elif line.startswith('+'): out.append(line[1:]);added+=1
        else: raise AssertionError(line)
out.extend(old[cursor:]);assert out==new
replay=subprocess.run([sys.executable,str(P/'freeze_final.py'),'--verify'],capture_output=True,text=True,check=True)
replay=json.loads(replay.stdout);assert replay['status']=='PASS' and replay['binding_count']==63
prior=R/'GCT13_INITIAL_ROOT_CONTROLS_01.json'
assert sha(prior)=='f0633dc553749a3b2dd4acc6e06539e0d0384eaf0fdb62e259c4d7573e25a0eb'
for item in bindings: assert bind(item['path'])==item,item['path']
report={
 'verified_at_utc':datetime.now(timezone.utc).isoformat(),
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root',
 'effort':'not exposed; not inferred','status':'PASS',
 'material_bindings':bindings,'binding_count':len(bindings),
 'initial_bindings_unchanged':len(initial['file_bindings']),
 'diff_regenerated_exactly':True,'diff_applied_by_root_line_parser_exactly':True,
 'diff_hunks':hunks,'added_lines':added,'removed_lines':removed,
 'author_read_only_verifier_replayed':replay,
 'root_distinct_arithmetic_comparison':bind(prior),
 'root_reading':'Entire INITIAL and FINAL, actual full diff, exposure record, checks_from_definitions.py and freeze_final.py read. Etingof et al. 2011 MIT primary pages 1 and 60–68 read in text; pages 66–67 additionally inspected as images. Earlier root primary Brion/Iarrobino and Simis–Ulrich/Sidman–Sullivant/Landsberg reads retained; no rereading of every recursive reference claimed.',
 'scope':'Frozen second packet only. POST confrontation and root gate decision remain separate.',
 'central_admission':False,'strict_movement_added':0,
 'permanent_multiplicity':'unknown; neither positivity nor zero asserted',
 'limit':'Integrity and finite arithmetic do not formally certify the uniform theorem.'
}
target=R/'GCT_SECANT_SECOND_ROOT_PACKET_VERIFICATION_01.json'
with target.open('x') as f: json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
target.chmod(0o444)
print(json.dumps({'path':str(target),'sha256':sha(target),'bindings':len(bindings),'hunks':hunks,'added':added,'removed':removed,'status':'PASS'}))
