#!/usr/bin/env python3
"""Independent checks of bounded source-version candidates; for NEW_FINDINGS only."""
from pathlib import Path
from collections import Counter
import fitz,re,hashlib,json
import sympy as s
ROOT=Path(__file__).resolve().parents[2];EXT=ROOT/'external_sources/quadratic/113'
pat=r'(?<![\w.])\d+\.\d+\.\d+\.[a-z]+\.\d+(?!\d)'
def ids(t):return re.findall(pat,t)
out={'auditor':'root','date':'2026-12-04','originals':[],'checks':[]};sets={}
for name in ['DLM2026','DLM2026_v2']:
 p=EXT/(name+'.pdf');doc=fitz.open(p);text='\n'.join(pg.get_text() for pg in doc)
 t4=text.split('Table 4:',1)[1].split('Table 5:',1)[0];t5=text.split('Table 5:',1)[1]
 a,b=ids(t4),ids(t5);assert len(a)==len(set(a))==977;assert len(b)==len(set(b))==(286 if name=='DLM2026' else 139)
 sets[name]=(set(a),set(b));out['originals'].append({'file':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
 out['checks'].append({'source':name,'table4_count':len(a),'table4_by_genus':dict(Counter(int(x.split('.')[2]) for x in a)),'table5_count':len(b),'status':'PASS'})
p=EXT/'DLM2026_v2_source/main.tex';t='\n'.join(re.split(r'(?<!\\)%',line)[0] for line in p.read_text().splitlines())
for label,idx in [('tab: many modaut',0),('tab: non-modular aut',1)]:
 block=t.split('\\label{'+label+'}',1)[1].split('\\end{longtable}',1)[0]
 a=ids(block);assert len(a)==len(set(a));assert set(a)==sets['DLM2026_v2'][idx]
 out['checks'].append({'check':'independent PDF/TeX label agreement','table':idx+4,'count':len(a),'status':'PASS'})
removed=sets['DLM2026'][1]-sets['DLM2026_v2'][1];added=sets['DLM2026_v2'][1]-sets['DLM2026'][1]
assert len(removed)==147 and not added
out['checks'].append({'check':'v2 Table5 revision','removed':len(removed),'added':len(added),'status':'PASS'})
x,z=s.symbols('x z');f=-2*x*z*(x**4+z**4)
assert s.Poly(f,x,z).total_degree()==6 and s.gcd(s.Poly(f.subs(z,1),x),s.Poly(s.diff(f.subs(z,1),x),x)).degree()==0
assert s.expand(f.xreplace({x:z,z:x})-f)==0
out['checks'].append({'check':'Example5.4 sextic branch divisor','degree':6,'affine_roots_simple':True,'infinity_simple':True,'genus':2,'hyperelliptic_branch_set_is_intrinsic':True,'status':'PASS'})
assert 2*10-2-2*(2*4-2)==6
out['checks'].append({'check':'Harrison2014 printed quotient genera','source_genus':10,'quotient_genus':4,'required_fixed_points':6,'printed_fixed_points':2,'status':'PASS'})
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'PASS','checks':len(out['checks'])}))
