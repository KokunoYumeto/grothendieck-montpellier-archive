import sys,json,pathlib,hashlib,datetime
packet=json.load(sys.stdin)
base=pathlib.Path('/workspace/scratch/5bf771930fc0/offline_exact_20261206/s2')
stamp=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
out=[]
for row in packet['files']:
    rel=pathlib.PurePosixPath(row['relative_path'])
    assert not rel.is_absolute() and '..' not in rel.parts
    target=base/'payloads'/rel
    target.parent.mkdir(parents=True,exist_ok=True)
    data=row['body'].encode('utf-8')
    digest=hashlib.sha256(data).hexdigest()
    assert len(data)==row['bytes'] and digest==row['sha256']
    started=stamp()
    with target.open('xb') as f:f.write(data)
    back=target.read_bytes()
    assert back==data and hashlib.sha256(back).hexdigest()==digest
    out.append({'original_or_intended_relative_path':str(rel),'retained_store_key':row['key'],'staging_path':str(target),'bytes':len(back),'sha256':digest,'actual_physical_write_start_utc':started,'actual_readback_verified_utc':stamp(),'historical_receipts_unchanged':True})
receipt={'batch':packet['batch'],'completed_utc':stamp(),'exclusive_new_files':True,'records':out}
rpath=base/'receipts'/(packet['batch']+'.json')
rpath.parent.mkdir(parents=True,exist_ok=True)
rbytes=(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n').encode('utf-8')
with rpath.open('xb') as f:f.write(rbytes)
assert rpath.read_bytes()==rbytes
print(json.dumps({'receipt_path':str(rpath),'receipt_sha256':hashlib.sha256(rbytes).hexdigest(),'files':len(out),'payload_bytes':sum(r['bytes'] for r in out),'verified_utc':receipt['completed_utc'],'records':out},ensure_ascii=False))
