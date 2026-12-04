"""Local compilation environment; standard installations need no extra paths."""
from pathlib import Path
import os
BASE=Path(__file__).resolve().parents[2]
def environment():
 env=os.environ.copy()
 extra=BASE/'external_sources/texlive_extra/usr/share/texlive/texmf-dist'
 pkgs=BASE/'external_sources/tex_packages'
 fmt=BASE/'tmp/tex_formats'
 if extra.exists():
  env['TEXINPUTS']=f'.:{pkgs}//:{extra}//:'
  env['LUAINPUTS']=f'{pkgs}//:{extra}//:'
  env['BSTINPUTS']=f'.:{pkgs}//:'
  env['TEXFORMATS']=f'{fmt}:'
 return env
