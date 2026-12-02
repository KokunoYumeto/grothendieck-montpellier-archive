from pathlib import Path
import json
from topology_edit import D
R=Path('/workspace/scratch/11746215f628/final_work/english_new')
patches={
 '156-4_scan006:18':[('. Si ','. If '),(', et :',', and :')],
 '149_scan038:8':[(r'\unsure{(du m|the latter}',r'\unsure{(of the m|the latter}')],
 '149_scan049:14':[(r'\unsure{équivt.|equivalence}',r'\unsure{equivalent|equivalence}')],
 '149_scan049:16':[(r'\unsure{anabelian|anabelian}',r'\unsure{anabelic|anabelian}')],
 '149_scan133:4':[('complétification','completification')],
 '156-3_scan026:37':[(r'\mathrm{element}|\mathrm{elements}|a',r'\mathrm{element}|\mathrm{element}|a')],
 '156-4_scan069:22':[(r'E_{\mathrm{disk.}}',r'E_{\mathrm{disc.}}')],
}
p=D/'topology_overrides.json';d=json.loads(p.read_text())
for key,pairs in patches.items():
 pg,n=key.split(':');path=R/pg.split('_')[0]/(pg+'.tex');t=path.read_text();lines=t.splitlines();s=lines[int(n)-1]
 for a,b in pairs:
  assert a in s or b in s,(key,a)
  s=s.replace(a,b)
 d[key]=s;lines[int(n)-1]=s;path.write_text('\n'.join(lines)+('\n' if t.endswith('\n') else ''))
p.write_text(json.dumps(d,ensure_ascii=False,indent=1))
