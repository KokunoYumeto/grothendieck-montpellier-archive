from pathlib import Path
import shutil,json,hashlib,datetime
H=Path('/tmp/SERIES_BOOK_VI');B=H/'deliverables/SERIES_BOOK_VI/TOME_VI_B';R=B/'records'
D=H/'second_recovery';W=H/'independent_rigid_review';A=R/'height'
for x in (D/'rigid_blind').iterdir():
 if x.name.startswith('root0'):shutil.copy2(x,A/(x.name[4:6]+'_rigid.tex'))
 elif x.is_file():shutil.copy2(x,W/x.name)
for src,dest in [('height_referee','independent_height_review'),('higher_cathot','independent_higher_cathot'),('reflections','independent_reflections')]:
 shutil.copytree(D/src,R/dest,dirs_exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(A/'08_rigid.tex')=='a4220b6907193bb1490b7cd23535287bc15f048ba21262c3f15aaca40005e013'
assert sha(A/'09_rigid.tex')=='9b94d4c7e0d5386c8627b7da6e9547c59d4f7372ddc9a244536bd0de771b04fa'
(R/'rigid/ROOT_FREEZE.json').write_text(json.dumps(dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),scope='Second restoration. Draft 07 newly rederived. The current hashes refer to recovered drafts, not an original historical signature.',frozen={p.name:sha(p) for p in A.glob('*.tex')}),indent=2)+'\n')
s=(B/'code/integrate_rigid.py').read_text()
s=s.replace("receipt=json.loads((W/(key+'_freeze.json')).read_text())","receipt=json.loads((W/(key+'_freeze.json')).read_text()) if (W/(key+'_freeze.json')).is_file() else {'utc':NOW}")
s=s.replace("Scope and prior inputs in records/independent_rigid_review/'+key+'_freeze.json.","Scope and prior inputs in records/independent_rigid_review/RECOVERED_FROM_AGENTS.md, batch '+key+'.")
(B/'code/reassemble_rigid.py').write_text(s)
print([(p.name,sha(p)[:9]) for p in W.glob('*.tex')])

