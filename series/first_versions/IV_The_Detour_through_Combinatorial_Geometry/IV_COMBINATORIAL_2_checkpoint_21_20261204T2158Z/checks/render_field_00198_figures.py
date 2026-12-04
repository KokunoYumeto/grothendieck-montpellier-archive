from pathlib import Path
import subprocess,sys,os
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from tex_environment import tex_env
root=Path(__file__).resolve().parents[2]
src=root/'source/field/hexagon/2612.00198v1'
out=root/'source_reading_maps/field_2612_00198'
out.mkdir(exist_ok=True)
names=['alcove_setup','dominant_tiling','zone_map','levi_boundary','a2_chamber_translation','parabolic_faces']
s=r'''\documentclass{article}
\pdfextension mapfile{+cm.map}
\pdfextension mapfile{+cmextra.map}
\pdfextension mapfile{+symbols.map}
\pdfextension mapfile{+lm.map}
\usepackage[a3paper,margin=20mm]{geometry}
\usepackage{fontspec,amsmath,amssymb,tikz}
\setmainfont{Latin Modern Roman}
\newcommand{\conv}{\operatorname{conv}}
\newcommand{\PB}{\operatorname{PB}}
\input{'''+str(src/'figures/figure_style.tex')+r'''}
\begin{document}
'''
for name in names:
 s+=r'\clearpage\section*{'+name.replace('_',r'\_')+r'}\input{'+str(src/'figures'/f'{name}.tex')+'}\n'
s+=r'\end{document}'
(out/'figures.tex').write_text(s)
env,_=tex_env()
r=subprocess.run(['lualatex','-interaction=nonstopmode','-halt-on-error','figures.tex'],cwd=out,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
(out/'figures.console.txt').write_text(r.stdout)
print(r.returncode,r.stdout[-1400:])
