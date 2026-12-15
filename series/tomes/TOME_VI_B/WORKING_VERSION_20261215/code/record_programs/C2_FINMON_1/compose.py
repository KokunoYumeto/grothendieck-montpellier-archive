"""Assemble the proposed print insert and machine-readable mappings, 2026-12-11."""
from pathlib import Path
import csv,re
D=Path(__file__).resolve().parent
ix=lambda name:{int(r['row_id'][2:]):r for r in csv.DictReader(open(D/name),delimiter='\t')}
ext=ix('EXTENDED.tsv')
v=ix('LIBRARY_VERIFIED.tsv')
assert len(ext)==len(v)==23
def emit(name,data):
 with open(D/name,'w') as o:
  w=csv.DictWriter(o,list(data[0]),delimiter='\t',lineterminator='\n')
  w.writeheader();w.writerows(data)
s=(D/'section.in').read_text()
out=[];links=[]
for line in s.splitlines():
 m=re.search(r'\\label\{([^}]+)\}',line)
 if m:label=m.group(1)
 if not line.startswith('%ROWS'):
  out.append(line);continue
 group=[int(x) for x in line.split()[1:]]
 for n in group:
  r=ext[n];info=v[n]
  url=info['library_url'].split('results-library/')[1].replace('#','\\#')
  out.append('\\resultslibrary{'+info['library_number']+'}{'+url+'}')
  links.append(dict(row_id=r['row_id'],eid=r['eid'],library_number=info['library_number'],printed_label=label,integration_id=r['integration_id'],section='sec:fin-arrow-cups',statement_locator=r['statement_at'].split('/')[-1],proof_locator=r['proof_at'].split('/')[-1],scope='supplementary re-proof with context' if n in [909,994] else 'same-model statement-first re-proof'))
 for n in group:
  if ext[n]['integration_id']:out.append('\\integratedlabel{'+ext[n]['integration_id']+'}')
assert len(links)==len(ext)==len({x['row_id'] for x in links}) and len({x['printed_label'] for x in links})==11
emit('PRINT_MAP.tsv',links)
(D/'section.tex').write_text('\n'.join(out)+'\n')
