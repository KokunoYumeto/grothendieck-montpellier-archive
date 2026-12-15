#!/usr/bin/env python3
"""Bind the first Picard POST after actual prose, source-code and replay audit."""
from pathlib import Path
from datetime import datetime, timezone
import ast, hashlib, json, re, subprocess, zipfile

B=Path(__file__).resolve().parents[1];R=B/'records'
F=R/'independent/PICARD_NON_Q_CARTIER_RESEARCH_05';P=F/'POST_COMPARISON_01'
bindings={};started=datetime.now(timezone.utc).isoformat()
helper=B/'code/verify_gct_border_first_packet_root_01.py'
nodes=[n for n in ast.parse(helper.read_text()).body if isinstance(n,ast.FunctionDef) and n.name in {'bind','load','walk','lines'}]
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(helper),'exec'),globals())
prior=load(R/'PICARD_NON_Q_CARTIER_FIRST_PACKET_ROOT_VERIFICATION_01.json','c344198a50f9e30decee57e6044c5f7ee8373fe0be47181eefc331ac63072650')
walk(prior);assert prior['distinct_binding_count']==279
meta=load(R/'PICARD_NON_Q_CARTIER_FIRST_POST_ROOT_FREEZE_CHECK_01.json','0e8cb7b62838087d6d6c95634730ca9a54bb613c4ab1d3a4a6456cf2e555fa7c');walk(meta)
receipt=load(P/'POST_FREEZE_RECEIPT.json','fd18e4130e67ae4e1a9bcd96471c562cd1299ebfe0ed32099af3ba9a1a166ada')
manifest=load(P/'POST_MANIFEST.json',receipt['manifest_sha256'])
for row in manifest['payloads']:
    p=P/row['path'];bind(p,row['sha256'],row['bytes']);assert not p.stat().st_mode&0o222
archive=Path(receipt['archive_path']);bind(archive,receipt['archive_sha256'],receipt['archive_bytes'])
with zipfile.ZipFile(archive) as z:
    expected={receipt['archive_prefix']+x['path'] for x in manifest['payloads']}|{receipt['archive_prefix']+'POST_MANIFEST.json'}
    assert set(z.namelist())==expected and len(expected)==17
    for name in z.namelist():assert z.read(name)==bind(P/Path(name).name)
v=load(P/'POST_VERIFICATION.json',receipt['verification_sha256']);walk(v)
assert v['status']=='PASS' and v['total_exact_assertions_replayed']==198 and v['hash_link_count']==56
source=load(P/'SOURCE_LINKS.json',receipt['source_links_sha256'])
for row in source['authorized_root_files']:
    bind(row['original_path'],row['sha256']);bind(row['raw_snapshot'],row['sha256'])
for key in ['all_post_raw_artifacts','own_prior_frozen_links']:
    for row in source[key]:bind(row['path'],row['sha256'])
opening=load(P/'AUTHORIZED_OPENING_RECEIPT.json',receipt['opening_receipt_sha256'])
assert opening['first_opening_utc']>'2026-12-10T17:28:57.775313+00:00'
before=bind(F/'FINAL.md');after=bind(P/'FINAL_AFTER_POST.md');delta=bind(P/'FINAL_TO_POST.diff')
generated=subprocess.run(['diff','-u','--label','FINAL.md','--label','FINAL_AFTER_POST.md',str(F/'FINAL.md'),str(P/'FINAL_AFTER_POST.md')],capture_output=True)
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
assert (hunks,added,removed)==(4,16,5)
for name in ['POST.md','POST_EXPOSURE.md','POST_SOURCE_AUDIT.md','FINAL_AFTER_POST.md']:
    t=bind(P/name).decode();assert '$' not in t
    stack=[]
    for m in re.finditer(r'(?<!\\)\\([()\[\]])',t):
        c=m[1]
        if c in '([':assert not stack;stack.append(c)
        else:assert stack and stack.pop()==('(' if c==')' else '[')
    assert not stack
root_replay={
    'command':'python SERIES_BOOK_I/TOME_I_B/records/independent/PICARD_NON_Q_CARTIER_RESEARCH_05/POST_COMPARISON_01/verify_post.py',
    'tool_session':48957,'exit_code':0,'finished_utc':'2026-12-10T17:48:34.744657+00:00',
    'status':'PASS','total_exact_assertions_replayed':198,'hash_link_count':56,
    'scope':'Actual root invocation after full code reading; 117 prior mathematical assertions, 46 own root assertions and 35 exposed comparisons. Author validator recreates isolated outputs and compares every nonclock field. No extra root rerun represented.',
}
bind(Path(__file__));bind(helper)
for row in list(bindings.values()):bind(row['path'],row['sha256'],row['bytes'])
j={
    'started_at_utc':started,'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
    'status':'PASS of first FINAL and POST; separate second proof pending',
    'central_admission':False,'strict_movement_added':0,
    'distinct_binding_count':len(bindings),'bindings':sorted(bindings.values(),key=lambda x:x['path']),
    'root_readonly_replay':root_replay,
    'actual_final_post_diff':{'hunks':hunks,'added':added,'removed':removed,'GNU_regeneration_byte_identical':True,'independent_hunk_parser_byte_identical':True},
    'POST_archive_members_byte_identical':17,
    'root_read_scope':'Full POST, source audit, exposure report, post_controls.py, verify_post.py and annotate_final.py read. All four real diff hunks and every changed line read. The original FINAL had already been read in full. Source-link records are parsed and bound; large raw source files are not claimed to have been reread as prose.',
    'mathematical_comparison':'Uniform product on arbitrary bases agrees; sections provide actual line bundles. Formal-trait chart scope is made precise. Exceptional signs, Euler polynomials, elliptic normalizations and visible intersection block agree. Powers, negative family and integral quotient are not retroactively credited to the root pre-proof.',
    'public_source_correction':'The Stacks05W1 repair is Yujie Zhang comment11750, already read by root; the first author missed it before FINAL and corrects the audit in a separate annotated copy. No theorem changed and no new mathematical movement is counted.',
    'limits':'Second reconstruction06 remains isolated and is not opened here. No general classification of normal nonfactorial models, no expert human referee and no Lean certificate claimed.',
}
out=R/'PICARD_NON_Q_CARTIER_FIRST_POST_ROOT_VERIFICATION_01.json';assert not out.exists()
out.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'status':j['status'],'bindings':len(bindings),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'diff':j['actual_final_post_diff']}))
