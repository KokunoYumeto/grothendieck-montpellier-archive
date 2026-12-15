#!/usr/bin/env python3
"""Verify the first statement-only degree review without changing its frozen files."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess,tempfile,shutil
B=Path(__file__).resolve().parents[1];R=B/'records';I=R/'independent/TAU_DEGREE_REVIEW'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    stamp=datetime.now(timezone.utc).isoformat();seal=json.loads((I/'FINAL.seal.json').read_text())
    assert sha(I/'INITIAL.md')==seal['initial_sha256']
    for f in seal['artifacts']:
        p=I/f['file'];assert p.stat().st_size==f['bytes'] and sha(p)==f['sha256'],p
    with tempfile.TemporaryDirectory(prefix='tau_first_patch_') as t:
        out=Path(t)/'FINAL.md'
        proc=subprocess.run(['patch','--batch','--silent','--output',str(out),str(I/'INITIAL.md'),str(I/'INITIAL_to_FINAL.diff')],capture_output=True,text=True)
        assert proc.returncode==0,proc.stdout+proc.stderr
        assert out.read_bytes()==(I/'FINAL.md').read_bytes()
    work=B.parents[1]/'work/tau_degree_root_replay_01';work.mkdir(exist_ok=True)
    code=work/'audit.py';shutil.copyfile(I/'audit.py',code)
    assert sha(code)==sha(I/'audit.py')
    proc=subprocess.run(['python3',str(code)],capture_output=True,text=True)
    assert proc.returncode==0,proc.stdout+proc.stderr
    result=json.loads((work/'audit_results.json').read_text())
    assert result==json.loads((I/'audit_results.json').read_text())
    record={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'started_at_utc':stamp,
      'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B',
      'final_seal_sha256':sha(I/'FINAL.seal.json'),'artifacts':seal['artifacts'],
      'initial_unchanged':True,'actual_patch_exact':True,'replay_exact_json_equality':True,
      'replay_stdout':proc.stdout,'replay_stderr':proc.stderr,'original_frozen_files_unchanged':True,
      'replay_code_location':str(code),'source_aware_replay':True,
      'mathematical_approval':False,'strict_movement':False,
      'next_step':'Separate degree-eight statement-only reconstruction remains pending.'}
    with (R/'TAU_DEGREE_ROOT_FIRST_REVIEW_VERIFICATION_01.json').open('x') as h:
        json.dump(record,h,ensure_ascii=False,indent=2);h.write('\n')
    print(json.dumps({'verified_at_utc':record['verified_at_utc'],'files':len(seal['artifacts']),
      'actual_patch_exact':True,'replay_exact_json_equality':True,'mathematical_approval':False}))
if __name__=='__main__':main()
