from pathlib import Path
import subprocess,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from tex_environment import tex_env
root=Path(__file__).resolve().parents[2]
src=root/'source/field/hexagon/2611.01144v1'
out=root/'source_reading_maps/field_2611_01144'
out.mkdir(exist_ok=True)
names=['fig1_before_after','fig2_metric_gap','fig3_poincare_zones','fig4_tip_geometry','fig5_zone_graph']
s=r'''\documentclass{article}
\pdfextension mapfile{+cm.map}
\pdfextension mapfile{+cmextra.map}
\pdfextension mapfile{+symbols.map}
\pdfextension mapfile{+lm.map}
\usepackage[a3paper,margin=20mm]{geometry}
\usepackage{fontspec,amsmath,amssymb,tikz,hyperref}
\usetikzlibrary{decorations.pathreplacing}
\setmainfont{Latin Modern Roman}
\newcommand{\HH}{\mathbb{H}}
\newcommand{\RR}{\mathbb{R}}
\newcommand{\CC}{\mathcal{C}}
\newcommand{\SSet}{\mathcal{S}}
\newcommand{\midpt}{\operatorname{mid}}
\newcommand{\tip}{\operatorname{tip}}
\newcommand{\diam}{\operatorname{diam}}
\newcommand{\cl}{\operatorname{cl}}
\begin{document}
'''
for name in names:
 s+=r'\clearpage\section*{'+name.replace('_',r'\_')+r'}\input{'+str(src/'figures'/f'{name}.tex')+'}\n'
s+=r'\end{document}'
(out/'figures.tex').write_text(s)
env,_=tex_env()
r=subprocess.run(['lualatex','-interaction=nonstopmode','-halt-on-error','figures.tex'],cwd=out,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
(out/'figures.console.txt').write_text(r.stdout)
print(r.returncode,r.stdout[-1200:])
