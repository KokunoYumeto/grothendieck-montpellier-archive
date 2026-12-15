#!/usr/bin/env python3
"""Root checks of POST40 and FINAL46 before the later union comparison46.

Full final proofs and source-audit scope were read before this material check.
It verifies exact diffs, all files, the prior real replay, and all43 symbolic
comparison objects. No central admission or historical rewrite is performed.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,difflib,re,ast
import sympy as S
B=Path(__file__).resolve().parents[1];R=B/'records'
P=R/'independent/PICARD_NEW_DOMAIN_RESEARCH_40/POST_01'
A=R/'independent/PICARD_PERSISTENT_COMPONENTS_SECOND_REVIEW_46';F=A/'FINAL'
O=R/'PICARD_POST40_FINAL46_ROOT_VERIFICATION_57.json';assert not O.exists()
start=datetime.now(timezone.utc).isoformat();bindings={}
load=lambda f:json.loads(f.read_text())
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
def bind(p,h=None,size=None,ro=False):
 p=Path(p).resolve();b=p.read_bytes();digest=hashlib.sha256(b).hexdigest()
 if h is not None:assert h==digest,p
 if size is not None:assert size==len(b),p
 if ro:assert not p.stat().st_mode&0o222,p
 x={'path':str(p),'bytes':len(b),'sha256':digest,'mode':oct(p.stat().st_mode&0o777)};bindings[str(p)]=x;return x
for name,h in [('PICARD_RESEARCH40_ROOT_VERIFICATION_47.json','35da2aefd8e70749728d9a683a9dc3054095e2c85c73fdc441b2a450e1dced55'),('PICARD_INITIAL46_ROOT_VERIFICATION_49.json','22295476b2ada8ab10848f74902d73c908106720e6a50d6d62b97db9c4a933c3')]:
 bind(R/name,h,ro=True);x=load(R/name);assert x['status']=='PASS'
 for row in x['bindings']:bind(row['path'],row['sha256'],row['bytes'])
for name,h in [('POST01.manifest.json','7c4dc212e26502b77fc59a774ed1f61a2acb138c48eaf6701b1d3bc23c378800'),('POST01.seal.json','fbf752c24e862f01ab76145504f68dab2b3cfefa81bd41e2e5478f1dbfb8549b'),('POST_REPORT_01.md','42a67bae5571d566a241f25761147845a270bdf8dddec9a17f8b047438e34035')]:bind(P/name,h,ro=True)
manifest=load(P/'POST01.manifest.json');assert len(manifest['files'])==manifest['file_count']==34
for row in manifest['files']:bind(P/row['path'],row['sha256'],row['bytes'],True)
assert {str(f.relative_to(P)) for f in P.rglob('*') if f.is_file()}=={r['path'] for r in manifest['files']}|{'POST01.manifest.json','POST01.seal.json'}
assert sum(r['bytes'] for r in manifest['files'])==manifest['bytes']
for f in [P]+list(P.rglob('*')):
 assert not f.is_symlink();assert f.stat().st_mode&0o777==(0o555 if f.is_dir() else 0o444)
captures=load(P/'ROOT43_INPUT_BINDINGS.json');assert len(captures)==5
for row in captures:
 for key in ['original_path','capture_path']:bind(row[key],row['sha256'],row['bytes'],True)

for name,h in [('REPORT_FINAL_46.md','f5c0607bf8fda8544d28cf6c43b7ae5006aa4292ed9cedd96080104daab57867'),('MANIFEST_FINAL_46.json','78e9582a4c72ae57420a32b581e989421784941742279f73c7dd537a39486aef'),('FREEZE_FINAL_46.json','2e7b70fa851be7748ca76015ade2aa059410cbd1c9e7af6ef3dec01abd41a21d')]:bind(F/name,h,ro=True)
fm=load(F/'MANIFEST_FINAL_46.json');assert fm['file_count']==len(fm['files'])==12
for row in fm['files']:bind(row['path'],row['sha256'],row['bytes'],True)
assert sum(x['bytes'] for x in fm['files'])==fm['payload_bytes']==154603
for row in fm['raw_public_source_references']:
 p=Path(row['path']);assert not p.is_relative_to(B.parent)
 bind(p,row['sha256'],row['bytes'],True)
assert len(fm['raw_public_source_references'])==20 and sum(x['bytes'] for x in fm['raw_public_source_references'])==2326249
assert F.stat().st_mode&0o777==0o555
initial=load(A/'INITIAL/MANIFEST_INITIAL_46.json')
for row in initial['files']:bind(A/row['relative_path'],row['sha256'],row['bytes'],True)
for n in ['MANIFEST_INITIAL_46.json','FREEZE_INITIAL_46.json']:bind(A/'INITIAL'/n,ro=True)
audit=load(F/'SOURCE_AUDIT_46.json')
for row in audit['capture_receipts']:bind(row['path'],row['sha256'],row['bytes'],True)
assert audit['initial_report_sha256']==sha(A/'INITIAL/REPORT_INITIAL_46.md')
assert audit['initial_freeze_sha256']==sha(A/'INITIAL/FREEZE_INITIAL_46.json')
assert audit['final_report_sha256']==sha(F/'REPORT_FINAL_46.md')

def apply_diff(old,new,patch):
 before=old.read_text().splitlines(True);after=new.read_text().splitlines(True);lines=patch.read_text().splitlines(True)
 assert lines[0].startswith('--- ') and lines[1].startswith('+++ ')
 assert lines==list(difflib.unified_diff(before,after,fromfile=lines[0][4:].rstrip('\n'),tofile=lines[1][4:].rstrip('\n')))
 out=[];pos=0;i=2;hunks=plus=minus=0
 while i<len(lines):
  h=re.match(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',lines[i]);assert h
  count=int(h[2] or 1);newcount=int(h[4] or 1);idx=int(h[1])-1 if count else int(h[1]);assert pos<=idx
  out.extend(before[pos:idx]);pos=idx;i+=1;c=d=0
  while i<len(lines) and not lines[i].startswith('@@ '):
   mark=lines[i][0];s=lines[i][1:]
   if mark==' ':assert before[pos]==s;out.append(s);pos+=1;c+=1;d+=1
   elif mark=='-':assert before[pos]==s;pos+=1;c+=1;minus+=1
   elif mark=='+':out.append(s);d+=1;plus+=1
   else:raise AssertionError(lines[i])
   i+=1
  assert c==count and d==newcount;hunks+=1
 out.extend(before[pos:]);assert ''.join(out).encode()==new.read_bytes()
 return {'path':str(patch),'sha256':sha(patch),'hunks':hunks,'added':plus,'removed':minus,'exactly_applied':True}
diffs=[apply_diff(P/'inputs/records/drafts/PICARD_PERSISTENT_COMPONENTS_ROOT_PRECOMPARISON_43.md',P/'ROOT43_DERIVED_SHEAF_CORRECTION.md',P/'ROOT43_to_DERIVED_SHEAF_CORRECTION.diff'),
 apply_diff(P/'POST_REPORT_01_DRAFT_01.md',P/'POST_REPORT_01_DRAFT_02.md',P/'POST_REPORT_DRAFT_01_to_DRAFT_02_HISTORICAL.diff'),
 apply_diff(P/'POST_REPORT_01_DRAFT_02.md',P/'POST_REPORT_01.md',P/'POST_REPORT_DRAFT_02_to_REPORT.diff'),
 apply_diff(P/'POST_REPORT_01_DRAFT_01.md',P/'POST_REPORT_01.md',P/'POST_REPORT_DRAFT_01_to_REPORT.diff'),
 apply_diff(A/'INITIAL/REPORT_INITIAL_46.md',F/'REPORT_FINAL_46.md',F/'INITIAL_TO_FINAL_46.diff')]
assert diffs[-1]['hunks']==12 and diffs[-1]['sha256']==audit['actual_unified_diff_sha256']
assert r'L_{\bar k}^{,2}' in (A/'INITIAL/REPORT_INITIAL_46.md').read_text()
assert r'L_{\bar k}^{,2}' not in (F/'REPORT_FINAL_46.md').read_text()

def leaves(a,b,path=()):
 assert type(a)==type(b)
 if isinstance(a,dict):
  assert a.keys()==b.keys();return sum((leaves(a[k],b[k],path+(k,)) for k in a),[])
 if isinstance(a,list):
  assert len(a)==len(b);return sum((leaves(x,y,path+(i,)) for i,(x,y) in enumerate(zip(a,b))),[])
 return [] if a==b else [{'path':list(path),'original':a,'replay':b}]
root=load(R/'PICARD_PERSISTENT_COMPONENTS_ROOT_EXACT_CONTROLS_43.json')
replay=load(P/'replay_43/records/PICARD_PERSISTENT_COMPONENTS_ROOT_EXACT_CONTROLS_43.json')
changes=leaves(root,replay);assert {tuple(x['path']) for x in changes}=={('started_at_utc',),('finished_at_utc',),('bound_preproof','path'),('bound_statement_packet','path')}
comparison=load(P/'EXACT_COMPARISON_POST_01.json')
assert changes==comparison['root_exact_replay_only_differences']
assert load(P/'ROOT43_REPLAY_EXECUTION.json')['exit_code']==0 and (P/'root43_replay.stderr.log').stat().st_size==0
assert sha(P/'replay_43/code/verify_picard_persistent_components_root_43.py')==root['program_sha256']

symbols={s:S.Symbol(s) for s in ['u','t','z','w','T','n']}
def parse(text):
 def visit(x):
  if isinstance(x,ast.Constant) and type(x.value) is int:return S.Integer(x.value)
  if isinstance(x,ast.Name):assert x.id in symbols;return symbols[x.id]
  if isinstance(x,ast.UnaryOp):
   if isinstance(x.op,ast.USub):return -visit(x.operand)
   if isinstance(x.op,ast.UAdd):return visit(x.operand)
  if isinstance(x,ast.BinOp):
   a=visit(x.left);b=visit(x.right)
   if isinstance(x.op,ast.Add):return a+b
   if isinstance(x.op,ast.Sub):return a-b
   if isinstance(x.op,ast.Mult):return a*b
   if isinstance(x.op,ast.Div):return a/b
   if isinstance(x.op,ast.Pow):assert b.is_Integer;return a**b
  raise AssertionError(ast.dump(x))
 return visit(ast.parse(str(text),mode='eval').body)
checks=[]
for x in comparison['all_exact_comparisons']:
 if 'exact_difference' in x:
  assert S.cancel(parse(x['left'])-parse(x['right']))==parse(x['exact_difference'])==0
 else:
  a=S.Matrix([[parse(z) for z in row] for row in x['actual']]);b=S.Matrix([[parse(z) for z in row] for row in x['expected']]);assert a.shape==b.shape
  assert all(S.expand(z)==0 for z in a-b)
  assert all(parse(z)==0 for row in x['entrywise_difference'] for z in row)
 checks.append(x['label'])
assert len(checks)==43
bind(Path(__file__))
for incident_name in ['PICARD_ROOT57_SCHEMA_INCIDENT.json','PICARD_ROOT57_ATTEMPT01_TO_ATTEMPT02.diff']:bind(R/incident_name,ro=True)
out={'phase':'root verification POST40 and FINAL46 before union POST46','started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','bindings':list(bindings.values()),'distinct_binding_count':len(bindings),
 'post40_payload':34,'post40_total_files':36,'final46_new_payload':12,'final46_public_raw_sources_outside_archive':20,'five_true_diffs_regenerated_and_applied':diffs,
 'all_originals_and_earlier_gels_unchanged':True,'root43_authentic_prior_replay_changes':changes,'all_other_replay_fields_equal':True,'all43_symbolic_comparison_labels_verified':checks,
 'proof_assessment':{'T40':'maximal special cycles, not whole reduced fibres of closures','S40':'Euler coefficients and Hodge criterion, no normality or excellence added','N40':'all specializations in a Picard atlas, then a genuine fppf representative on a trait','C40':'finite list of proper maps; map dimensions unrestricted; exact open-subfunctor equality','witness':'two persistent surface components, nonnormal total, diagonal not in rational prolongable space','root43_correction':'ill-typed q pushforwards repaired only in a derived copy using branch immersions','FINAL46_correction':'stray comma in exponent repaired only in derived FINAL','independent_scope46':'INITIAL proof and first C40 route precede new primary reading; second C40 route and rigidification clarification are post-INITIAL imports','four_old_domain_union':'reserved by FINAL46; separate authorized POST46 is still required for its comparison, not presumed by this check'},
 'reading_scope':'root read POST40 report and mathematical comparison code fully, then FINAL46 and complete source-audit scope; earlier INITIAL46 and FINAL40 fully read previously. Large coefficient records checked by exact programs, not claimed visually read one by one.',
 'new_old_mathematical_program_replayed_by_this_check':False,'human_expert_review':'none recorded','formal_certificate':False,'new_independent_credit_by_this_check':False,'central_admission':False,'strict_movement':0}
O.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
print(json.dumps({'status':'PASS','sha256':sha(O),'distinct_bindings':len(bindings),'five_exact_diffs':len(diffs),'symbolic_objects':len(checks),'finished_at_utc':out['finished_at_utc']},indent=2))
