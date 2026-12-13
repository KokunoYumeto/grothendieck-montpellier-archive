"""Archive current work, refusing unchanged input files or nested checkpoints."""
from pathlib import Path
import argparse, datetime, hashlib, json, zipfile


def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('source_root',type=Path)
    ap.add_argument('destination',type=Path)
    ap.add_argument('--source-overlay',type=Path,action='append',default=[],
                    help='Additional received source trees whose unchanged bytes must also be excluded.')
    args=ap.parse_args()
    root=Path(__file__).resolve().parents[1]
    src=args.source_root.resolve()
    dest=args.destination.resolve()
    if dest.exists():
        raise SystemExit('Refusing to overwrite an existing checkpoint: '+str(dest))
    source_trees=[src]+[p.resolve() for p in args.source_overlay]
    source_hashes={digest(p):str(p.relative_to(tree)) for tree in source_trees
                   for p in tree.rglob('*') if p.is_file()}
    excluded_suffixes={'.synctex.gz','.fls','.fdb_latexmk'}
    files=[]
    empty_generated=[]
    for p in sorted(root.rglob('*')):
        if not p.is_file() or p==dest or '__pycache__' in p.parts: continue
        if p.suffix.lower()=='.zip': raise SystemExit('Refusing nested ZIP: '+str(p))
        if any(p.name.endswith(x) for x in excluded_suffixes): continue
        h=digest(p)
        if p.stat().st_size==0 and p.name.endswith('.toc') and 'history' in p.parts:
            empty_generated.append({'path':str(p.relative_to(root)),'bytes':0,'sha256':h,
                'reason':'An empty generated failed-build auxiliary is represented completely by this zero-byte metadata; it is not an attached source copy. Recreate as an empty file if needed.'})
            continue
        if h in source_hashes:
            raise SystemExit('Unchanged attached source in deliverables: '+str(p)+' matches '+source_hashes[h])
        files.append((p,h))
    manifest={'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_root_required':True,'completion_status':(root/'REPORT.md').read_text().splitlines()[0],'empty_generated_auxiliaries_represented_by_metadata':empty_generated,'files':[{'path':str(p.relative_to(root)),'bytes':p.stat().st_size,'sha256':h} for p,h in files]}
    dest.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as z:
        for p,h in files:z.write(p,arcname='TOME_II_B/'+str(p.relative_to(root)))
        z.writestr('TOME_II_B/PACKAGE_MANIFEST.json',json.dumps(manifest,indent=2)+'\n')
    print(json.dumps({'archive':str(dest),'bytes':dest.stat().st_size,'files':len(files),'sha256':digest(dest),'completion_status':manifest['completion_status']},indent=2))


if __name__=='__main__':main()
