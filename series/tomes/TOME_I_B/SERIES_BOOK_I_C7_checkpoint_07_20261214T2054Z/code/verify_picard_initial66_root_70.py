#!/usr/bin/env python3
"""Verify sealed INITIAL66 and run its exact controls once, without modifying it."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import difflib, json, shutil, stat, subprocess, sys

B=Path(__file__).resolve().parents[1];R=B/'records'
A=R/'independent/PICARD_POSITIVE_GRAM_SECOND_REVIEW_66';I=A/'INITIAL'
O=R/'derived/PICARD_INITIAL66_ROOT_EXECUTION_70'
result=R/'PICARD_INITIAL66_ROOT_VERIFICATION_70.json'
assert not O.exists() and not result.exists()
O.mkdir()
bindings=[]
def bind(p, expected=None, size=None):
    p=Path(p);data=p.read_bytes();h=sha256(data).hexdigest()
    if expected is not None:assert h==expected,p
    if size is not None:assert len(data)==size,p
    rec={'path':str(p),'bytes':len(data),'sha256':h,'mode':oct(stat.S_IMODE(p.stat().st_mode))}
    bindings.append(rec);return rec

m=bind(I/'MANIFEST_INITIAL_66.json','f808feb4887e4efbc9b34996630f628c856cb16e03a35703a6426eb4b26dd3d8')
f=bind(I/'FREEZE_INITIAL_66.json','3d11b5aed3e7c30af669d296fd1c52582358261aca0d36011e8f2631b22bdfd1')
manifest=json.loads((I/'MANIFEST_INITIAL_66.json').read_text())
freeze=json.loads((I/'FREEZE_INITIAL_66.json').read_text())
assert freeze['manifest_sha256']==m['sha256']
assert len(manifest['files'])==manifest['payload_count']==15
assert sum(x['bytes'] for x in manifest['files'])==manifest['payload_bytes']==77051
for x in manifest['files']:
    r=bind(x['path'],x['sha256'],x['bytes']);assert r['mode']=='0o444'
capture=json.loads((A/'CAPTURE_BEFORE_READ_66.json').read_text())
for x in capture['files']:
    r=bind(x['source'],x['sha256'],x['bytes'])
    assert r['mode']==x['source_mode']
    assert Path(x['source']).stat().st_mtime_ns==x['source_mtime_ns']
    assert Path(x['source']).read_bytes()==Path(x['capture']).read_bytes()
assert stat.S_IMODE(I.stat().st_mode)==0o555

# This draft was built before root's first semantic reading of INITIAL66.
draft=R/'drafts/PICARD_ROOT_COMPARISON_05_DRAFT.md'
draft_binding=bind(draft,'a87cbd1e71d7f70f2a93fadca315153555563621779ec8d3d2e3cb52ff4b7e69',42298)
draft_seal=draft.with_suffix(draft.suffix+'.seal.json')
assert not draft_seal.exists()
draft.chmod(0o444)
draft_seal.write_text(json.dumps({'sealed_at_utc':datetime.now(timezone.utc).isoformat(),
 'document':draft_binding,'created_at_utc':'2026-12-10T23:08:40.315488+00:00',
 'chronology':'Draft built before root first opened INITIAL66; sealing occurs after that reading. Root65 precomparison was sealed22:42:24.971791UTC before any66 proof.',
 'admission':False},ensure_ascii=False,indent=2)+'\n')
draft_seal.chmod(0o444);bind(draft_seal)

program=I/'verify_initial_66.py';copy=O/program.name
shutil.copyfile(program,copy);assert copy.read_bytes()==program.read_bytes()
copy.chmod(0o444)
started=datetime.now(timezone.utc).isoformat()
run=subprocess.run([sys.executable,str(copy)],capture_output=True,text=True,cwd=O)
(O/'stdout.log').write_text(run.stdout);(O/'stderr.log').write_text(run.stderr)
assert run.returncode==0,(run.returncode,run.stderr)
out=O/'EXACT_CONTROLS_INITIAL_66.json'
old=json.loads((I/out.name).read_text());new=json.loads(out.read_text())
assert old['check_count']==new['check_count']==79 and new['status']=='PASS'
assert old['program_sha256']==new['program_sha256']==sha256(copy.read_bytes()).hexdigest()
diff_fields=[k for k in old if old[k]!=new[k]]
assert set(old)==set(new) and set(diff_fields)=={'started_at_utc','finished_at_utc'},diff_fields
delta=''.join(difflib.unified_diff((I/out.name).read_text().splitlines(True),out.read_text().splitlines(True),fromfile='INITIAL66.json',tofile='ROOT_REPLAY70.json'))
(O/'INITIAL66_TO_ROOT_REPLAY70.diff').write_text(delta)
patched=O/'PATCH_APPLIED_RESULT.json'
pr=subprocess.run(['patch','--batch','--output',str(patched),str(I/out.name)],input=delta,text=True,capture_output=True)
(O/'patch.stdout.log').write_text(pr.stdout);(O/'patch.stderr.log').write_text(pr.stderr)
assert pr.returncode==0,(pr.returncode,pr.stderr)
assert patched.read_bytes()==out.read_bytes()
for p in sorted(O.iterdir()):
    if p.is_file():p.chmod(0o444);bind(p)
O.chmod(0o555)
record={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
 'scope':'Root read complete INITIAL66, capture, manifest, freeze and both programs; verified original inputs, one real unchanged replay, full JSON comparison and real diff application.',
 'initial_frozen_at_utc':freeze['frozen_at_utc'],'initial_payloads':15,
 'root65_preproof_before_any66_proof':True,'root05_draft_before_first_INITIAL66_read':True,
 'replay_started_at_utc':started,'replay_exit_code':run.returncode,'exact_assertions':79,
 'changed_output_fields_only':diff_fields,'true_diff_applied_byte_identically':True,
 'historical_phase_labels_retained':'The unchanged program still says INITIAL66 before public sources; this wrapper records an exposed root replay after INITIAL66 was read. No retroactive independence.',
 'mathematical_reading':'A-D agree with root65. Rational-to-real index, signed orthogonality, positive complement, arbitrary-base Euler/fppf, maximal-dimensional block cycles and finite proper-list detection checked. Geometric zero-Gram double-fibre counterexample is valid and belongs to the same criterion boundary, not extra movement.',
 'FINAL66_read':False,'POST66_authorized':False,'admission':False,'strict_movement_added':0,
 'distinct_verified_artifacts':len({x['path'] for x in bindings}),'bindings':bindings}
result.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');result.chmod(0o444)
print(json.dumps({'status':'PASS','record':str(result),'sha256':sha256(result.read_bytes()).hexdigest(),
 'bindings':record['distinct_verified_artifacts'],'assertions':79,'replay_exit_code':run.returncode},indent=2))
