"""Configure an extracted TeX Live tree without modifying system directories.

The host supplied LuaHBTeX but no format/data files. Debian packages were
downloaded with apt-get download and extracted with dpkg-deb -x under the
workspace's tex-runtime/install. Those reproducible dependencies are not
part of the mathematical deliverable.
"""
from pathlib import Path
import os, subprocess

PACKAGES = ['texlive-base', 'texlive-latex-base', 'texlive-latex-recommended',
            'texlive-latex-extra', 'texlive-pictures', 'texlive-luatex',
            'texlive-fonts-recommended', 'fonts-texgyre',
            'fonts-texgyre-math', 'lmodern', 'fonts-lmodern',
            'texlive-plain-generic']

def tex_environment(base=None):
    base=Path(base or Path(__file__).resolve().parents[2]/'tex-runtime')
    env=os.environ.copy()
    dist=base/'install/usr/share/texlive/texmf-dist'
    extra=base/'install/usr/share/texmf'
    if not (dist/'tex/latex/base/latex.ltx').is_file():
        return env
    var=base/'var'
    config=base/'config'
    for p in (var,config,var/'web2c/luahbtex'):
        p.mkdir(parents=True,exist_ok=True)
    env.update(TEXMFROOT=str(dist.parent),TEXMFDIST=str(dist),
               TEXMFMAIN=str(dist),TEXMFDEBIAN=str(extra),
               TEXMFSYSVAR=str(var),TEXMFVAR=str(var),
               TEXMFSYSCONFIG=str(config),TEXMFCONFIG=str(config),
               TEXMFCACHE=str(var),TEXMFHOME=str(base/'home-tree'),
               TEXMFLOCAL=str(base/'local-tree'),
               TEXMFCNF=str(dist/'web2c'),
               TEXMF='{'+','.join(map(str,[config,var,extra,dist]))+'}',
               TEXFORMATS=str(var/'web2c')+'//:',
               OSFONTDIR=str(extra/'fonts')+'//')
    return env

def bootstrap():
    env=tex_environment()
    var=Path(env['TEXMFVAR'])
    cfg=Path(env['TEXMFCONFIG'])/'web2c/updmap.cfg'
    cfg.parent.mkdir(parents=True,exist_ok=True)
    maps=sorted((Path(env['TEXMFDIST'])/'fonts/map/dvips/amsfonts').glob('*.map'))
    entries=[('MixedMap',p.name) for p in maps]
    rsfs=Path(env['TEXMFDIST'])/'fonts/map/dvips/rsfs/rsfs.map'
    if rsfs.is_file():
        entries.append(('Map',rsfs.name))
    cfg.write_text(''.join(kind+' '+name+'\n' for kind,name in entries))
    with (var/'font-map-build.txt').open('w') as stream:
        subprocess.run(['updmap-sys','--force'],env=env,stdout=stream,
                       stderr=subprocess.STDOUT,check=True)
    fmt=var/'web2c/luahbtex/lualatex.fmt'
    if not fmt.is_file():
        log=var/'lualatex-format-build.txt'
        with log.open('w') as stream:
            result=subprocess.run(['luahbtex','--ini','--jobname=lualatex',
                                   '--progname=lualatex','-interaction=nonstopmode',
                                   'lualatex.ini'],cwd=fmt.parent,env=env,
                                  stdout=stream,stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(f'format generation failed: {log}')
    print(fmt)

if __name__=='__main__':
    bootstrap()
