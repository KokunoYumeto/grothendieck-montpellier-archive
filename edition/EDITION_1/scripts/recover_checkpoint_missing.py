#!/usr/bin/env python3
"""Restore only missing checkpoint members; preserve newer surviving outputs."""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json, os, time, zipfile

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('checkpoint',type=Path)
    ap.add_argument('--root',type=Path,required=True)
    ap.add_argument('--report',type=Path,required=True)
    a=ap.parse_args(); root=a.root.resolve()
    allowed=[root,Path('/tmp/archive-edition-9d86023e0265'),Path('/dev/shm/archive-edition-9d86023e0265')]
    fixtures={'reports/caption_keep/'+k+'/test.pdf' for k in ['before_reading','after_reading','before_full','after_full']}
    records=[]; kept=0; encoded=[]
    with zipfile.ZipFile(a.checkpoint) as z:
        manifest=json.loads(z.read('PACKAGE_MANIFEST.json'))
        for row in manifest['files']:
            name=row['path']; rel=PurePosixPath(name)
            if rel.is_absolute() or '..' in rel.parts: raise ValueError(name)
            if name in fixtures:
                encoded.append(name); continue
            p=(root/'work'/name[len('work_records/'):]) if name.startswith('work_records/') else root/'edition'/name
            if p.exists(): kept+=1; continue
            for parent in reversed(p.parents):
                if parent.is_symlink() and not parent.exists():
                    target=parent.resolve()
                    own=any(target==x or x in target.parents for x in allowed) or str(target).startswith('/dev/shm/edition_')
                    if not own: raise ValueError('Unexpected symlink target '+str(target))
                    target.mkdir(parents=True,exist_ok=True)
            target=p.resolve() if p.is_symlink() else p
            target.parent.mkdir(parents=True,exist_ok=True)
            h=hashlib.sha256(); size=0
            with z.open(name) as f,target.open('xb') as g:
                for block in iter(lambda:f.read(1024*1024),b''):
                    g.write(block); h.update(block); size+=len(block)
            if size!=row['bytes'] or h.hexdigest()!=row['sha256']:
                raise ValueError('Restoration digest mismatch '+name)
            records.append({'path':name,'bytes':size,'sha256':h.hexdigest()})
    result={'pass':True,'created_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'checkpoint':a.checkpoint.name,'restored_files':len(records),'restored_bytes':sum(x['bytes'] for x in records),'surviving_files_preserved':kept,'encoded_caption_fixtures_preserved':encoded,'files':records}
    a.report.parent.mkdir(parents=True,exist_ok=True)
    a.report.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='files'}),flush=True)

if __name__=='__main__': main()
