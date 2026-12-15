#!/usr/bin/env python3
"""Root replay of unchanged POST24 programs, plus exact freeze and data checks."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
import json, shutil, subprocess, sys, difflib

B=Path(__file__).resolve().parents[1]; R=B/'records'
P=R/'independent/GCT_QUADRATIC_FOULKES_SECOND_REVIEW_24'
W=B.parents[1]/'work/gct_canonical_square_post24_root_replay_01'
O=R/'derived/GCT_CANONICAL_SQUARE_POST24_ROOT_REPLAY_01'
assert not W.exists() and not O.exists()
W.mkdir(parents=True); O.mkdir(parents=True)
bindings=[]
def digest(p): return sha256(p.read_bytes()).hexdigest()
def bind(p):
    item={'path':str(p),'bytes':p.stat().st_size,'sha256':digest(p)}
    bindings.append(item); return item
def read(p): return json.loads(p.read_text())
def verify_freezes():
    total=0
    for phase,expected in [('INITIAL','f409c8a835470ea44c5ff5d028be560e79439eddebd09de72aa4f05a74d4ce89'),
                           ('FINAL','8ee1c69e85fa497439e12ecc097d6025ee2e2cf43babcdeaa0ac6636d876fa4a'),
                           ('POST_WITNESS_SEPARATE','03eb219603b15f4d542af4661743c1f5093bb1e66521890bca538d516650267c'),
                           ('POST','06414b586fb7e5f39c033016af62439ecafa863f83ecbc480f0210ac00376933')]:
        d=P/phase; m=d/'MANIFEST.json'; assert digest(m)==expected
        for item in read(m)['payload']:
            p=d/item['path']; assert p.stat().st_size==item['bytes'] and digest(p)==item['sha256'],p
            assert p.stat().st_mode & 0o222 == 0,p
            bind(p);total+=1
        assert m.stat().st_mode & 0o222 == 0; bind(m)
        assert all(q.stat().st_mode & 0o222 == 0 for q in [d,*d.rglob('*')] if q.is_dir())
    return total
payloads=verify_freezes()
for dirname,names in [
 ('post_root_capture_24',['GCT_QUADRATIC_FOULKES_ROOT_PRECOMPARISON_24.md','GCT_QUADRATIC_FOULKES_ROOT_PRECOMPARISON_SEAL_24.json',
 'GCT_QUADRATIC_FOULKES_ROOT_POWER_PRECOMPARISON_24.md','GCT_QUADRATIC_FOULKES_ROOT_POWER_PRECOMPARISON_24.seal.json',
 'GCT_QUADRATIC_FOULKES_ROOT_CONTROLS_24.json','verify_gct_quadratic_foulkes_root_24.py']),
 ('post_root_witness_capture_24',['GCT_SQUARE_BOUND_ROOT_WITNESS_24.json','verify_gct_square_bound_root_witness_24.py','verify_gct_degree_ten_root_candidate_01.py'])]:
    (W/dirname).mkdir()
    for name in names:
        source=(B/'code' if name.endswith('.py') else R)/name
        bind(source);shutil.copyfile(source,W/dirname/name)
        assert digest(source)==digest(W/dirname/name)
programs=['replay_frozen_programs_post.py','replay_root_witness_post.py','post_compare_canonical_and_power.py','post_compare_witness_and_filters.py']
for name in programs:
    source=P/'POST'/name;bind(source);shutil.copyfile(source,W/name)
    assert digest(source)==digest(W/name)
def run(name):
    began=datetime.now(timezone.utc).isoformat()
    result=subprocess.run([sys.executable,'-u',str(W/name)],cwd=W,capture_output=True)
    (W/(name+'.stdout.txt')).write_bytes(result.stdout)
    (W/(name+'.stderr.txt')).write_bytes(result.stderr)
    record={'program':name,'started_utc':began,'finished_utc':datetime.now(timezone.utc).isoformat(),
      'exit_code':result.returncode,'stdout_bytes':len(result.stdout),'stderr_bytes':len(result.stderr),
      'unchanged_program_sha256':digest(W/name)}
    print(json.dumps(record),flush=True)
    assert result.returncode==0,result.stderr.decode(errors='replace')
    assert not result.stderr
    return record
with ThreadPoolExecutor(max_workers=2) as pool:
    executions=list(pool.map(run,programs[:2]))
with ThreadPoolExecutor(max_workers=2) as pool:
    executions+=list(pool.map(run,programs[2:]))

comparisons=[]
for name,omitted in [('POST_CANONICAL_POWER_COMPARISON.json',{'checked_utc','root_seals','replays','extensions'}),
                     ('POST_WITNESS_COMPARISON.json',{'checked_utc','root_replay_equal_except'})]:
    earlier=read(P/'POST'/name); fresh=read(W/name)
    a={k:v for k,v in earlier.items() if k not in omitted}
    b={k:v for k,v in fresh.items() if k not in omitted}
    assert a==b,name
    details={'all_non_path_nonclock_mathematical_fields_exactly_equal':True,'omitted_keys':sorted(omitted)}
    if 'CANONICAL' in name:
        assert earlier['root_seals']==fresh['root_seals']
        assert len(earlier['replays'])==len(fresh['replays'])==36
        assert all(x['all_other_fields_equal'] for x in fresh['replays'])
        assert [(Path(x['path']).name,x['bytes'],x['sha256']) for x in earlier['extensions']]==[(Path(x['path']).name,x['bytes'],x['sha256']) for x in fresh['extensions']]
        details.update(root_seals_equal=True,all_36_original_json_replays_exact_except_declared_clocks=True,all_extension_bytes_equal=True)
    else:
        assert earlier['root_replay_equal_except']['helper_path_original']==fresh['root_replay_equal_except']['helper_path_original']
        assert fresh['root_replay_equal_except']['timestamp_field_changed']
        details['only_replay_helper_local_path_and_clock_vary']=True
    comparisons.append({'file':name,**details})

# Apply the exposure erratum only to new derived copies; preserve original hashes.
err=read(P/'POST/POST_PROVENANCE_CORRECTION.json')
orig_json=R/'GCT_QUADRATIC_FOULKES_ROOT_CONTROLS_24.json'
orig_code=B/'code/verify_gct_quadratic_foulkes_root_24.py'
assert digest(orig_json)==err['original_json_sha256'] and digest(orig_code)==err['original_code_sha256']
j=read(orig_json);assert j['exposure']==err['old_exposure'];j['exposure']=err['proposed_exposure']
new_json=json.dumps(j,ensure_ascii=False,indent=2)+'\n'
old_code=orig_code.read_text();assert old_code.count(repr(err['old_exposure']))==1
new_code=old_code.replace(repr(err['old_exposure']),repr(err['proposed_exposure']))
for source,new_text,suffix,key in [(orig_json,new_json,'CONTROLS','proposed_json_sha256_if_written'),(orig_code,new_code,'CODE','proposed_code_sha256_if_written')]:
    assert sha256(new_text.encode()).hexdigest()==err[key]
    actual=''.join(difflib.unified_diff(source.read_text().splitlines(keepends=True),new_text.splitlines(keepends=True),
      fromfile='captured/'+source.name,tofile='proposed/'+source.name))
    expected=P/'POST'/('ROOT_'+suffix+'_EXPOSURE_CORRECTION.diff')
    assert actual==expected.read_text()
    (O/source.name).write_text(new_text);(O/expected.name).write_text(actual)
correction={'corrected_utc':datetime.now(timezone.utc).isoformat(),'originals_unchanged':True,
 'all_mathematical_fields_unchanged':True,'derived_json_program_sha256_refers_to_original_executed_program':True,
 'derived_code_is_provenance_corrected_source_not_the_code_replayed':True,
 'prior_exposure_and_correction':err}
(O/'EXPOSURE_CORRECTION_APPLIED_TO_DERIVED_COPIES.json').write_text(json.dumps(correction,ensure_ascii=False,indent=2)+'\n')

# Preserve fresh outputs and execution logs; exact source copies are bound above.
for source in W.rglob('*'):
    if source.is_file() and (source.suffix=='.json' or source.name.endswith('.stdout.txt') or source.name.endswith('.stderr.txt')):
        if source.parts[len(W.parts)].startswith('post_root_capture') or source.parts[len(W.parts)].startswith('post_root_witness_capture'):
            continue
        target=O/'fresh_outputs'/source.relative_to(W);target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,target)
        assert digest(source)==digest(target)
assert verify_freezes()==payloads
for item in bindings:
    p=Path(item['path']);assert p.stat().st_size==item['bytes'] and digest(p)==item['sha256']
files=[]
for p in sorted(O.rglob('*')):
    if p.is_file():files.append({'path':str(p.relative_to(O)),'bytes':p.stat().st_size,'sha256':digest(p)});p.chmod(0o444)
result={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','scope':'Targeted root audit and actual unmodified-program replays after exposure; no independent-proof claim.',
 'all_four_prior_gels_unchanged_before_and_after':True,'payload_bindings_each_pass':payloads,
 'bindings':list({x['path']:x for x in bindings}.values()),'wrapper_executions':executions,
 'programs_executed_in_five_inner_runs':5,'comparisons':comparisons,'derived_exposure_correction_applied':True,
 'mathematical_changes':False,'preserved_outputs':files,'program_sha256':digest(Path(__file__)),'central_admission':False}
out=R/'GCT_CANONICAL_SQUARE_POST24_ROOT_REPLAY_01.json'
assert not out.exists();out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
for p in sorted([O,*[q for q in O.rglob('*') if q.is_dir()]],key=lambda q:len(q.parts),reverse=True):p.chmod(0o555)
print(json.dumps({'path':str(out),'sha256':digest(out),'bindings':len(result['bindings']),'status':'PASS'}),flush=True)
