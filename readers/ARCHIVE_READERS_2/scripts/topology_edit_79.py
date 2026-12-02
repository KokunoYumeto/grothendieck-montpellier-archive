"""Final word-sign audit, including same-signs inside unsure alternatives."""
from pathlib import Path
import json,re
from topology_edit import D
R=Path('/workspace/scratch/11746215f628/final_work/english_new')
patches={
 '149_scan029:2':[(r'$\unsure{\overline m|=}$',r'\unsure{even|even}')],
 '149_scan031:8':[(r'$\unsure{=|\overline m}$',r'\unsure{same|same}')],
 '149_scan038:2':[(r'$\overline m$s','same')],
 '149_scan038:4':[(r'$\overline m$','same')],
 '149_scan055:10':[(r'in $\unsure{=|\overline m}$',r'in the \unsure{same|same}')],
 '149_scan057:12':[(r'$\unsure{=|\overline m}$',r'\unsure{same|same}')],
 '149_scan058:4':[(r'$\unsure{=|\overline m}$',r'\unsure{same|same}')],
 '149_scan060:3':[(r'$\unsure{=|\overline m}$',r'\unsure{same|same}')],
 '149_scan060:6':[(r'$\unsure{=|\overline m}$',r'\unsure{same|same}')],
 '149_scan060:9':[(r'$\unsure{=|\overline m}$',r'\unsure{same|same}')],
 '149_scan060:13':[(r'$\unsure{=|\overline m}$',r'\unsure{even|even}')],
 '149_scan060:17':[(r'$\unsure{=|\overline m}$',r'\unsure{same|same}')],
 '149_scan061:3':[(r'$\unsure{=|\overline m}$',r'\unsure{even|even}')],
 '149_scan067:9':[(r'one constructs from $\overline m$','one similarly constructs')],
 '149_scan070:2':[(r'it-$\overline m$','itself')],
 '149_scan072:14':[(r'we may assume $\overline m$','we may even assume')],
 '149_scan077:21':[(r'let of $\unsure{=|\overline m}$',r'let \unsure{likewise|likewise}')],
 '156-3_scan023:7':[(r'$\unsure{=|\Leftarrow}$',r'\unsure{even|$\Leftarrow$}')],
 '156-5_scan031:28':[(r'\unsure{has a smallest|$=$ a smallest}',r'\unsure{has a smallest|even a smallest}')],
 '156-5_scan039:38':[(r"\unsure{$=$'|$\Leftarrow$}",r"\unsure{even'|$\Leftarrow$}")],
}
p=D/'topology_overrides.json';d=json.loads(p.read_text())
for key,pairs in patches.items():
 pg,n=key.split(':');path=R/pg.split('_')[0]/(pg+'.tex');t=path.read_text();lines=t.splitlines();s=lines[int(n)-1]
 for a,b in pairs:
  assert a in s or b in s,(key,a)
  s=s.replace(a,b)
 d[key]=s;lines[int(n)-1]=s;path.write_text('\n'.join(lines)+('\n' if t.endswith('\n') else ''))
p.write_text(json.dumps(d,ensure_ascii=False,indent=1))
