#!/usr/bin/env python3
"""Audit first non-Q-Cartier FINAL without opening its unfinished POST or second proof."""
from pathlib import Path
from datetime import datetime,timezone
import ast,difflib,hashlib,json,re,zipfile,subprocess
B=Path(__file__).resolve().parents[1];R=B/'records';P=R/'independent/PICARD_NON_Q_CARTIER_RESEARCH_05'
bindings={};started=datetime.now(timezone.utc).isoformat()
helper=B/'code/verify_gct_border_first_packet_root_01.py'
functions=[n for n in ast.parse(helper.read_text()).body if isinstance(n,ast.FunctionDef) and n.name in {'bind','load','walk','lines','check_diff'}]
exec(compile(ast.Module(body=functions,type_ignores=[]),str(helper),'exec'),globals())
prior=load(R/'PICARD_QFACTORIAL_ROOT_FINAL_VERIFICATION_01.json','dad1824354788ed06824a9f35eee0b628887b47ef67002533dd1c9b77e89fc07');walk(prior)
assert prior['distinct_verified_artifacts']==206
archives=[]
for phase,expected in [('INITIAL','20c929569f80c6bc7e4f02bc4803d1f99b937c7a8c54e599fef909fbc91d6c5c'),('FINAL','c8d5def63f6aefa7e7ea5bd8186fae43312b7dc225f79e345a03e3777fd611f8')]:
 receipt=load(P/(phase+'_FREEZE_RECEIPT.json'),expected)
 manifest=load(P/(phase+'_MANIFEST.json'),receipt['manifest_sha256'])
 names=set()
 for item in manifest['payloads']:
  p=P/item['path'];bind(p,item['sha256'],item['bytes']);assert not p.stat().st_mode&0o222;names.add(item['path'])
 names.add(phase+'_MANIFEST.json');archive=Path(receipt['archive_path']);bind(archive,receipt['archive_sha256'])
 with zipfile.ZipFile(archive) as z:
  assert set(z.namelist())=={P.name+'/'+name for name in names}
  for name in names:assert z.read(P.name+'/'+name)==bind(P/name)
 archives.append({'path':str(archive),'members':len(names),'byte_identical':True})
 assert not (P/(phase+'_MANIFEST.json')).stat().st_mode&0o222
 assert not (P/(phase+'_FREEZE_RECEIPT.json')).stat().st_mode&0o222
v=load(P/'FINAL_VERIFICATION.json','dd6d0a83a849e6711510c478339fb0605624fc3204aabfbc68c4253da6aba77c');walk(v)
assert v['status']=='PASS' and v['hash_link_count']==66
source=load(P/'SOURCE_RECEIPTS.json','f1f266e6177579fc5de6ef52a7f22e538f48e6af3b7aaf6609dff8c3aa683fb4');walk(source)
for row in source['provided_human_excerpts']:
 bind(row['source_path'],row['source_sha256']);bind(row['raw_excerpt'],row['excerpt_sha256'])
for row in source['inherited_AI']:
 bind(row['path'],row['sha256']);bind(row['raw_snapshot'],row['sha256'])
for name,h in [('PICARD_NON_Q_CARTIER_ROOT_PRECOMPARISON_01.md','b63ff9ae5d4f13f6bce29f7c8818e74303b4f38c9c52936f1754a5fb4f52f220'),('PICARD_NON_Q_CARTIER_ROOT_CONTROLS_01.json','613b2f925e12fcd4d51565f43c19df105f93e5b78a3ee373db4c9aa77ee2ec92'),('PICARD_NON_Q_CARTIER_FIRST_FINAL_ROOT_FREEZE_CHECK_01.json','b8876fc1b01564ca9cb23596e6d5779985080e96a1e2d16bbc2b0d312f97bed4'),('PICARD_NON_Q_CARTIER_ROOT_PRIMARY_READING_02.json','d50c015483ada4d6b4d4e53fab54aff19797e5c9500a4eb27a496390cfc07bc0')]:
 raw=bind(R/name,h)
 if name.endswith('.json'):walk(json.loads(raw))
walk(load(R/'STACKS_05W1_DIAGRAM_PUBLIC_CORRECTION_01.seal.json','dbb2e7197ea02dd3d4745924efc8ac59ef8a568771cb7806230c0e8478f3bd62'))
replay=load(R/'PICARD_NON_Q_CARTIER_FIRST_ROOT_REPLAY_01.json','780eb07918c1d73301d8718df09dd1a82d0e927ade3695771c2f789a70cbe0cd');walk(replay)
assert replay['status']=='PASS' and replay['all_117_assertions_passed']
for row in replay['outputs']:
 a=load(row['original']['path']);b=load(row['output']['path'])
 for o in [a,b]:
  for key in ['started_utc','finished_utc']:o.pop(key)
 assert a==b and a['passed']==row['checks']
before=bind(P/'INITIAL.md');after=bind(P/'FINAL.md');delta=bind(P/'INITIAL_TO_FINAL.diff')
generated=subprocess.run(['diff','-u','--label','INITIAL.md','--label','FINAL.md',str(P/'INITIAL.md'),str(P/'FINAL.md')],capture_output=True,check=False)
assert generated.returncode==1 and generated.stdout==delta
old=lines(before.decode());patch=lines(delta.decode());rebuilt=[];cursor=0;i=2;hunks=added=removed=0
while i<len(patch):
 m=re.match(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',patch[i]);assert m
 start=int(m[1])-1;rebuilt.extend(old[cursor:start]);cursor=start
 assert len(rebuilt)==int(m[3])-1
 nold=nnew=0;hunks+=1;i+=1
 while i<len(patch) and not patch[i].startswith('@@ '):
  line=patch[i];assert line[0] in ' +-'
  if line[0] in ' -':assert old[cursor]==line[1:];cursor+=1;nold+=1
  if line[0] in ' +':rebuilt.append(line[1:]);nnew+=1
  added+=line[0]=='+';removed+=line[0]=='-';i+=1
 assert nold==int(m[2] or 1) and nnew==int(m[4] or 1)
rebuilt.extend(old[cursor:]);assert ''.join(rebuilt).encode()==after
changes={'hunks':hunks,'added':added,'removed':removed,'GNU_regeneration_byte_identical':True,'independent_hunk_parser_byte_identical':True,'first_attempt':'Python difflib selected different matching blocks from the author GNU diff; it stopped before writing. Original GNU algorithm now reproduces exact diff, and separate hunk parser reconstructs FINAL. No frozen file changed.'}
assert (changes['hunks'],changes['added'],changes['removed'])==(15,156,16)
for name in ['FINAL.md','SOURCE_AUDIT.md','EXPOSURE_AND_CHANGES.md']:
 t=bind(P/name).decode();assert '$' not in t and not any(ord(c)<32 and c not in '\n\t' for c in t)
 stack=[]
 for m in re.finditer(r'(?<!\\)\\([()\[\]])',t):
  c=m[1]
  if c in '([':assert not stack;stack.append(c)
  else:assert stack and stack.pop()==('(' if c==')' else '[')
 assert not stack
for name in ['verify_picard_non_q_cartier_root_controls_01.py','replay_picard_non_q_cartier_first_root_01.py']:bind(B/'code'/name)
bind(Path(__file__));bind(helper)
for row in list(bindings.values()):bind(row['path'],row['sha256'],row['bytes'])
j={'started_at_utc':started,'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS of first FINAL; first POST and separate second proof pending','central_admission':False,'strict_movement_added':0,'distinct_binding_count':len(bindings),'bindings':sorted(bindings.values(),key=lambda x:x['path']),'archives':archives,'actual_initial_final_diff':changes,'all_117_assertions_replayed':True,'root_preproof_and_46_prior_controls_bound':True,'root_read_scope':'Entire INITIAL previously read; entire FINAL, both mathematical programs, source audit, exposure/change report and final verifier read now. All15 actual diff hunks and all added/removed lines read; complete diff regenerated and reapplied. Large certificates parsed, not visually prose-read. Root primary reading02 specifies all fresh source passages, with residual imports qualified. POST05 not opened while unfinished; second06 proof not opened.','main_audit':'Node degree proves local class nontorsion; cubes give exact vertical Cartier groups. Product normality checked separately by complete intersections and codimension. The étale Picard product lemma is functorial on arbitrary bases. Universal Cech contraction supplies actual formal étaleness. Varying elliptic surface has exact global Picard image; Gaussian lattice argument proves full integral NS basis. Explicit special point lifting supplies actual Picard quotient Z[i].','source_correction':'Stacks05W1 printed diagram corrected by public Yujie Zhang comment11750; lemma unchanged and no new movement. First author is treating this in separate POST without rewriting FINAL.','limits':'No universal normal-nonfactorial classification claimed. Vertical diagonal kernel alone is not sufficient. Separate second reconstruction still required before central admission. No human expert referee or Lean certificate.'}
p=R/'PICARD_NON_Q_CARTIER_FIRST_PACKET_ROOT_VERIFICATION_01.json';assert not p.exists();p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n');p.chmod(0o444)
print(json.dumps({'status':j['status'],'bindings':len(bindings),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'diff':changes}))
