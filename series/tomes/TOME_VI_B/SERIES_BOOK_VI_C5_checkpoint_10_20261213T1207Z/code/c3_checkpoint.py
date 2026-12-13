#!/usr/bin/env python3
"""Stream a complete C3 checkpoint into <=95 MiB parts and original manifest.

Run only at the scheduled 45-minute checkpoint. Never overwrite an earlier
delivery. Retain the current reviewed PDFs and review images, all mathematical
work, logs, source manifests, scripts, records and pending drafts. Superseded
review media stay in their identified original checkpoint; failed/unreviewed
build PDFs are represented by their complete source/log/hash receipts.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, os, shutil, sys, zipfile

ROOT=Path(os.environ.get('C3_CHECKPOINT_SOURCE_ROOT', str(Path(__file__).resolve().parents[2]))).resolve()
B=ROOT/'TOME_VI_B'
DEST=Path(os.environ.get('C3_CHECKPOINT_DESTINATION', str(ROOT.parent/'deliveries_c3'))).resolve()
DEST.mkdir(exist_ok=True)
num=int(sys.argv[1]); name=f'SERIES_BOOK_VI_C3_checkpoint_{num:02d}'
zipname=name+'.zip'; LIMIT=95*1024**2
assert not list(DEST.glob(name+'*')), 'Earlier delivery exists; never overwrite.'
assert (ROOT/(name+'_out.md')).is_file(), 'Write the outgoing note first.'
record=B/'records'/f'C3_CHECKPOINT_{num:02d}'; record.mkdir(exist_ok=False)
now=datetime.now(timezone.utc).isoformat()
usage=shutil.disk_usage(ROOT)
memory={}
for line in Path('/proc/meminfo').read_text().splitlines():
 k,v=line.split(':',1)
 if k in ('MemTotal','MemAvailable','SwapTotal','SwapFree'): memory[k]=v.strip()
cg=Path('/sys/fs/cgroup/memory.max')
(record/'RESOURCES.json').write_text(json.dumps(dict(at_utc=now,disk_bytes=dict(total=usage.total,used=usage.used,free=usage.free),memory=memory,cgroup_memory_max=cg.read_text().strip() if cg.exists() else None),indent=2)+'\n')
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

CP11_WHOLE = 'ef220585c71600961bd696a86e9d503db7389d9f7dc4a9deb055fbd6ec307b6b'
P08_LATE = {
 'TOME_VI_B/records/C3_RUNTIME/builds/c3_production_17/source/TOME.pdf': 'de833067aef36fe142faa3464e4a8d39a01edbcc4174cb542330d4db378422e3',
 'TOME_VI_B/records/C3_RUNTIME/builds/c3_production_17/source/TOME_WITH_HIS_TEXT.pdf': '6d9f694fb0a49c459eab6d728ecf7fdfab55058738348e35863b8adc7a38494c',
}
def cp11_p08_preservation():
 result = dict(omission_authorized=False, fallback='Retain both exact P08 accepted PDFs until complete CP11 remote verification is evidenced.')
 try:
  prepath=ROOT/'C3_11_PRE_SAVE_VERIFICATION.json'
  savepath=ROOT/'C3_11_SAVE_VERIFICATION.json'
  remotepath=ROOT/'C3_11_REMOTE_CHECKSUMS.json'
  memberpath=B/'records/C3_CHECKPOINT_11/MEMBERS.tsv'
  if not all(p.is_file() for p in (prepath,savepath,remotepath,memberpath)):
   return dict(result,reason='Required actual CP11 verification receipt is not yet present.')
  pre=json.loads(prepath.read_text()); saved=json.loads(savepath.read_text()); remote=json.loads(remotepath.read_text())
  assert pre['archive_sha256']==saved['archive_sha256']==CP11_WHOLE
  assert pre['archive_bytes']==saved['archive_bytes']==519055385
  assert saved['all_original_parts_verified'] is True
  assert saved['all_remote_sizes_and_sha256_verified'] is True
  assert saved['original_manifest_in_helper'] is True
  assert len(pre['parts'])==6
  for part in pre['parts']:
   actual=remote[part['name']]['structuredContent']
   assert int(actual['size'])==part['bytes'] and actual['sha256_checksum']==part['sha256']
  helper=remote['SERIES_BOOK_VI_C3_checkpoint_11_REASSEMBLY.zip']['structuredContent']
  assert int(helper['size'])==pre['helper_bytes'] and helper['sha256_checksum']==pre['helper_sha256']
  with memberpath.open(newline='') as stream:
   members={row['path']:row for row in csv.DictReader(stream,delimiter='\t')}
  for path,digest in P08_LATE.items():
   assert members[path]['sha256']==digest
  return dict(omission_authorized=True,checkpoint='SERIES_BOOK_VI_C3_checkpoint_11.zip',archive_sha256=CP11_WHOLE,
      evidence_sha256={str(p.relative_to(ROOT)):sha(p) for p in (prepath,savepath,remotepath,memberpath)},
      exact_members={path:members[path] for path in P08_LATE},
      qualification='P08 PDFs were omitted from CP10; this binds their actual late retention in CP11 only.')
 except (AssertionError,KeyError,ValueError,TypeError) as error:
  return dict(result,reason='CP11 evidence is incomplete or inconsistent; preserve PDFs.',detail=repr(error))
cp11_p08 = cp11_p08_preservation() if num>=12 else dict(omission_authorized=False,reason='Original CP11 late-retention capture.')
if num>=12:
 (record/'P08_LATE_RETENTION_DECISION.json').write_text(json.dumps(cp11_p08,indent=2)+'\n')

# Omit duplicate/superseded diagnostic media and the explicitly identified
# full third-party PDFs. Their source/retrieval/hash receipts and bounded
# primary-page evidence remain included; external input/runtime trees are absent.
excluded=[]
def ship(p):
 if not p.is_file():return False
 rel=p.relative_to(ROOT).as_posix(); ext=p.suffix.lower(); why=None
 if p.is_symlink():
  if num>=12 and rel in P08_LATE:
   assert sha(p)==P08_LATE[rel], 'P08 cache PDF hash mismatch'
   if not cp11_p08['omission_authorized']:return True
   excluded.append(dict(path=rel,bytes=p.stat().st_size,sha256=sha(p),reason='Accepted P08 pair retained through a verified cache symlink and preserved by the exact CP11 late-retention correction, whole SHA256 '+CP11_WHOLE+'; completed remote and member evidence checked. No CP10 preservation claim.'))
  elif '/C3_RUNTIME/builds/' in rel and ext=='.pdf':
   excluded.append(dict(path=rel,bytes=p.stat().st_size,sha256=sha(p),reason='Old runtime PDF retained byte-for-byte in an external sibling cache through a verified absolute symlink; see C3_CHECKPOINT11_PREPARATION/ROOT_RELOCATION_EXECUTION.json. Complete source/log/digest evidence remains; no deletion or claim that all diagnostic PDFs were archived.'))
  elif '/C3_PRODUCTION08/' in rel and ext in ('.png','.jpg','.jpeg','.pdf') and p.name.startswith('TOME'):
   excluded.append(dict(path=rel,bytes=p.stat().st_size,sha256=sha(p),reason='Superseded P08 review image retained through a verified cache symlink and preserved exactly in SERIES_BOOK_VI_C3_checkpoint_10.zip, whole SHA256 f1a684d927a46a9ba90d9604229bbc65fa1e6e5159ef91ce18329b3cd93a18a7; CP10 member hashes verified. This does not claim that P08 PDFs were included in CP10.'))
  return False
 if '__pycache__' in p.parts or ext=='.pyc':why='regenerable interpreter cache'
 elif ext=='.zip' or '.zip.part' in p.name:why='earlier package or copied archive; never nest packages'
 elif any('/C2_production'+n+'/' in rel for n in ('46','46b')) and ext in ('.pdf','.jpg','.png','.jpeg'):
  why='superseded review media preserved in verified SERIES_BOOK_VI_C2_checkpoint_10.zip; original REVIEW_LOCATOR and hash receipts retained'
 elif num==11 and rel in ('TOME_VI_B/records/C3_RUNTIME/builds/c3_production_19/source/TOME.pdf','TOME_VI_B/records/C3_RUNTIME/builds/c3_production_19/source/TOME_WITH_HIS_TEXT.pdf') and sha(B/p.name)!=sha(p):
  expected={'TOME.pdf':'e66786b5d93094fec8e5f989eda90d59de9ea621204da9e402bdfbf47dd67602','TOME_WITH_HIS_TEXT.pdf':'aafcad626149199403d67d541df4fa00f902f809e3a1429d80fb12f8c2cde3be'}
  assert sha(p)==expected[p.name], 'Current unpromoted build19 candidate changed'
  # Retain this current candidate pair if the accepted root PDFs are still historical. No promotion is inferred.
 elif num>=11 and rel in P08_LATE:
  assert sha(p)==P08_LATE[rel], 'P08 accepted PDF hash mismatch'
  if num>=12 and cp11_p08['omission_authorized']:
   why='Superseded accepted P08 PDF preserved by the explicit late-retention correction in SERIES_BOOK_VI_C3_checkpoint_11.zip, whole SHA256 '+CP11_WHOLE+'; original parts, helper remote size/SHA and exact member hashes verified. It was not included in CP10. Source/log/seal receipts remain.'
  # If verification is not ready, no omission reason is set: retain the exact PDF.
 elif '/C3_RUNTIME/builds/' in rel and ext=='.pdf':
  why='frozen build PDF: current reviewed edition is retained at tome root; earlier diagnostic build source, log and digest retained'
 elif '/C3_RUNTIME/smoke/' in rel and ext=='.pdf':
  why='runtime smoke PDF, not a mathematical deliverable; smoke source, log and digest retained'
 elif '/C3_PRODUCTION01/' in rel and p.parent.name=='C3_PRODUCTION01' and ext in ('.png','.jpg','.jpeg','.pdf') and p.name.startswith('TOME'):
  why='superseded main-edition review media preserved in SERIES_BOOK_VI_C3_checkpoint_01.zip, whole SHA256 865f7bd60ba798e1b13cdec23fd8e1e3c936ad2a9025c26154b44044b6b283e3; exact review and image hashes retained. Standalone reports remain current and are not omitted.'
 elif '/C3_PRODUCTION02/' in rel and p.parent.name=='C3_PRODUCTION02' and ext in ('.png','.jpg','.jpeg','.pdf') and p.name.startswith('TOME'):
  why='superseded main-edition review media preserved in SERIES_BOOK_VI_C3_checkpoint_02.zip, whole SHA256 de85490c133f88e59732ec1f7b52b7d8c7efca5ace45907a52028c461e914f49; exact review and image hashes retained. Standalone groupoid/source reports remain current and are not omitted.'
 elif '/C3_PRODUCTION03/' in rel and p.parent.name=='C3_PRODUCTION03' and ext in ('.png','.jpg','.jpeg','.pdf') and p.name.startswith('TOME') and (B/'records/C3_PRODUCTION04/PROMOTION.json').exists() and (B/'records/C3_PRODUCTION04/RECORD_SHA256SUMS').exists():
  why='superseded main-edition review media preserved in SERIES_BOOK_VI_C3_checkpoint_03.zip, whole SHA256 7fb26859377f8a2edf77e88e6928774fb17c101a6b623b41e14b9442062cc65b; exact review and image hashes retained. Production04 media and all standalone reports are retained.'
 elif '/C3_PRODUCTION04/' in rel and ext in ('.png','.jpg','.jpeg','.pdf') and p.name.startswith('TOME') and (B/'records/C3_PRODUCTION05/PROMOTION.json').exists() and (B/'records/C3_PRODUCTION05/RECORD_SHA256SUMS').exists():
  why='superseded main-edition review media, including prepromotion diagnostics, preserved in SERIES_BOOK_VI_C3_checkpoint_04.zip, whole SHA256 87effb7584f6aca7364cde987444e638121b061b3c230d017849698eea0082f0; exact review and image hashes retained. Production05 media and all distinct standalone reports are retained.'
 elif '/C3_PRODUCTION05/' in rel and ext in ('.png','.jpg','.jpeg','.pdf') and p.name.startswith('TOME') and (B/'records/C3_PRODUCTION06/PROMOTION.json').exists() and (B/'records/C3_PRODUCTION06/RECORD_SHA256SUMS').exists():
  why='superseded main-edition review media preserved in SERIES_BOOK_VI_C3_checkpoint_05.zip, whole SHA256 a32bfc0a03295adc1444376acea870895129166c36595e860d141c0804c5f732; exact source, review and image hashes retained. Production06 media and all distinct standalone reports are retained.'
 elif '/C3_PRODUCTION06/' in rel and ext in ('.png','.jpg','.jpeg','.pdf') and p.name.startswith('TOME') and (B/'records/C3_PRODUCTION07/PROMOTION.json').exists() and (B/'records/C3_PRODUCTION07/RECORD_SHA256SUMS').exists():
  why='superseded main-edition review media, including pass3 diagnostics, preserved in SERIES_BOOK_VI_C3_checkpoint_06.zip, whole SHA256 f4067a12497d2d9bf8a24b6d1ccb5ae247abb5b1160813689b72ef5eeb48b156; exact source, review and image hashes retained. Production07 media and all distinct standalone reports are retained.'
 elif '/C3_PRODUCTION07/' in rel and ext in ('.png','.jpg','.jpeg','.pdf') and p.name.startswith('TOME') and (B/'records/C3_PRODUCTION08/PROMOTION.json').exists() and (B/'records/C3_PRODUCTION08/RECORD_SHA256SUMS').exists():
  why='superseded main-edition review media preserved in SERIES_BOOK_VI_C3_checkpoint_09.zip, whole SHA256 49b0815c4d83525842ffbdaf6dc220bd9bca0dde281c9a62cfc227638aea2652; the original whole and parts were freshly verified before checkpoint10. Exact source, review and image hashes remain. Production08 media and all distinct standalone reports are retained.'
 elif '/C3_PRODUCTION08/' in rel and ext in ('.png','.jpg','.jpeg','.pdf') and p.name.startswith('TOME') and (B/'records/C3_PRODUCTION09/PROMOTION.json').exists() and (B/'records/C3_PRODUCTION09/RECORD_SHA256SUMS').exists():
  why='Superseded P08 main-review images preserved in SERIES_BOOK_VI_C3_checkpoint_10.zip, whole SHA256 f1a684d927a46a9ba90d9604229bbc65fa1e6e5159ef91ce18329b3cd93a18a7; all 108 exact image hashes were verified. P08 accepted PDFs were omitted from CP10 and are explicitly retained once in CP11 under the late-retention correction. All receipts, logs, source and distinct companions remain.'
 elif '/C3_PRODUCTION09/' in rel and p.parent.name=='C3_PRODUCTION09' and ext in ('.png','.jpg','.jpeg','.pdf') and p.name.startswith('TOME') and (B/'records/C3_PRODUCTION10/PROMOTION.json').exists() and (B/'records/C3_PRODUCTION10/RECORD_SHA256SUMS').exists():
  why='Superseded P09 pair and all 26 main-review sheets preserved exactly in SERIES_BOOK_VI_C3_checkpoint_10.zip, whole SHA256 f1a684d927a46a9ba90d9604229bbc65fa1e6e5159ef91ce18329b3cd93a18a7; omission enabled only after a sealed P10 promotion. All focused diagnostics and distinct FIRST/standalone companions remain included.'
 elif '/C3_FINMON_B05_COMPLETED_POST/' in rel and p.name=='Fiedorowicz2002.pdf':
  why='Full third-party primary PDF excluded under the operative checkpoint rule; publisher citation, exact SHA256, complete bounded Lemma/proof reading receipt and mathematical comparison are retained in C3_FINMON_B05_COMPLETED_POST.'
 elif '/C3_FINMON_RECONCILIATION_05/primary/' in rel and p.name in ('Fiedorowicz1984.pdf','Jardine2004_Tac.pdf','JardineErratum.pdf','Atiyah1961.pdf'):
  why='full third-party primary PDF excluded by the operative checkpoint rule; exact retrieval/source hashes, bounded reading receipts, mathematical checks and selected primary-page image evidence are retained in C3_FINMON_RECONCILIATION_05'
 elif '/C3_CORE_FORMAT_REPAIR_07B/smoke/' in rel and ext=='.pdf':
  why='syntax-only diagnostic PDF, not a reviewed standalone publication; complete own source, logs and exact PDF hash remain in SMOKE_RESULT.json and the sealed repair record'
 if why:
  excluded.append(dict(path=rel,bytes=p.stat().st_size,reason=why));return False
 return True

old=ROOT/'CHECKPOINT_MANIFEST.json'
if old.exists():shutil.copy2(old,record/'PREVIOUS_CHECKPOINT_MANIFEST.json')
editions={}
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
 p=B/(stem+'.pdf');editions[stem]=dict(bytes=p.stat().st_size,sha256=sha(p))
manifest=dict(checkpoint=name,status='INCOMPLETE',created_at_utc=now,current_tome='TOME_VI_B',tome_a_opened=False,authoritative_base='SERIES_BOOK_VI_C2_checkpoint_10.zip',previous_c3=None if num==1 else f'SERIES_BOOK_VI_C3_checkpoint_{num-1:02d}.zip',editions=editions,outgoing=name+'_out.md',source_decisions='See TOME_VI_B/records/C3_RECOVERY/XVI_ADMISSION.json and current INVENTORY.tsv.',part_limit_bytes=LIMIT)
old.write_text(json.dumps(manifest,indent=2)+'\n')
paths=sorted(p for p in ROOT.rglob('*') if ship(p))
(record/'OMITTED_MEDIA.json').write_text(json.dumps(excluded,indent=2)+'\n')
paths.append(record/'OMITTED_MEDIA.json'); paths=sorted(set(paths))
members=record/'MEMBERS.tsv'
with members.open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(('path','bytes','sha256'))
 for p in paths:
  if p!=members:w.writerow((p.relative_to(ROOT).as_posix(),p.stat().st_size,sha(p)))
paths.append(members);paths=sorted(set(paths))

class Segments(io.RawIOBase):
 def __init__(self):self.fd=None;self.pos=0;self.whole=hashlib.sha256();self.parts=[]
 def writable(self):return True
 def seekable(self):return False
 def tell(self):return self.pos
 def closepart(self):
  if self.fd:
   n=self.fd.tell();self.fd.flush();os.fsync(self.fd.fileno());self.fd.close()
   self.parts.append(dict(name=self.path.name,bytes=n,sha256=self.h.hexdigest()));self.fd=None
 def write(self,data):
  n=len(data);view=memoryview(data)
  while view:
   if self.fd is None:
    self.path=DEST/(zipname+f'.part{len(self.parts)+1:03d}');self.fd=self.path.open('xb');self.h=hashlib.sha256()
   chunk=view[:LIMIT-self.fd.tell()];self.fd.write(chunk);self.whole.update(chunk);self.h.update(chunk);self.pos+=len(chunk);view=view[len(chunk):]
   if self.fd.tell()==LIMIT:self.closepart()
  return n

stream=Segments()
with zipfile.ZipFile(stream,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5,allowZip64=True) as z:
 for p in paths:z.write(p,'SERIES_BOOK_VI_C3/'+p.relative_to(ROOT).as_posix())
stream.closepart()
transport=dict(schema='C3-stream-transport-v1',checkpoint=name,archive=zipname,bytes=stream.pos,sha256=stream.whole.hexdigest(),parts=stream.parts,entries=len(paths),created_at_utc=now,part_limit_bytes=LIMIT)
(DEST/(name+'_manifest.json')).write_text(json.dumps(transport,indent=2)+'\n')

class Joined(io.RawIOBase):
 def __init__(self):self.pos=0
 def readable(self):return True
 def seekable(self):return True
 def tell(self):return self.pos
 def seek(self,n,whence=0):self.pos=n+(0 if whence==0 else self.pos if whence==1 else stream.pos);return self.pos
 def readinto(self,b):
  if self.pos>=stream.pos:return 0
  i,o=divmod(self.pos,LIMIT);fd=files[i];fd.seek(o);n=fd.readinto(b);self.pos+=n;return n
files=[(DEST/p['name']).open('rb') for p in stream.parts]
with zipfile.ZipFile(io.BufferedReader(Joined(),1024*256)) as z:
 assert len(z.infolist())==len(paths) and z.testzip() is None
for f in files:f.close()
transport['crc_verification']='all members passed'
(DEST/(name+'_manifest.json')).write_text(json.dumps(transport,indent=2)+'\n')
helper=r'''#!/usr/bin/env python3
"""Join adjacent transport parts and verify their ORIGINAL hashes and whole hash."""
from pathlib import Path
import hashlib,json,sys,zipfile
base=Path(__file__).resolve().parent
manifest=json.loads((base/'MANIFEST.json').read_text())
out=base/manifest['archive']
assert not out.exists(), 'Refusing to overwrite an existing archive.'
whole=hashlib.sha256();size=0
try:
 with out.open('xb') as dest:
  for item in manifest['parts']:
   p=base/item['name'];h=hashlib.sha256();n=0
   with p.open('rb') as src:
    while True:
     block=src.read(1024*1024)
     if not block:break
     h.update(block);whole.update(block);dest.write(block);n+=len(block);size+=len(block)
   assert n==item['bytes'] and h.hexdigest()==item['sha256'], 'Part failed: '+item['name']
 assert size==manifest['bytes'] and whole.hexdigest()==manifest['sha256'], 'Whole archive failed.'
 with zipfile.ZipFile(out) as z:assert z.testzip() is None, 'ZIP member CRC failed.'
 print('Verified:',out.name,'bytes:',size,'SHA256:',whole.hexdigest())
except BaseException:
 if out.exists():out.unlink()
 raise
'''
readme='Place these three helper files next to every numbered part. Run python reassemble.py. It verifies every original part and the original whole-file hash before reporting success. The ZIP is a byte-stream split, not separate ZIP volumes. The full archive is not read into memory.\n'
with zipfile.ZipFile(DEST/(name+'_REASSEMBLY.zip'),'x',compression=zipfile.ZIP_DEFLATED) as z:
 z.writestr('MANIFEST.json',json.dumps(transport,indent=2)+'\n');z.writestr('reassemble.py',helper);z.writestr('README.txt',readme)
shutil.copy2(ROOT/(name+'_out.md'),DEST/(name+'_out.md'))
print(json.dumps(transport,indent=2),flush=True)
