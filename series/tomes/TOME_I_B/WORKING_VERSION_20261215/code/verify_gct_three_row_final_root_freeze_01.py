#!/usr/bin/env python3
"""Verify all nested payloads of FINAL22 without importing its proof."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,zipfile
R=Path(__file__).resolve().parents[1]/'records'
P=R/'independent/GCT_THREE_ROW_RANGE_RESEARCH_22/CONTINUATION_01'
O=R/'GCT_THREE_ROW_RANGE_FINAL_ROOT_FREEZE_CHECK_01.json';assert not O.exists()
bindings={}
def bind(path,expected=None,ro=False):
    path=Path(path).resolve();data=path.read_bytes()
    d={'path':str(path),'bytes':len(data),'sha256':sha256(data).hexdigest()}
    if expected:assert all(d[k]==expected[k] for k in ['bytes','sha256']),path
    if ro:assert not path.stat().st_mode&0o222,path
    bindings[str(path)]=d
    return data
seal=json.loads(bind(P/'FINAL_FREEZE_RECEIPT.json',ro=True))
manifest=json.loads(bind(P/'FINAL_MANIFEST.json',seal['manifest'],True))
assert len(manifest['files'])==20
names=[]
for item in manifest['files']:
    p=Path(item['path']);assert p.is_relative_to(P)
    bind(p,item,True);names.append(str(p.relative_to(P)))
assert len(names)==len(set(names))
for item in manifest['original_packet_bindings']+manifest['human_source_bindings_outside_archive']:bind(item['path'],item)
bind(manifest['initial_archive']['path'],manifest['initial_archive'],True)
bind(seal['archive']['path'],seal['archive'],True)
names.append('FINAL_MANIFEST.json')
with zipfile.ZipFile(seal['archive']['path']) as z:
    assert z.testzip() is None and sorted(z.namelist())==sorted(names)
    for name in names:assert z.read(name)==(P/name).read_bytes(),name
bind(__file__)
result={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS material FINAL22 freeze only',
 'freeze_at_utc':seal['frozen_at_utc'],'payloads':20,'archive_members':21,'all_payload_readonly':True,
 'all_old_bindings_unchanged':True,'bindings':list(bindings.values()),'distinct_bindings':len(bindings),
 'mathematical_reading_claimed':False,'central_admission':False,
 'precheck_incident':'Initial inline precheck incorrectly expected every payload to be directly in the top directory. FINAL_REPLAY_01 legitimately contains two nested output files. No byte/hash failure or mutation occurred. This check verifies relative paths and every nested archive member explicitly.'}
O.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
print(json.dumps({'record':str(O),'sha256':sha256(O.read_bytes()).hexdigest(),'bindings':len(bindings)},indent=2))
