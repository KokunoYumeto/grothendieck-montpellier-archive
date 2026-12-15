#!/usr/bin/env python3
"""Bind the second even-border FINAL, its true diff, archives and root replays."""
from pathlib import Path
from datetime import datetime,timezone
import ast,difflib,hashlib,json,re,tarfile

B=Path(__file__).resolve().parents[1]
R=B/'records'
P=R/'independent/GCT_EVEN_BORDER_SECOND_REVIEW_17'
RAW=B.parents[0].parent/'work/gct_even_border_second_review_17'
RAW=Path('/workspace/scratch/318630248380/work/gct_even_border_second_review_17')
bindings={}
started=datetime.now(timezone.utc).isoformat()
helper=B/'code/verify_gct_border_first_packet_root_01.py'
functions=[n for n in ast.parse(helper.read_text()).body
           if isinstance(n,ast.FunctionDef) and n.name in {'bind','load','walk','lines','check_diff'}]
exec(compile(ast.Module(body=functions,type_ignores=[]),str(helper),'exec'),globals())
first=load(R/'GCT_BORDER_FIRST_PACKET_ROOT_VERIFICATION_01.json',
           '4ad2759a434e92319dd18243184a6ba1e05d41366e14a90b62b85cd4b8fffdee')
assert first['distinct_verified_artifacts']==482
walk(first)
seal=load(P/'FINAL_FREEZE.json','94623e98d721ca5794e5a51e8110dcf0c6ddcda5502794587901e6b56bab8864')
assert seal['total_files']==22
final_names={'FINAL_FREEZE.json'}
for row in seal['files']:
    q=P/row['name'];bind(q,row['sha256'],row['bytes'])
    assert not q.stat().st_mode&0o222
    final_names.add(row['name'])
assert len(final_names)==22 and not (P/'FINAL_FREEZE.json').stat().st_mode&0o222
for line in bind(P/'SHA256SUMS',seal['manifest_sha256']).decode().splitlines():
    h,n=line.split('  ',1);assert Path(n).name==n;bind(P/n,h)
initial=load(P/'INITIAL_FREEZE.json',seal['INITIAL_receipt_sha256'])
initial_names={'INITIAL_FREEZE.json'}
for row in initial['files']:
    q=P/row['name'];bind(q,row['sha256'],row['bytes'])
    assert not q.stat().st_mode&0o222
    initial_names.add(row['name'])
assert len(initial_names)==8
archives=[]
for name,receipt_name,names in [('INITIAL17.tar','INITIAL_ARCHIVE_RECEIPT.json',initial_names),
                                ('FINAL17.tar','FINAL_ARCHIVE_RECEIPT.json',final_names)]:
    rec=load(RAW/receipt_name)
    bind(RAW/name,rec['archive_sha256'])
    with tarfile.open(RAW/name) as archive:
        members=archive.getmembers()
        assert len(members)==len(names) and {m.name for m in members}==names
        for m in members:
            assert m.isfile() and Path(m.name).name==m.name
            assert archive.extractfile(m).read()==bind(P/m.name)
    archives.append({'archive':str(RAW/name),'members':len(names),'all_members_byte_identical':True})
source=load(P/'SOURCE_HASHES.json')
assert source['binding_count']==len(source['files'])==22
walk(source)
diff=check_diff(P/'INITIAL.md',P/'FINAL.md',P/'INITIAL_TO_FINAL.diff',True)
assert (diff['hunks'],diff['added'],diff['removed'])==(4,149,14)
replay=load(R/'GCT_BORDER_SECOND_PACKET_ROOT_REPLAY_01.json',
            'c24d0fd96158f06145728fe719655ea33c3c5183ca5846832fcf6824ddbf0539')
assert replay['status']=='PASS' and len(replay['outputs'])==2
for row in replay['outputs']:
    bind(row['program'],row['program_sha256'])
    bind(row['output'],row['output_sha256'],row['bytes'])
    assert bind(row['expected'])==bind(row['output'])
    bind(row['stdout']);bind(row['stderr'])
cross=load(R/'GCT_BORDER_SECOND_ROOT_CROSSCHECK_01.json',
           '0d27aa77326a69e785118e027bc1922cee86cd7756899268aa036673b55bf641')
assert cross['status']=='PASS' and len(cross['whole_HW_spaces'])==11
assert cross['all_1344_signed_cycle_contributions_equal']
for row in cross['helper_paths_and_hashes']:bind(row['path'],row['sha256'])
bind(R/'GCT_BORDER_SECOND_PACKET_ROOT_FREEZE_CHECK_01.json',
     '9a91b7654feafe701406a6fa7384f5df95310987912fb180d9a98320f8888fb4')
verification=load(RAW/'FINAL_FREEZE_VERIFICATION.json',
                  '2003b759a13c795085110294cf6ea2ac2dc01dea140c9586096ce05d1215a9a0')
assert verification['all_checks_passed'] and verification['check_count']==201
assert all(x['passed'] for x in verification['checks'])
for name in ['replay_gct_border_second_packet_root_01.py','compare_gct_border_second_root_controls_01.py']:
    bind(B/'code'/name)
bind(Path(__file__));bind(helper)
for row in list(bindings.values()):bind(row['path'],row['sha256'],row['bytes'])
result={'started_at_utc':started,'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
        'status':'PASS of second FINAL; second POST and central decision remain pending',
        'distinct_verified_artifacts':len(bindings),'bindings':sorted(bindings.values(),key=lambda x:x['path']),
        'actual_initial_final_diff':diff,'archives':archives,
        'two_math_programs_replayed_byte_exactly':True,
        'eleven_whole_HW_spaces_reconstructed_by_prior_root_code':True,
        'natural_restriction_factors_and_kernel_row_spaces_equal':True,
        'all_1344_signed_cycle_contributions_compared':True,
        'second_additional_joint_weight_spaces':71,'second_additional_determinants':56,
        'root_read_scope':'Entire 576-line FINAL and entire actual INITIAL-FINAL diff read; removed INITIAL paragraphs read in the diff. Entire two mathematical programs, CORRECTIONS, SOURCES, INITIAL_EXPOSURE, EXPOSURE_LOG and VERIFY read. No claim that the INITIAL file was separately displayed in full. Existing bound primary reading scopes are retained; hashes do not create a new reading.',
        'main_proof_comparison':'Moment reduction and root polarized block reduction agree on the complete translation kernel. The sole surviving quadratic module is Sym^K W, absent when n<K; degree one is separate. s=1 remains excluded. The two proofs use the same prior odd tensor lemma, with that exposure declared.',
        'source_corrections':'KL unrestricted sufficiency is excluded. KL proposition1.6 index correction has no effect on this proof; first FINAL/POST escape repairs preserve old gels.',
        'central_admission':False,'strict_movement_added':0}
target=R/'GCT_BORDER_SECOND_PACKET_ROOT_VERIFICATION_01.json'
assert not target.exists()
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');target.chmod(0o444)
print(json.dumps({'path':str(target),'status':result['status'],'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
                  'bindings':len(bindings),'diff':diff},ensure_ascii=False))
