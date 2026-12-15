#!/usr/bin/env python3
"""Read-only checks of two frozen packets; writes only separate root receipts."""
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
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def bind(p):return dict(path=str(p),bytes=p.stat().st_size,sha256=digest(p))
def verify(q):
    p=Path(q['path'])
    assert p.stat().st_size==q['bytes'] and digest(p)==q['sha256'],p
def write(name,data):
    p=R/name
    data.update(verified_at_utc=datetime.now(timezone.utc).isoformat(),
        credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; SERIES_BOOK_I / TOME_I_B',
        reasoning_effort='not exposed; not inferred',status='PASS',
        central_admission=False,strict_movement_added=0,human_expert_review='none recorded')
    with p.open('x') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
    p.chmod(0o444)
    print(json.dumps(dict(receipt=str(p),sha256=digest(p),status='PASS')))

P=R/'independent/PICARD_CURVE_CLOSEDNESS_SECOND_REVIEW'
freeze=json.loads((P/'FINAL_FREEZE.json').read_text())
assert digest(P/'FINAL.md')=='40e13ccf649653dddd5271fc2a3e2dd5efa377c2547751adc8410b092b067659'
for q in freeze['file_bindings']:verify(q)
old=(P/'INITIAL.md').read_text().splitlines(keepends=True)
new=(P/'FINAL.md').read_text().splitlines(keepends=True)
patch=(P/'INITIAL_TO_FINAL.diff').read_text()
assert patch==''.join(difflib.unified_diff(old,new,fromfile='INITIAL.md',tofile='FINAL.md'))
lines=patch.splitlines(keepends=True);cursor=0;out=[];i=2;hunks=added=removed=0
while i<len(lines):
    m=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',lines[i])
    assert m,lines[i]
    start=int(m[1])-1;assert start>=cursor
    out.extend(old[cursor:start]);cursor=start;i+=1;hunks+=1
    while i<len(lines) and not lines[i].startswith('@@ '):
        s=lines[i];i+=1
        if s.startswith(' '):assert old[cursor]==s[1:];out.append(old[cursor]);cursor+=1
        elif s.startswith('-'):assert old[cursor]==s[1:];cursor+=1;removed+=1
        elif s.startswith('+'):out.append(s[1:]);added+=1
        else:raise AssertionError(s)
out.extend(old[cursor:]);assert out==new
replay=subprocess.run([sys.executable,str(P/'checks_from_definitions.py')],capture_output=True,text=True,check=True)
assert replay.stdout==(P/'CHECKS.json').read_text()
source=json.loads((P/'SOURCE_RECEIPTS.json').read_text())
for card in source['sources']:
    for q in card['source_capture']['files']:verify(q)
    verify(card['capture_metadata_binding']);verify(card['read_passage_binding'])
    source_text=Path(card['source_capture']['files'][1]['path']).read_text()
    a,b=card['character_bounds_half_open']
    assert Path(card['read_passage_binding']['path']).read_text()==source_text[a:b]
for q in freeze['file_bindings']:verify(q)
write('PICARD_CURVES_SECOND_ROOT_PACKET_VERIFICATION_02.json',dict(
    final_freeze=bind(P/'FINAL_FREEZE.json'),bindings=freeze['file_bindings'],
    binding_count=len(freeze['file_bindings']),diff_regenerated_exactly=True,
    diff_applied_exactly=True,diff_hunks=hunks,diff_added=added,diff_removed=removed,
    exact_finite_control_replay=True,source_cards_verified=len(source['sources']),
    root_reading='Entire INITIAL, FINAL, actual diff, finite-control code, freeze code and exposure record read. Root primary readings are bound separately, not inferred from the 35 second-reader source cards.',
    exposure_scope='Statement-only candidate reconstruction after earlier Picard06/07 exposure; first candidate proof not opened before FINAL. Root method hint disclosed. No claim of independent discovery.',
    mathematical_scope='A arbitrary-base curves; B integral block kernel on split strict henselian trait; C given regular cover and subtraction sign; D dimension-two example. General inherited question remains open.',
    limits='Hash and finite identity controls are not a formal proof of the geometric theorem. POST comparison is still a separate requirement.'))

P=R/'independent/GCT_SECANT_AMPLIFICATION_REVIEW_12/POST_COMPARISON_01'
manifest=json.loads((P/'POST_MANIFEST.json').read_text())
seal=json.loads((P/'POST.seal.json').read_text())
bindings=list(manifest['files'])
for key in ('post','manifest','comparison_output','baseline_recheck'):bindings.append(seal[key])
for q in bindings:verify(q)
code=(P/'compare_root_witness.py').read_text()
marker="(OUT/'COMPARISON_OUTPUT.json').write_text"
assert code.count(marker)==1
ns={'__file__':str(P/'compare_root_witness.py')}
exec(compile(code.split(marker,1)[0],str(P/'compare_root_witness.py'),'exec'),ns)
actual=ns['result'];expected=json.loads((P/'COMPARISON_OUTPUT.json').read_text())
for obj in (actual,expected):
    obj.pop('started_at_utc');obj.pop('finished_at_utc')
assert json.loads(json.dumps(actual))==expected
for q in bindings:verify(q)
write('GCT_SECANT_FIRST_ROOT_POST_VERIFICATION_01.json',dict(
    post_seal=bind(P/'POST.seal.json'),bindings=bindings,binding_count=len(bindings),
    read_only_replay_equal_except_actual_times=True,
    all_fraction_comparisons=actual['fraction_comparisons'],weight_count=24,class_count=56,
    ambient_multiplicity=actual['ambient_multiplicity'],
    preserved_own_bindings=actual['preserved_binding_count'],
    root_reading='Entire POST comparison and comparison program read; replay stops before its frozen writer. Root own 26-predicate witness and first FINAL verification already sealed.',
    permanent_multiplicity='unknown; no positivity or nullity asserted',
    limits='First-reader POST only. Second statement-only reconstruction remains required before central admission.'))
