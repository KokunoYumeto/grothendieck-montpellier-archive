"""Close an exact full Drive save while explicitly recording Library quota failures.

This never deletes saved files or treats the redundant Library copy as complete.
It accepts only the observed explicit storage-limit error, never an uncertain save.
"""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import argparse, csv, hashlib, json, os

def sha(path):
    with Path(path).open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()

def read(path): return json.loads(Path(path).read_text())

def save(path,value):
    with Path(path).open('x') as f: json.dump(value,f,ensure_ascii=False,indent=2);f.write('\n')

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--number',type=int,required=True)
    ap.add_argument('--library-capacity-fallback',action='store_true')
    args=ap.parse_args(); assert args.library_capacity_fallback
    S=Path(__file__).resolve().parents[1]; C=S/'C5_receipts'; n=args.number
    packpath=C/f'SERIES_BOOK_III_C5_checkpoint_{n:02d}_attempt01_packaging.json'
    pack=read(packpath); D=Path(pack['directory']); raw=C/f'checkpoint{n:02d}_uploads'
    assert pack['all_authored_inputs_unchanged_during_snapshot'] and pack['checkpoint']==n
    plan=read(raw/'UPLOAD_PLAN.json')
    outname=f'SERIES_BOOK_III_C5_checkpoint_{n:02d}_out.md'
    seal=read(C/f'CHECKPOINT_{n:02d}_OUTNOTE_SEAL.json')
    outpath=S/outname
    assert seal['outgoing_note']==outname and sha(outpath)==seal['sha256']
    assert plan['outgoing_note']==str(outpath)
    with (S/'CHECKPOINT_MANIFEST.tsv').open(newline='') as f:
        outrows=[r for r in csv.DictReader(f,delimiter='\t') if r['path']==outname]
    assert len(outrows)==1 and outrows[0]['sha256']==seal['sha256']
    assert int(outrows[0]['bytes'])==outpath.stat().st_size
    expected=list(pack['split']['parts'])+[{'name':Path(pack['helper']['path']).name,
        'bytes':pack['helper']['bytes'],'sha256':pack['helper']['sha256']}]
    assert plan['paths']==[str(D/e['name']) for e in expected]
    for e in expected:
        p=D/e['name']; assert 0<p.stat().st_size==e['bytes']<=95*1024*1024
        assert sha(p)==e['sha256']
    whole=hashlib.sha256(); size=0
    for e in pack['split']['parts']:
        with (D/e['name']).open('rb') as f:
            for block in iter(lambda:f.read(1024*1024),b''): whole.update(block);size+=len(block)
    assert whole.hexdigest()==pack['split']['sha256'] and size==pack['split']['bytes']
    lr=read(raw/'library.json')
    assert lr['status']=='fulfilled' and not lr['value'].get('isError',False)
    results=lr['value']['structuredContent']['results']; assert len(results)==len(expected)
    libraries=[]; failures=[]
    for e,x in zip(expected,results):
        p=D/e['name']
        if x.get('status')=='succeeded':
            assert x['file_name']==e['name'] and x['file_size_bytes']==e['bytes']
            attrs={a['name']:a['value'] for a in x['xattrs']}
            attrs['user.library-file-id']=x['library_file_id']
            for name,value in attrs.items(): assert os.getxattr(p,name)==value.encode()
            libraries.append({'file_name':x['file_name'],'library_file_id':x['library_file_id'],
                'file_id':x['file_id'],'bytes':x['file_size_bytes']})
        else:
            assert x.get('status')=='failed' and x.get('error_code')=='library_storage_limit_exceeded',x
            failures.append({'file_name':e['name'],'bytes':e['bytes'],
                'error_code':x['error_code'],'message':x['message']})
    assert failures, 'Use the ordinary closer when Library has no capacity failure.'
    drives=[]
    for i,e in enumerate(expected,1):
        r=read(raw/f'drive_{i:02d}.json')
        assert r['status']=='fulfilled' and not r['value'].get('isError',False)
        x=r['value']['structuredContent']
        assert x['success'] is True and x['id'] and x['url'] and x['file_name']==e['name']
        drives.append({k:x[k] for k in ['file_name','id','url']})
    r=read(raw/'drive_out.json'); assert r['status']=='fulfilled' and not r['value'].get('isError',False)
    x=r['value']['structuredContent']
    assert x['success'] is True and x['id'] and x['url'] and x['file_name']==outname
    drives.append({k:x[k] for k in ['file_name','id','url']})
    assert len({x['id'] for x in drives})==len(drives)
    statepath=S/'C5_SESSION_STATE.json'; state=read(statepath)
    active_tome=state['active_tome']; assert active_tome in {'TOME_III_A','TOME_III_B'}
    decisions=S/active_tome/'OPEN_DECISIONS.md'; assert decisions.is_file()
    assert state['c5_checkpoints_saved']==n-1 and not (C/f'CHECKPOINT_{n:02d}_SAVED.json').exists()
    now=datetime.now(timezone.utc); due=now+timedelta(minutes=45)
    uploads={'verified_at_utc':now.isoformat(),'library':libraries,'library_failures':failures,'drive':drives,
        'raw_receipts':{p.name:sha(p) for p in sorted(raw.glob('*.json'))},
        'local_bytes_reverified':True,'successful_library_xattrs_verified':True,
        'complete_drive_copy':True,'complete_library_copy':False,
        'redundant_save_requirement_complete':False}
    up=C/f'CHECKPOINT_{n:02d}_UPLOADS.json';save(up,uploads)
    save(C/f'CHECKPOINT_{n:02d}_SESSION_STATE_BEFORE_CLOSE.json',state)
    saved={'at_utc':now.isoformat(),'checkpoint':n,
        'status':'Full exact checkpoint and outgoing note saved to Drive; Library copy is partial because explicit storage quota failures blocked the remaining parts.',
        'archive_sha256':pack['split']['sha256'],'archive_bytes':size,'member_count':pack['member_count'],
        'library_files':libraries,'library_failures':failures,'drive_files':drives,
        'complete_drive_copy':True,'complete_library_copy':False,'redundant_save_requirement_complete':False,
        'local_part_and_whole_hashes_reverified':True,'successful_library_xattrs_applied_and_verified':True,
        'packaging_receipt':str(packpath.relative_to(S)),'packaging_receipt_sha256':sha(packpath),
        'upload_receipt':str(up.relative_to(S)),'next_checkpoint_due':due.isoformat(),
        'active_tome':state['active_tome'],'active_chapter':state['active_chapter'],
        'tome_a_begun':state['tome_a_begun'],'task_continues':True,
        'limitation':'The requested redundant full Library/Space copy remains unmet. No old checkpoint was deleted and no failed write was retried. The full separately authorized Drive copy survives loss of this environment. This bounded storage failure does not stop the mathematical task.'}
    save(C/f'CHECKPOINT_{n:02d}_SAVED.json',saved)
    state.update(c5_checkpoints_saved=n,last_checkpoint_saved_at=now.isoformat(),
        last_checkpoint_name=pack['split']['archive'],next_checkpoint_due=due.isoformat(),
        latest_checkpoint_complete_drive_copy=True,latest_checkpoint_complete_library_copy=False,
        library_storage_limit_observed=True)
    tmp=statepath.with_suffix('.capacity.tmp'); assert not tmp.exists()
    tmp.write_text(json.dumps(state,indent=2)+'\n');os.replace(tmp,statepath)
    with decisions.open('a') as f:
        f.write(f'\n\n## Checkpoint {n:02d} storage-capacity limit — {now.isoformat()}\n\n'
            'The full checkpoint and outgoing note were saved to the separately authorized Google Drive destination. '
            f'Library saved {len(libraries)} transport files and explicitly rejected {len(failures)} others with '
            'library_storage_limit_exceeded. The raw messages and exact failed filenames are retained in the upload and save receipts. '
            'The redundant Library/Space requirement is not claimed complete. Saved checkpoints are preserved; no deletion, retry of a saved item, '
            'or permission request was used to work around the quota. Available Page file uploads have a 10 MiB limit, which does not accept '
            'the existing 95 MiB transport parts. The task continues with the full durable Drive copy and the next scheduled checkpoint.\n')
    print(json.dumps({k:saved[k] for k in ['at_utc','checkpoint','archive_sha256','member_count',
        'complete_drive_copy','complete_library_copy','redundant_save_requirement_complete','next_checkpoint_due','task_continues']},indent=2))

if __name__=='__main__':main()
