#!/usr/bin/env python3
"""Root verification of FINAL53 and its exposed POST after full proof reading."""
from pathlib import Path
from datetime import datetime,timezone
import ast,difflib,hashlib,json,re,shutil,subprocess,sys
B=Path(__file__).resolve().parents[1];R=B/'records'
A=R/'independent/PICARD_BEYOND_PERSISTENT_COMPONENTS_RESEARCH_53';P=A/'POST_01'
O=R/'PICARD_FINAL_POST53_ROOT_VERIFICATION_68.json'
D=R/'derived/PICARD_FINAL_POST53_ROOT_EXECUTION_68'
assert not O.exists() and not D.exists();D.mkdir()
start=datetime.now(timezone.utc).isoformat();bindings={}
load=lambda p:json.loads(Path(p).read_text())
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bind(p,h=None,size=None,ro=True):
 p=Path(p).resolve();b=p.read_bytes();digest=hashlib.sha256(b).hexdigest()
 if h is not None:assert digest==h,p
 if size is not None:assert len(b)==size,p
 if ro:assert not p.stat().st_mode&0o222,p
 q={'path':str(p),'bytes':len(b),'sha256':digest,'mode':oct(p.stat().st_mode&0o777)}
 bindings[str(p)]=q;return q
# Execute only two previously inspected pure functions, never the old module.
utility=B/'code/verify_picard_post46_root_64.py'
bind(utility,'5e052d002dd313a8d7b7f5707692c71a3851ecc261e74b1bb6cbaf579e42eafe')
nodes=[n for n in ast.parse(utility.read_text()).body if isinstance(n,ast.FunctionDef) and n.name in {'apply_diff','changes'}]
assert len(nodes)==2
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(utility)+' [pure functions only]','exec'),globals())
for root,mn,sn,mh,sh,count in [
 (A,'FINAL53.manifest.json','FINAL53.seal.json','1620bf1c20569cacf9d2525a73a17aa3ffb7169a118a13312c156928bacda696','6a79134c53a0029c023412714f0ee9d8f1f33072d1fb702f6bd8d8bccf2e0047',62),
 (P,'POST01.manifest.json','POST01.seal.json','884bbe0e683981ea8b9be61ec36544455ba7c4a8ccbdc7022ebe00146f1f8f09','d9681533820d95dd4b3b2275baab3fa05b662c5d00613fa0246878e86a6a2e37',54)]:
 bind(root/mn,mh);bind(root/sn,sh);m=load(root/mn);seal=load(root/sn)
 assert len(m['files'])==m['file_count']==count
 for x in m['files']:bind(root/x['path'],x['sha256'],x['bytes'])
 expected={x['path'] for x in m['files']}|{mn,sn}
 actual={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file() and (root==P or not p.is_relative_to(P))}
 assert actual==expected,(actual-expected,expected-actual)
 for key in (['manifest','final','actual_diff'] if root==A else ['manifest','report','corrected_derivative','correction_diff','validation']):
  x=seal[key];pp=Path(x['path']);pp=pp if pp.is_absolute() else root/pp;bind(pp,x['sha256'],x.get('bytes'))
 if root==A:assert sum(x['bytes'] for x in m['files'])==m['bytes']
for p in [P]+list(P.rglob('*')):
 assert not p.is_symlink();assert p.stat().st_mode&0o777==(0o555 if p.is_dir() else 0o444)
fs=load(A/'FINAL53.seal.json')
for name,key in [('PRE_PUBLIC_01.md','pre_public_proof_sha256'),('STATEMENTS_ONLY_53.md','statements_sha256'),('FINAL_VALIDATION_53.json','validation_sha256'),('PUBLIC_RAW_BINDINGS_53.json','public_raw_bindings_sha256')]:bind(A/name,fs[key])
old=load(P/'OWN_FINAL53_BEFORE_POST.json');assert old['file_count']==len(old['files'])==64
for x in old['files']:bind(A/x['path'],x['sha256'],x['bytes'])
captures=load(P/'ROOT58_60_INPUT_BINDINGS.json');assert len(captures)==7
for x in captures:
 assert x['before_semantic_reading'] is True
 for key in ['source','capture']:bind(x[key],x['sha256'],x['bytes'])
 assert Path(x['source']).stat().st_ino!=Path(x['capture']).stat().st_ino
raw=load(A/'PUBLIC_RAW_BINDINGS_53.json');assert len(raw['new_raw_files'])==raw['count']==66
assert sum(x['bytes'] for x in raw['new_raw_files'])==raw['bytes']==8893014
for x in raw['new_raw_files']+[raw['prior_public_capture_reused_without_modification']]:
 assert not Path(x['path']).is_relative_to(B.parent);bind(x['path'],x['sha256'],x['bytes'])
specs=[
 (A/'PRE_PUBLIC_DRAFT_01.md',A/'PRE_PUBLIC_01.md',A/'PRE_PUBLIC_DRAFT_01_to_PRE_PUBLIC_01.diff'),
 (A/'PRE_PUBLIC_01.md',A/'FINAL_RESEARCH_53.md',A/'PRE_PUBLIC_01_to_FINAL_53.diff'),
 (A/'FINAL_RESEARCH_53.md',P/'FINAL53_POST_CORRECTED_PRODUCT_PARAGRAPH.md',P/'FINAL53_to_POST_CORRECTED_PRODUCT_PARAGRAPH.diff'),
 (P/'compare_exact_53_60.py',P/'compare_exact_53_60_v2.py',P/'compare_exact_v1_to_v2.diff'),
 (P/'run_exact_comparison_01.py',P/'run_exact_comparison_02.py',P/'run_exact_comparison_v1_to_v2.diff'),
 (P/'POST_REPORT_DRAFT_01.md',P/'POST_REPORT_01.md',P/'POST_REPORT_DRAFT_01_to_REPORT_01.diff')]
diffs=[]
for i,(source,target,patch) in enumerate(specs,1):
 data,counts=apply_diff(source,target,patch);out=D/f'diff_{i:02d}_applied.txt';out.write_bytes(data)
 diffs.append({'source':bind(source),'target':bind(target),'diff':bind(patch),'counts':counts,'exact_application_sha256':sha(out)})
root60=R/'PICARD_CONTROLLED_SPLITTING_ROOT_EXACT_CONTROLS_60.json'
replay60=P/'replay60/records/PICARD_CONTROLLED_SPLITTING_ROOT_EXACT_CONTROLS_60.json'
delta=changes(load(root60),load(replay60));recorded=load(P/'ROOT60_REPLAY_COMPARISON.json')
assert [{'json_pointer':x['path'],'original':x['old'],'replay':x['new']} for x in delta]==recorded['actual_recursive_output_differences']
assert {x['path'] for x in delta}=={'/started_at_utc','/finished_at_utc','/proof/path'}
execution=load(P/'ROOT60_REPLAY_EXECUTION.json');assert execution['returncode']==0
for key in ['stdout','stderr','output']:
 x=execution[key];bind(x['path'],x['sha256'],x['bytes'])
assert execution['stderr']['bytes']==0
for x in execution['input_bindings']:
 for k in ['capture','replay_input']:bind(x[k],x['sha256'],x['bytes'])
assert sha(P/'replay60/code/verify_picard_controlled_splitting_root_60.py')==sha(B/'code/verify_picard_controlled_splitting_root_60.py')
for number,expected_code in [(1,1),(2,0)]:
 ex=load(P/f'EXACT_COMPARISON_{number:02d}_EXECUTION.json');assert ex['returncode']==expected_code
 for key in ['stdout','stderr']:
  x=ex[key];bind(x['path'],x['sha256'],x['bytes'])
 assert ex['program_sha256']==sha(P/('compare_exact_53_60.py' if number==1 else 'compare_exact_53_60_v2.py'))
assert (P/'EXACT_COMPARISON_01.stderr.log').stat().st_size==1924
# Reproduce the entire small common-data comparison, not the old geometric programs.
tree=D/'common_replay';pp=tree/'POST_01';pp.mkdir(parents=True)
for source,target in [(P/'compare_exact_53_60_v2.py',pp/'compare_exact_53_60_v2.py'),(A/'CANDIDATE_53_EXACT_CONTROLS.json',tree/'CANDIDATE_53_EXACT_CONTROLS.json'),(A/'SINGULAR_SUPPORT_53_EXACT_CONTROLS.json',tree/'SINGULAR_SUPPORT_53_EXACT_CONTROLS.json'),(root60,pp/'inputs/records/PICARD_CONTROLLED_SPLITTING_ROOT_EXACT_CONTROLS_60.json')]:
 target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,target);assert sha(source)==sha(target)
run=subprocess.run([sys.executable,str(pp/'compare_exact_53_60_v2.py')],capture_output=True)
(D/'comparison.stdout.log').write_bytes(run.stdout);(D/'comparison.stderr.log').write_bytes(run.stderr)
assert run.returncode==0 and not run.stderr
common=load(P/'ALL_EXACT_COMPARISONS_53_60.json');fresh=load(pp/'ALL_EXACT_COMPARISONS_53_60.json');cd=changes(common,fresh)
assert {x['path'] for x in cd}=={'/started_at_utc','/finished_at_utc','/input_bindings/0/path','/input_bindings/1/path','/input_bindings/2/path'}
assert common['number_of_exact_comparison_entries']==len(common['checks'])==190
assert common['coverage']['own25_count']==25 and common['coverage']['root22_count']==22 and common['coverage']['critical_dictionaries_compared']==9
v=load(P/'POST_VALIDATION_01.json');assert v['status']=='PASS' and v['old_own53_files_unchanged']==64 and v['root_originals_and_captures_unchanged']==7
for p in D.rglob('*'):
 if p.is_file():p.chmod(0o444)
for p in sorted([x for x in D.rglob('*') if x.is_dir()],reverse=True):p.chmod(0o555)
D.chmod(0o555)
for p in D.rglob('*'):
 if p.is_file():bind(p)
bind(Path(__file__),ro=False)
out={'phase':'root FINAL53 and exposed POST53 verification','started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','bindings':list(bindings.values()),'distinct_binding_count':len(bindings),'final_payload_files':62,'final_total_files':64,'post_payload_files':54,'post_total_files':56,'protected_root_captures':7,'new_raw_public_files_outside_series':66,'six_true_diffs_regenerated_and_applied':diffs,'earlier_real_root60_replay_only_differences':delta,'common_comparison_replay_only_differences':cd,'common_comparison_replay_exit_code':run.returncode,'complete_common_190_entries_and_coordinate_data_equal':True,'own25_root22_critical9_covered':True,'parser_failure_preserved':True,'product_point_error_corrected_only_in_derived_copy':True,
 'proof_reading':'Root read FINAL53 entirely, the PRE-to-FINAL diff entirely, both53 scientific programs, source audit receipts, POST report and complete v2 comparison code. Raw source readings are separately recorded by root58/43; receipt reading is not source-body reading.',
 'proof_assessment':{'A_B_C_D':'Concordant exact scope; arbitrary-base Euler distinct from noetherian trait globalization','witness':'Normal total, exact reduced singular support, non-Q-Cartier components and norm obstruction E different from V','strictness':'Outside four old admitted domains and C40; two-curve products excluded, point products possible but tautological','matrices':'G3 restriction of G4 and degree-two pullback; no full Num(X) rank','independence':'root58 follows statement and disclosed outline; POST exposed; no historical discovery claim','central_status':'Combined Picard5 pending other separate reviews; full classification open'},
 'formal_certificate':False,'human_expert_review':'none recorded','central_admission':False,'strict_movement':0}
O.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
print(json.dumps({'status':'PASS','finished_at_utc':out['finished_at_utc'],'bindings':len(bindings),'sha256':sha(O),'true_diffs':6,'comparison_entries':190},indent=2))
