#!/usr/bin/env python3
"""Bind the completed tail proof, full comparisons and root read-only replay."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import difflib,json,re,subprocess
B=Path(__file__).resolve().parents[1];R=B/'records';W=B.parents[1]
P=R/'independent/GCT_TAIL_DETECTION_SECOND_REVIEW_16_POST_01'
OUT=R/'GCT_TAIL_ROOT_FINAL_VERIFICATION_11.json'
assert not OUT.exists()
start=datetime.now(timezone.utc).isoformat();bindings={}
def bind(path,expected=None,size=None):
    p=Path(path).resolve();data=p.read_bytes();h=sha256(data).hexdigest()
    if expected is not None:assert h==expected,(p,h,expected)
    if size is not None:assert len(data)==size,p
    bindings[str(p)]={'path':str(p),'bytes':len(data),'sha256':h}
    return data
def traverse(x,base):
    if isinstance(x,dict):
        if isinstance(x.get('path'),str) and 'sha256' in x:
            p=Path(x['path']);p=p if p.is_absolute() else base/p
            bind(p,x['sha256'],x.get('bytes'))
        for key,value in x.items():
            if isinstance(key,str) and key.startswith('/') and isinstance(value,dict) and 'sha256' in value:
                bind(key,value['sha256'],value.get('bytes'))
            traverse(value,base)
    elif isinstance(x,list):
        for value in x:traverse(value,base)

prior={
 'GCT_PADDED_ROOT_FINAL_VERIFICATION_10.json':'a2a5cb1cf9db5d73cc708ebcfb41072fffb5c0953d1cf201fe4a0c67a5748144',
 'GCT_TAIL_FIRST_PACKET_ROOT_VERIFICATION_01.json':'e707db73524f9e4a5d889643a8f0cafb04d6bac1520308954b384699c4181190',
 'GCT16_FINAL_PACKET_ROOT_VERIFICATION_01.json':'7d3b127a4389191725d8a88df82f642b0239633b2d6ae48df005c4e877926e5f'}
for name,h in prior.items():
    data=json.loads(bind(R/name,h));assert data['status'].startswith('PASS')
    traverse(data.get('bindings',[]),R)
for path in sorted(P.iterdir()):
    assert path.is_file() and path.stat().st_mode&0o222==0
    bind(path)
seal=json.loads(bind(P/'POST_FREEZE.json','6c705fa3f1c3aefed8d7ae347f863cb74ce5510f9205ac5ad14862ab1e65af54'))
manifest=bind(P/'SHA256SUMS','bebba7916ba0c5d3a090a3b9b1a4900b3c95c23e0fcaa992b5f6980d8eb04ee6')
for line in manifest.decode().splitlines():
    h,name=line.split('  ',1);assert Path(name).name==name;bind(P/name,h)
for name in ['SOURCE_HASHES.json','OPENING_RECEIPT.json','ADDITIONAL_AUTHORIZED_BINDINGS.json']:
    traverse(json.loads((P/name).read_text()),P)
process=subprocess.run(['python',str(P/'VERIFY_POST.py')],capture_output=True,check=True)
seal_check=json.loads(process.stdout);assert seal_check['all_checks_passed'] and seal_check['frozen']
execution=json.loads(bind(W/'work/root_gct16_post_01/POST_REPLAY_RECEIPT.json'))
assert execution['returncode']==0 and execution['byte_identical_to_frozen']
assert bind(W/'work/root_gct16_post_01/POST_REPLAY_STDOUT.json',execution['stdout_sha256'])==(P/'POST_RESULTS.json').read_bytes()
assert execution['program_sha256']==sha256((P/'POST_COMPARE.py').read_bytes()).hexdigest()
post=json.loads((P/'POST_RESULTS.json').read_text())
assert post['all_comparisons_passed'] and post['old_input_bindings_preserved']==61

# Independently regenerate and apply the cross-reader difference, with hunk counts.
first=R/'independent/GCT_PADDED_MULTI_SECANT_REVIEW_14/TAIL_DETECTION_01/FINAL.md'
second=R/'independent/GCT_TAIL_DETECTION_SECOND_REVIEW_16/FINAL.md'
old=first.read_text().splitlines(True);new=second.read_text().splitlines(True)
diff=(P/'FIRST_FINAL_TO_SECOND_FINAL.diff').read_text()
assert diff==''.join(difflib.unified_diff(old,new,fromfile='FIRST_FINAL.md',tofile='SECOND_FINAL.md'))
dl=diff.splitlines(True);i=2;position=0;out=[];hunks=0
while i<len(dl):
    match=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',dl[i]);assert match
    a,b,c,d=[int(x) if x is not None else 1 for x in match.groups()]
    begin=a-1 if b else a;assert begin>=position;out.extend(old[position:begin]);position=begin;i+=1
    seen_old=seen_new=0
    while i<len(dl) and not dl[i].startswith('@@ '):
        sign=dl[i][0];text=dl[i][1:];assert sign in ' +-'
        if sign in ' -':assert old[position]==text;position+=1;seen_old+=1
        if sign in ' +':out.append(text);seen_new+=1
        i+=1
    assert (seen_old,seen_new)==(b,d);hunks+=1
out.extend(old[position:]);assert ''.join(out)==''.join(new)

extra=['GCT_ROOT_GATE_COMPARISON_11.md','GCT_TAIL_ROOT_PRECOMPARISON_01.md',
       'GCT_TAIL_CANDIDATE_ROOT_CONTROLS_01.json','GCT_TAIL_ODD_PROJECTION_ROOT_01.json',
       'GCT16_FOUR_ROW_ROOT_CONTROLS_01.json','KADISH_LANDSBERG_TH1_3_SUFFICIENCY_CORRECTION_01.md',
       'KADISH_LANDSBERG_TH1_3_SUFFICIENCY_CORRECTION_01.md.seal.json',
       'KADISH_LANDSBERG_TH1_3_SUFFICIENCY_ROOT_CONTROL_01.json',
       'GCT_GATE_DECISION_RECEIPT_10.json','PICARD_CURVES_GATE_DECISION_RECEIPT_01.json',
       'PICARD_HIGHER_GATE_DECISION_RECEIPT_01.json']
for name in extra:bind(R/name)
content=(R/'GCT_ROOT_GATE_COMPARISON_11.md').read_text()
assert content.count(r'\(')==content.count(r'\)') and content.count(r'\[')==content.count(r'\]') and '$' not in content
assert not any(ord(c)<32 and c not in '\n\t\r' for c in content)
w=json.loads((R/'GCT_TAIL_CANDIDATE_ROOT_CONTROLS_01.json').read_text())
assert all(w['checks'].values()) and w['ambient_multiplicity']==17948594672198410475317
assert len(post['witness']['all_1344_contributions'])==1344 and all(x['all_equal'] for x in post['witness']['all_1344_contributions'])
assert min(w['values']['H5_table'].values())==787 and min(w['values']['H_tail_table'].values())==487
for e in list(bindings.values()):bind(e['path'],e['sha256'],e['bytes'])
record={'started_at_utc':start,'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root','effort':'not exposed; not inferred',
 'status':'PASS','gate_ready_for_root_decision':True,'central_admission':False,
 'distinct_binding_count':len(bindings),'bindings':list(bindings.values()),
 'root_reading':'Both complete mathematical FINAL texts, INITIAL-to-FINAL changes, programs and exposure/source audits were read in prior bound receipts. Root now read the complete second POST report, DIFFERENCES, EXPOSURE_POST, SOURCES, POST_COMPARE and VERIFY_POST. The new cross-reader diff is regenerated and independently applied between two complete texts already read; no new prose reading is claimed from a hash.',
 'post_full_replay':execution,'post_seal_checks':seal_check,
 'cross_reader_diff':{'hunks':hunks,'regenerated_exactly':True,'independent_hunk_counting_parser_applied_exactly':True},
 'previous_root_audits':prior,
 'witness':w['witness'],'all_previous_checks_pass':True,'ambient_multiplicity':w['ambient_multiplicity'],
 'H5':787,'H_tail':487,'new_candidate_border_excluded':True,
 'KL_qualification':'The unrestricted second clause of the inspected Theorem1.3 is false and excluded; neither the new proof nor inherited determinant filters use it. First clause and Theorem1.7 not refuted.',
 'uniform_proof_not_inferred_from_finite_tests':True,'permanent_multiplicity':'unknown',
 'human_expert_review':False,'lean_certificate':False,
 'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
with OUT.open('x') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
OUT.chmod(0o444)
print(json.dumps({'path':str(OUT),'status':'PASS','sha256':sha256(OUT.read_bytes()).hexdigest(),'bindings':len(bindings),'seal_checks':seal_check['check_count'],'cross_diff_hunks':hunks}))
