#!/usr/bin/env python3
"""Package only a fully validated set; preserve current checkpoint contents."""
from pathlib import Path
import csv,hashlib,json,os,tempfile,zipfile

ROOT=Path(__file__).resolve().parents[1]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def candidates(checkpoint_members=()):
 for p in sorted(ROOT.rglob('*')):
  if not p.is_file():continue
  rel=p.relative_to(ROOT)
  if 'texcache' in rel.parts:continue
  if '__pycache__' in rel.parts and rel.as_posix() not in checkpoint_members:continue
  if rel.parts[0]=='logs' and p.suffix in ['.pdf','.aux','.toc']:continue
  if p.name.endswith('.zip'):continue
  yield p

def main():
 gate=json.loads((ROOT/'qa/FINAL_VALIDATION.json').read_text());assert gate['passed'] and gate['edition_pdfs']==40
 types=json.loads((ROOT/'qa/TYPESETTING_SUMMARY.json').read_text());assert types['passed'] and types['editions']==40
 assert not json.loads((ROOT/'qa/LEDGER_COVERAGE.json').read_text())['uncovered_changed_new_lines']
 for name in ['README.md','TYPESETTING.md','OPEN_DECISIONS.md','CHANGES_EN.tsv','EN_WRITTEN_HERE.tsv','TERMS_CHANGED.tsv','TERMS_ADDED.tsv','REPORT.tsv','REPORT_EXCEPTIONS.md','SUSPECT_READINGS.tsv','CHECK_EVENTS.tsv','style.tex']:assert (ROOT/name).is_file(),name
 for p in ROOT.glob('*.pdf'):
  receipt=json.loads((ROOT/'logs'/(p.stem+'.success.json')).read_text())
  assert all(digest(ROOT/name)==sha for name,sha in receipt['sha256'].items()),'Stale receipt: '+p.stem
 integrity=list(csv.DictReader((ROOT/'qa/PAGE_INTEGRITY.tsv').open(),delimiter='\t'))
 for row in integrity:
  cote=row['page'].split('_')[0];assert digest(ROOT/'english_new'/cote/(row['page']+'.tex'))==row['english_sha256']
 checkpoint_paths=sorted(set((ROOT.parent/'restore').glob('ARCHIVE_READERS_6_checkpoint_*.zip'))|set(ROOT.parent.glob('ARCHIVE_READERS_6_checkpoint_*.zip')))
 coverage=[];checkpoint_members=set()
 for checkpoint in checkpoint_paths:
  with zipfile.ZipFile(checkpoint) as z:
   for name in z.namelist():
    if name.endswith('/'):continue
    p=ROOT/name;assert p.is_file(),'Missing checkpoint member: '+name
    checkpoint_members.add(name)
    coverage.append({'checkpoint':checkpoint.name,'member':name,'current_version_present':True})
 with (ROOT/'qa/CHECKPOINT_COVERAGE.tsv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=['checkpoint','member','current_version_present'],delimiter='\t');w.writeheader();w.writerows(coverage)
 manifest=ROOT/'MANIFEST_FINAL.tsv'
 with manifest.open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['file','bytes','sha256'])
  for p in candidates(checkpoint_members):
   if p!=manifest:w.writerow([p.relative_to(ROOT).as_posix(),p.stat().st_size,digest(p)])
 files=list(candidates(checkpoint_members));assert sum(p.suffix=='.pdf' for p in files)==40
 included={p.relative_to(ROOT).as_posix() for p in files}
 assert checkpoint_members<=included,'Checkpoint members excluded from final ZIP: '+str(sorted(checkpoint_members-included))
 assert sum(p.name.endswith('_master.tex') for p in files)==20
 dest=ROOT.parent/'ARCHIVE_READERS_6_FINAL.zip';assert not dest.exists(),'Refusing to replace an existing final archive'
 handle=tempfile.NamedTemporaryFile(prefix='archive-final-',suffix='.zip.tmp',dir=ROOT.parent,delete=False);temp=Path(handle.name);handle.close()
 try:
  with zipfile.ZipFile(temp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=True) as z:
   for p in files:z.write(p,p.relative_to(ROOT).as_posix())
  with zipfile.ZipFile(temp) as z:
   assert z.testzip() is None,'ZIP CRC failure'
   assert len(z.namelist())==len(set(z.namelist()))==len(files),'Duplicate or missing ZIP entries'
   for row in csv.DictReader(z.read('MANIFEST_FINAL.tsv').decode().splitlines(),delimiter='\t'):
    b=z.read(row['file']);assert len(b)==int(row['bytes']) and hashlib.sha256(b).hexdigest()==row['sha256'],row['file']
  os.replace(temp,dest)
 finally:
  temp.unlink(missing_ok=True)
 receipt={'file':str(dest),'bytes':dest.stat().st_size,'sha256':digest(dest),'files':len(files),'pdfs':40,'masters':20,'crc_and_manifest_verified':True}
 (ROOT.parent/'work/final_package_receipt.json').write_text(json.dumps(receipt,indent=2));print(json.dumps(receipt,indent=2))

if __name__=='__main__':main()
