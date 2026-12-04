from pathlib import Path
import subprocess,sys
from tex_environment import environment
base=Path(__file__).resolve().parents[1]
tmp=base.parent/'tmp/preamble_check';tmp.mkdir(parents=True,exist_ok=True)
s=(base/'sections_support/preamble.tex').read_text()
s+='\n\\begin{document}\n\\chapter{Typography check}\nA finite partition has an algebra of functions $A=\\Lambda^3$.\\par\n\\[\\chi(X)=\\frac1{2\\pi}\\int_X K\\,dA+\\sum_i(1-\\theta_i)+\\theta_\\infty.\\]\n\\end{document}\n'
(tmp/'check.tex').write_text(s)
env=environment();env['TEXINPUTS']=str(base)+':'+env.get('TEXINPUTS','')
r=subprocess.run(['lualatex','-interaction=nonstopmode','-halt-on-error','check.tex'],cwd=tmp,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
(tmp/'stdout.log').write_text(r.stdout)
print(r.returncode);print(r.stdout[-5000:]);sys.exit(r.returncode)
