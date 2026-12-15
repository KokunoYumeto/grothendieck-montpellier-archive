#!/usr/bin/env python3
"""Root material comparison of the exposed POST46, after full proof reading.

The old mathematical programs are not run again. The small common-data
comparison alone is replayed unchanged in a new isolated tree.
"""
from pathlib import Path
from datetime import datetime, timezone
import difflib, hashlib, json, re, shutil, subprocess, sys

B=Path(__file__).resolve().parents[1]; R=B/'records'
A=R/'independent/PICARD_PERSISTENT_COMPONENTS_SECOND_REVIEW_46'
P=A/'POST_01'; O=R/'PICARD_POST46_ROOT_VERIFICATION_64.json'
D=R/'derived/PICARD_POST46_ROOT_EXECUTION_64'
assert not O.exists() and not D.exists()
D.mkdir(); started=datetime.now(timezone.utc).isoformat()
load=lambda p:json.loads(Path(p).read_text())
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
bindings={}
def bind(p,h=None,size=None,readonly=True):
 p=Path(p).resolve(); data=p.read_bytes(); digest=hashlib.sha256(data).hexdigest()
 if h is not None: assert digest==h,p
 if size is not None: assert len(data)==size,p
 if readonly: assert not p.stat().st_mode&0o222,p
 r={'path':str(p),'bytes':len(data),'sha256':digest,'mode':oct(p.stat().st_mode&0o777)}
 bindings[str(p)]=r; return r

for name,h in [
 ('REPORT_POST_01_46.md','ceb96666df41f7c3ad06ff4d58b21f28b47d8b657177fdad294fc012fff09487'),
 ('MANIFEST_POST_01_46.json','55ffd75a680f89de63a4635f06103916f977529a14671ba4e71ba0e5623376e0'),
 ('FREEZE_POST_01_46.json','9a27cdf7a1d1bf03c225798b34b35430597f66fa6c75fe96850a4de93d876760')]:
 bind(P/name,h)
m=load(P/'MANIFEST_POST_01_46.json'); f=load(P/'FREEZE_POST_01_46.json')
assert len(m['files'])==m['file_count']==f['payload_file_count']==81
assert sum(x['bytes'] for x in m['files'])==m['payload_bytes']==f['payload_bytes']==680295
assert {str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}=={x['relative_path'] for x in m['files']}|{'MANIFEST_POST_01_46.json','FREEZE_POST_01_46.json'}
for x in m['files']:
 assert Path(x['path']).resolve()==(P/x['relative_path']).resolve()
 bind(x['path'],x['sha256'],x['bytes'])
for x in m['prior_phase_references']+m['raw_public_source_references']:
 bind(x['path'],x['sha256'],x['bytes'])
for x in m['raw_public_source_references']:
 assert not Path(x['path']).is_relative_to(B.parent)
assert len(m['raw_public_source_references'])==18
assert sum(x['bytes'] for x in m['raw_public_source_references'])==216578
for p in [P]+list(P.rglob('*')):
 assert not p.is_symlink()
 assert p.stat().st_mode&0o777==(0o555 if p.is_dir() else 0o444)
for key,name in [
 ('report_sha256','REPORT_POST_01_46.md'),('manifest_sha256','MANIFEST_POST_01_46.json'),
 ('material_verification_sha256','MATERIAL_VERIFICATION_POST_01_46.json'),
 ('root43_derived_diff_sha256','derived/ROOT43_TYPED_POST_01.diff'),
 ('final46_derived_diff_sha256','derived/FINAL46_COMPARED_POST_01.diff')]:
 assert sha(P/name)==f[key]
captures={}
for name in ['CAPTURE_STAGE_ONE_POST_01_46.json','CAPTURE_STAGE_TWO_POST_01_46.json']:
 c=load(P/name); assert c['count']==len(c['files'])
 for x in c['files']:
  assert x['scientific_display_before_capture'] is False
  for k in ['source','capture']: bind(x[k],x['sha256'],x['bytes'])
  p=Path(x['source']); assert p.stat().st_mtime_ns==x['source_mtime_ns']
  assert oct(p.stat().st_mode&0o777)==x['source_mode']
  captures[x['source']]=x
assert len(captures)==49
prior=R/'PICARD_POST40_FINAL46_ROOT_VERIFICATION_57.json'
bind(prior)
assert sha(prior).startswith('235d8a')
v57=load(prior); assert v57['status']=='PASS'
for x in v57['bindings']: bind(x['path'],x['sha256'],x['bytes'],False)

def apply_diff(old,new,patch):
 before=Path(old).read_text().splitlines(True); after=Path(new).read_text().splitlines(True)
 lines=Path(patch).read_text().splitlines(True)
 assert lines[0].startswith('--- ') and lines[1].startswith('+++ ')
 assert lines==list(difflib.unified_diff(before,after,fromfile=lines[0][4:].rstrip('\n'),tofile=lines[1][4:].rstrip('\n')))
 out=[]; pos=0; i=2; hunks=added=removed=0
 while i<len(lines):
  h=re.match(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',lines[i]); assert h
  n=int(h[2] or 1); nn=int(h[4] or 1); at=int(h[1])-1 if n else int(h[1])
  assert pos<=at; out.extend(before[pos:at]); pos=at; i+=1; a=b=0
  while i<len(lines) and not lines[i].startswith('@@ '):
   mark,s=lines[i][0],lines[i][1:]
   if mark==' ': assert before[pos]==s; out.append(s);pos+=1;a+=1;b+=1
   elif mark=='-': assert before[pos]==s;pos+=1;a+=1;removed+=1
   elif mark=='+': out.append(s);b+=1;added+=1
   else: raise AssertionError(lines[i])
   i+=1
  assert (a,b)==(n,nn); hunks+=1
 out.extend(before[pos:]); data=''.join(out).encode();assert data==Path(new).read_bytes()
 return data,{'hunks':hunks,'added_lines':added,'removed_lines':removed}

mv=load(P/'MATERIAL_VERIFICATION_POST_01_46.json'); assert mv['status']=='PASS'
diffs=[]
for i,x in enumerate(mv['true_diffs_recomputed_and_applied'],1):
 for k in ['source','target','diff']: bind(x[k]['path'],x[k]['sha256'],x[k]['bytes'])
 data,counts=apply_diff(x['source']['path'],x['target']['path'],x['diff']['path'])
 assert counts==x['counts']
 q=D/f'diff_{i:02d}_applied.md';q.write_bytes(data)
 diffs.append({'diff':x['diff'],'target':x['target'],'counts':counts,'applied_sha256':sha(q),'exact':True})
assert len(diffs)==3

def changes(a,b,path=''):
 assert type(a)==type(b),(path,type(a),type(b))
 if isinstance(a,dict):
  assert a.keys()==b.keys(),path
  return sum((changes(a[k],b[k],path+'/'+k) for k in a),[])
 if isinstance(a,list):
  assert len(a)==len(b),path
  return sum((changes(x,y,path+'/'+str(i)) for i,(x,y) in enumerate(zip(a,b))),[])
 return [] if a==b else [{'path':path,'old':a,'new':b}]

replays=[]
for old,new,key,allowed in [
 (R/'PICARD_PERSISTENT_COMPONENTS_ROOT_EXACT_CONTROLS_43.json',P/'REPLAYS/root43_tree/records/PICARD_PERSISTENT_COMPONENTS_ROOT_EXACT_CONTROLS_43.json','authentic_root43_replay_differences',{'/started_at_utc','/finished_at_utc','/bound_preproof/path','/bound_statement_packet/path'}),
 (P/'input_captures/research40/WITNESS_EXACT_CHECKS_40.json',P/'REPLAYS/research40_fresh/WITNESS_EXACT_CHECKS_40.json','authentic_research40_replay_differences',{'/started_at_utc','/finished_at_utc'})]:
 delta=changes(load(old),load(new));assert delta==mv[key];assert {x['path'] for x in delta}==allowed
 replays.append({'original':bind(old),'existing_authentic_replay':bind(new),'only_differences':delta})
for p in [P/'REPLAYS/root43_tree/stderr.log',P/'REPLAYS/research40_fresh/stderr.log']:assert p.stat().st_size==0
assert sha(P/'REPLAYS/root43_tree/code/verify_picard_persistent_components_root_43.py')==sha(B/'code/verify_picard_persistent_components_root_43.py')
assert sha(P/'REPLAYS/research40_fresh/verify_witness_40.py')==sha(P/'input_captures/research40/verify_witness_40.py')

# Replay exactly the short exposed comparison, with every input copied and hashed.
tree=D/'common_replay'; pp=tree/'POST_01';pp.mkdir(parents=True)
for source,dest in [
 (P/'compare_common_calculations_post_01_46.py',pp/'compare_common_calculations_post_01_46.py'),
 (P/'input_captures/root43/PICARD_PERSISTENT_COMPONENTS_ROOT_EXACT_CONTROLS_43.json',pp/'input_captures/root43/PICARD_PERSISTENT_COMPONENTS_ROOT_EXACT_CONTROLS_43.json'),
 (P/'input_captures/research40/WITNESS_EXACT_CHECKS_40.json',pp/'input_captures/research40/WITNESS_EXACT_CHECKS_40.json'),
 (A/'INITIAL_LIGHT_CHECKS_46.json',tree/'INITIAL_LIGHT_CHECKS_46.json')]:
 dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,dest);assert sha(source)==sha(dest)
run=subprocess.run([sys.executable,str(pp/'compare_common_calculations_post_01_46.py')],capture_output=True)
(D/'common_replay.stdout.log').write_bytes(run.stdout);(D/'common_replay.stderr.log').write_bytes(run.stderr)
assert run.returncode==0 and not run.stderr
common=load(P/'COMMON_CALCULATIONS_POST_01_46.json');fresh=load(pp/'COMMON_CALCULATIONS_POST_01_46.json')
delta=changes(common,fresh); assert {x['path'] for x in delta}=={'/recorded_at_utc'}
assert common['check_count']==len(common['checks'])==24 and all(x['passed'] for x in common['checks'])
assert common['program_sha256']==sha(P/'compare_common_calculations_post_01_46.py')
assert mv['common_exact_checks']==24 and mv['captures_verified']==49
for p in D.rglob('*'):
 if p.is_file():p.chmod(0o444)
for p in sorted([q for q in D.rglob('*') if q.is_dir()],reverse=True):p.chmod(0o555)
D.chmod(0o555)
for p in D.rglob('*'):
 if p.is_file():bind(p)
bind(Path(__file__),readonly=False)
out={'phase':'root exposed POST46 verification','started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
 'status':'PASS','bindings':list(bindings.values()),'distinct_binding_count':len(bindings),'payload_files':81,'total_post_files':83,
 'authorized_originals_and_captures_unchanged':49,'raw_public_sources_outside_series':18,'three_diffs_regenerated_and_applied':diffs,
 'earlier_mathematical_replays_compared_in_full':replays,'common_comparison_replay_exit_code':run.returncode,
 'all24_common_comparisons_and_complete_data_equal':True,'common_replay_only_difference':delta,
 'proof_assessment':{'T_S_N_C40':'unchanged exact scope; finite LIST of proper maps; maximal special cycles',
 'old_four_domain_union':'witness outside the four admitted domains only; no classification of every abstract product decomposition',
 'known_root43_typing':'repaired only in derived copy with branch immersions',
 'independence':'comparison after authorized exposure; no retroactive INITIAL credit',
 'whole_Picard_question':'remains open; pending combined Picard5 not admitted by this check'},
 'full_proof_reading':'Root previously read the complete POST report, common-calculation code and both corrective diffs; the code is reread before this check.',
 'formal_certificate':False,'human_expert_review':'none recorded','central_admission':False,'strict_movement':0}
O.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
print(json.dumps({'status':'PASS','finished_at_utc':out['finished_at_utc'],'bindings':len(bindings),'sha256':sha(O),'diffs':3,'common_checks':24},indent=2))
