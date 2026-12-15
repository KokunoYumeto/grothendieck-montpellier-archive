#!/usr/bin/env python3
"""Verify second degree-eight seals and replay away from frozen output files."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess,tempfile,shutil
B=Path(__file__).resolve().parents[1];R=B/'records'
D=R/'independent/TAU_DEGREE_EIGHT_SECOND_REVIEW'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    start=datetime.now(timezone.utc).isoformat()
    seal=json.loads((D/'FINAL.seal.json').read_text())
    assert not seal['target_proof_seen_before_final']
    for item in seal['artifacts']+seal['raw_sources']:
        p=Path(item['path']);assert p.stat().st_size==item['bytes'] and sha(p)==item['sha256'],p
    with tempfile.TemporaryDirectory(prefix='tau_second_patch_') as t:
        p=Path(t)/'FINAL.md'
        proc=subprocess.run(['patch','--batch','--silent','--output',str(p),str(D/'INITIAL.md'),str(D/'INITIAL_TO_FINAL.diff')],capture_output=True,text=True)
        assert proc.returncode==0,proc.stdout+proc.stderr
        assert p.read_bytes()==(D/'FINAL.md').read_bytes()
    W=B.parents[1]/'work/tau_degree_second_root_replay_01';W.mkdir(exist_ok=True)
    for name in ['checks_from_definitions.py','INITIAL.md']:
        shutil.copyfile(D/name,W/name);assert sha(D/name)==sha(W/name)
    proc=subprocess.run(['python3',str(W/'checks_from_definitions.py')],capture_output=True,text=True)
    assert proc.returncode==0,proc.stdout+proc.stderr
    original=json.loads((D/'CHECKS_OUTPUT.json').read_text());result=json.loads((W/'CHECKS_OUTPUT.json').read_text())
    clock_keys=['started_at_utc','completed_at_utc']
    differences={k:{'original':original.pop(k),'replay':result.pop(k)} for k in clock_keys}
    assert original==result
    out={'started_at_utc':start,'verified_at_utc':datetime.now(timezone.utc).isoformat(),
      'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B',
      'final_seal_sha256':sha(D/'FINAL.seal.json'),'artifacts_verified':len(seal['artifacts']),
      'raw_sources_verified':len(seal['raw_sources']),'actual_patch_exact':True,
      'all_nonclock_output_fields_exactly_equal':True,'clock_differences':differences,
      'replay_stdout':proc.stdout,'replay_stderr':proc.stderr,
      'frozen_files_not_written_by_replay':True,'source_aware_replay':True,
      'mathematical_approval':False,'strict_movement':False,
      'pending':'Root exact-scope comparison with the inherited minimum question; separate quartic reconstruction is pending.'}
    with (R/'TAU_DEGREE_ROOT_SECOND_REVIEW_VERIFICATION_02.json').open('x') as f:
        json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
    print(json.dumps({k:out[k] for k in ['verified_at_utc','artifacts_verified','raw_sources_verified','actual_patch_exact','all_nonclock_output_fields_exactly_equal']}))
if __name__=='__main__':main()
