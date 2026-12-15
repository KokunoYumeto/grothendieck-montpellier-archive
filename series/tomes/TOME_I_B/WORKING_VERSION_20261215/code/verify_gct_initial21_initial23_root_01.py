#!/usr/bin/env python3
"""Material verification only; does not import either mathematical program."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import json, tarfile

B=Path(__file__).resolve().parents[1]
R=B/'records'
ROOT=B.parents[1]
bindings={}
def bind(path, expected=None, readonly=False):
    p=Path(path).resolve(); data=p.read_bytes()
    item={'path':str(p),'bytes':len(data),'sha256':sha256(data).hexdigest()}
    if expected is not None:
        for key in ('bytes','sha256'):
            if key in expected: assert item[key]==expected[key], (p,key)
    if readonly: assert not p.stat().st_mode & 0o222,p
    bindings[str(p)]=item
    return data

p=R/'independent/GCT_NEXT_EVEN_BORDER_SECOND_REVIEW_21'
f=json.loads(bind(p/'INITIAL_FREEZE.json',readonly=True))
assert f['frozen_at_utc']=='2026-12-10T19:11:38.291974+00:00'
manifest=bind(p/f['manifest']['name'],f['manifest'],True).decode()
assert len(f['payload'])==12
for item in f['payload']:bind(p/item['name'],item,True)
for line in manifest.splitlines():
    digest,name=line.split('  ',1)
    assert sha256(bind(p/name,readonly=True)).hexdigest()==digest
for name in f['readonly_files']:bind(p/name,readonly=True)
archive=ROOT/'work/gct_next_even_border_second_review_21/INITIAL21.tar'
assert sha256(bind(archive)).hexdigest()=='feacf9d1bbe4620c281a2a7dc625c9dab1243b382284d86b9e16f00eb4a50bf5'
with tarfile.open(archive) as tar:
    members=[m for m in tar.getmembers() if m.isfile()]
    assert sorted(m.name for m in members)==sorted(f['readonly_files'])
    for member in members: assert tar.extractfile(member).read()==(p/member.name).read_bytes()
assert f['material_assertions']==23088
scope21={'frozen_at_utc':f['frozen_at_utc'],'payloads':12,'archive_files':14,'proof_status':f['verdict']}

p=R/'independent/GCT_THREE_ROW_RANGE_SECOND_REVIEW_23/INITIAL'
f=json.loads(bind(p/'FREEZE.json',readonly=True))
manifest=bind(p/f['manifest_file'],readonly=True)
assert sha256(manifest).hexdigest()==f['manifest_sha256']
items=json.loads(manifest)['files'];assert len(items)==20
for item in items:
    q=(p/item['path']).resolve();assert q.is_relative_to(p.resolve())
    bind(q,item,True)
verification=json.loads(bind(p/'VERIFY.json',readonly=True))
assert verification['all_hashes_match'] and verification['manifest_hash_matches']
assert verification['files_verified']==20
log=json.loads((p/'READING_AND_CALCULATION_LOG.json').read_text())
for item in log['read_project_inputs']:
    q=B/item['path'];assert sha256(bind(q,readonly=True)).hexdigest()==item['sha256']
assert not log['new_human_sources_read'] and not log['old_programs_imported']
scope23={'frozen_at_utc':f['frozen_at_utc'],'payloads':20,'proof_status':f['status']}
bind(__file__)
out=R/'GCT_INITIAL21_INITIAL23_ROOT_FREEZE_CHECK_01.json';assert not out.exists()
result={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS material freezes',
        'initial21':scope21,'initial23':scope23,'distinct_bindings':len(bindings),
        'bindings':list(bindings.values()),'mathematical_reading_claimed':False,
        'central_admission':False,'strict_movement_added':0}
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),'bindings':len(bindings)},indent=2))
