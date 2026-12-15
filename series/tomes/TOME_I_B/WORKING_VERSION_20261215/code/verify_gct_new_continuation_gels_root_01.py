#!/usr/bin/env python3
"""Check two new frozen dossiers materially, without importing their proofs."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import json, zipfile

R=Path(__file__).resolve().parents[1]/'records'
def now():return datetime.now(timezone.utc).isoformat()
def run(folder,receipt_name,manifest_name,manifest_key,prefix,output_name):
    p=R/'independent'/folder
    target=R/output_name
    assert not target.exists()
    bindings={}
    def bind(path,expected=None,readonly=False):
        path=Path(path);data=path.read_bytes()
        item={'path':str(path.resolve()),'bytes':len(data),'sha256':sha256(data).hexdigest()}
        if expected:
            assert item['sha256']==expected['sha256'],str(path)
            if 'bytes' in expected:assert item['bytes']==expected['bytes'],str(path)
        if readonly:assert not path.stat().st_mode&0o222,str(path)
        bindings[str(path.resolve())]=item
        return data
    receipt=json.loads(bind(p/receipt_name,readonly=True))
    manifest=json.loads(bind(p/manifest_name,receipt['manifest'],True))
    payloads=manifest[manifest_key]
    names=[]
    for item in payloads:
        path=Path(item['path'])
        if not path.is_absolute():path=p/path
        assert path.is_relative_to(p)
        names.append(str(path.relative_to(p)))
        bind(path,item,True)
    assert len(names)==len(set(names))
    if manifest_key=='files':
        for item in manifest['original_packet_bindings']+manifest['history_bindings']:
            bind(item['path'],item)
    archive=Path(receipt['archive']['path'])
    bind(archive,receipt['archive'],True)
    names.append(manifest_name)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert sorted(z.namelist())==sorted(prefix+n for n in names)
        for name in names:assert z.read(prefix+name)==(p/name).read_bytes(),name
    rec={'verified_at_utc':now(),'status':'PASS material freeze only',
         'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I / TOME_I_B; /root; effort not exposed',
         'receipt':str(p/receipt_name),'freeze_at_utc':receipt['frozen_at_utc'],
         'payloads':len(payloads),'archive_members':len(names),
         'all_bytes_and_readonly_verified':True,'distinct_bindings':len(bindings),'bindings':list(bindings.values()),
         'mathematical_reading_claimed_by_this_receipt':False,'central_admission':False,'strict_movement_added':0}
    target.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');target.chmod(0o444)
    print(json.dumps({'record':str(target),'sha256':sha256(target.read_bytes()).hexdigest(),'bindings':len(bindings),'payloads':len(payloads)}))

if __name__=='__main__':
    run('GCT_ODD_BORDER_SECOND_REVIEW_19/POST_COMPARISON_CONTINUATION_02','POST_FREEZE_RECEIPT.json','POST_MANIFEST.json','payloads','POST_COMPARISON_CONTINUATION_02/','GCT_ODD_BORDER_SECOND_POST_ROOT_FREEZE_CHECK_01.json')
    run('GCT_THREE_ROW_RANGE_RESEARCH_22/CONTINUATION_01','INITIAL_FREEZE_RECEIPT.json','INITIAL_MANIFEST.json','files','','GCT_THREE_ROW_RANGE_INITIAL_ROOT_FREEZE_CHECK_01.json')
