from pathlib import Path
import subprocess,hashlib,shutil,json,base64,urllib.request,concurrent.futures,os
H=Path('/tmp/SERIES_BOOK_VI')
B=H/'deliverables/SERIES_BOOK_VI/TOME_VI_B'
R=B/'records/runtime_recovery_20261210'
T=H/'tex-runtime';E=H/'tex-extra';V=H/'texmf-var/web2c/luahbtex'
for d in [T,V,H/'texmf-config',E/'maps']:d.mkdir(parents=True,exist_ok=True)
def data(n):return json.loads((R/(n+'.json')).read_text())
def sha(s):return hashlib.sha256(s).hexdigest()
dl=[r for r in data('SOURCE_DOWNLOADS') if r['status']=='downloaded']
a=data('ARCHIVE_HELPER_RECOVERY_RECEIPT');a.update(name='archive_links.lua',requested_url=a['api_url'],final_url='https://raw.githubusercontent.com/KokunoYumeto/grothendieck-montpellier-archive/main/'+a['source_path']);dl.append(a)
def get(r):
 name=r['name'];p=T/name
 if p.exists() and sha(p.read_bytes())==r['sha256']:return
 for link in dict.fromkeys([r['requested_url'],r['final_url']]):
  try:
   b=urllib.request.urlopen(link,timeout=45).read()
   if 'api.github' in link:b=base64.b64decode(json.loads(b)['content'])
   assert sha(b)==r['sha256'],sha(b)
   p.write_bytes(b);print(name,sha(b),flush=True);return
  except Exception as e:print(name,str(e),flush=True)
 print('failed',name,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(get,dl))
if not (T/'usr').is_dir():subprocess.run(['dpkg-deb','-x',str(T/dl[0]['name']),str(T)],check=True)
for r,d in zip(dl[1:],['tex/latex/ulem','fonts/opentype/public/libertinus','tex/latex/archive']):
 if (T/r['name']).is_file():
  (E/d).mkdir(parents=True,exist_ok=True);shutil.copy2(T/r['name'],E/d)
fonts={}
for s in data('MAP_RECONSTRUCTION')['source_maps']:
 p=Path(s['path']);assert sha(p.read_bytes())==s['sha256']
 for l in p.read_text(errors='replace').splitlines():
  if l.strip() and l.split()[0] in s['font_names']:fonts[l.split()[0]]=l
(E/'maps/pdftex.map').write_text('\n'.join(fonts.values())+'\n')
print('private map',len(fonts))
for n in ['runtime_env.sh','runtime_env.json']:shutil.copyfile(R/n,T/n)
os.environ.update(data('runtime_env'))
for n,c in [('format',['luahbtex','-ini','-interaction=nonstopmode','-halt-on-error','-jobname=lualatex','-progname=lualatex','lualatex.ini']),('fonts',['texlua',str(next(T.rglob('luaotfload-tool.lua'))),'--update','--force'])]:
 with (T/(n+'.stdout')).open('w') as h:rc=subprocess.run(c,cwd=V,stdout=h,stderr=subprocess.STDOUT).returncode
 print(n,rc,(T/(n+'.stdout')).read_text()[-450:])

