from pathlib import Path
import re,subprocess,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from tex_environment import tex_env
root=Path(__file__).resolve().parents[2]
src=root/'source/field/hexagon/2611.01416v1/manuscript.tex'
out=root/'source_reading_maps/field_2611_01416'
out.mkdir(exist_ok=True)
figs=re.findall(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',src.read_text(),re.S)
s=r'''\documentclass{article}
\pdfextension mapfile{+cm.map}
\pdfextension mapfile{+cmextra.map}
\pdfextension mapfile{+symbols.map}
\pdfextension mapfile{+lm.map}
\usepackage[a3paper,margin=20mm]{geometry}
\usepackage{fontspec,amsmath,amssymb,tikz}
\definecolor{qblue}{HTML}{24576C}
\definecolor{qgold}{HTML}{BE771E}
\usetikzlibrary{arrows.meta,calc,positioning}
\newcommand{\R}{\mathbb{R}}
\newcommand{\ip}[2]{\langle #1,#2\rangle}
\setmainfont{Latin Modern Roman}
\begin{document}
'''
for i,fig in enumerate(figs,1):
 s+=r'\clearpage\section*{Figure '+str(i)+'}\n'+fig+'\n'
s+=r'\end{document}'
(out/'figures.tex').write_text(s)
env,_=tex_env()
r=subprocess.run(['lualatex','-interaction=nonstopmode','-halt-on-error','figures.tex'],cwd=out,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
(out/'figures.console.txt').write_text(r.stdout)
print(len(figs),'figures; exit',r.returncode,r.stdout[-650:])
