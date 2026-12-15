"""Stream a lean checkpoint into transport files no larger than 95 MiB."""
from pathlib import Path
import io,os,re,json,zipfile,hashlib,datetime,shutil,argparse
ap=argparse.ArgumentParser();ap.add_argument('number',type=int);a=ap.parse_args()
R=Path(__file__).resolve().parents[2];O=R.parent/'outputs';O.mkdir(exist_ok=True)
key=R.name;stem=f'{key}_checkpoint_{a.number:02d}';cap=95*1024*1024
assert not list(O.glob(stem+'.zip*')) and not (O/(stem+'_REASSEMBLY.zip')).exists()
# Current-state selection: Telegram003–005 current deliverables; Telegram006 restores all useful work and check notes.
ACTIVE_PREFIXES = ('C6_quadratic_', 'C6_clean_quadratic_', 'C6_independent_lattices_829',
 'C6_independent_pd_pushout_831_833', 'C6_jacobian_', 'C6_independent_jacobian_',
 'C6_fierce_', 'C6_independent_fierce_', 'C6_nori_', 'C6_primitive_',
 'C6_independent_nori_', 'C6_857_', 'C6_reconstruction_', 'C6_small_excess_', 'C6_categories_wild_', 'C6_independent_categories_wild_',
 'C6_boundary_', 'C6_independent_boundary_', 'C6_source_finding_Lyons',
 'C6_local_pi1_', 'C6_independent_local_pi1_')
ADMIN = r'(?:^|_)(accept|admit|admission|approve|append|commit|seal|record|replay|refresh|prepare|restore|recover|integrate|plan|receipt|audit|census|individualize|reconcile|register|import|sort|compact|create|progress|finalize|readiness|update|mark|bind|choose|copy|fill|classify|place|source_exclusions|source_paths|consolidate|adjudicate|materialize|event_normalization|message)'
def omitted(p):
 r=p.relative_to(R);s=r.as_posix();n=p.name
 if '__pycache__' in r.parts or n.endswith(('.pyc','.tmp','.bak')):return 'Transient runtime data.'
 if 'source_views' in r.parts:return 'Source images; excluded by current instructions.'
 if n.endswith(('.aux','.fls','.out','.toc','.fdb_latexmk','.synctex.gz','.fmt')):return 'Rebuildable intermediate.'
 if n.endswith('.pdf'):
  return None if len(r.parts)==2 and r.parts[0] in ('TOME_I_A','TOME_I_B') and n in ('TOME.pdf','TOME_WITH_HIS_TEXT.pdf') else 'PDF duplicate or source/earlier output.'
 if n.endswith(('.png','.jpg','.jpeg','.webp')):
  return None if 'figures' in r.parts and 'records' not in r.parts else 'Page image, source image or render.'
 if n.endswith('.log'):
  return None if len(r.parts)==2 and n in ('TOME.log','TOME_WITH_HIS_TEXT.log') else 'Earlier or intermediate log.'
 if re.search(r'checkpoint_\d+_out\.md$',n):
  return None if n==stem+'_out.md' else 'Earlier checkpoint message.'
 if s.startswith('records/') or '/records/' in s:
  # Telegram006: keep useful proof/check write-ups and source-reading notes,
  # including completed ones cited by CHECK_EVENTS. Exclude only identified bulk.
  if n=='SOURCE_RECORDS.jsonl':return 'Unchanged extracted copy of supplied source records.'
  if n.startswith(('ORIGINAL_READ_VIEW_', 'ORIGINAL_HISTORY_')):return 'Copied supplied-source views/history; attached inputs and provenance retain the originals.'
  if any(re.search(r'(?:^|_)(before|after|staged|staging|transactions?|replays?|receipts?|seals?|caches?)(?:_|$)', x, re.I) for x in r.parts):return 'Administrative copy, receipt, transaction or cache.'
  if re.search(r'(?:^|_)(receipt|seal|admission|guarded|binding|bindings|stage|restore_receipt|replay)(?:_|\.|$)',n,re.I):return 'Administrative receipt, binding or staged-copy record.'
  return None
 if '/code/' in s:
  if 'C2_replay_copies' in r.parts:return 'Earlier duplicate program copy.'
  if n in ('build_current_c6.py','package_current_c6.py','setup_tex_runtime.py','tex_dependencies.json'):return None
  if re.search(ADMIN,n,re.I):return 'Earlier administrative operation; not a current build/check or mathematical program.'
  return None
 if n=='INPUT_RECEIPTS.tsv':return 'Attached-input receipt; supplied inputs are restored independently.'
 return None
included=[];excluded=[]
for p in sorted(R.rglob('*')):
 if not p.is_file():continue
 reason=omitted(p)
 if reason:excluded.append((p.relative_to(R).as_posix(),p.stat().st_size,reason))
 else:included.append(p)
# The restoration note is a current state table, not a second archive catalogue.
rest=R/'RESTORED_FROM.md';s=rest.read_text();marker='\n## Current checkpoint exclusions\n'
s=s.split(marker)[0]+marker+'\nC6 Telegram006 requires completeness: all useful derivations, drafts, proof/reproof/check write-ups, source-reading notes, programs and outputs are retained, including completed notes. Telegram003–005 requires all current manuscript inputs and exactly one current PDF pair per tome. Only copied source inputs, duplicate or superseded builds, renders, caches, intermediate files, receipts, seals and earlier checkpoints are omitted. Nothing in earlier saved checkpoints is deleted.\n'
from collections import Counter
counts=Counter();sizes=Counter()
for path,size,reason in excluded:counts[reason]+=1;sizes[reason]+=size
s+='\n| Excluded category | Files | Bytes |\n|---|---:|---:|\n'+'\n'.join(f'| {reason} | {counts[reason]} | {sizes[reason]} |' for reason in sorted(counts))+'\n'
rest.write_text(s)
class Parts(io.RawIOBase):
 def __init__(self):self.pos=0;self.part=0;self.used=0;self.fp=None;self.whole=hashlib.sha256();self.items=[];self.h=None
 def writable(self):return True
 def seekable(self):return False
 def tell(self):return self.pos
 def _close_part(self):
  if self.fp:self.fp.close();self.items.append({'name':self.path.name,'size_bytes':self.used,'sha256':self.h.hexdigest()});self.fp=None
 def write(self,b):
  b=memoryview(b);n=len(b);self.whole.update(b)
  while b:
   if self.fp is None:
    self.part+=1;self.path=O/f'{stem}.zip.part{self.part:02d}';self.fp=self.path.open('xb');self.h=hashlib.sha256();self.used=0
   take=min(len(b),cap-self.used);piece=b[:take];self.fp.write(piece);self.h.update(piece);self.used+=take;self.pos+=take;b=b[take:]
   if self.used==cap:self._close_part()
  return n
 def finish(self):self._close_part()
stream=Parts()
with zipfile.ZipFile(stream,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=True) as z:
 for p in included:
  arc=key+'/'+p.relative_to(R).as_posix()
  with p.open('rb') as src,z.open(arc,'w',force_zip64=True) as dst:shutil.copyfileobj(src,dst,1024*1024)
stream.finish()
if len(stream.items)==1:
 old=O/stream.items[0]['name'];new=O/(stem+'.zip');old.rename(new);stream.items[0]['name']=new.name
manifest={'archive_name':stem+'.zip','size_bytes':stream.pos,'sha256':stream.whole.hexdigest(),'parts':stream.items,'maximum_part_bytes':cap,'file_count':len(included),'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
mp=O/(stem+'_MANIFEST.json');mp.write_text(json.dumps(manifest,indent=2)+'\n')
helper='''from pathlib import Path
import hashlib,json,shutil,zipfile
R=Path(__file__).resolve().parent
m=json.loads(next(R.glob('*_MANIFEST.json')).read_text())
out=R/'reassembled';out.mkdir(exist_ok=True);target=out/m['archive_name']
assert not target.exists(), 'Refusing to overwrite an existing assembled archive'
h=hashlib.sha256();total=0
with target.open('xb') as dst:
 for p in m['parts']:
  src=R/p['name'];ph=hashlib.sha256();n=0
  with src.open('rb') as f:
   while b:=f.read(1024*1024):ph.update(b);h.update(b);n+=len(b);total+=len(b);dst.write(b)
  assert n==p['size_bytes'] and ph.hexdigest()==p['sha256'],src.name
assert total==m['size_bytes'] and h.hexdigest()==m['sha256']
with zipfile.ZipFile(target) as z:assert z.testzip() is None
print('Verified:',target)
'''
kit=O/(stem+'_REASSEMBLY.zip')
with zipfile.ZipFile(kit,'x',zipfile.ZIP_DEFLATED) as z:
 z.writestr(mp.name,mp.read_text());z.writestr('reassemble.py',helper);z.writestr('README.md','# Checkpoint verification\n\nPut the checkpoint file(s) and these extracted kit files in one directory and run `python reassemble.py`. It checks every size and SHA-256, streams the whole archive into `reassembled/`, and tests every ZIP member CRC. A single `.zip` checkpoint may also be opened directly.\n')
# Verify the newly written ZIP without a second full in-memory copy.
if len(stream.items)==1:
 with zipfile.ZipFile(O/stream.items[0]['name']) as z:assert z.testzip() is None
outnote=R/(stem+'_out.md');shutil.copyfile(outnote,O/outnote.name)
print(json.dumps(manifest,indent=2));print('reassembly',kit)
