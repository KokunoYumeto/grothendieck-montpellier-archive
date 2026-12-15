#!/usr/bin/env python3
"""Bind the fully read POST06, actual root replay, real diff and prior packets."""
from pathlib import Path
from datetime import datetime, timezone
import ast, difflib, hashlib, json, re, tarfile

B=Path(__file__).resolve().parents[1]
R=B/'records'
P=R/'independent/PICARD_NON_Q_CARTIER_SECOND_POST_06'
Q=R/'independent/PICARD_NON_Q_CARTIER_SECOND_REVIEW_06'
O=R/'PICARD_NON_Q_CARTIER_SECOND_POST_ROOT_VERIFICATION_01.json'
assert not O.exists()
started=datetime.now(timezone.utc).isoformat()
bindings={}
helper=B/'code/verify_gct_border_first_packet_root_01.py'
tree=ast.parse(helper.read_text())
names={'bind','load','walk','lines','check_diff'}
defs=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
assert {n.name for n in defs}==names
exec(compile(ast.Module(body=defs,type_ignores=[]),str(helper),'exec'))
bind(helper)
seal=load(P/'POST_FREEZE.json','f01dcb181067a2a4d663dff14f0ed5ff05dbf5857c7f4ae4f4b6cd0041a3750b')
assert len(seal['payload'])==22 and len(seal['readonly_files'])==24
for item in seal['payload']+[seal['manifest']]:
    bind(P/item['name'],item['sha256'],item['bytes'])
for name in seal['readonly_files']:
    bind(P/name);assert (P/name).stat().st_mode&0o222==0
for row in bind(P/'POST_SHA256SUMS').decode().splitlines():
    h,name=row.split(maxsplit=1);bind(P/name.lstrip('*'),h)
for name in ['OPENING_RECEIPT.json','POST_MATERIAL_VERIFICATION.json',
             'REPLAY_RESULTS.json','POST_SOURCE_BINDINGS.json','READ_LOG.json']:
    walk(load(P/name))
archive=Path('/workspace/scratch/318630248380/work/picard_non_q_cartier_second_review_06/post06/POST06.tar')
bind(archive,'b09ada18f84dbc65eb919db88fdaddf86215e8368fb8043310290579cc1e0589',686080)
with tarfile.open(archive) as tf:
    assert sorted(tf.getnames())==sorted(seal['readonly_files'])
    for member in tf.getmembers():
        assert member.isfile() and member.mode&0o222==0
        assert tf.extractfile(member).read()==bind(P/member.name)
walk(load(archive.with_name('POST06_ARCHIVE_VERIFICATION.json')))
actual_diff=check_diff(Q/'FINAL.md',P/'FINAL06_AFTER_POST.md',P/'FINAL06_TO_POST.diff')
changes=load(P/'DERIVED_CHANGES.json')
assert len(changes['single_replacements'])==6
assert changes['new_integral_appendix_after_exposure'] and changes['original_unchanged']
replay=load(R/'replays/PICARD_NON_Q_CARTIER_SECOND_POST_ROOT_01/MATERIAL_VERIFICATION.json',
            '43a9339cb009a4f1e14c87e56c6d242946bd4aad8895b9a45c3e6300158acb05')
assert replay['status']=='PASS' and replay['assertions']==2179
assert replay['hash_link_count']==367 and replay['unique_bound_files']==144
assert replay['new_exposed_math_assertions']==1477 and replay['old_distinct_math_assertions']==198
walk(replay)
assert bind(replay['new_replay_output']['path'])==bind(P/'POST_CONTROLS.json')
for folder in [R/'replays/PICARD_NON_Q_CARTIER_SECOND_POST_ROOT_01',
    archive.parent/'root_material_replay_01']:
    for q in sorted(folder.rglob('*')):
        if q.is_file():bind(q)
for name,h in [
 ('PICARD_NON_Q_CARTIER_SECOND_FINAL_ROOT_VERIFICATION_01.json','7dd620b05ba0d5ee460413c1a14f8a18807fd90fb4b28a4c083fca59f231fd7c'),
 ('PICARD_NON_Q_CARTIER_FIRST_POST_ROOT_VERIFICATION_01.json','912d027955a0487135a4bdc31b6323a1a19bb50b311ab21d77ec9eb5862094cf'),
 ('PICARD_NON_Q_CARTIER_SECOND_POST_ROOT_FREEZE_CHECK_01.json','1f35a0cf3f6b9f9344ae37af0f760445e2b2fbf368a88c72cf340e0941d972d0')]:
    walk(load(R/name,h))
for q in P.glob('*.py'):ast.parse(bind(q).decode(),filename=str(q))
bind(__file__)
for item in list(bindings.values()):bind(item['path'],item['sha256'],item['bytes'])
record={
 'started_at_utc':started,'verified_at_utc':datetime.now(timezone.utc).isoformat(),
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B','effort':'not exposed',
 'status':'PASS complete second FINAL and POST comparison',
 'distinct_verified_artifacts':len(bindings),'bindings':sorted(bindings.values(),key=lambda x:x['path']),
 'actual_POST_diff':actual_diff,'actual_material_verifier_replayed':True,
 'material_assertions':2179,'new_mathematics_assertions':1477,
 'new_complete_mathematics_output_byte_identical':True,
 'first_distinct_assertions_previously_root_replayed':198,
 'all_12_families_full_incidence_entries':1926,
 'Cech_complete_matrices':206,'Cech_integer_entries':348,
 'reading':'Root read all POST_COMPARISON, INTEGRAL_COMPLEMENT, POST_SOURCE_AUDIT, exposure texts, actual FINAL-POST diff, and all six Python programs including builders. Original FINAL06 and full code were previously read and replayed. All JSON outputs are parsed and their explicit dependencies compared; this is not eye-reading of every matrix entry or every bound book.',
 'agreement':'The open equalizer handles arbitrary nonreduced or nonseparated bases. Global and local proofs give identical integral Cartier networks and opposite closedness for both families. The second FINAL numerical defect and ranks agree with first05 and root.',
 'integral_scope':'Stronger integral actual-Picard quotient is proved only in exposed POST06, with all points lifted and the complete Gaussian correspondence lattice. It is not credited as independently obtained before FINAL06 and is excluded from the proposed central gate statement.',
 'source_correction':'The public 05W1 correction is credited to Yujie Zhang; second06 pre-FINAL capture stopped at source line34 before the comment. Six explicit derived replacements and the integral appendix preserve every old gel. The theorem used and numerical conclusions do not change.',
 'finite_controls_limit':'Uniform geometry is proved in prose, not inferred from finite matrix tests, hash counts, or the value H2=1.',
 'central_admission':False,'strict_movement_added':0}
O.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
print(json.dumps({'status':record['status'],'bindings':len(bindings),'sha256':hashlib.sha256(O.read_bytes()).hexdigest()},indent=2))
