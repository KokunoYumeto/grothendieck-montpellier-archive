"""From workspace root. Stream one ZIP, cutting before 95 MiB. Never overwrite any earlier delivery."""
import zipfile,io,hashlib,json,sys,shutil,os
from pathlib import Path
from datetime import datetime,timezone
root=Path('run')
name='SERIES_BOOK_VI_C2_checkpoint_'+sys.argv[1]
zipname=name+'.zip'
dest=Path('deliveries')
assert not list(dest.glob(zipname+'*'))
assert (root/(name+'_out.md')).exists()
limit=95*1024**2
class Segments(io.RawIOBase):
 def __init__(self):
  self.fd=None;self.pos=0;self.h=hashlib.sha256();self.info=[]
 def writable(self):return True
 def tell(self):return self.pos
 def seekable(self):return False
 def closepart(self):
  if self.fd:
   size=self.fd.tell();self.fd.close();self.info.append([str(self.path),self.chunk.hexdigest(),size]);self.fd=None
 def write(self,buf):
  n=len(buf);buf=memoryview(buf)
  while buf:
   if self.fd is None:
    self.path=dest/(zipname+'.part%03d'%(len(self.info)+1))
    self.fd=self.path.open('xb');self.chunk=hashlib.sha256()
   a=buf[:limit-self.fd.tell()];self.fd.write(a);self.h.update(a);self.chunk.update(a);self.pos+=len(a);buf=buf[len(a):]
   if self.fd.tell()==limit:self.closepart()
  return n
 def finish(self):
  self.closepart()
  if len(self.info)==1:
   self.path.rename(dest/zipname);self.info[0][0]=str(dest/zipname)
def sha(p):
 with open(p,'rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def ship(p):
 n=str(p.relative_to(root))
 if p.is_symlink() or not p.is_file() or p.suffix in ['.pyc','.zip'] or '__pycache__' in n:return False
 if n.startswith('TOME_VI_B/trial.') or n.endswith('missfont.log'):return False
 # Intermediate trial renders were diagnostic probes only. Keep their census and logs.
 if '/C2_build32/' in n and p.suffix in ['.pdf','.jpg']:return False
 if p.suffix=='.pdf' and p.name not in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']:return False
 if any('/C2_production'+i+'/' in n for i in ('32','33')) and sys.argv[1]!='01' and p.suffix in ['.pdf','.jpg','.png']:return False
 if any('/C2_production'+i+'/' in n for i in ('35','35b')) and int(sys.argv[1])>=3 and p.suffix in ['.pdf','.jpg','.png']:return False
 if any('/C2_production'+i+'/' in n for i in ('36','36b')) and int(sys.argv[1])>=4 and p.suffix in ['.pdf','.jpg','.png']:return False
 if '/C2_production37/' in n and int(sys.argv[1])>=5 and p.suffix in ['.pdf','.jpg','.png']:return False
 if any('/C2_production'+i+'/' in n for i in ('38','38b')) and int(sys.argv[1])>=6 and p.suffix in ['.pdf','.jpg','.png']:return False
 if any('/C2_production'+i+'/' in n for i in ('39','39b')) and int(sys.argv[1])>=7 and p.suffix in ['.pdf','.jpg','.png']:return False
 if any('/C2_production'+i+'/' in n for i in ('40','40b','41','41b')) and int(sys.argv[1])>=8 and p.suffix in ['.pdf','.jpg','.png']:return False
 if any('/C2_production'+i+'/' in n for i in ('42b','43')) and int(sys.argv[1])>=9 and p.suffix in ['.pdf','.jpg','.png']:return False
 if any('/C2_production'+i+'/' in n for i in ('44','45')) and int(sys.argv[1])>=10 and (root/'TOME_VI_B/records/C2_production46/REVIEW_LOCATOR.tsv').exists() and p.suffix in ['.pdf','.jpg','.png']:return False
 if '/_tmp/' in n:return False
 if '/temp/' in n and p.suffix.lower() in ('.png','.jpg','.pdf','.tif','.tiff'):return False
 return True
book=root/'TOME_VI_B'
manifest=dict(checkpoint=name,at=datetime.now(timezone.utc).isoformat(),status='INCOMPLETE',outgoing=name+'_out.md',previous='SERIES_BOOK_VI_checkpoint_41.zip' if sys.argv[1]=='01'else 'SERIES_BOOK_VI_C2_checkpoint_%02d.zip'%(int(sys.argv[1])-1),editions={})
for t in ('TOME','TOME_WITH_HIS_TEXT'):
 p=book/(t+'.pdf');manifest['editions'][t]=dict(sha256=sha(p),size=p.stat().st_size)
(root/'CHECKPOINT_MANIFEST.json').write_text(json.dumps(manifest,indent=2))
paths=sorted(p for p in root.rglob('*')if ship(p))
parts=Segments()
with zipfile.ZipFile(parts,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5,allowZip64=True)as z:
 for p in paths:
  z.write(p,'SERIES_BOOK_VI_C2/'+p.relative_to(root).as_posix())
parts.finish()
out=dict(zip=zipname,bytes=parts.pos,sha256=parts.h.hexdigest(),parts=parts.info,entries=len(paths))
print(json.dumps(out),flush=True)
(dest/(name+'_manifest.json')).write_text(json.dumps(out,indent=2))
# Seek virtually in the concatenation, for streaming decompression and CRC verification.
class Joined(io.RawIOBase):
 def __init__(self):self.pos=0
 def tell(self):return self.pos
 def seekable(self):return True
 def readable(self):return True
 def seek(self,n,whence=0):self.pos=n+[0,self.pos,parts.pos][whence];return self.pos
 def readinto(self,b):
  if self.pos>=parts.pos:return 0
  i,o=divmod(self.pos,limit);f=files[i];f.seek(o);n=f.readinto(b);self.pos+=n;return n
files=[open(path,'rb') for path,h,n in parts.info]
with zipfile.ZipFile(io.BufferedReader(Joined(),1024*256))as z:
 assert len(z.infolist())==len(paths)and z.testzip()is None
print('All CRC checks passed.')
