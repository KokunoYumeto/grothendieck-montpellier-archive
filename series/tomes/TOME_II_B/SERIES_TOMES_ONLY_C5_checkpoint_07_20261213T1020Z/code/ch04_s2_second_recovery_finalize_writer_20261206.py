import sys,json,pathlib,hashlib,datetime
p=json.load(sys.stdin);base=pathlib.Path('/workspace/scratch/5bf771930fc0/offline_exact_20261206/s2')
folder=base/'transfer_parts'/p['id']
data=b''.join((folder/(str(i).zfill(5)+'.part')).read_bytes() for i in range(p['parts']))
assert len(data)==p['bytes'] and hashlib.sha256(data).hexdigest()==p['sha256']
rel=pathlib.PurePosixPath(p['relative_path']);assert not rel.is_absolute() and '..' not in rel.parts
target=base/'payloads'/rel;target.parent.mkdir(parents=True,exist_ok=True)
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
with target.open('xb') as f:f.write(data)
back=target.read_bytes();assert back==data and hashlib.sha256(back).hexdigest()==p['sha256']
r={'original_or_intended_relative_path':str(rel),'retained_store_key':p['key'],'selector':p.get('selector'),'staging_path':str(target),'bytes':len(back),'sha256':p['sha256'],'parts':p['parts'],'actual_physical_write_start_utc':started,'actual_readback_verified_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exclusive_new_file':True,'historical_data_not_recomputed':True}
rp=base/'receipts'/('s2_recovery_large_'+p['id']+'.json');rb=(json.dumps(r,indent=2)+'\n').encode()
with rp.open('xb') as f:f.write(rb)
assert rp.read_bytes()==rb
print(json.dumps({'record':r,'receipt_path':str(rp),'receipt_sha256':hashlib.sha256(rb).hexdigest()}))
