#!/usr/bin/env python3
"""Recreate the pinned private TeX dependencies used by the current tome.

Third-party runtime bytes stay outside the deliverable tree. The three small
runtime_specs files preserve the pinned dependency and font-map specifications.
Run once before building; no historical migration is performed.
"""
from pathlib import Path
import base64, concurrent.futures, hashlib, json, os, shutil, subprocess
import urllib.request

TOME = Path(__file__).resolve().parents[1]
WORK = TOME.parents[1]
RT = WORK / 'runtime_c7'
SPECS = TOME / 'code/runtime_specs'


def environment():
    e = os.environ.copy()
    extra = RT / 'extra'
    e.update(TEXMF='{'+','.join(map(str,[extra, RT/'install/usr/share/texlive/texmf-dist',
                   Path('/usr/share/texmf'),Path('/usr/share/texlive/texmf-dist')]))+'}',
             TEXMFVAR=str(RT/'var'), TEXMFSYSVAR=str(RT/'var'), TEXMFCACHE=str(RT/'var'),
             TEXMFCONFIG=str(RT/'config'), TEXMFSYSCONFIG=str(RT/'config'),
             TEXFORMATS=str(RT/'var/web2c')+'//:', TEXFONTMAPS=str(extra/'maps')+'//:',
             TEXINPUTS=str(TOME)+':'+str(TOME/'tools')+':'+str(extra/'tex/latex/archive')+':',
             MALLOC_ARENA_MAX='1', MALLOC_TRIM_THRESHOLD_='65536')
    return e


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def main():
    deps=[r for r in json.loads((SPECS/'SOURCE_DOWNLOADS.json').read_text())
          if r['status']=='downloaded']
    helper=json.loads((SPECS/'ARCHIVE_HELPER_RECOVERY_RECEIPT.json').read_text())
    deps.append(dict(name='archive_links.lua',requested_url=helper['api_url'],
                     sha256=helper['sha256']))
    cache=RT/'deps'; cache.mkdir(parents=True,exist_ok=True)
    def fetch(r):
        target=cache/r['name']
        if target.exists() and digest(target)==r['sha256']:
            return str(target)
        urls=list(dict.fromkeys([r['requested_url'],r.get('final_url',r['requested_url'])]))
        if r['name']=='ulem.sty':
            urls.append('https://mirrors.ibiblio.org/CTAN/macros/latex/contrib/ulem/ulem.sty')
        error=None
        for url in urls:
            try:
                request=urllib.request.Request(url,headers={'User-Agent':'Book-VI-build/1.0'})
                with urllib.request.urlopen(request,timeout=45) as response:
                    with target.with_suffix(target.suffix+'.part').open('wb') as out:
                        shutil.copyfileobj(response,out,length=1024*1024)
                break
            except Exception as exc:
                error=exc
        else:
            raise RuntimeError('Dependency download failed: '+r['name']) from error
        part=target.with_suffix(target.suffix+'.part')
        if 'api.github.com' in url:
            part.write_bytes(base64.b64decode(json.loads(part.read_text())['content']))
        if digest(part)!=r['sha256']:
            raise RuntimeError('Dependency digest mismatch: '+r['name'])
        part.replace(target)
        return str(target)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for result in pool.map(fetch,deps):
            print('Verified',Path(result).name,flush=True)
    for sub in ['install','extra/tex/latex/archive','extra/fonts/opentype/c6',
                'extra/maps','var/web2c/luahbtex','var/web2c/pdftex','config']:
        (RT/sub).mkdir(parents=True,exist_ok=True)
    deb=next(r for r in deps if r['name'].endswith('.deb'))
    if not (RT/'install/usr/share/texlive/texmf-dist/tex/luatex/luaotfload').exists():
        subprocess.run(['dpkg-deb','-x',str(cache/deb['name']),str(RT/'install')],check=True)
    for r in deps:
        if r['name'].endswith('.deb'): continue
        sub='extra/fonts/opentype/c6' if r['name'].endswith('.otf') else 'extra/tex/latex/archive'
        shutil.copyfile(cache/r['name'],RT/sub/r['name'])
    fonts={}
    for source in json.loads((SPECS/'MAP_RECONSTRUCTION.json').read_text())['source_maps']:
        path=Path(source['path'])
        if digest(path)!=source['sha256']:
            raise RuntimeError('Installed font-map digest changed: '+str(path))
        names=set(source['font_names'])
        for line in path.read_text().splitlines():
            if line.strip() and line.split()[0] in names:
                fonts.setdefault(line.split()[0],line)
    if len(fonts)!=755: raise RuntimeError('Unexpected font-map entry count')
    (RT/'extra/maps/pdftex.map').write_text('\n'.join(fonts.values())+'\n')
    env=environment()
    for engine,format_name in [('luahbtex','lualatex'),('pdftex','pdflatex')]:
        fmt=RT/'var/web2c'/engine
        if not (fmt/(format_name+'.fmt')).exists():
            with (RT/(format_name+'-format.stdout')).open('w') as log:
                subprocess.run([engine,'-ini']+(['-etex'] if engine=='pdftex' else [])+['-progname='+format_name,'-jobname='+format_name,
                                '-interaction=nonstopmode','-halt-on-error',format_name+'.ini'],
                               cwd=fmt,env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
    for name in ['lualatex.fmt','pdflatex.fmt','luaotfload-main.lua','hislayer.sty','archive.sty',
                 'LibertinusSerif-Regular.otf','archive_links.lua','pdftex.map','plainnat.bst']:
        found=subprocess.check_output(['kpsewhich',name],env=env,text=True).strip()
        if not found: raise RuntimeError('Missing runtime file: '+name)
        print('Ready',name,flush=True)


if __name__=='__main__':
    main()
