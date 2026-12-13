#!/usr/bin/env python3
"""Bind actual completed approvals for the formal-algebra event registrar.

This is bookkeeping, not authorization. All supplied approvals and review
receipts must already exist. No central file is modified.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json
import os

R=Path(__file__).resolve().parents[1]
D=R/'records'
I=D/'independent'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def resolve(path):
    p=Path(path)
    return p if p.is_absolute() else R/p


def short(path):
    return str(resolve(path).relative_to(R))


def artifact(path):
    p=resolve(path)
    return {'path':short(p),'sha256':digest(p)}


def stage(name, accepted, phase, outcome):
    p=I/name
    o=json.loads(p.read_text())
    return {'receipt':short(p),'receipt_sha256':digest(p),'artifact_key':'artifact',
            'artifact_path':o['artifact'],'artifact_hash_key':'sha256','artifact_sha256':o['sha256'],
            'time_key':'freeze_completed_utc' if 'freeze_completed_utc' in o else 'freeze_utc',
            'accepted_stage':accepted,'phase':phase,'outcome':outcome}


def case(approval_path,root_path,key,worker,prefix,statement_hash,stages,control,post_name,post_time_key,
         lower,upper,boundary,post_boundary,control_outcome):
    ap=resolve(approval_path);rp=resolve(root_path)
    app=json.loads(ap.read_text());root=json.loads(rp.read_text())
    assert app['root_review_completed'] is True
    rows=app['approved_rows']
    assert len(rows)==3
    first=rows[0]
    for x in rows:
        assert x['proof_record']==first['proof_record'] and x['proof_sha256']==first['proof_sha256']
        assert x['comparison_record']==first['comparison_record'] and x['comparison_sha256']==first['comparison_sha256']
    assert root['checked_at']==app['root_approved_at']
    assert digest(resolve(first['proof_record']))==first['proof_sha256']
    assert digest(resolve(first['comparison_record']))==first['comparison_sha256']
    post=I/post_name
    additional=[artifact(p) for p in sorted(I.glob(prefix+'*')) if p.is_file()]
    return {'key':key,'approval_path':short(ap),'approval_sha256':digest(ap),
            'root_receipt_path':short(rp),'root_receipt_sha256':digest(rp),'root_time_key':'checked_at',
            'exact_ids':[x['row_id'] for x in rows],'worker':worker,
            'final_proof_path':first['proof_record'],'final_proof_sha256':first['proof_sha256'],
            'independent_final_proof_sha256':next(x['artifact_sha256'] for x in stages if x['accepted_stage']),
            'root_comparison_path':first['comparison_record'],'root_comparison_sha256':first['comparison_sha256'],
            'root_exposure_boundary':root['root_read_scope'],
            'source_statement_sha256':statement_hash,'independent_stages':stages,
            'target_exposure_lower_bound_utc':lower,'target_exposure_upper_bound_utc':upper,
            'independent_exposure_boundary':boundary,
            'worker_comparison_receipt_path':short(post),'worker_comparison_receipt_sha256':digest(post),
            'post_time_key':post_time_key,'post_outcome':'Completed source-aware exact comparison registered; its findings and access limits remain in the bound worker records.',
            'post_exposure_boundary':post_boundary,'additional_frozen_artifacts':additional,
            'control_path':'records/'+control,'control_sha256':digest(D/control),'control_outcome':control_outcome}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('projectivity_approval');parser.add_argument('projectivity_root')
    parser.add_argument('descent_approval');parser.add_argument('descent_root')
    parser.add_argument('sa12_root')
    args=parser.parse_args()
    projectivity=case(args.projectivity_approval,args.projectivity_root,
        'DELIGNE_FORMAL_PROJECTIVITY_FULL',
        'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/deligne_formal_projectivity_isolated',
        'DELIGNE_FORMAL_PROJECTIVITY_ISOLATED_',
        'f0aaf5d2909184f84669c8eaa0e7511ed1773b4b2b2b41705b606a2090f608e8',[
            stage('DELIGNE_FORMAL_PROJECTIVITY_ISOLATED_INITIAL_RECEIPT.json',False,
                  'separately preserved unaided initial attempt','Initial unaided bytes retained; substantive self-review checks were still reserved.'),
            stage('DELIGNE_FORMAL_PROJECTIVITY_ISOLATED_FINAL_RECEIPT.json',False,
                  'first completed unaided proof; superseded wording retained','First completed proof retained; later corrected final clarifies the rank-zero case. This is not an extra accepted proof.'),
            stage('DELIGNE_FORMAL_PROJECTIVITY_ISOLATED_FINAL_RECEIPT_V2.json',True,
                  'corrected final unaided reconstruction frozen before target','Corrected complete proof accepted later at the exact scope; prior initial and first-final bytes preserved.')],
        'FORMAL_PROJECTIVITY_CONTROLS.json','DELIGNE_FORMAL_PROJECTIVITY_ISOLATED_SOURCE_AWARE_RECEIPT.json','freeze_completed_utc',
        '2026-12-10T07:03:35.947065Z','2026-12-10T07:03:35.947065Z',
        'Only the statement packet and own frozen attempts before the initial, first-final and corrected-final freezes. No outside human, target or other-agent mathematics before those freezes.',
        'First target exposure exactly recorded at 07:03:35.947065 UTC, after corrected final freeze. Subsequent human-source reads, incidental metadata selector overreach, source-version qualifications and parent message are retained. Root controls were not opened by the worker.',
        '672 exact finite monomial cases, known lifts and adverse nonflat/fixed-exponent tests, plus an allowed submodule lacking target-ring stability. No infinite theorem certificate.')
    projectivity['additional_frozen_artifacts'] += [artifact(I/'DELIGNE_STRICT_FORMAL_PROJECTIVITY_STATEMENT_ONLY.md'),artifact(I/'DELIGNE_STRICT_FORMAL_PROJECTIVITY_STATEMENT_ONLY_RECEIPT.json')]
    descent=case(args.descent_approval,args.descent_root,'FORMAL_SMOOTH_DESCENT_FULL',
        'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/formal_smooth_descent_isolated',
        'FORMAL_SMOOTH_DESCENT_ISOLATED_',
        '21a3ab261a2f6ecdfe2d5dbd8c2bfc14f0d6b2acf5629dc912a0a65bb9286819',[
            stage('FORMAL_SMOOTH_DESCENT_ISOLATED_INITIAL_FREEZE.json',False,
                  'separately preserved initial unaided descent derivation','Initial complete bytes retained before separate self-review; no additional accepted proof is counted.'),
            stage('FORMAL_SMOOTH_DESCENT_ISOLATED_FINAL_FREEZE.json',True,
                  'final unaided descent reconstruction frozen before target','Complete unaided proof accepted later at the arbitrary topology and arbitrary coefficient-ideal scope. Original final bytes retained.')],
        'FORMAL_SMOOTH_DESCENT_CONTROLS.json','FORMAL_SMOOTH_DESCENT_ISOLATED_COMPARISON_FREEZE.json','freeze_utc',
        '2026-12-10T07:07:58Z','2026-12-10T07:08:37.541641Z',
        'Only the assigned statement before both independent freezes. No neighboring record, receipt, source collection, target, human source or other-agent mathematics was opened.',
        'Target and EGA exposure began within the observed interval 07:07:58–07:08:37.541641 UTC, not at an invented exact per-page time. Later exact variant/source reads, incidental image/page edges and parent control summary are retained. Worker did not open or execute root controls.',
        '64 square-zero image-locus products and 1024 split nonflat products, explicit polynomial lifting/obstruction tests, and adverse square-zero and faithfulness boundaries. No universal theorem certificate.')
    addendum=I/'FORMAL_SMOOTH_DESCENT_ISOLATED_FINAL_V2_ADDENDUM.json'
    descent['presentation_stages']=[{'receipt':short(addendum),'receipt_sha256':digest(addendum),'time_key':'corrected_copy.freeze_utc'}]
    descent['additional_frozen_artifacts'] += [artifact(I/'FORMAL_SMOOTH_DESCENT_STATEMENT_ONLY.md'),artifact(I/'FORMAL_SMOOTH_DESCENT_STATEMENT_ONLY_RECEIPT.json')]
    srp=resolve(args.sa12_root);sr=json.loads(srp.read_text())
    # These are the actual keys of the completed root review receipt.
    assert sr['full_main_independent_reconstruction_accepted'] is False
    assert sr['mathematical_status_change'] is False
    assert sr['strict_progress_review_movement'] is False
    sa={'root_receipt_path':short(srp),'root_receipt_sha256':digest(srp),
        'root_time_key':'checked_at','root_actor':sr['who'],
        'root_outcome':sr['scope'],
        'root_read_boundary':'Root read the five own artifacts in full and verified 25 source-capture hashes; hash verification is not a claim of semantic reading of all captured sources. Initial exposure: '+sr['initial_exposure']+'. Final exposure: '+sr['final_exposure']+'. No full-main acceptance or status change.',
        'artifacts':[artifact(p) for p in sorted(I.glob('SA12_THIRD_STATEMENT_ONLY_*')) if p.is_file()]}
    assert sr['checked_at']
    assert len(sr['root_full_read_scope'])==5 and len(sr['source_capture_hashes_verified'])==25
    data={'prepared_at_utc':datetime.now(timezone.utc).isoformat(),
          'prepared_by':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/deligne_sa12_check_register',
          'purpose':'Bind already completed root approvals and actual clocks; no new authorization, source review or mathematical verdict.',
          'cases':[projectivity,descent],'sa12_third':sa}
    out=D/'FORMAL_EVENT_REGISTRATION_INPUTS.json'
    fd=os.open(out,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o444)
    with os.fdopen(fd,'w') as h:json.dump(data,h,ensure_ascii=False,indent=2);h.write('\n')
    Path(__file__).chmod(0o444)
    print(json.dumps({'configuration':str(out),'sha256':digest(out),'cases_bound':2,'no_events_written':True},indent=2))


if __name__=='__main__':main()
