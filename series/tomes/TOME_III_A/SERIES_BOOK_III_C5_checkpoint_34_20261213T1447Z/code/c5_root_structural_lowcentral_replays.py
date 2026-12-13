#!/usr/bin/env python3
"""Bounded, byte-identical root replays of already read, frozen controls."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil, subprocess, sys

A=Path(__file__).resolve().parents[1]
R=A/'records/C5_root/structural_and_lowcentral_review_01'
R.mkdir(parents=True,exist_ok=True)
def now(): return datetime.now(timezone.utc).isoformat()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write_new(p,obj):
    with p.open('x') as f: json.dump(obj,f,indent=2);f.write('\n')
def verify_manifest(base,name):
    manifest=json.loads((base/name).read_text())
    checked=[]
    entries=manifest['files']
    rows=[dict(value,file=key) for key,value in entries.items()] if isinstance(entries,dict) else entries
    for row in rows:
        value=row.get('file',row.get('path'))
        p=Path(value)
        if not p.is_absolute(): p=base/p
        assert p.is_file(),str(p)
        assert sha(p)==row['sha256'],str(p)
        assert p.stat().st_size==row['bytes'],str(p)
        checked.append({'path':str(p.relative_to(A)),'sha256':sha(p),'bytes':p.stat().st_size})
    return {'manifest':str((base/name).relative_to(A)),'sha256':sha(base/name),'all_file_hashes_match':True,'files':checked}
def run_copy(src,names,script,outdir):
    outdir.mkdir(parents=True,exist_ok=False)
    copied=[]
    for name in names:
        q=outdir/name;shutil.copyfile(src/name,q)
        assert sha(q)==sha(src/name)
        copied.append({'file':name,'sha256':sha(q)})
    started=now()
    p=subprocess.run([sys.executable,str(outdir/script)],cwd=outdir,capture_output=True,text=True)
    completed=now()
    (outdir/'stdout.txt').write_text(p.stdout)
    (outdir/'stderr.txt').write_text(p.stderr)
    assert p.returncode==0,(script,p.returncode,p.stderr)
    return {'script':script,'started_at_utc':started,'completed_at_utc':completed,'exit_code':p.returncode,'copied_inputs':copied,'stdout_sha256':sha(outdir/'stdout.txt'),'stderr_sha256':sha(outdir/'stderr.txt'),'directory':str(outdir.relative_to(A))}

started=now()
S=A/'records/C5_workers/a_fresh/structural'
D1=A/'records/C5_workers/a_b_obstruction_fresh/freeze_low_central_01'
D2=A/'records/C5_workers/a_b_obstruction_fresh/freeze_low_central_02'
checks=[verify_manifest(S,'STRUCTURAL_FREEZE_MANIFEST.json')]
for D in (D1,D2):
    candidates=list(D.glob('*MANIFEST*.json'))
    assert len(candidates)==1,[str(p) for p in candidates]
    checks.append(verify_manifest(D,candidates[0].name))
runs=[]
runs.append(run_copy(S,['structural_exact_controls.py'],'structural_exact_controls.py',R/'structural_replay'))
sr=json.loads((R/'structural_replay/STRUCTURAL_CONTROL_RESULT.json').read_text())
assert sr['status']=='PASS' and sr['assertions']==41577 and sr['negative_control_count']==7
runs.append(run_copy(D1,['EXACT_MAGNUS_CONTROLS.py','LOW_CENTRAL_RECONSTRUCTION.tex'],'EXACT_MAGNUS_CONTROLS.py',R/'lowcentral_replay'))
lr=json.loads((R/'lowcentral_replay/stdout.txt').read_text())
assert lr['all_exact_algebra_assertions_passed'] is True
runs.append(run_copy(D2,['DEGREE4_LINEAR_TRIAL.py','EXACT_MAGNUS_CONTROLS.py'],'DEGREE4_LINEAR_TRIAL.py',R/'degree4_linear_replay'))
runs.append(run_copy(D2,['PENTAGON_DEGREE4_CERTIFICATE.py'],'PENTAGON_DEGREE4_CERTIFICATE.py',R/'pentagon_replay'))
result={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root','started_at_utc':started,'completed_at_utc':now(),'kind':'Source-aware root replay of author-written exact controls','manifest_checks':checks,'runs':runs,'structural_assertions':sr['assertions'],'structural_negative_controls':sr['negative_controls'],'scope':'Byte-identical finite and truncated integer algebra controls. The separately read written arguments carry the universal profinite claims. These replays are not independent re-proofs, human reviews, formal verification or a decision of B=0.','embedded_script_identities':'Raw copied programs preserve their original author strings; the actual current executor is the root identified by this wrapper.','new_independent_reconstructions':0,'universal_proof_credit_from_execution':0}
write_new(R/'REPLAY_RECEIPT.json',result)
print(json.dumps({'receipt':str(R/'REPLAY_RECEIPT.json'),'sha256':sha(R/'REPLAY_RECEIPT.json'),'runs':runs},indent=2))
