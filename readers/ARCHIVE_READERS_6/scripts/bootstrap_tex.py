#!/usr/bin/env python3
"""Repair this session's incomplete TeX Live installation without system writes.

Not needed with a standard, complete TeX Live. Downloads are external build
dependencies, kept outside the deliverable and recorded by URL and SHA-256.
"""
from pathlib import Path
import concurrent.futures, hashlib, json, os, subprocess, urllib.request

ROOT=Path(__file__).resolve().parents[1]
WORK=ROOT.parent/'work'
PACKAGES=[
 'https://deb.debian.org/debian/pool/main/t/texlive-base/texlive-luatex_2024.20250309-1_all.deb',
 'https://deb.debian.org/debian/pool/main/t/texlive-lang/texlive-lang-french_2024.20250309-1_all.deb',
 'https://deb.debian.org/debian/pool/main/t/texlive-extra/texlive-plain-generic_2024.20250309-2_all.deb',
]

def fetch(url):
 p=WORK/'texpackages'/url.rsplit('/',1)[1]
 p.parent.mkdir(parents=True,exist_ok=True)
 if not p.exists():
  with urllib.request.urlopen(url,timeout=60) as src,p.open('wb') as dst:
   while chunk:=src.read(1024*1024):dst.write(chunk)
 return {'url':url,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'path':str(p)}

def main():
 WORK.mkdir(exist_ok=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:records=list(ex.map(fetch,PACKAGES))
 installed=WORK/'texpackages/installed';installed.mkdir(exist_ok=True)
 for row in records:
  subprocess.run(['dpkg-deb','-x',row['path'],str(installed)],check=True)
 local=WORK/'texenv';local.mkdir(exist_ok=True)
 (local/'pdftexconfig.tex').write_text(r'''\pdfoutput=1
\pdfminorversion=7
\pdfcompresslevel=9
\pdfobjcompresslevel=2
\pdfdecimaldigits=3
\pdfpagewidth=210mm
\pdfpageheight=297mm
\pdfhorigin=1in
\pdfvorigin=1in
''')
 (local/'language.dat').write_text('english hyphen.tex\nfrench loadhyph-fr.tex\n')
 (local/'language.dat.lua').write_text("return {['english']={loader='hyphen.tex',lefthyphenmin=2,righthyphenmin=3},['french']={loader='loadhyph-fr.tex',lefthyphenmin=2,righthyphenmin=3}}\n")
 (local/'language.def').write_text('\\addlanguage{USenglish}{hyphen}{}{2}{3}\n\\addlanguage{french}{loadhyph-fr}{}{2}{3}\n')
 trees=[local,installed/'usr/share/texlive/texmf-dist',Path('/usr/share/texlive/texmf-dist'),Path('/usr/share/texmf')]
 envvars={'TEXMF':'{'+','.join(map(str,trees))+'}','TEXFORMATS':str(local)+':','TEXMFCACHE':str(local/'cache'),'TEXMFVAR':str(local/'var'),'TEXMFCONFIG':str(local/'config'),'OSFONTDIR':'/usr/share/fonts//:/usr/share/texmf/fonts//:/usr/share/texlive/texmf-dist/fonts//'}
 for key in ['TEXMFCACHE','TEXMFVAR','TEXMFCONFIG']:Path(envvars[key]).mkdir(parents=True,exist_ok=True)
 entries={}
 for tree in trees:
  for mp in (tree/'fonts/map/dvips').rglob('*.map'):
   for line in mp.read_text(errors='replace').splitlines():
    if line.strip() and not line.lstrip().startswith(('%','#')):entries.setdefault(line.split()[0],line)
 maps=local/'fonts/map/pdftex';maps.mkdir(parents=True,exist_ok=True)
 (maps/'pdftex.map').write_text('\n'.join(entries.values())+'\n')
 (WORK/'tex_environment.json').write_text(json.dumps(envvars,indent=2))
 env=os.environ.copy();env.update(envvars);env['TEXINPUTS']=str(local)+':';env['LUAINPUTS']=str(local)+':';
 with (WORK/'format_build.log').open('w') as log:
  subprocess.run(['luahbtex','-ini','-interaction=nonstopmode','-halt-on-error','-jobname=lualatex','-progname=lualatex','lualatex.ini'],cwd=local,env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
 (ROOT/'qa').mkdir(exist_ok=True)
 for r in records:r.pop('path')
 (ROOT/'qa/TOOLCHAIN_DEPENDENCIES.json').write_text(json.dumps(records,indent=2))
 print('Local LuaLaTeX format ready;',len(entries),'font map entries.',flush=True)

if __name__=='__main__':main()
