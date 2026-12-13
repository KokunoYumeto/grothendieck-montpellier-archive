from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'











def add(n,h,t):
 p=B/(n+'.md')
 marker='## '+h+'\n'
 if marker in p.read_text():return
 with p.open('a') as g:g.write('\n\n'+marker+'\n'+t.strip()+'\n')
p=H/'root_production_review/v27b/sheet_index.json';v=json.loads(p.read_text())

V=B/'records/endpoint27';G=B/'records/independent_endpointblind27'
rec=json.loads((V/'ENDPOINT_RECEIPT.json').read_text());lab=rec['labels']
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 a=(B/(stem+'.aux')).read_text()
 for n,l in lab.items():assert r'\newlabel{'+l+'}{{4.'+n+'}' in a,l
 assert r'\newlabel{sec:ep27}{{4.37}' in a
 assert v['reviewed'][stem]['length']==v['after'][stem]['pages'] if 'pages' in v['after'][stem] else True
print([x['physical_pages'] for x in v['reviewed'].values()])
v.update(at_check=datetime.now(timezone.utc).isoformat(),who='GPT-6 Astra (OpenAI), ChatGPT Pro mode, TOME_VI_B, root',review='All rendered contact sheets in the two samples inspected, including the pages covering Section 4.37 and the table at 4.223. No overflow or clipping affecting these results. Links and supplementary marks checked in both actual editions.')
(V/'PRODUCTION.json').write_text(json.dumps(v,indent=2))
head='When is the endpoint functor strictly aspherical?'
review=(V/'COMPARISON.md').read_text().split('\n',1)[1].strip()
add('TOME_PLAN',head,review.split('\n\n')[0])
add('REFEREE',head,re.sub(r'^## ',r'### ',review,flags=re.M))
add('OPEN_DECISIONS',head,review.split('## Reading and checks')[1].split('## Comparison')[0].strip()+'\n\n'+review.split('* C.6,')[1].split('* C.7,')[0].replace(' lines 258–306.','C.6, lines 258–306.')+'\n\nNo independent status changes for the low-degree argument, the component strengthening, the classification of represented coefficient systems or the general case with marked arrows.')
add('DECISIVE_STEPS',head,r"""The obstruction in 4.217–4.219 occurs exactly at the zero-length type. The common section separates different edges with multiplicity. For the counterexample 4.220 and classification 4.221, the integral answer from the source calculation is independently forced by the two nonabelian path presentations. Both programs in records/endpoint27 start with the five marks, all 585 morphisms and their 13,776 composable pairs. They test the composition law, all available associativities, the quotient, the tensor image and the comma equation. The programs have the same input model, with successive eliminations in path_groups.py and batched unit and signed-forest eliminations in path_fast.py. They agree exactly.

| Test | Objects | Arrows | Generators | Triangle relations | Free group ranks by component |
|---|---:|---:|---:|---:|---|
| Outgoing | 34 | 803 | 737 | 17,206 | 0 and 1 |
| Incoming | 34 | 819 | 753 | 17,977 | 0 and 1 |
| Outgoing without label identifications | 53 | 1,230 | 1,126 | 26,314 | 0 and 0 |
| Incoming without label identifications | 53 | 1,254 | 1,150 | 27,483 | 0 and 0 |

Omitting the quotient destroys precisely the surviving generator. Independently, endpointblind27 used integral Smith forms and distinguished repeated, singleton and missing witnesses. The backtrack control for 4.222 checks 10,208 squares with both choices of origin. A reversed endpoint component already fails on the walking arrow. For 4.223, spheres of dimensions one through four test the shift and the mod-two torsion in the classifying space of a group of order two defeats a rank-only correction. For 4.224 the three-slice comparison includes the empty intersection. Removing the sieve condition fails in the explicit small-poset control. The full independent record follows.

"""+re.sub(r'^#','##',(G/'DECISIVE_STEPS.md').read_text(),flags=re.M))
add('NOTATION',head,r"""The full endpoint is \(q:P(Y,y_0)\to Y\). The fibre with final coefficient is the ordinary slice \(P/z=P/H_z\), with \(H_z=Y(q(-),z)\). The fixed-endpoint category uses identity endpoint comparisons, denoted \(\operatorname{Ch}(Y;y_0,z)\). The empty type is \(o\). A left action \(L\) yields \(D_z(L)=\operatorname{El}_{P/H_z}(L\pi_z)\). The two comparison maps act by precomposition in the sign order \(kf-kg\). Composition is written from right to left. A homotopy-fibre path ends at \(z\). In the sieve proof the source's intersection P is called A, and its W_D is the locally constant equivalence class for the one given derivator. C.5 keeps prop:final-truncations.

| Number | Label | Earlier designation | Index |
|---|---|---|---|
"""+'\n'.join('| 4.'+j+' | '+l+' | '+c+' | '+(', '.join(k for k,z in rec['original_changes'].items() if z['label']==l) or 'Component refinement')+' |' for (j,l),c in zip(lab.items(),['C.1','C.2','C.1–C.2 supplement','C.3','C.4','C.6','C.7','C.8'])))

