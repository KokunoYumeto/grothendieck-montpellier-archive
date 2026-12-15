#!/usr/bin/env python3
"""Verify actual frozen payloads and archives, without substituting for proof review."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import json,tarfile,difflib
B=Path(__file__).resolve().parents[1];R=B/'records';bindings=[]
def bind(path,expected=None,size=None,readonly=False):
    p=Path(path);data=p.read_bytes();digest=sha256(data).hexdigest()
    if expected is not None:assert digest==expected,(p,digest,expected)
    if size is not None:assert len(data)==size,(p,len(data),size)
    if readonly:assert not p.stat().st_mode&0o222,p
    bindings.append({'path':str(p.resolve()),'bytes':len(data),'sha256':digest})
    return data
def load(path,**kw):return json.loads(bind(path,**kw))
P=R/'independent/GCT_NEXT_EVEN_BORDER_SECOND_POST_21'
seal=load(P/'POST_FREEZE.json',expected='c29bfac11d61c152ac9aa69c671ec56e740025b1559e65c992851761d4555571',readonly=True)
bind(seal['manifest']['path'],seal['manifest']['sha256'],seal['manifest']['bytes'],True)
assert len(seal['payloads'])==seal['payload_count']==51
names=[]
for item in seal['payloads']:
    assert Path(item['path']).resolve().parent==P.resolve()
    bind(item['path'],item['sha256'],item['bytes'],True);names.append(item['name'])
manifest={name:digest for digest,name in (row.split('  ',1) for row in (P/'SHA256SUMS').read_text().splitlines())}
assert set(manifest)==set(names)
for name,digest in manifest.items():assert digest==sha256((P/name).read_bytes()).hexdigest()
names+=['SHA256SUMS','POST_FREEZE.json']
archive=B.parents[1]/'work/gct_next_even_border_second_review_21/post21/POST21.tar'
bind(archive,'05fcef0b9aa210554bc65d46f3d78a5040fef8708469406ad97f1df4ae056958',readonly=True)
with tarfile.open(archive) as t:
    members=t.getmembers();assert len(members)==53
    mapped={Path(m.name).name:m for m in members}
    assert set(mapped)==set(names) and len(mapped)==53
    for name in names:
        m=mapped[name];assert m.isfile() and not Path(m.name).is_absolute() and '..' not in Path(m.name).parts
        assert t.extractfile(m).read()==(P/name).read_bytes()
freezecheck=load(archive.parent/'POST21_FREEZE_VERIFICATION.json',expected='8c4e67033704f43dacf6a8a2713e1c51fcc64e01ba79e6af0f83a5379538e111')
assert seal['material_assertions']==6738 and seal['authorized_old_files_verified_unchanged']==111

Q=R/'independent/GCT_QUADRATIC_FOULKES_SECOND_REVIEW_24'
fs=load(Q/'FINAL.seal.json',readonly=True)
fm=load(Q/'FINAL/MANIFEST.json',expected='8ee1c69e85fa497439e12ecc097d6025ee2e2cf43babcdeaa0ac6636d876fa4a',readonly=True)
assert fm['payload_count']==len(fm['payload'])==33
for item in fm['payload']:bind(Q/'FINAL'/item['path'],item['sha256'],item['bytes'],True)
assert len([p for p in (Q/'FINAL').rglob('*') if p.is_file()])==34
for p in [Q/'FINAL',*[x for x in (Q/'FINAL').rglob('*') if x.is_dir()]]:assert not p.stat().st_mode&0o222
im=load(Q/'INITIAL/MANIFEST.json',expected='f409c8a835470ea44c5ff5d028be560e79439eddebd09de72aa4f05a74d4ce89',readonly=True)
assert len(im['payload'])==35
for item in im['payload']:bind(Q/'INITIAL'/item['path'],item['sha256'],item['bytes'],True)
a=bind(Q/'INITIAL/INITIAL_REPORT.md').decode();b=bind(Q/'FINAL/FINAL_REPORT.md').decode()
actual=bind(Q/'FINAL/INITIAL_TO_FINAL.diff').decode()
expected=''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='INITIAL/INITIAL_REPORT.md',tofile='FINAL/FINAL_REPORT.md'))
assert actual==expected
assert fs['initial_unchanged_verified_before_and_after'] and not fs['immutability']['all_payload_and_manifest_hardware_immutable']
bind(Path(__file__))
unique={x['path']:x for x in bindings}
out=R/'GCT_POST21_FINAL24_ROOT_FREEZE_CHECK_01.json';assert not out.exists()
record={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS metadata, bytes, read-only modes, actual archive members and true FINAL24 diff',
 'central_admission':False,'strict_movement_added':0,'distinct_bindings':len(unique),'bindings':list(unique.values()),
 'POST21_payloads':51,'POST21_archive_members':53,'FINAL24_payloads':33,'INITIAL24_payloads_rechecked':35,
 'FINAL24_true_diff_verified':True,'POST21_mathematical_code_replay_done_by_this_program':False,
 'reading_scope':'Root has read FINAL24 completely and SOURCE_AUDIT/CHANGELOG. POST21 mathematical report and operational code remain separately reviewable. Metadata verification is not a proof check.',
 'immutability_scope':'Only hashes and read-only modes; no hardware immutable attribute claimed.'}
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'status':'PASS','bindings':len(unique),'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest()}))
