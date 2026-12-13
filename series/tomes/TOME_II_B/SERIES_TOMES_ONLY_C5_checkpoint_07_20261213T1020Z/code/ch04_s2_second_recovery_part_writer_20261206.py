import sys,json,pathlib,hashlib,datetime
p=json.load(sys.stdin);base=pathlib.Path('/workspace/scratch/5bf771930fc0/offline_exact_20261206/s2')
folder=base/'transfer_parts'/p['id'];folder.mkdir(parents=True,exist_ok=True)
target=folder/(str(p['part']).zfill(5)+'.part');data=p['body'].encode('utf-8')
with target.open('xb') as f:f.write(data)
back=target.read_bytes();assert back==data
print(json.dumps({'id':p['id'],'part':p['part'],'bytes':len(back),'sha256':hashlib.sha256(back).hexdigest(),'readback_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}))
