"""Reproduce the local LuaLaTeX repair used in this run, without privileges.

This program downloads dependencies outside the deliverable folder. It assumes
the base TeX Live LaTeX packages and LuaHBTeX binary are installed. Dependencies
are inputs, never included in the checkpoint ZIP. The primary build works with
an ordinary complete TeX installation without running this repair.
"""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import urllib.request

ROOT=Path(__file__).resolve().parents[1]
RUNTIME=ROOT.parent/'work_analysis'/'tex_runtime'
RUNTIME.mkdir(parents=True,exist_ok=True)
TEXROOT=RUNTIME/'extracted/usr/share/texlive/texmf-dist'
CONFIG=RUNTIME/'config'
FORMATS=RUNTIME/'formats'
for path in (CONFIG,FORMATS,RUNTIME/'cache'):
    path.mkdir(parents=True,exist_ok=True)
receipts=[]

def acquire(url,path,digest):
    path.parent.mkdir(parents=True,exist_ok=True)
    if not path.exists():
        request=urllib.request.Request(url,headers={'User-Agent':'Book-IV-source-verification'})
        with urllib.request.urlopen(request,timeout=60) as response:
            data=response.read()
        path.write_bytes(data)
    data=path.read_bytes()
    actual=hashlib.sha256(data).hexdigest()
    if actual!=digest:
        raise RuntimeError(f'Dependency bytes changed: {url}; obtained {actual}')
    receipts.append({'url':url,'bytes':len(data),'sha256':actual})

package=RUNTIME/'texlive-luatex.deb'
acquire('https://deb.debian.org/debian/pool/main/t/texlive-base/texlive-luatex_2024.20250309-1_all.deb',package,
        'c6601d6856af0b9cd25c64fcdab4a219a6ce7fd7a37724f532305add28fc72ff')
subprocess.run(['dpkg-deb','-x',str(package),str(RUNTIME/'extracted')],check=True)
acquire('https://mirrors.ctan.org/macros/latex/contrib/ulem/ulem.sty',
        TEXROOT/'tex/latex/local-ulem/ulem.sty',
        'c97c15736b46cf13071c52070c07aa933fc8253748422d0df56e97286b563685')
acquire('https://mirrors.ctan.org/fonts/libertinus-fonts/otf/LibertinusSerif-Regular.otf',
        TEXROOT/'fonts/opentype/public/libertinus/LibertinusSerif-Regular.otf',
        'eaca0213ab907e36524aa61130ed5b8faa8c0b0f54e74bf84b7c87e85ba25df7')
(CONFIG/'language.dat').write_text('english hyphen.tex\n')
(CONFIG/'language.def').write_text('\\addlanguage{english}{hyphen}{ }{2}{3}\n')
(CONFIG/'language.dat.lua').write_text("return {english={loader='hyphen.tex',lefthyphenmin=2,righthyphenmin=3,synonyms={'usenglish','USenglish','american'}}}\n")
maps=[]
for base in (Path('/usr/share/texlive/texmf-dist'),Path('/usr/share/texmf')):
    for path in sorted(base.glob('fonts/map/dvips/amsfonts/*.map')):
        if path.name in {'cm.map','cmextra.map','cyrillic.map','euler.map','latxfont.map','symbols.map'}:
            maps.append(path)
    maps.extend(sorted(base.glob('fonts/map/dvips/lm/lm.map')))
if not maps:
    raise RuntimeError('Base TeX font maps absent; install a complete TeX distribution.')
(CONFIG/'pdftex.map').write_text('\n'.join(path.read_text() for path in maps))
texmf='{'+str(TEXROOT)+',/usr/share/texlive/texmf-dist,/usr/share/texmf}'
environment={
    'TEXMF':texmf,'TEXINPUTS':str(CONFIG)+'//:',
    'TEXFORMATS':str(FORMATS)+':','TEXMFVAR':str(RUNTIME/'cache'),
    'TEXMFCACHE':str(RUNTIME/'cache'),'TEXFONTMAPS':str(CONFIG)+':',
    'LUAINPUTS':texmf+'/scripts//:'+texmf+'/tex//:'}
(RUNTIME/'tex_environment.json').write_text(json.dumps(environment,indent=2)+'\n')
env=dict(os.environ);env.update(environment)
run=subprocess.run(['luahbtex','--ini','--jobname=lualatex','--progname=lualatex','lualatex.ini'],
                   cwd=FORMATS,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
(RUNTIME/'FORMAT_BUILD.txt').write_text(run.stdout)
run.check_returncode()
(ROOT/'records/build/RUNTIME_INPUTS.json').write_text(json.dumps(receipts,indent=2)+'\n')
print('Local LuaLaTeX format and dependency paths prepared.')
