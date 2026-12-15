#!/usr/bin/env python3
"""Close root's FINAL19 audit; a separate POST19 is still required."""
from pathlib import Path
from datetime import datetime,timezone
import ast,hashlib,json,re,subprocess,zipfile

B=Path(__file__).resolve().parents[1];R=B/'records'
P=R/'independent/GCT_ODD_BORDER_SECOND_REVIEW_19'
O=R/'GCT_ODD_BORDER_SECOND_FINAL_ROOT_VERIFICATION_01.json';assert not O.exists()
started=datetime.now(timezone.utc).isoformat();bindings={}
helper=B/'code/verify_gct_border_first_packet_root_01.py'
names={'bind','load','walk','lines'}
defs=[n for n in ast.parse(helper.read_text()).body if isinstance(n,ast.FunctionDef) and n.name in names]
assert {n.name for n in defs}==names
exec(compile(ast.Module(body=defs,type_ignores=[]),str(helper),'exec'));bind(helper)
for phase,expected in [('INITIAL','0854572e99027e2e052c734d9c44e404fedaa26a0e40e21b58e37c4f41c8061b'),
                       ('FINAL','1b97817470af5f93e67c01a1a72f97be937aced5047f5f3aeff4312074d07379')]:
    receipt=load(P/(phase+'_FREEZE_RECEIPT.json'),expected);walk(receipt)
    manifest=load(P/(phase+'_MANIFEST.json'),receipt['manifest']['sha256'])
    for item in manifest['payloads']:
        q=P/item['path'];bind(q,item['sha256'],item['bytes']);assert q.stat().st_mode&0o222==0
    archive=Path(receipt['archive']['path']);bind(archive,receipt['archive']['sha256'],receipt['archive']['bytes'])
    prefix=receipt['archive']['prefix'];listed=[x['path'] for x in manifest['payloads']]+[phase+'_MANIFEST.json']
    with zipfile.ZipFile(archive) as z:
        assert sorted(z.namelist())==sorted(prefix+n for n in listed)
        for name in listed:assert z.read(prefix+name)==bind(P/name)
for name in ['INPUT_RECEIPT.json','POST_INITIAL_OPENINGS.json','SOURCE_RECEIPTS.json',
             'HUMAN_EXTRACTION_RECEIPTS.json','FINAL_VERIFICATION.json','FINAL_ASSEMBLY_LOG.json']:
    walk(load(P/name))
v=load(P/'FINAL_VERIFICATION.json');assert v['passed']==215 and v['failed']==0
for x in v['isolated_replays']:
    bind(x['replay_output'],x['replay_sha256']);bind(x['stdout'],x['stdout_sha256'])
sources=load(P/'SOURCE_RECEIPTS.json')
for x in sources['human_primary_sources']:
    bind(x['human_primary_local_original'],x['sha256'],x.get('bytes'))
    if 'copy' in x:bind(x['copy'],x['sha256'])
    if 'excerpt' in x:bind(x['excerpt'],x['excerpt_sha256'])
    for y in x.get('extraction_receipts',[]):bind(y['excerpt'],y['excerpt_sha256'])

delta=bind(P/'INITIAL_TO_FINAL.diff').decode()
gnu=subprocess.run(['diff','-u','--label','INITIAL.md','--label','FINAL.md',
                    str(P/'INITIAL.md'),str(P/'FINAL.md')],capture_output=True,text=True)
assert gnu.returncode==1 and gnu.stdout==delta
old=lines(bind(P/'INITIAL.md').decode());new=bind(P/'FINAL.md').decode()
patch=lines(delta);assert patch[:2]==['--- INITIAL.md\n','+++ FINAL.md\n']
index=2;cursor=0;out=[];hunks=added=removed=0
while index<len(patch):
    m=re.match(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',patch[index]);assert m
    start=int(m.group(1))-1;assert start>=cursor
    out.extend(old[cursor:start]);cursor=start
    assert len(out)==int(m.group(3))-1
    ac=bc=0;index+=1;hunks+=1
    while index<len(patch) and not patch[index].startswith('@@ '):
        line=patch[index];assert line[0] in ' +-'
        if line[0] in ' -':assert old[cursor]==line[1:];cursor+=1;ac+=1
        if line[0] in ' +':out.append(line[1:]);bc+=1
        added+=line[0]=='+';removed+=line[0]=='-';index+=1
    assert ac==int(m.group(2) or 1) and bc==int(m.group(4) or 1)
out.extend(old[cursor:]);assert ''.join(out)==new
assert (hunks,added,removed)==(10,219,21)

replay=load(R/'GCT_ODD_BORDER_SECOND_FINAL_ROOT_REPLAY_01.json',
            '91f3b948ffcd95e422f66d60f1eba2691d0e831f28b1d9c9eba82cebdf481d1d');walk(replay)
assert replay['material_checks']==216 and replay['named_math_controls']==304
for path,h in replay['all_original_files_unchanged'].items():bind(path,h)
rv=load(replay['actual_output']['path']);walk(rv)
for x in rv['isolated_replays']:
    bind(P/x['program'],x['program_sha256'])
    bind(x['replay_output'],x['replay_sha256']);bind(x['stdout'],x['stdout_sha256'])
    assert x['all_other_fields_identical']
cross=load(R/'GCT_ODD_BORDER_SECOND_ROOT_CROSSCHECK_01.json',
           'ccbaef4cf11cebbc46e2c72e520c37dfa3f3f0abde6ca18271380b7861e387a6')
assert cross['status']=='PASS' and len(cross['all_seven_whole_HW_spaces'])==7
assert cross['all_six_root_matrix_entries_compared']==208814
assert cross['all_nonzero_root_matrix_entries_compared']==4059
for x in cross['helpers']+cross['inputs']+[cross['code']]:bind(x['path'],x['sha256'])
for name,h in [
 ('GCT_ODD_BORDER_FIRST_PACKET_ROOT_VERIFICATION_01.json','4f82e06f5a23b5903c2e1136211f482f0e46012951a5360b59961fe1f339f1cd'),
 ('GCT_ODD_BORDER_SECOND_INITIAL_ROOT_FREEZE_CHECK_01.json','6a2f950277d89bd75da0bac9779f8e132075121601cc4f28ee17d65270f71be6'),
 ('GCT_ODD_BORDER_SECOND_FINAL_ROOT_FREEZE_CHECK_01.json','228011ab45f028ca7941e55d96d35bd1920b70d16f04dfbfb5df3816cc503492'),
 ('GCT_ODD_BORDER_SECOND_ROOT_PRIMARY_READING_01.json','311b90f760e61292e5dba16ef4fda055012aae069fcfff01194b442a144c2b47')]:walk(load(R/name,h))
for directory in [R/'replays/GCT_ODD_BORDER_SECOND_FINAL_ROOT_01',R/'replays/GCT_ODD_BORDER_SECOND_FINAL_ROOT_ATTEMPT_01']:
    for q in directory.iterdir():
        if q.is_file():bind(q)
for name in ['compare_gct_odd_border_second_root_01.py','replay_gct_odd_border_second_final_root_01.py']:bind(B/'code'/name)
bind(__file__)
for x in list(bindings.values()):bind(x['path'],x['sha256'],x['bytes'])
result={'started_at_utc':started,'verified_at_utc':datetime.now(timezone.utc).isoformat(),
 'status':'PASS complete second FINAL19; POST19 still required before admission',
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; effort not exposed',
 'distinct_verified_artifacts':len(bindings),'bindings':sorted(bindings.values(),key=lambda x:x['path']),
 'actual_diff':{'hunks':hunks,'added':added,'removed':removed,'GNU_exact':True,'own_parser_reconstructs_FINAL_bytes':True},
 'actual_root_replay_named_math_controls':304,'actual_root_material_checks':216,
 'original_verifier_checks':215,'extra_final_constructor_syntax_check_explained':True,
 'seven_whole_HW_spaces_compared':True,'all_root_matrix_entries_compared':208814,
 'all_nonzero_root_matrix_entries_compared':4059,'all_1344_character_terms_compared':True,
 'all_56_complete_coefficient_series_rebuilt_by_log_derivative':True,
 'all_old_filter_tables_and_four_envelopes_compared':True,
 'root_reading':'Complete FINAL19 read in four contiguous ranges, complete actual INITIAL-FINAL diff in two ranges, INITIAL work/exposure, source audit, and all nine Python sources including mathematics, verifier, builder and freeze programs. The original INITIAL proof is recovered exactly by its true diff and was read through unchanged FINAL portions and all original changed passages. No claim that every bound book was newly read.',
 'proof_agreement':'The polarized exact-support argument and first18 moment-support/cubic argument agree. The two-block tensor relation kills the sole s+1,s,1,1 collision; support>=4 vanishes for every finite n>=s. HW projections kill supports<=2, and the exact support-three derivative has coefficient d-2, hence its common summand is translation-invariant and zero at a zero argument. All multiplicities, d<=3 and the finite ceiling are covered.',
 'exposure':'Second19 declared historical GCT15/Picard memory and the literal phrase cubic-kernel statement in the statement seal. No proposition or proof route was supplied in that seal. INITIAL preceded new sources and historical rereads; FINAL preceded first18/root opening. Root is fully exposed and makes no separate discovery claim.',
 'incidents':'First root replay completed all mathematics but its wrapper expected215 rather than216 material checks: freeze_final.py had been added after original verifier output. The one extra syntax check is explicitly matched; all original checks, bindings, calculations and diffs agree. Failed wrapper source and completed raw replays are preserved.',
 'scope':'Odd border K2s3, s>=2, positive fourth part; full HW injection and padded-secant determinant consequence. Counterexamples do not authorize wider claims. Permanent multiplicity unknown.',
 'central_admission':False,'strict_movement_added':0}
O.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
print(json.dumps({'status':result['status'],'bindings':len(bindings),'sha256':hashlib.sha256(O.read_bytes()).hexdigest()},indent=2))
