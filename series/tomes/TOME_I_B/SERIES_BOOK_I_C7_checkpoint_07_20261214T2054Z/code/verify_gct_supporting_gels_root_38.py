#!/usr/bin/env python3
"""Read-only root verification of the post28, initial32 and conservation34 gels."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,stat
B=Path(__file__).resolve().parents[1];R=B/'records'
out=R/'GCT_SUPPORTING_GELS_ROOT_VERIFICATION_38.json'
assert not out.exists()
rows=[]
def read(p):return json.loads(p.read_text())
def bind(p):
    return {'path':str(p),'bytes':p.stat().st_size,'sha256':sha256(p.read_bytes()).hexdigest(),
            'mode':oct(stat.S_IMODE(p.stat().st_mode))}
def check(p,e):
    b=bind(p);assert b['bytes']==e['bytes'] and b['sha256']==e['sha256'],p
    assert not p.stat().st_mode&0o222,p
    rows.append(b)
post=R/'independent/GCT_FOUR_BLOCK_CLEAN_SECOND_REVIEW_28/POST_01'
m=read(post/'POST.manifest.json');seal=read(post/'POST.seal.json')
assert bind(post/'POST.manifest.json')['sha256']=='c228564de1db023136698e83ed5628eea2f58fb9cf052006a7749a9a27123206'
for e in m['files']:check(post/e['path'],e)
for key in ['report','manifest','validation']:
    e=seal[key];p=Path(e['path']);check(p if p.is_absolute() else post/p,e)
assert len(m['files'])==76
initial=R/'independent/GCT_CHARACTER_KERNEL_SECOND_REVIEW_32'
m32=read(initial/'INITIAL_MANIFEST.json');seal32=read(initial/'INITIAL_FREEZE.json')
assert bind(initial/'INITIAL_MANIFEST.json')['sha256']==seal32['manifest_sha256']=='9cb9c65c924846c4cd1aba449290b14fdf9d7965282df7b9415880b22ae385d4'
assert bind(initial/'INITIAL.md')['sha256']==seal32['initial_report_sha256']=='d77033bdc4914b226a909778aa51cf5e3d98cad8b82638a735f2aa421744cc07'
for e in m32['payload_files']:check(initial/e['path'],e)
assert len(m32['payload_files'])==20
caproot=R/'derived/GCT_AUDIT29_WORK_MATERIAL_34'
cap=read(caproot/'CAPTURE_MANIFEST_34.json')
assert bind(caproot/'CAPTURE_MANIFEST_34.json')['sha256']=='52f189c6140e21e41f3a6e0761613ae66a51ca5f5f5890ac06b543494f603175'
for e in cap['linked_files']:
    p,q=Path(e['original']),Path(e['capture'])
    check(q,e)
    assert p.samefile(q) and p.stat().st_size==e['bytes']
    assert not p.stat().st_mode&0o222
    assert p.stat().st_mtime_ns==e['source_state_before']['mtime_ns']
assert len(cap['linked_files'])==503 and cap['excluded_count']==13
report={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
 'central_admission':False,'new_strict_movement':0,'bindings':rows,
 'binding_count':len(rows),'POST28_payload_files':76,'INITIAL32_payload_files':20,
 'conservation34_own_work_files':503,'conservation34_public_source_exclusions':13,
 'root_reading_scope':{
 'POST28':'Full POST_REPORT read before this run; compare_matrices_v1.py, compare_numeric_v1.py, audit_material_v1.py and replay_authorized.py read in full. No new unchanged comparator replay claimed here.',
 'audit29':'Full REPORT_AUDIT_29.md, compare_root22_full_hw.py and finalize_and_freeze_audit29.py read. The --verify branch actually rerun; receipt GCT_AUDIT29_ROOT_FREEZE_RECHECK_38.json. The long unchanged root replay was performed by audit29, not by this root material check.',
 'INITIAL32':'INITIAL.md read fully after20:53:37 actual gel and before receipt of FINAL. The memorized Conca-Herzog import remains explicit in INITIAL; no retroactive autonomous proof claim. Root proof and witness had been sealed before reader32 results.'},
 'linked_artifacts':[bind(R/'GCT_AUDIT29_ROOT_FREEZE_RECHECK_38.json'),bind(R/'GCT_EXTRA_HW33_ROOT_VERIFICATION_36.json'),bind(post/'POST.seal.json'),bind(initial/'INITIAL_FREEZE.json'),bind(caproot/'CAPTURE_MANIFEST_34.json')],
 'binding_count_is_not_a_proof_count':True,'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; root; effort not exposed'}
out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':bind(out)['sha256'],'binding_count':len(rows),'status':'PASS'}))
