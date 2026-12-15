#!/usr/bin/env python3
"""Root verification of frozen POST32; no former mathematical main is run.

The proof and all seven POST programs were read in full before this check.
This exposed check authenticates material, actual replays and complete saved
comparison arrays. It is not a new independent proof or a fourth root replay.
"""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
import hashlib, json, difflib, re

B = Path(__file__).resolve().parents[1]
R = B/'records'
A = R/'independent/GCT_CHARACTER_KERNEL_SECOND_REVIEW_32'
P = A/'POST_01'
OUTPUT = R/'GCT_POST32_ROOT_VERIFICATION_52.json'
assert not OUTPUT.exists()
started = datetime.now(timezone.utc).isoformat()
bindings = {}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text())
def bind(p, digest=None, size=None, readonly=False):
    p = Path(p).resolve(); raw=p.read_bytes(); h=hashlib.sha256(raw).hexdigest()
    if digest is not None: assert h == digest, p
    if size is not None: assert len(raw) == size, p
    if readonly: assert not p.stat().st_mode & 0o222, p
    row={'path':str(p),'bytes':len(raw),'sha256':h,'mode_observed':oct(p.stat().st_mode & 0o777)}
    bindings[str(p)]=row
    return row

bind(P/'POST_MANIFEST.json','290205c3957d4cfbc77eb39303b5afe4938ff2873a6c9c320a55373b12452dad',readonly=True)
bind(P/'POST_FREEZE.json','bafa9b7c1c3b338b1e88aa7e28278983d2395abef15ea389d133eb5094cb2403',readonly=True)
bind(P/'POST_GEL_RECEIPT.json','eaa204cbb674c2c8b3999edf9f4d7a271388656cc59a5ae6cc0a6ab475309b3a',readonly=True)
manifest=read(P/'POST_MANIFEST.json'); freeze=read(P/'POST_FREEZE.json'); receipt=read(P/'POST_GEL_RECEIPT.json')
assert manifest['payload_count']==len(manifest['payload_files'])==87
for row in manifest['payload_files']: bind(P/row['path'],row['sha256'],row['bytes'],True)
assert sum(row['bytes'] for row in manifest['payload_files'])==manifest['payload_logical_bytes']
actual={str(f.relative_to(P)) for f in P.rglob('*') if f.is_file()}
expected={row['path'] for row in manifest['payload_files']}|{'POST_MANIFEST.json','POST_FREEZE.json','POST_GEL_RECEIPT.json'}
assert actual==expected and len(actual)==90
for f in [P]+list(P.rglob('*')):
    assert not f.is_symlink()
    assert f.stat().st_mode & 0o777 == (0o555 if f.is_dir() else 0o444),f
assert sha(P/'POST_MANIFEST.json')==freeze['manifest_sha256']==receipt['manifest_sha256']
assert sha(P/'POST_FREEZE.json')==receipt['seal_sha256']
for key,name in [('report_sha256','POST_REPORT.md'),('derived_final_sha256','POST_DERIVED_FINAL.md'),('real_diff_sha256','FINAL_TO_POST_DERIVED.diff')]:
    assert freeze[key]==sha(P/name)
assert sha(A/'FINAL.md')==freeze['original_final_sha256']

old=[]
for name in ['INITIAL_MANIFEST.json','FINAL_MANIFEST.json']:
    m=read(A/name);bind(A/name,readonly=True)
    for row in m['payload_files']:bind(A/row['path'],row['sha256'],row['bytes'],True)
    old.append({'manifest':name,'payload_occurrences':len(m['payload_files'])})
material=read(P/'POST_MATERIAL_VALIDATION.json')
for name,h in material['earlier_key_hashes'].items():bind(A/name,h,readonly=True)
assert A.stat().st_mode & 0o777 == 0o555

capture_rows=[]
for name in ['POST_INPUT_CAPTURE_MANIFEST.json','POST_ROOT41_CAPTURE_MANIFEST.json']:
    for row in read(P/name)['files']:
        bind(row['capture'],row['sha256'],row['bytes'],True)
        b=bind(row['source'],row['sha256'],row['bytes'])
        before=row.get('original_mode',row.get('original_mode_observed'))
        capture_rows.append({'source':row['source'],'sha256':row['sha256'],'historical_mode':before,'current_mode':b['mode_observed'],'bytes_unchanged':True})
assert len(capture_rows)==22
# Historical writable modes are retained. Late chmod receipts are separately
# authenticated; neither historical capture is rewritten to claim early 0444.
bind(R/'GCT_ROOT32_LATE_READONLY_PROTECTION_50.json','417aa14261e6fd6ee6a5d7cb44115b5329a92d106c76e8ce15157cd1f20c13dd',readonly=True)
bind(R/'ROOT_NEGATIVE41_LATE_READONLY_PROTECTION_44.json',readonly=True)

def verify_diff(source,target,patch):
    before=source.read_text().splitlines(True); after=target.read_text().splitlines(True)
    delta=patch.read_text().splitlines(True)
    assert delta==list(difflib.unified_diff(before,after,fromfile=str(source),tofile=str(target))),patch
    out=[];pos=0;i=2;hunks=plus=minus=0
    while i<len(delta):
        h=re.match(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',delta[i]);assert h,patch
        count=int(h[2] or 1);newcount=int(h[4] or 1)
        start=int(h[1])-1 if count else int(h[1]);assert pos<=start
        out.extend(before[pos:start]);pos=start;i+=1;c=d=0
        while i<len(delta) and not delta[i].startswith('@@ '):
            mark=delta[i][0]; value=delta[i][1:]
            if mark==' ': assert before[pos]==value;out.append(value);pos+=1;c+=1;d+=1
            elif mark=='-': assert before[pos]==value;pos+=1;c+=1;minus+=1
            elif mark=='+': out.append(value);d+=1;plus+=1
            else: raise AssertionError((patch,delta[i]))
            i+=1
        assert c==count and d==newcount;hunks+=1
    out.extend(before[pos:]);assert ''.join(out).encode()==target.read_bytes()
    return {'path':str(patch),'sha256':sha(patch),'hunks':hunks,'added_lines':plus,'removed_lines':minus,'applies_exactly':True}

diffs=[verify_diff(A/'FINAL.md',P/'POST_DERIVED_FINAL.md',P/'FINAL_TO_POST_DERIVED.diff'),
       verify_diff(P/'compare_negative_details32_attempt01.py',P/'compare_negative_details32.py',P/'NEGATIVE_DETAILS_ATTEMPT01_TO_ATTEMPT02.diff')]
assert (P/'POST_DERIVED_FINAL.md').read_bytes().startswith((A/'FINAL.md').read_bytes())
assert diffs[0]['added_lines']==45 and diffs[0]['removed_lines']==0

def leaves(a,b,path=''):
    assert type(a) is type(b),path
    if isinstance(a,dict):
        assert a.keys()==b.keys(),path
        return sum((leaves(a[k],b[k],path+'.'+k if path else k) for k in a),[])
    if isinstance(a,list):
        assert len(a)==len(b),path
        return sum((leaves(x,y,path+f'[{i}]') for i,(x,y) in enumerate(zip(a,b))),[])
    return [] if a==b else [{'path':path,'before':a,'after':b}]

names={'witness':'GCT_CHARACTER_KERNEL_ROOT_WITNESS_32.json','complement':'GCT_CHARACTER_KERNEL_COMPLEMENT_ROOT_32.json','small':'GCT_CHARACTER_KERNEL_SMALL_ROOT_32.json'}
programs={'witness':'verify_gct_character_kernel_root_witness_32.py','complement':'verify_gct_character_kernel_complement_root_32.py','small':'verify_gct_character_kernel_small_root_32.py'}
allowed={'witness':{'recorded_at_utc','program.path','proof.path','reused_character_program.path','helper.path'},'complement':{'recorded_at_utc','first_result.path','first_result.sha256'},'small':{'recorded_at_utc','reused_definition_program.path'}}
replay_records=read(P/'POST_ROOT_REPLAY_VERIFICATION.json')
replays=[]
for label,name in names.items():
    oldfile=P/'ROOT_CAPTURE/records'/name;newfile=P/'ROOT_REPLAY/records'/name
    changes=leaves(read(oldfile),read(newfile));assert {x['path'] for x in changes}==allowed[label]
    recorded=next(x for x in replay_records['comparisons'] if x['label']==label)
    assert changes==recorded['all_changed_leaves']
    if label=='complement':assert read(newfile)['first_result']['sha256']==sha(P/'ROOT_REPLAY/records'/names['witness'])
    diffs.append(verify_diff(oldfile,newfile,P/'ROOT_REPLAY'/(label+'.REAL.diff')))
    program=programs[label]
    assert (P/'ROOT_REPLAY/code'/program).read_bytes()==(P/'ROOT_CAPTURE/code'/program).read_bytes()
    log=read(P/'ROOT_REPLAY'/(Path(program).stem+'.ACCESS.json'))
    assert log['old_helper_main_calls']==[]
    assert all(Path(x['path']).resolve().is_relative_to((P/'ROOT_REPLAY').resolve()) for x in log['project_open_events'])
    execution=next(x for x in replay_records['executions'] if x['label']==label)
    assert execution['returncode']==0 and (P/'ROOT_REPLAY'/(label+'.stderr.log')).stat().st_size==0
    replays.append({'label':label,'execution':execution,'all_changed_leaves':changes,'unchanged_program':sha(P/'ROOT_CAPTURE/code'/program),'access_events':len(log['project_open_events']),'all_math_identical':True})

exact=read(P/'POST_EXACT_COMPARISON_OUTPUT.json')
filters=read(P/'POST_FILTER_COMPARISON_OUTPUT.json')
negative=read(P/'POST_NEGATIVE_DETAILS_OUTPUT.json')
root=read(R/'GCT_CHARACTER_KERNEL_ROOT_WITNESS_32.json')
assert all(x['status']=='PASS' for x in [exact,filters,negative,replay_records,material])
assert filters['all_recomputed_values']==root['values']
assert filters['all_46_named_checks_recomputed']==root['checks'] and all(root['checks'].values())
assert filters['counts']=={'parametric_options':54,'T_options':318,'threshold_options':63,'named_checks':46}
assert len(exact['all_source_series_comparisons'])==43 and len(exact['all_source_weight_comparisons'])==4159
assert len(exact['all_complementary_partition_and_class_checks'])==23
assert len(exact['all_1344_finite_terms_bridged_classwise'])==56
for row in exact['all_1344_finite_terms_bridged_classwise']:
    assert len(row['all_24_finite_terms'])==24
    assert sum(t['signed_numerator'] for t in row['all_24_finite_terms'])==row['finite_trace']==row['root_stable_trace']
    assert all(Fraction(t['rational_contribution'])==Fraction(t['signed_numerator'],row['z']) for t in row['all_24_finite_terms'])
ambient=next(x for x in exact['all_stable_ambient_class_checks'] if x['label']=='large_witness')
assert len(ambient['all_class_comparisons'])==56
assert sum(Fraction(x['rational_contribution']) for x in ambient['all_class_comparisons'])==ambient['multiplicity']==root['ambient_multiplicity']==7337250948354586
assert sum(x['product'] for x in exact['all_complementary_partition_and_class_checks'])==39
assert [x['majorant'] for x in exact['all_cardinality_Weyl_convolution_vs_LR_checks'] if x['label']=='large']==[39,0,0]
small=exact['all_own_POST_small_calculations'];assert len(small)==8 and sum(not x['present_in_INITIAL_rectangle_grid'] for x in small)==6
assert [x['root_majorant'] for x in small]==[0,0,0,0,8,25,1,0]
assert [x['ambient_check']['multiplicity'] for x in small]==[0,0,1,0,3,6,1,2]
finite_terms=0
for group in exact['all_root41_finite_ambient_coefficients_compared']:
    assert group['multiplicity']==1
    for cl in group['all_classes']:
        assert len(cl['all24_term_comparisons'])==24;finite_terms+=24
assert finite_terms==648
stable=negative['stable_vs_finite_cap_identity_case'];assert stable['finite_ambient']==1 and stable['stable_ambient']==10 and stable['n_ge_nu1'] is False
assert len(stable['all_stable_class_terms'])==22
assert sum(Fraction(x['contribution']) for x in stable['all_stable_class_terms'])==10
for name,expected in [('G',(47,1,1,0)),('D',(24,1,0,1))]:
    x=negative[name];dim=x.get('HW_dimension',x.get('whole_HW_dimension'))
    assert (x['coefficient_count'],dim,x['restriction_rank'],x['kernel_dimension'])==expected
for entry in negative['G']['all_six_fresh_derivations']:
    assert entry['all_nonzero_image']==[]
    assert all(sum(row[1])==row[2]==0 for row in entry['all_collected_cancellation_coefficients'])
for key in ['all_three_fresh_translation_derivations','all_three_fresh_raising_derivations']:
    for entry in negative['D'][key]:
        assert entry['image']==[]
        assert all(sum(row[1])==row[2]==0 for row in entry['all_collected_cancellation_coefficients'])

source=read(P/'POST_PRIMARY_PLACEMENT_AUDIT.json')
source_rows=[]
for row in source['raw_capture_metadata']:
    f=Path(row['path']);assert not f.is_relative_to(B.parents[0])
    source_rows.append(bind(f,row['sha256'],row['bytes'],True))
assert len(source_rows)==6
chronology={'initial':read(A/'INITIAL_FREEZE.json')['sealed_at_utc'],'final':read(A/'FINAL_FREEZE.json')['sealed_at_utc'],'post_capture':read(P/'POST_INPUT_CAPTURE_MANIFEST.json')['captured_at_utc'],'public_reading_completed':source['completed_at_utc'],'post_sealed':freeze['sealed_at_utc']}
times=[datetime.fromisoformat(v) for v in chronology.values()];assert times==sorted(times)

program=bind(Path(__file__))
out={'phase':'root exposed verification of complete frozen POST32','started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
 'program':program,'unique_file_bindings':list(bindings.values()),'unique_file_binding_count':len(bindings),'post_payload_count':87,'post_total_file_count':90,'earlier_manifest_checks':old,
 'all_22_original_capture_checks':capture_rows,'historical_modes_preserved':True,'five_real_diffs_regenerated_and_applied':diffs,'three_actual_prior_root_replays_checked':replays,
 'counts':{'source_series_occurrences':43,'weight_record_occurrences':4159,'complements':23,'finite_witness_terms':1344,'small_cases':8,'post_new_small_cases':6,'finite_negative_terms':648,'named_checks':46,'parametric_options':54,'T_options':318,'threshold_options':63},
 'witness':{'m':54,'n':78,'d':11,'nu':[53,53,53],'ambient':7337250948354586,'majorants_at_38_39_40':[39,0,0],'tau_original_d':39,'previous_four_block_threshold':79,'new_threshold':77,'all_admitted_gate14_filters_survived':True},
 'negative_controls':{'formal_quadratic_G_HW_rank_kernel':[1,1,0],'affine_D_sixth_power_HW_rank_kernel':[1,0,1],'finite_vs_stable_at_n2_d8_nu622':[1,10],'positive_majorant_does_not_imply_nonzero_kernel':True},
 'primary_chronology':chronology,'public_raw_bindings':source_rows,
 'reading_scope':'All POST_REPORT paragraphs and all seven successful POST comparison/replay/material programs read in full by root. JSON arrays verified by retained programs and this check; no claim of visual inspection of every numeric coefficient.',
 'proof_assessment':'The source module surjects onto the CH invariant ideal and bounds each highest-weight kernel at every finite cap n>=s; zero is sufficient, positivity is not necessary failure. CH imported after INITIAL32; uniform proof not counted independently. Inner stability uses n>=nu1; original outer d is never replaced by seed q.',
 'precision':'Intermediate root41 DP records expose stage counts and final coefficients: stage counts and complete common final coefficients are compared. The POST keeps its own full intermediate coefficients; this is not a claim that absent intermediate root coefficients were compared.',
 'new_mathematical_main_executed':False,'new_independent_credit':False,'central_admission':False,'counter_change':False}
OUTPUT.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n');OUTPUT.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(OUTPUT),'sha256':sha(OUTPUT),'unique_bindings':len(bindings),'five_diffs':len(diffs),'prior_actual_replays':len(replays),'finished_at_utc':out['finished_at_utc']},indent=2))
