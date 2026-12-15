#!/usr/bin/env python3
"""Check three frozen packages by bytes, hashes, permissions, and tar members."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,tarfile
R=Path(__file__).resolve().parents[1]/'records';ROOT=R.parents[2]
bindings={}
def bind(p,expected=None,ro=True):
    p=Path(p).resolve();b=p.read_bytes();d={'path':str(p),'bytes':len(b),'sha256':sha256(b).hexdigest()}
    if expected:
        for k in ('bytes','sha256'):
            if k in expected:assert d[k]==expected[k],(p,k)
    if ro:assert not p.stat().st_mode&0o222,p
    bindings[str(p)]=d;return b
P=R/'independent/GCT_NEXT_EVEN_BORDER_SECOND_REVIEW_21'
f=json.loads(bind(P/'FINAL_FREEZE.json'));m=bind(P/f['manifest']['name'],f['manifest'])
assert len(f['payload'])==37
for item in f['payload']:bind(P/item['name'],item)
for line in m.decode().splitlines():
    digest,name=line.split('  ',1);assert sha256(bind(P/name)).hexdigest()==digest
archive=ROOT/'work/gct_next_even_border_second_review_21/FINAL21.tar'
assert sha256(bind(archive,ro=False)).hexdigest()=='e41529a73dfbeb972f9e72dd34f445630e81040dbf0f457d47b0b1d271630388'
with tarfile.open(archive) as tar:
    members=[x for x in tar.getmembers() if x.isfile()]
    assert sorted(x.name for x in members)==sorted(f['readonly_files'])
    for member in members:assert tar.extractfile(member).read()==(P/member.name).read_bytes()
assert len(members)==39
scope21={'frozen_at_utc':f['frozen_at_utc'],'payloads':37,'archive_files':39,'status':f['verdict']}

P=R/'independent/GCT_THREE_ROW_RANGE_SECOND_REVIEW_23'
correction=json.loads(bind(P/'INITIAL_MATERIAL_FREEZE_CORRECTION.json'))
Q=P/'FINAL';f=json.loads(bind(Q/'FREEZE.json'));m=bind(Q/f['manifest_file'])
assert sha256(m).hexdigest()==f['manifest_sha256']
items=json.loads(m)['files'];assert len(items)==28
for item in items:
    path=(Q/item['path']).resolve();assert path.is_relative_to(Q.resolve());bind(path,item)
old=json.loads(bind(P/'INITIAL/MANIFEST.json'))
assert sha256((P/'INITIAL/MANIFEST.json').read_bytes()).hexdigest()==f['initial_manifest_sha256']
for item in old['files']:bind(P/'INITIAL'/item['path'],item)
scope23={'frozen_at_utc':f['frozen_at_utc'],'payloads':28,'status':f['status'],'initial_bytes_preserved':True}

P=R/'independent/GCT_QUADRATIC_FOULKES_SECOND_REVIEW_24';f=json.loads(bind(P/'INITIAL.seal.json'))
manifest_path=Path(f['manifest']['path']);m=bind(manifest_path,f['manifest']);manifest=json.loads(m)
items=manifest['payload']
assert len(items)+1==f['file_count_including_manifest']==36
for item in items:
    rel=item.get('path',item.get('name'));path=(P/'INITIAL'/rel).resolve()
    assert path.is_relative_to((P/'INITIAL').resolve());bind(path,item)
scope24={'frozen_at_utc':f['frozen_at_utc'],'files':36,'uniform_proof_status':'gap in INITIAL; no source audit before freeze',
         'hardware_immutability_obtained':f['immutability']['all_payload_and_manifest_hardware_immutable']}
bind(__file__,ro=False)
out=R/'GCT_FINAL21_FINAL23_INITIAL24_ROOT_FREEZE_CHECK_01.json';assert not out.exists()
o={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS material only',
   'FINAL21':scope21,'FINAL23':scope23,'INITIAL24':scope24,
   'distinct_bindings':len(bindings),'bindings':list(bindings.values()),
   'proof_or_math_code_not_read_by_this_program':True,'central_admission':False}
out.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),'bindings':len(bindings)}))
