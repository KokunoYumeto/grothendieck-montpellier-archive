from c2_stage import *
import sys,subprocess,shutil
D=Path('input/rescd');U=Path('b/records/C2_33')
root=D/'replay';C=root/'code/root';C.mkdir(exist_ok=True,parents=True);(root/'tables').mkdir(exist_ok=True)
for p in D.glob('*.py'):shutil.copyfile(p,C/p.name)
out=[]
for script,files in [('verify_counterexamples',['verification_output.json']),('verify_D',['D_output.json','D_BISITE_B15.csv']),('verify_coverings',['coverings_output.json'])]:
 with (U/(script+'.out')).open('w') as f:subprocess.run([sys.executable,str(C/(script+'.py'))],stdout=f,check=True)
 for name in files:
  g=(root/'tables' if name.endswith('csv') else C)/name
  out.append(dict(file=name,original=digest(D/name),rerun=digest(g),identical=g.read_bytes()==(D/name).read_bytes()))
  if not out[-1]['identical']:print(name,'DIFFERENCE')
write(U/'rerun.tsv',out)
print(len(out),'comparisons')
