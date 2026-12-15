#!/usr/bin/env python3
"""Check fresh GCT15 frozen texts, exact diff, manifests, archives and source receipts."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import difflib
import json
import re
import zipfile

B=Path(__file__).resolve().parents[1];R=B/'records'
F=R/'independent/GCT_PADDED_MULTI_SECANT_SECOND_REVIEW_15'
bindings={}
def bind(p):
    p=Path(p);data=p.read_bytes()
    x={'path':str(p),'bytes':len(data),'sha256':sha256(data).hexdigest()}
    if str(p) in bindings:assert bindings[str(p)]==x
    bindings[str(p)]=x
    return x
def check(p,x):
    a=bind(p);assert a['sha256']==x['sha256'],str(p)
    if 'bytes' in x:assert a['bytes']==x['bytes']
    return a
def load(p):bind(p);return json.loads(p.read_text())

final_receipt=load(F/'FINAL_FREEZE_RECEIPT.json')
assert final_receipt['frozen_utc']=='2026-12-10T15:33:53.466650+00:00'
assert final_receipt['final_sha256']=='1788c6110dc265774ab79f89b914a99164d170386120bdb5c33b0eba6bc71a5f'
assert final_receipt['diff_sha256']=='e768056ad9e43444258a7804493546565abdc33b3ef7295eb5e0ef17caccd76e'
assert final_receipt['manifest_sha256']=='2e74491c839d8e46ffa414332deb2c26ba9b1f809214490e8d5b0ad617602360'
assert final_receipt['archive_sha256']=='df3a3a0beef493fb6181df6a48c6eabc645403d941089b1a6290b3ef469102b9'
for name,key in [('FINAL.md','final_sha256'),('INITIAL_TO_FINAL.diff','diff_sha256'),
                 ('FINAL_MANIFEST.json','manifest_sha256'),('FINAL_FROZEN.zip','archive_sha256')]:
    assert bind(F/name)['sha256']==final_receipt[key]
assert bind(F/'FINAL_FROZEN.zip')['bytes']==final_receipt['archive_bytes']
archive_checks=[]
for stage in ['INITIAL','FINAL']:
    manifest=load(F/(stage+'_MANIFEST.json'))
    for x in manifest['files']:check(F/x['path'],x)
    archive=F/(stage+'_FROZEN.zip');bind(archive)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert len(z.namelist())==len(set(z.namelist()))
        members=[]
        for name in z.namelist():
            assert not Path(name).is_absolute() and '..' not in Path(name).parts
            assert z.read(name)==(F/name).read_bytes(),name
            members.append(name)
        assert set(members)=={x['path'] for x in manifest['files']}|{stage+'_MANIFEST.json'}
        assert not any(n.endswith(('.pdf','.png','.jpg','.jpeg')) for n in members)
    archive_checks.append({'stage':stage,'payloads':len(manifest['files']),
                           'members':len(members),'crc_and_every_member_byte_equal':True,
                           'raw_human_scans_absent':True})
assert archive_checks[0]['payloads']==8 and archive_checks[1]['payloads']==23

old=(F/'INITIAL.md').read_text().splitlines(keepends=True)
new=(F/'FINAL.md').read_text().splitlines(keepends=True)
diff=(F/'INITIAL_TO_FINAL.diff').read_text()
assert diff==''.join(difflib.unified_diff(old,new,fromfile='INITIAL.md',tofile='FINAL.md'))
lines=diff.splitlines(keepends=True);i=2;cursor=0;rebuilt=[];hunks=adds=dels=0
while i<len(lines):
    m=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',lines[i]);assert m
    start,count,nstart,ncount=int(m[1])-1,int(m[2] or 1),int(m[3])-1,int(m[4] or 1)
    assert start>=cursor;rebuilt+=old[cursor:start];cursor=start;assert len(rebuilt)==nstart
    i+=1;hunks+=1;oc=nc=0
    while i<len(lines) and not lines[i].startswith('@@ '):
        mark,body=lines[i][0],lines[i][1:];assert mark in ' +-'
        if mark in ' -':assert old[cursor]==body;cursor+=1;oc+=1
        if mark in ' +':rebuilt.append(body);nc+=1
        adds+=mark=='+';dels+=mark=='-';i+=1
    assert (oc,nc)==(count,ncount)
rebuilt+=old[cursor:]
assert ''.join(rebuilt).encode()==(F/'FINAL.md').read_bytes()

source_receipt=load(F/'SOURCE_RECEIPTS.json');raw=Path(source_receipt['raw_root'])
for x in source_receipt['raw_inventory']:check(raw/x['relative_path'],x)
for x in source_receipt['human_sources']:
    if x.get('success') is True:check(Path(x['raw_absolute_path']),x)
    elif x.get('source_absolute_path'):check(Path(x['source_absolute_path']),x)
for name in ['GCT15_PROGRAMS_ROOT_VERIFICATION_01.json','GCT15_INITIAL_ROOT_CONTROLS_01.json']:
    d=load(R/name)
    for x in d.get('bindings',[]):check(Path(x['path']),x)

primary={
    'read_at_recording_utc':datetime.now(timezone.utc).isoformat(),
    'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root',
    'new_direct_readings':[
      {'work':'Brambilla–Ottaviani, On the Alexander–Hirschowitz Theorem',
       'url':'https://arxiv.org/pdf/math/0701409','web_reference':'turn483698806view0',
       'locator':'Theorems 1.1–1.2 and the explicit Waring consequence, pp.1–2',
       'read_scope':'Both statements, complete exceptional list and explicit generic Waring consequence; whole 29-page proof not read.',
       'used_scope':r'\(\dim U=4\), \(q\ge6\), generic rank \(\lceil\binom{q+3}{3}/4\rceil\); no exception in this range.',
       'capture':bind(B.parents[1]/'work/root_primary_reads_20261210_14/gct15_brambilla_primary_01.json')},
      {'work':'Milne, Algebraic Groups (2017), attached human text',
       'locator':'Proposition 22.41 and Theorem 22.42, pp.477–478',
       'read_scope':'Full proposition proof and full theorem statement/proof in the attached original text.',
       'source':bind(B.parents[1]/'inputs/TOME_I_B/library/D11_Milne2017/D11_Milne2017.txt')},
      {'work':'Etingof et al., Introduction to Representation Theory',
       'locator':'Lemma 4.56; Theorem 4.57; Proposition 4.58; Corollary 4.59; sections 4.20–4.21; Theorem 4.66(i), pp.65–67',
       'read_scope':'Statements and the displayed proofs read; Theorem 4.66(ii) only its statement and opening, not used.',
       'extraction':bind(raw/'human/Etingof_2011_read_pages.txt')}
    ],
    'older_readings_retained':'Root already read the decisive Brion, Iarrobino, Cheung–Ikenmeyer–Mkrtchyan, Ikenmeyer and secant primary passages at their recorded scopes. This record does not claim to reopen every recursive historical source.',
    'iarrobino_fresh_reader_limit':'Fresh reader failed direct access and used the explicit Alexander–Hirschowitz consequence in Brambilla–Ottaviani; inherited Iarrobino credit and root earlier receipt stay.',
    'CIM_large_human_seed_computation_rerun':False,
    'Ikenmeyer_normalization_correction':bind(R/'IKENMEYER_PROPAGATION_NORMALIZATION_01.md'),
}
primary_path=R/'GCT15_ROOT_PRIMARY_READING_01.json'
assert not primary_path.exists()
primary_path.write_text(json.dumps(primary,ensure_ascii=False,indent=2)+'\n');primary_path.chmod(0o444);bind(primary_path)
for x in list(bindings.values()):check(Path(x['path']),x)
out={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
     'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root','effort':'non exposé ; aucune inférence',
     'root_read_initial_full':True,'root_read_final_full':True,'root_read_actual_diff_full':True,
     'root_read_exposure_log_and_source_audit_full':True,
     'diff':{'hunks':hunks,'added_lines':adds,'removed_lines':dels,
             'regenerated_exactly':True,'applied_to_exact_final_bytes':True},
     'archives':archive_checks,'frozen_initial_files_unchanged':8,
     'precise_independence':'Fresh INITIAL from statement-only packets before proofs and new literature; expected conclusions and witness values known. FINAL after declared old-proof and human-source exposure. New first-reader proofs and new root controls only opened after FINAL. Root program checks are targeted.',
     'root_program_verification':bind(R/'GCT15_PROGRAMS_ROOT_VERIFICATION_01.json'),
     'primary_reading':bind(primary_path),
     'POST_required_for_admission':True,'central_admission':False,
     'distinct_binding_count':len(bindings),'bindings':sorted(bindings.values(),key=lambda x:x['path']),
     'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
target=R/'GCT15_FINAL_PACKET_ROOT_VERIFICATION_01.json';assert not target.exists()
target.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');target.chmod(0o444)
print(json.dumps({'status':'PASS','record':bind(target),'bindings':out['distinct_binding_count'],'diff':out['diff']},ensure_ascii=False,indent=2))
