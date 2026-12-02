#!/usr/bin/env python3
"""Package the current deliverables without source attachments or runtime caches."""
import argparse, hashlib, json, zipfile
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser();ap.add_argument('destination');ap.add_argument('--packed-qa',action='store_true',help='Store verified lossless QA image bundle instead of duplicate raster files');args=ap.parse_args()
dst=Path(args.destination).resolve()
if dst.exists():raise SystemExit('Refusing to overwrite an existing delivery or checkpoint')
encoded=[]
if args.packed_qa:
 receipt_path=ROOT/'qa_bundle/DELIVERY_RESTORATION_RECEIPT.json'
 image_manifest=ROOT/'qa_bundle/DELIVERY_ORIGINAL_IMAGES.json'
 if not receipt_path.exists() or not image_manifest.exists():raise SystemExit('Verified lossless QA bundle is required')
 receipt=json.loads(receipt_path.read_text())
 if receipt.get('verified') is not True:raise SystemExit('QA restoration is not verified')
 encoded=json.loads(image_manifest.read_text())
 if len(encoded)!=2876 or receipt.get('original_image_paths')!=2876:raise SystemExit('Incomplete image bundle')
 if {x['path'] for x in encoded}!={str(p.relative_to(ROOT)) for p in (ROOT/'qa').rglob('*') if p.is_file()}:raise SystemExit('The bundle does not account for every QA file')
 for item in encoded:
  name=item['path'];p=ROOT/name
  if not name.startswith('qa/') or '..' in Path(name).parts:raise SystemExit('Unsafe image path')
  if not p.is_file() or p.stat().st_size!=item['bytes'] or hashlib.sha256(p.read_bytes()).hexdigest()!=item['sha256']:raise SystemExit('Image manifest no longer matches '+name)
 for item in receipt['bundle_files']:
  p=ROOT/item['path']
  if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=item['sha256']:raise SystemExit('Verified bundle changed: '+item['path'])
files=[]
for p in sorted(ROOT.rglob('*')):
 if not p.is_file() or '__pycache__' in p.parts or p.suffix in {'.pyc','.zip'}:continue
 if args.packed_qa and p.relative_to(ROOT).parts[0]=='qa':continue
 if p.parent.name=='logs' and p.suffix in {'.aux','.out','.toc','.pdf'}:continue
 if p.name.startswith('test'):continue
 files.append(p)
manifest=[]
with zipfile.ZipFile(dst,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in files:
  b=p.read_bytes();name=str(p.relative_to(ROOT));z.writestr(name,b,compress_type=zipfile.ZIP_STORED if args.packed_qa and p.suffix=='.xz' and p.relative_to(ROOT).parts[0]=='qa_bundle' else zipfile.ZIP_DEFLATED);manifest.append({'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
 info={'created_utc':datetime.now(timezone.utc).isoformat(),'files':manifest}
 if encoded:info.update({'encoded_files':encoded,'restore_encoded_files':'python scripts/restore_qa.py','encoding':'Lossless image bundle; restoration verifies every original PNG SHA-256'})
 z.writestr('PACKAGE_MANIFEST.json',json.dumps(info,ensure_ascii=False,indent=2)+'\n')
with zipfile.ZipFile(dst) as z:
 bad=z.testzip()
 if bad:raise SystemExit('CRC failure: '+bad)
print(json.dumps({'file':str(dst),'stored_files':len(files)+1,'encoded_image_paths':len(encoded),'bytes':dst.stat().st_size,'sha256':hashlib.sha256(dst.read_bytes()).hexdigest()}))
