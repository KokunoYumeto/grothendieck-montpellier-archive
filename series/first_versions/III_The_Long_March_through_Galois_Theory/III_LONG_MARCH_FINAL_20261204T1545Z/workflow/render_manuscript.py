"""Locally render the supplied page files for reading their figures."""
import concurrent.futures, os, pathlib, re, subprocess, sys
root=pathlib.Path(__file__).resolve().parents[1]
bindir=root/'working/typeset/.TinyTeX/bin/x86_64-linux'
env={**os.environ, 'PATH':str(bindir)+':'+os.environ['PATH'], 'TEXINPUTS':str(root/'source/tools')+':'}
def render(p):
 d=root/'working/pageviews'/p.parent.name/p.stem
 d.mkdir(parents=True,exist_ok=True)
 text=r'''\documentclass[10pt]{article}
\usepackage[paperwidth=34cm,paperheight=42cm,left=30mm,right=63mm,top=12mm,bottom=18mm,marginparwidth=52mm]{geometry}
\usepackage[full,french]{archive}
\pagestyle{empty}
\begin{document}
'''+'\\input{'+str(p)+'}\n\\end{document}\n'
 (d/'leaf.tex').write_text(text)
 try:
  with (d/'build.txt').open('w') as out:
   x=subprocess.run([str(bindir/'lualatex'),'-no-shell-escape','-interaction=nonstopmode','leaf.tex'],cwd=d,stdout=out,stderr=subprocess.STDOUT,env=env,timeout=60)
  if (d/'leaf.pdf').exists():
   y=subprocess.run(['pdftoppm','-f','1','-l','2','-scale-to','1100','-png','leaf.pdf','leaf'],cwd=d,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  print(p.name,x.returncode,(d/'leaf.pdf').exists(),flush=True)
 except Exception as e:print(p.name,repr(e),flush=True)
if __name__=='__main__':
 files=[p for c in sys.argv[1:] for p in sorted((root/'source/his_french'/c).glob('*.tex'))]
 with concurrent.futures.ThreadPoolExecutor(4) as pool: list(pool.map(render,files))
