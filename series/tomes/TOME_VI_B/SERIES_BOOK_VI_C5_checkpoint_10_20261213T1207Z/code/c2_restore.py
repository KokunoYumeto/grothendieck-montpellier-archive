import zipfile,glob,pathlib,shutil,hashlib
if pathlib.Path("run").exists(): raise RuntimeError("Initial restoration is for a fresh workspace only.")
checkpoint=next(pathlib.Path("upload").glob("SERIES*41*.zip"))
assert checkpoint.stat().st_size==71856031
with checkpoint.open("rb") as stream: assert hashlib.file_digest(stream,"sha256").hexdigest()=="2bfa2614d9360e28c70d21218907857bda106e369d7fe61cd4979b76d46d971f"
for pat,dest in [('SERIES*41(1)','run'),('SERIES*DOCUMENT*','docs'),('SERIES*MESS*','messages'),('TOME_VI_B*','B'),('REFER*','French'),('NOTES*','extra'),('SWEEP*','extra'),('ALPO*','extra')]:
 for f in sorted(glob.glob('upload/'+pat+'.zip')):
  z=zipfile.ZipFile(f)
  for i in z.infolist():
   if i.is_dir():continue
   n=i.filename
   if dest=='run': n=n.removeprefix('SERIES_BOOK_VI/')
   if dest=='B' and n.startswith('latex_sources/EGA_FR/'):continue
   assert '..' not in n.split('/') and not n.startswith('/')
   o=pathlib.Path(dest if dest=='run' else 'input/'+dest)/n
   o.parent.mkdir(parents=True,exist_ok=True)
   with z.open(i) as a,o.open('wb') as b:shutil.copyfileobj(a,b)
  print(f,'OK',flush=True)
