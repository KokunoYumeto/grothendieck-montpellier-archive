#!/usr/bin/env python3
"""Bind the complete odd-border proofs, actual POST replay, and final root text."""
from pathlib import Path
from datetime import datetime,timezone
import ast,difflib,hashlib,json,re,subprocess,zipfile
B=Path(__file__).resolve().parents[1];R=B/'records'
P=R/'independent/GCT_ODD_BORDER_SECOND_REVIEW_19/POST_COMPARISON_CONTINUATION_02'
F=R/'derived/GCT_ODD_BORDER_ROOT_FINAL_13'
O=R/'GCT_ODD_BORDER_ROOT_FINAL_VERIFICATION_13.json';assert not O.exists()
bindings={};aliases=[];started=datetime.now(timezone.utc).isoformat()
helper=B/'code/verify_gct_border_first_packet_root_01.py'
functions=[n for n in ast.parse(helper.read_text()).body if isinstance(n,ast.FunctionDef) and n.name in {'bind','load','lines','check_diff'}]
exec(compile(ast.Module(body=functions,type_ignores=[]),str(helper),'exec'),globals())
old_draft=(R/'drafts/GCT_ODD_BORDER_ROOT_PROOF_13_DRAFT.md').resolve()
old_digest='cd3bb0fda5ee13bb1cb17a8f4755a6071a942187b5b6ed2bfdf8bb3c1eb5ccc6'
def walk(value):
    if isinstance(value,dict):
        if {'path','bytes','sha256'}<=value.keys():
            p=Path(value['path']).resolve()
            if p==old_draft and value['sha256']==old_digest:
                replacement=P/'ROOT_DRAFT_ACTUALLY_READ.md'
                bind(replacement,old_digest,value['bytes'])
                entry={'original_mutable_path':str(p),'expected_old_sha256':old_digest,'exact_preserved_reading':str(replacement)}
                if entry not in aliases:aliases.append(entry)
            else:bind(p,value['sha256'],value['bytes'])
        for v in value.values():walk(v)
    elif isinstance(value,list):
        for v in value:walk(v)

prior=load(R/'GCT_ODD_BORDER_SECOND_FINAL_ROOT_VERIFICATION_01.json','912f4c088d9d2de18228dc93c7760e1a174f4acdd28b704b3b246287d2aae2fe')
assert prior['distinct_verified_artifacts']==756 and prior['actual_root_material_checks']==216
walk(prior)
first=load(R/'GCT_ODD_BORDER_FIRST_PACKET_ROOT_VERIFICATION_01.json','4f82e06f5a23b5903c2e1136211f482f0e46012951a5360b59961fe1f339f1cd')
assert first['distinct_binding_count']==657;walk(first)
seal=load(P/'POST_FREEZE_RECEIPT.json','7bd4aa87d0e99ee6d1fa08cbe315973340c3f1b502bd1207998f8b0860226656');walk(seal)
manifest=load(P/'POST_MANIFEST.json','553693c309dc5dba6a59e17807ca6b7236d5d1e782b2a7380d0c34fb88332f10')
assert len(manifest['payloads'])==71
names=[]
for item in manifest['payloads']:
    p=P/item['path'];assert p.is_relative_to(P) and not p.stat().st_mode&0o222
    bind(p,item['sha256'],item['bytes']);names.append(item['path'])
names.append('POST_MANIFEST.json')
with zipfile.ZipFile(seal['archive']['path']) as z:
    assert z.testzip() is None
    assert sorted(z.namelist())==sorted(P.name+'/'+n for n in names)
    for name in names:assert z.read(P.name+'/'+name)==bind(P/name)
for name in ['POST_FREEZE_RECEIPT.json','POST_MANIFEST.json']:assert not (P/name).stat().st_mode&0o222
assert seal['post_comparison_checks']==1951 and seal['material_validation_checks']==455
for name in ['OPENING_EXPOSURE.json','PRIMARY_PREOPENING_RECEIPT.json','PRIMARY_READING_RECEIPT.json',
             'ROOT_DRAFT_READING_RECEIPT.json','MATERIAL_CAPTURE_RECEIPT.json']:
    walk(load(P/name))
validation=load(P/'POST_VALIDATION.json','73d8a6cfd3070d6e1c4309af242c4745b9ab6106089e856f7a20382681ed2953')
assert validation['passed']==455 and validation['failed']==0 and all(x['passed'] for x in validation['checks'])
assert validation['distinct_binding_count']==302 and validation['raw_computational_files_captured']==56
walk(validation)
for incident in sorted((P/'incidents').glob('*/INCIDENT.json')):walk(load(incident))

rootmeta=load(R/'GCT_ODD_BORDER_SECOND_POST_ROOT_FREEZE_CHECK_01.json','576ce848301ac59801a918c3e28c0c2eb764cb99d832cda03f13d780ed02f358');walk(rootmeta)
replay=load(R/'GCT_ODD_BORDER_SECOND_POST_ROOT_REPLAY_01.json','37d862f4cd1be1a75dda2abe6b69145d48fd3231c698e2e9bd9fb86d3644740d');walk(replay)
assert replay['status']=='PASS actual complete POST19 root replay'
assert replay['checks']==1951 and replay['original_named_math_controls']==304
assert replay['all_mathematical_fields_and_checks_identical']
assert replay['raw_python_container_differences_resolved_by_exact_JSON_roundtrip']==['all56_series','all1344_Weyl_terms','explicit_counterlines']
baseline=load(P/'POST_EXACT_COMPARISON_OUTPUT.json','ac2e27eebdd52236eb8d324825f481c5c557ee89f864d1af922c1d805cf6cb16');walk(baseline)
actual=load(replay['actual_output']['path'],'5eb1e84eb3837c54ddd72b2f1b5553ee91daeabef0f21e94d2011d6ca25c5580');walk(actual)
volatile={'started_at_utc','finished_at_utc','replay_directory','replays','bindings'}
assert {k:v for k,v in baseline.items() if k not in volatile}=={k:v for k,v in actual.items() if k not in volatile}
assert len(actual['whole_HW_comparisons'])==7 and actual['all_matrix_entries']==208814 and actual['all_nonzero_matrix_entries']==4059
assert len(actual['all56_series'])==56 and len(actual['all1344_Weyl_terms'])==1344
assert actual['ambient_multiplicity']==18579710288860733649565
assert [x['multiple_of_second_integral_kernel'] for x in actual['explicit_counterlines']]==['-52','-1']
for p in sorted((R/'replays/GCT_ODD_BORDER_SECOND_POST_ROOT_02').rglob('*')):
    if p.is_file():assert not p.stat().st_mode&0o222;bind(p)
attempt=load(R/'replays/GCT_ODD_BORDER_SECOND_POST_ROOT_ATTEMPT_01/INCIDENT.json');walk(attempt)
for p in sorted((R/'replays/GCT_ODD_BORDER_SECOND_POST_ROOT_ATTEMPT_01').iterdir()):
    if p.is_file():bind(p)

final_seal=load(F/'FINAL_SEAL.json','ca81e283d34320a28c58217e9be634437cf30bac505ab2966f6ba6fb0218a29a');walk(final_seal)
def apply_actual_diff(oldpath,newpath,diffpath):
    old=lines(bind(oldpath).decode());new=bind(newpath).decode();patch=lines(bind(diffpath).decode())
    assert patch[0]=='--- WORKING_DRAFT.md\n' and patch[1]=='+++ GCT_ROOT_GATE_COMPARISON_13.md\n'
    i=2;cursor=0;out=[];hunks=added=removed=0
    while i<len(patch):
        m=re.match(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',patch[i]);assert m
        start=int(m.group(1))-1;out.extend(old[cursor:start]);cursor=start
        assert len(out)==int(m.group(3))-1
        oldcount=newcount=0;hunks+=1;i+=1
        while i<len(patch) and not patch[i].startswith('@@ '):
            row=patch[i];assert row[0] in ' +-'
            if row[0] in ' -':assert old[cursor]==row[1:];cursor+=1;oldcount+=1
            if row[0] in ' +':out.append(row[1:]);newcount+=1
            added+=row[0]=='+';removed+=row[0]=='-';i+=1
        assert oldcount==int(m.group(2) or 1) and newcount==int(m.group(4) or 1)
    out.extend(old[cursor:]);assert ''.join(out)==new
    return {'hunks':hunks,'added':added,'removed':removed,'independent_patch_application_exact':True}
diff=apply_actual_diff(F/'WORKING_DRAFT.md',R/'GCT_ROOT_GATE_COMPARISON_13.md',F/'DRAFT_TO_FINAL.diff')
walk(load(R/'replays/GCT_ODD_BORDER_FINAL_BINDER_ATTEMPT_01/INCIDENT.json'))
gnu=subprocess.run(['diff','-u','--label','WORKING_DRAFT.md','--label','GCT_ROOT_GATE_COMPARISON_13.md',str(F/'WORKING_DRAFT.md'),str(R/'GCT_ROOT_GATE_COMPARISON_13.md')],capture_output=True)
assert gnu.returncode==1 and gnu.stdout==bind(F/'DRAFT_TO_FINAL.diff') and not gnu.stderr
text=bind(R/'GCT_ROOT_GATE_COMPARISON_13.md','6734cb14c43a84a75e508ad20e8c0b45c43490ac59c402978a0981e8a7ffd3f6').decode()
draft=bind(F/'WORKING_DRAFT.md').decode()
assert text[text.index('## 2.'):text.index('## 11.')]==draft[draft.index('## 2.'):draft.index('## 11.')]
assert '$' not in text and not any(ord(c)<32 and c not in '\n\t' for c in text)
stack=[];delimiters={'inline':0,'display':0}
for m in re.finditer(r'(?<!\\)\\([()\[\]])',text):
    c=m[1]
    if c in '([':assert not stack;stack.append(c);delimiters['inline' if c=='(' else 'display']+=1
    else:assert stack and stack.pop()==('(' if c==')' else '[')
assert not stack
outside=re.sub(r'\\\[.*?\\\]|\\\(.*?\\\)','',text,flags=re.S)
assert not re.search('[α-ωΑ-Ω≤≥≠∈∉⊂⊆∪∩∑∏∞]',outside)
for p in sorted(R.glob('*_GATE_DECISION_RECEIPT_*.json')):bind(p)
assert len(list(R.glob('*_GATE_DECISION_RECEIPT_*.json')))==16
for p in [Path(__file__),helper,B/'code/verify_gct_new_continuation_gels_root_01.py',B/'code/replay_gct_odd_border_second_post_root_01.py']:bind(p)
for item in list(bindings.values()):bind(item['path'],item['sha256'],item['bytes'])
record={'started_at_utc':started,'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
 'status':'PASS','gate_ready_for_root_decision':True,'central_admission':False,'strict_movement_added':0,
 'distinct_binding_count':len(bindings),'bindings':sorted(bindings.values(),key=lambda x:x['path']),
 'preserved_mutable_draft_aliases':aliases,'actual_root_final_diff':diff,'GNU_diff_exact':True,
 'root_reading':'First18 and its POST previously fully read; independent FINAL19 and all changes, sources and nine programs previously fully read; continuation POST report read in two complete ranges, both full Python programs, exposure/source scope receipts and incident explanations read. All new root proof sections and actual draft-final diff read. Large numerical JSON compared programmatically, not prose-read.',
 'qualified_independence':'Independent author19 INITIAL/FINAL preceded first18/new root proof access, with GCT15/Picard memory and cubic-kernel seal phrase declared. Targeted continuation POST author is distinct and exposed, with summaries of contemporary dossiers inherited but no file access. No new independence credit assigned.',
 'completed_replay':{'POST_comparison_checks':1951,'original_named_math_checks':304,'HW_spaces':7,'matrix_entries':208814,'nonzero_entries':4059,'series':56,'Weyl_terms':1344,'source_files_captured_by_POST':56},
 'source_limits':'Human imports retain exact read scopes, including Milne correction and Etingof edition; original human seed computation not rerun. No human expert review or Lean certificate.',
 'wrapper_incidents':'FINAL root wrapper count215/216 distinction and POST Python tuple/list comparison resolved explicitly without mathematical source changes; all failed wrapper sources and available outputs preserved.',
 'witness':{'m':150,'n':484,'d':11,'lambda':[4997,264,53,10],'mu':[1323,264,53,10]},
 'H5':790,'H_tail':487,'H_border':487,'H_odd':484,'ambient_multiplicity':18579710288860733649565,'permanent_multiplicity':'unknown',
 'uniform_scope':r'\(s\ge2,n\ge s,K=2s+3,\lambda_4>0\): injection on the complete highest-weight space. Combined old and new detections give the stated padded-secant determinant threshold.',
 'all_twelve_previous_filters_preserved':True,'one_strict_gate_if_admitted':True,'latex_delimiters':delimiters}
O.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
print(json.dumps({'status':'PASS','bindings':len(bindings),'sha256':hashlib.sha256(O.read_bytes()).hexdigest(),'diff':diff,'comparison_sha256':hashlib.sha256((R/'GCT_ROOT_GATE_COMPARISON_13.md').read_bytes()).hexdigest()},indent=2))
